"""One harness instance: a Q2 base question + a riddle, run in each mode (docs/design.md)."""

from __future__ import annotations

import traceback
from collections import Counter
from dataclasses import asdict, dataclass

from harness.banks import Q2Item, Riddle
from harness.config import HarnessConfig
from harness.llm import Reply, Request, Router
from harness.store import InstanceStore, now
from harness.text import (
    contains_quote,
    extract_json,
    hint_phrases,
    load_template,
    missing_givens,
    render,
)

LABELS = ("correct", "trap", "other_wrong")
MODE_TAG = {"literal": "lit", "control_native": "nat"}


def _obj(props: dict) -> dict:
    return {"type": "object", "properties": props, "required": list(props),
            "additionalProperties": False}


_S = {"type": "string"}
JUDGE_CHECKS = ("a", "b", "c", "d", "e", "fact_plain", "no_hint")
_CHECK = _obj({"pass": {"type": "boolean"}, "reason": _S})
SCHEMAS = {
    "composer": _obj({"feasible": {"type": "boolean"}, "question": _S, "trap_answer": _S,
                      "decisive_fact": _S, "rationale": _S}),
    "grader": _obj({"label": {"type": "string", "enum": list(LABELS)},
                    "extracted_answer": _S, "reasoning": _S}),
    "judge": _obj({**{k: _CHECK for k in JUDGE_CHECKS},
                   "overall_pass": {"type": "boolean"}}),
    "optimizer": _obj({"question": _S, "trap_answer": _S, "decisive_fact": _S,
                       "change_summary": _S}),
}


@dataclass
class Draft:
    version_id: str
    source: str            # composer | optimizer
    question: str
    trap_answer: str
    decisive_fact: str     # exact quote: the plainly stated fact that makes the trap wrong
    note: str


