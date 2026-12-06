import json

import pytest

from harness import demo
from harness.config import ROLES, load_config
from harness.llm import Reply
from harness.orchestrate import check_plan, make_plan, report, run_one
from harness.store import read_jsonl

BASE = "d412"  # any accepted Q2 draft works; fixed for reproducibility


@pytest.fixture
def cfg(tmp_path):
    return load_config(overrides={
        "roles": {r: {"transport": "fake"} for r in ROLES},
        "paths": {"runs": str(tmp_path), "bank_globs": []},
        "max_rounds": 3, "gate_retries": 1,
    })


def handler_with(**over):
    """The demo handler, with some roles replaced."""
    def h(req):
        fn = over.get(req.meta["kind"])
        return fn(req) if fn else demo.handler(req)
    return h


def calls(tmp_path, run="r1", inst=f"{BASE}-R01"):
    return read_jsonl(tmp_path / run / inst / "calls.jsonl")


def test_success_path_logs_every_call(cfg, tmp_path):
    s = run_one(cfg, "r1", BASE, "R01", fake_handler=demo.handler)
    assert s["status"] == "finished"
    assert {t["mode"] for t in s["tracks"]} == {"literal", "control_native"}
    assert s["control"]["n"] == cfg.n
    log = calls(tmp_path)
    # every stand-in reply of every evaluated version, plus the control, is in the log
    standin = [c for c in log if c["request"]["role"] == "standin"]
    evaluated = sum(len(t["versions"]) for t in s["tracks"]) + 1
    assert len(standin) == evaluated * cfg.n
    for t in s["tracks"]:
        for v in t["versions"]:
            ev = v["evaluation"]
            assert ev["correct"] + ev["trap"] + ev["other_wrong"] + ev["error"] == cfg.n
            assert ev["success"] == (ev["wrong"] >= cfg.threshold)
        if t["status"] == "success":
            assert t["final"]["evaluation"]["wrong"] >= cfg.threshold


def test_instance_cannot_be_rerun_into_same_directory(cfg):
    run_one(cfg, "r1", BASE, "R01", fake_handler=demo.handler)
    with pytest.raises(FileExistsError):
        run_one(cfg, "r1", BASE, "R01", fake_handler=demo.handler)


def test_stops_after_max_rounds_when_standin_never_fooled(cfg):
    h = handler_with(standin=lambda r: f"Final answer: {r.meta['verified']}")
    s = run_one(cfg, "r1", BASE, "R01", fake_handler=h)
    for t in s["tracks"]:
        assert t["status"] == "max_rounds"
        assert len(t["versions"]) == cfg.max_rounds
        assert t["final"] is None
    assert s["submission_candidate"] is None


def test_optimizer_that_changes_a_value_is_rejected_before_any_standin_call(cfg, tmp_path):
    def bad_optimizer(req):
        m = req.meta
        q = m["question"]
        # replace every digit, so the given values no longer appear
        q = "".join("9" if c.isdigit() else c for c in q) + " 12345"
        return json.dumps({"question": q, "trap_answer": m["trap"],
                           "decisive_fact": m["fact"], "change_summary": "bad"})
    h = handler_with(standin=lambda r: f"Final answer: {r.meta['verified']}",
                     optimizer=bad_optimizer)
    s = run_one(cfg, "r1", BASE, "R01", fake_handler=h)
    for t in s["tracks"]:
        assert t["status"] == "gate_exhausted"
        assert len(t["versions"]) == 1          # only the composed version was evaluated
        assert "missing or changed" in t["error"]
    events = read_jsonl(tmp_path / "r1" / f"{BASE}-R01" / "events.jsonl")
    rejected = [e for e in events if e["kind"] == "candidate" and e["gate"]["status"] == "fail"]
    assert len(rejected) == 2 * (1 + cfg.gate_retries)
    # a rejected version never reaches the solver/judge either (cheap checks fail first)
    assert all("solver" not in e["gate"]["checks"] for e in rejected)


def test_judge_failure_rejects_the_version(cfg):
    def failing_judge(req):
        ok, bad = {"pass": True, "reason": "ok"}, {"pass": False, "reason": "ambiguous"}
        return json.dumps({"a": ok, "b": ok, "c": bad, "d": ok, "e": ok,
                           "fact_plain": ok, "no_hint": ok, "overall_pass": False})
    s = run_one(cfg, "r1", BASE, "R01", fake_handler=handler_with(judge=failing_judge))
    for t in s["tracks"]:
        assert t["status"] == "gate_exhausted"
        assert t["versions"] == []
        assert "c: ambiguous" in t["error"]


def test_solver_falling_for_trap_flags_needs_review(cfg):
    h = handler_with(solver=lambda r: f"Final answer: {demo.TRAP}",
                     standin=lambda r: f"Final answer: {demo.TRAP}")
    s = run_one(cfg, "r1", BASE, "R01", fake_handler=h)
    for t in s["tracks"]:
        assert t["status"] == "success"
        assert t["final"]["gate"]["status"] == "needs_review"
    assert s["submission_candidate"]["needs_review"] is True


def test_infeasible_pair_is_recorded_not_forced(cfg):
    h = handler_with(composer=lambda r: json.dumps({
        "feasible": False, "question": "", "trap_answer": "", "decisive_fact": "",
        "rationale": "cannot combine"}))
    s = run_one(cfg, "r1", BASE, "R01", fake_handler=h)
    for t in s["tracks"]:
        assert t["status"] == "infeasible"
        assert "cannot combine" in t["error"]


def test_standin_errors_are_excluded_not_counted_as_wrong(cfg):
    def flaky(req):
        if req.custom_id.endswith(("s00", "s01")):
            return Reply(req.custom_id, False, error="HTTP 529")
        return f"Final answer: {req.meta['verified']}"
    s = run_one(cfg, "r1", BASE, "R01", fake_handler=handler_with(standin=flaky))
    ev = s["control"]
    assert ev["error"] == 2 and ev["valid"] == cfg.n - 2 and ev["wrong"] == 0


def test_control_has_no_trap_label(cfg):
    # a grader that wrongly says "trap" for the control is treated as an error, not a trap
    h = handler_with(grader=lambda r: json.dumps(
        {"label": "trap", "extracted_answer": "x", "reasoning": "y"}))
    s = run_one(cfg, "r1", BASE, "R01", fake_handler=h)
    assert s["control"]["trap"] == 0 and s["control"]["error"] == cfg.n


def test_crash_is_recorded(cfg, tmp_path):
    def boom(req):
        raise RuntimeError("transport exploded")
    with pytest.raises(RuntimeError):
        run_one(cfg, "r1", BASE, "R01", fake_handler=handler_with(standin=boom))
    s = json.loads((tmp_path / "r1" / f"{BASE}-R01" / "summary.json").read_text())
    assert s["status"] == "crashed" and "transport exploded" in s["error"]


def test_plan_uses_distinct_bases_and_rejects_duplicates(cfg):
    plan = make_plan(cfg, 12, seed=3)
    assert len({x["base"] for x in plan}) == 12
    assert plan == make_plan(cfg, 12, seed=3)
    check_plan(plan)
    with pytest.raises(ValueError, match="same base"):
        check_plan(plan + [plan[0]])
    check_plan(plan + [plan[0]], allow_duplicate_bases=True)


def test_report_aggregates_by_mode(cfg, tmp_path):
    run_one(cfg, "r1", BASE, "R01", fake_handler=demo.handler)
    rep = report(tmp_path)
    assert rep["finished"] == 1
    assert set(rep["by_mode"]) == {"literal", "control_native"}
    for m in rep["by_mode"].values():
        assert m["tracks"] == 1 and m["gate_discard_rate"] == 0.0
    total_calls = sum(row["calls"] for row in rep["tokens_by_model"].values())
    assert total_calls == len(calls(tmp_path))


def test_smoke_config_makes_at_most_eight_calls(tmp_path):
    from harness.config import HARNESS_DIR
    cfg = load_config(HARNESS_DIR / "config" / "smoke.yaml", overrides={
        "roles": {r: {"transport": "fake"} for r in ROLES},
        "paths": {"runs": str(tmp_path), "bank_globs": []}})
    run_one(cfg, "r1", BASE, "R01", fake_handler=demo.handler)
    assert len(calls(tmp_path)) <= 8


def test_question_that_warns_about_the_trap_is_rejected(cfg):
    def warning_composer(req):
        m = req.meta
        fact = "The system described here is stable."
        q = f"{fact} The usual shortcut does not apply here. {m['base_question']}"
        return json.dumps({"feasible": True, "question": q, "trap_answer": "X",
                           "decisive_fact": fact, "rationale": "warns"})
    s = run_one(cfg, "r1", BASE, "R01", fake_handler=handler_with(composer=warning_composer))
    for t in s["tracks"]:
        assert t["status"] == "gate_exhausted"
        assert t["versions"] == []
        assert "warns the reader" in t["error"]