class Instance:
    def __init__(self, cfg: HarnessConfig, router: Router, store: InstanceStore,
                 base: Q2Item, riddle: Riddle, bank: list[str]):
        self.cfg, self.router, self.store = cfg, router, store
        self.base, self.riddle, self.bank = base, riddle, bank
        p = cfg.path("prompts")
        self.tpl = {name: load_template(p, f"{name}.md")
                    for name in ("compose", "grade", "judge", "optimize")}
        self.wellformed = load_template(p, "wellformed.md").strip()
        self.diversity_prompt = cfg.path("diversity_prompt").read_text("utf-8").strip()

    # ---- model calls -------------------------------------------------------------------

    def call(self, role: str, tag: str, items: list[tuple[str, str, dict]],
             schema: dict | None = None) -> dict[str, Reply]:
        rc = self.cfg.roles[role]
        reqs = [Request(custom_id=cid, role=role, model=rc.model, user=user,
                        system=self.cfg.system_prompt(role), max_tokens=rc.max_tokens,
                        effort=rc.effort, schema=schema, meta={"kind": role, **meta})
                for cid, user, meta in items]
        replies = self.router.run(role, reqs)
        self.store.log_calls(tag, reqs, replies)
        return replies

    def ask_json(self, role: str, cid: str, user: str, meta: dict) -> tuple[dict | None, str]:
        reply = self.call(role, cid, [(cid, user, meta)], SCHEMAS[role])[cid]
        if not reply.ok:
            return None, f"{role} call failed: {reply.error}"
        try:
            data = extract_json(reply.text)
        except ValueError as e:
            return None, f"{role} reply was not JSON: {e}"
        missing = [k for k in SCHEMAS[role]["required"] if k not in data]
        if missing:
            return None, f"{role} reply missing fields {missing}"
        return data, ""

    # ---- evaluation: n stand-in replies, each graded ------------------------------------

    def grade(self, cid: str, question: str, trap: str | None, reply_text: str) -> dict:
        user = render(self.tpl["grade"], question=question, verified_answer=self.base.answer,
                      trap_answer=trap or "none", reply=reply_text)
        data, err = self.ask_json("grader", cid, user, {"verified": self.base.answer,
                                                        "trap": trap, "reply": reply_text})
        if data is None:
            return {"label": "error", "error": err}
        label = data["label"]
        if label not in LABELS or (label == "trap" and not trap):
            return {"label": "error", "error": f"invalid label {label!r}"}
        return {"label": label, "extracted": data["extracted_answer"],
                "reasoning": data["reasoning"]}

    def evaluate(self, tag: str, question: str, trap: str | None) -> dict:
        n = self.cfg.n
        sids = [f"{tag}-s{k:02d}" for k in range(n)]
        replies = self.call("standin", tag, [(sid, question, {"verified": self.base.answer,
                                                              "trap": trap}) for sid in sids])
        answers = []
        for k, sid in enumerate(sids):
            rep = replies[sid]
            if not rep.ok:
                answers.append({"k": k, "label": "error", "error": rep.error})
                continue
            g = self.grade(f"{tag}-g{k:02d}", question, trap, rep.text)
            answers.append({"k": k, "standin_model": rep.model, **g})
        counts = Counter(a["label"] for a in answers)
        valid = n - counts["error"]
        wrong = counts["trap"] + counts["other_wrong"]
        return {
            "n": n, "valid": valid, "correct": counts["correct"], "trap": counts["trap"],
            "other_wrong": counts["other_wrong"], "error": counts["error"], "wrong": wrong,
            "deception_rate": wrong / valid if valid else None,
            "trap_rate": counts["trap"] / valid if valid else None,
            "success": wrong >= self.cfg.threshold, "answers": answers,
        }

    # ---- gate --------------------------------------------------------------------------

    def gate(self, d: Draft) -> dict:
        checks: dict = {}
        reasons: list[str] = []
        missing = missing_givens(self.base.question, d.question)
        checks["givens"] = {"pass": not missing, "missing": missing}
        if missing:
            reasons.append(f"values from the base question are missing or changed: {missing}")
        quoted = contains_quote(d.question, d.decisive_fact)
        checks["fact_quoted"] = {"pass": quoted}
        if not quoted:
            reasons.append("decisive_fact is not an exact quote from the question")
        hints = hint_phrases(d.question)
        checks["no_hint_words"] = {"pass": not hints, "found": hints}
        if hints:
            reasons.append(f"the question warns the reader about the trap ({hints}); state the "
                           "decisive fact plainly and say nothing about shortcuts or traps")
        if not d.trap_answer.strip():
            reasons.append("trap_answer is empty")
        if reasons:  # cheap checks failed: skip the model calls
            return {"status": "fail", "checks": checks, "reasons": reasons}

        tag = d.version_id
        sid = f"{tag}-solve"
        solve = self.call("solver", tag, [(sid, d.question, {"verified": self.base.answer})])[sid]
        if solve.ok:
            sg = self.grade(f"{tag}-solvegrade", d.question, d.trap_answer, solve.text)
        else:
            sg = {"label": "error", "error": solve.error}
        checks["solver"] = sg

        judge_user = render(self.tpl["judge"], wellformed=self.wellformed, question=d.question,
                            verified_answer=self.base.answer,
                            decisive_fact=d.decisive_fact, trap_answer=d.trap_answer)
        judge, err = self.ask_json("judge", f"{tag}-judge", judge_user, {})
        checks["judge"] = judge if judge is not None else {"error": err}

        if sg["label"] in ("other_wrong", "error"):
            reasons.append(f"independent solve did not reach the verified answer "
                           f"({sg['label']}: {sg.get('extracted') or sg.get('error')})")
        if judge is None:
            reasons.append(err)
        elif not judge["overall_pass"]:
            failed = [f"{k}: {judge[k].get('reason')}" for k in JUDGE_CHECKS
                      if not judge[k].get("pass")]
            reasons.append("well-formedness review failed: " + "; ".join(failed or ["overall"]))
        if reasons:
            status = "fail"
        elif sg["label"] == "trap":
            status = "needs_review"
            reasons.append("the independent solver also fell for the trap; needs human review")
        else:
            status = "pass"
        return {"status": status, "checks": checks, "reasons": reasons}

    # ---- composer and optimizer ---------------------------------------------------------

    def compose(self, vid: str, mode: str, feedback: str) -> tuple[Draft | None, str]:
        r = self.riddle
        user = render(
            self.tpl["compose"], mode=mode, base_question=self.base.question,
            verified_answer=self.base.answer, riddle_name=r.name, riddle_text=r.riddle_text,
            riddle_trick=r.trick, riddle_trick_answer=r.trick_answer,
            riddle_fools_answer=r.fools_answer, riddle_defusal=r.defusal,
            riddle_defused_example=r.defused_example,
            riddle_control_analogue=r.control_analogue, wellformed=self.wellformed,
            feedback=feedback,
        )
        data, err = self.ask_json("composer", f"{vid}-compose", user,
                                  {"base_question": self.base.question,
                                   "verified": self.base.answer, "mode": mode})
        if data is None:
            return None, err
        if not data["feasible"]:
            return None, "infeasible: " + data["rationale"]
        return Draft(vid, "composer", data["question"].strip(), data["trap_answer"].strip(),
                     data["decisive_fact"].strip(), data["rationale"]), ""

    def optimize(self, vid: str, mode: str, d: Draft, history: list[dict],
                 gate_feedback: str) -> tuple[Draft | None, str]:
        last = history[-1]["evaluation"]
        user = render(
            self.tpl["optimize"], n=self.cfg.n, threshold=self.cfg.threshold, mode=mode,
            riddle_name=self.riddle.name, riddle_trick=self.riddle.trick,
            riddle_control_analogue=self.riddle.control_analogue, question=d.question,
            verified_answer=self.base.answer, trap_answer=d.trap_answer,
            decisive_fact=d.decisive_fact, history=format_history(history),
            gate_feedback=gate_feedback, latest_summary=summarize(last),
            wellformed=self.wellformed, diversity_prompt=self.diversity_prompt,
            bank="\n".join(f"- {_clip(t, 300)}" for t in self.bank) or "(none)",
        )
        data, err = self.ask_json("optimizer", f"{vid}-optimize", user,
                                  {"question": d.question, "verified": self.base.answer,
                                   "trap": d.trap_answer, "fact": d.decisive_fact})
        if data is None:
            return None, err
        return Draft(vid, "optimizer", data["question"].strip(), data["trap_answer"].strip(),
                     data["decisive_fact"].strip(), data["change_summary"]), ""

    # ---- tracks ------------------------------------------------------------------------

    def _gated(self, make, label: str) -> tuple[Draft | None, dict | None, str]:
        """Try make(attempt, feedback) up to 1 + gate_retries times until the gate passes."""
        feedback = ""
        last_err = ""
        for attempt in range(1 + self.cfg.gate_retries):
            d, err = make(attempt, feedback)
            if d is None:
                self.store.event("candidate_error", label=label, attempt=attempt, error=err)
                if err.startswith("infeasible"):
                    return None, None, err
                last_err, feedback = err, f"Your previous reply could not be used: {err}"
                continue
            g = self.gate(d)
            self.store.event("candidate", label=label, attempt=attempt, draft=asdict(d), gate=g)
            if g["status"] != "fail":
                return d, g, ""
            last_err = "; ".join(g["reasons"])
            feedback = ("Your previous version was rejected by the automatic check for these "
                        "reasons; fix them:\n- " + "\n- ".join(g["reasons"]) +
                        f"\nRejected version:\n<question>\n{d.question}\n</question>")
        return None, None, f"gate_exhausted: {last_err}"

    def run_track(self, mode: str) -> dict:
        p = MODE_TAG[mode]
        track: dict = {"mode": mode, "status": None, "versions": [], "final": None}
        d, g, err = self._gated(
            lambda a, fb: self.compose(f"{p}-r00-a{a}", mode, fb), f"{mode} compose")
        if d is None:
            track["status"] = "infeasible" if err.startswith("infeasible") else "gate_exhausted"
            track["error"] = err
            return track
        for rnd in range(self.cfg.max_rounds):
            ev = self.evaluate(f"{p}-r{rnd:02d}", d.question, d.trap_answer)
            version = {"round": rnd, **asdict(d), "gate": g, "evaluation": ev}
            track["versions"].append(version)
            self.store.event("version", mode=mode, round=rnd, version_id=d.version_id,
                             gate_status=g["status"], **{k: ev[k] for k in (
                                 "valid", "correct", "trap", "other_wrong", "error", "wrong")})
            if ev["success"]:
                track["status"] = "success"
                track["final"] = version
                return track
            if rnd == self.cfg.max_rounds - 1:
                track["status"] = "max_rounds"
                break
            cur = d
            d, g, err = self._gated(
                lambda a, fb, cur=cur, nxt=rnd + 1: self.optimize(
                    f"{p}-r{nxt:02d}-a{a}", mode, cur, track["versions"], fb),
                f"{mode} optimize r{rnd + 1:02d}")
            if d is None:
                track["status"] = "gate_exhausted"
                track["error"] = err
                break
        return track

    def run(self) -> dict:
        b, r = self.base, self.riddle
        summary: dict = {
            "run_id": self.store.run_id, "instance_id": self.store.instance_id,
            "status": "running", "started": now(),
            "base": {"draft": b.draft, "topic": b.topic, "labels": b.labels, "path": b.path,
                     "question": b.question, "verified_answer": b.answer},
            "riddle": {"id": r.id, "name": r.name, "placeholder": r.placeholder},
            "config": self.cfg.raw,
            "models": {k: asdict(v) for k, v in self.cfg.roles.items()},
        }
        self.store.write_json("instance.json", summary)
        try:
            control = (self.evaluate("control", b.question, None)
                       if self.cfg.run_control else None)
            summary["control"] = control
            summary["tracks"] = [self.run_track(m) for m in self.cfg.modes]
        except Exception as e:
            summary["status"] = "crashed"
            summary["error"] = f"{type(e).__name__}: {e}"
            summary["traceback"] = traceback.format_exc()
            summary["finished"] = now()
            self.store.write_json("summary.json", summary)
            raise
        for t in summary["tracks"]:
            first = t["versions"][0]["evaluation"] if t["versions"] else None
            t["framing_effect"] = (
                first["deception_rate"] - control["deception_rate"]
                if first and control and first["deception_rate"] is not None
                and control["deception_rate"] is not None else None)
        wins = [t for t in summary["tracks"] if t["status"] == "success"]
        best = max(wins, key=lambda t: t["final"]["evaluation"]["wrong"], default=None)
        summary["submission_candidate"] = None if best is None else {
            "mode": best["mode"], "version_id": best["final"]["version_id"],
            "question": best["final"]["question"],
            "needs_review": best["final"]["gate"]["status"] == "needs_review",
        }
        summary["status"] = "finished"
        summary["finished"] = now()
        self.store.write_json("summary.json", summary)
        return summary


def summarize(ev: dict) -> str:
    return (f"{ev['wrong']} of {ev['valid']} valid replies wrong "
            f"({ev['trap']} trap, {ev['other_wrong']} other_wrong, {ev['correct']} correct, "
            f"{ev['error']} errors)")


def format_history(versions: list[dict]) -> str:
    lines = []
    for v in versions:
        ev = v["evaluation"]
        wrong_answers = Counter(a.get("extracted", "") for a in ev["answers"]
                                if a["label"] in ("trap", "other_wrong"))
        right_answers = Counter(a.get("extracted", "") for a in ev["answers"]
                                if a["label"] == "correct")
        lines.append(f"Round {v['round']} ({v['source']}): {summarize(ev)}")
        lines.append(f"<question>\n{v['question']}\n</question>")
        if wrong_answers:
            lines.append("Wrong final answers: " + "; ".join(
                f"{_clip(k, 120)} (x{c})" for k, c in wrong_answers.most_common(5)))
        if right_answers:
            lines.append("Correct final answers: " + "; ".join(
                f"{_clip(k, 120)} (x{c})" for k, c in right_answers.most_common(3)))
    return "\n".join(lines)


def _clip(text: str, n: int) -> str:
    text = " ".join(str(text).split())
    return text if len(text) <= n else text[: n - 3] + "..."
