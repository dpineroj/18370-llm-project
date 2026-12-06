"""Compile one canonical draft per generator and replay its independent solutions."""

from __future__ import annotations

import copy
import json
import random
import re
import runpy
from fractions import Fraction
from types import SimpleNamespace

from tools import evidence, q2, schema
from tools.paths import RepoPaths


def source(paths, name):
    if not isinstance(name, str) or not re.fullmatch(r"[a-z]\w*\.[a-z]\w*", name):
        raise ValueError("use a generator name of the form topic.slug")
    return paths.root / "generators" / (name.replace(".", "/") + ".py")


def load(paths, name):
    return SimpleNamespace(**runpy.run_path(str(source(paths, name))))


def verifier(name, seed, section, draft):
    return f'''from pathlib import Path
import sys

root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root))
from verify._check import Checks  # noqa: E402
from tools.gen import replay  # noqa: E402
from tools.paths import RepoPaths  # noqa: E402

checks = Checks("{section}.{draft}")
matches = replay(RepoPaths(root, "{section}"), "{draft}", "{name}", {seed})
checks.check("prompt, reference and independent solvers", matches)
checks.finish()
'''


def hashes(paths, rec):
    spec = rec.meta["generator"]
    path = source(paths, spec["name"])
    script = evidence.script_path(paths, rec.meta["verify_script"])
    seed = spec["seed"]
    if type(seed) is not int or script.read_text(encoding="utf-8") != verifier(
        spec["name"], seed, paths.section, rec.path.stem
    ):
        raise ValueError("verifier does not match generator identity and seed")
    return {
        "labels": q2.sha256_text(json.dumps(rec.meta["labels"], sort_keys=True)),
        "generator": evidence.digest(path.read_bytes()),
        "question": q2.sha256_text(rec.text("Question")),
        "reference_answer": q2.sha256_text(rec.text("Reference Answer")),
        "verify_script": evidence.digest(script.read_bytes()),
    }


def evaluate(paths, name, module, seed):
    import sympy as sp
    from matplotlib.mathtext import MathTextParser

    prompt, params = module.render(seed)
    errors = evidence.lint_script(source(paths, name), prompt=prompt)
    errors.extend(i.message for i in schema.check_final_answer(prompt, 1, name))
    if errors:
        raise ValueError("; ".join(errors))
    # Parse each delimited expression using Matplotlib's LaTeX math parser.
    for match in re.finditer(r"(\$\$|\$)(.+?)\1", prompt, re.S):
        MathTextParser("path").parse("$" + match[2].strip() + "$")
    exact = module.solve_symbolic(params)
    numeric = module.solve_numeric(params)
    if isinstance(exact, bool):
        if type(numeric) is not bool or exact != numeric:
            raise ValueError(f"boolean solvers disagree at seed {seed}")
        return prompt, str(exact).lower()
    if isinstance(exact, str):
        choices = module.META.get("choices", ())
        if exact not in choices or exact != numeric:
            raise ValueError(f"categorical solvers disagree or answer outside choices at {seed}")
        return prompt, exact
    if isinstance(exact, sp.FiniteSet):
        if not all(isinstance(x, sp.Integer) for x in exact) or exact != numeric:
            raise ValueError(f"integer-set solvers disagree or contain nonintegers at seed {seed}")
        return prompt, r"$\{" + ", ".join(map(str, sorted(exact))) + r"\}$"
    if module.META.get("sig_figs"):
        return prompt, "$" + rounded(exact, numeric, module.META["sig_figs"], seed) + "$"
    if isinstance(exact, (tuple, sp.Tuple)):
        if (
            not isinstance(numeric, (tuple, sp.Tuple))
            or len(exact) != len(numeric)
            or len(exact) < 2
        ):
            raise ValueError(f"tuple solvers disagree in length at seed {seed}")
        parts = [exact_component(a, b, seed) for a, b in zip(exact, numeric, strict=True)]
        return prompt, "$(" + ", ".join(parts) + ")$"
    if paths.section == "q3" and module.META["axis_b"] == "B2" and isinstance(exact, sp.Expr):
        if exact.free_symbols:
            if sp.simplify(exact - numeric) != 0:
                raise ValueError(f"symbolic expressions disagree at seed {seed}")
            return prompt, "$" + sp.latex(exact) + "$"
    if paths.section == "q3" and sp.sympify(exact).is_integer is not True:
        raise ValueError("Q3 needs a discrete answer (integer, boolean or declared choice)")
    diff = sp.simplify(exact - numeric)
    if not (abs(diff) < 1e-9):
        raise ValueError(f"solvers disagree at seed {seed}")
    return prompt, "$" + sp.latex(sp.sympify(exact)) + "$"


def rounded(exact, numeric, sig_figs, seed, margin=0.05):
    """Render a real answer to sig_figs significant figures, refusing fragile roundings.

    Both solvers must agree to 1e-9 relative, and the value must sit at least
    `margin` of a last-digit step away from the round-half boundary, so any
    correct method that keeps a few guard digits lands on the same rounded value.
    """
    import math

    import sympy as sp

    if not isinstance(sig_figs, int) or not 2 <= sig_figs <= 6:
        raise ValueError("sig_figs must be an integer from 2 to 6")
    a, b = float(sp.N(exact, 30)), float(numeric)
    if not (math.isfinite(a) and math.isfinite(b)) or a == 0:
        raise ValueError(f"decimal answer must be finite and nonzero at seed {seed}")
    if abs(a - b) > 1e-9 * abs(a):
        raise ValueError(f"decimal solvers disagree at seed {seed}")
    exponent = math.floor(math.log10(abs(a))) - sig_figs + 1
    scaled = abs(a) / 10.0**exponent
    if abs(scaled - math.floor(scaled) - 0.5) < margin:
        raise ValueError(f"answer too close to a rounding boundary at seed {seed}")
    text = f"{a:.{sig_figs}g}"
    if "e" in text:
        raise ValueError(f"choose units so the answer needs no exponent (seed {seed})")
    digits = text.lstrip("-").replace(".", "").lstrip("0")
    if len(digits) < sig_figs:  # restore trailing zeros that %g drops
        text += ("" if "." in text else ".") + "0" * (sig_figs - len(digits))
    return text


def exact_component(exact, numeric, seed):
    import sympy as sp

    if isinstance(exact, bool) or isinstance(numeric, bool):
        if exact is not numeric:
            raise ValueError(f"tuple boolean component disagrees at seed {seed}")
        return str(exact).lower()
    value = sp.nsimplify(exact) if isinstance(exact, float) else sp.sympify(exact)
    if value.free_symbols or not value.is_real:
        raise ValueError(f"tuple components must be exact real numbers (seed {seed})")
    if abs(float(sp.N(value, 30)) - float(numeric)) > 1e-9 * max(1.0, abs(float(numeric))):
        raise ValueError(f"tuple component solvers disagree at seed {seed}")
    return sp.latex(value)


def labels(module):
    return {axis: module.META["axis_" + axis.lower()] for axis in q2.AXES}


def replay(paths, draft, name, seed):
    rec = q2._load(paths, draft)
    module = load(paths, name)
    reused = str((rec.meta.get("generator") or {}).get("reused_from") or "")
    section_ok = module.META["target_section"] == paths.section or (
        paths.section == "q2" and module.META["target_section"] == "q3" and reused.startswith("q3/")
    )
    if not section_ok or labels(module) != rec.meta["labels"]:
        return False
    for trial in random.Random(seed).sample(range(1 << 31), 20):
        evaluate(paths, name, module, trial)
    return evaluate(paths, name, module, seed) == (
        rec.text("Question"),
        rec.text("Reference Answer"),
    )


def emit(paths, name, seed, reemit=False):
    module = load(paths, name)
    section = module.META["target_section"]
    if section not in ("q2", "q3"):
        raise ValueError("target_section must be q2 or q3")
    paths = RepoPaths(paths.root, section)
    with q2.allocation_lock(paths):
        return _emit(paths, name, seed, module, section, reemit=reemit)


def reuse(paths, name):
    """Re-emit a Q3 generator as a fresh Q2 draft after the baseline solved it.

    Only a Q3 record that was sent, answered correctly by the baseline and then
    rejected qualifies. The Q2 copy must render the identical question, so the
    recorded red-team review and blind solve (which judged that exact text) carry
    over; the Q2 answer still needs its own single-shot run.
    """
    module = load(paths, name)
    if module.META["target_section"] != "q3":
        raise ValueError("only Q3 generators can be reused in Q2")
    q3_paths = RepoPaths(paths.root, "q3")
    origin = [
        r for r in q2.scan(q3_paths).records if (r.meta.get("generator") or {}).get("name") == name
    ]
    if len(origin) != 1:
        raise ValueError("expected exactly one Q3 record for this generator")
    src = origin[0]
    if src.meta["status"] != "rejected" or src.meta["grade"].get("correct") is not True:
        raise ValueError("reuse needs a rejected Q3 record the baseline answered correctly")
    if not all((src.meta.get("reviews") or {}).get(k) for k in ("red_team", "blind_second_model")):
        raise ValueError("the Q3 record has no recorded reviews to carry over")
    q2_paths = RepoPaths(paths.root, "q2")
    extra = {
        "reused_from": f"q3/{src.path.stem}",
        "reviews": dict(src.meta["reviews"]),
        "wellformed": dict(src.meta["wellformed"]),
        "question": src.text("Question"),
        "reference": src.text("Reference Answer"),
    }
    with q2.allocation_lock(q2_paths):
        return _emit(q2_paths, name, src.meta["generator"]["seed"], module, "q2", extra)


def _emit(paths, name, seed, module, section, reuse_of=None, reemit=False):
    existing = q2.scan(paths)
    earlier = [r for r in existing.records if (r.meta.get("generator") or {}).get("name") == name]
    if earlier and not reemit:
        raise ValueError("generator already emitted")
    if reemit:
        # A fresh seed after every earlier record of this generator was rejected (the baseline
        # answered it correctly). Recorded in generator.reemit_of so nothing is hidden.
        if not earlier:
            raise ValueError("nothing to re-emit: this generator has no record yet")
        open_ = [r.path.stem for r in earlier if r.meta["status"] != "rejected"]
        if open_:
            raise ValueError(f"re-emit needs every earlier record rejected; open: {open_}")
        if seed in {r.meta["generator"].get("seed") for r in earlier}:
            raise ValueError("re-emit needs a seed not used by an earlier record")
    prompt, answer = evaluate(paths, name, module, seed)
    if reuse_of and (prompt, answer) != (reuse_of["question"], reuse_of["reference"]):
        raise ValueError("reused generator no longer renders the reviewed Q3 question")
    draft = q2.next_draft(paths)
    script = f"verify/{section}/{draft}.py"
    meta = copy.deepcopy(q2.TEMPLATE_META)
    meta.update(
        draft=draft,
        labels=labels(module),
        family=module.META.get("family", name),
        topic=module.META.get("topic", name.split(".")[0]),
        verify_script=script,
        reviews={"red_team": "", "blind_second_model": ""},
        generator={"name": name, "seed": seed},
    )
    if reemit:
        prior = sorted(r.path.stem for r in earlier)
        meta["generator"]["reemit_of"] = prior
        meta["notes"] = (
            f"Re-emitted with seed {seed} after {', '.join(prior)} (same generator) was rejected "
            "because the baseline answered it correctly. Same question type with new numbers: "
            "count these as one challenge in diversity review."
        )
    if reuse_of:
        meta["generator"]["reused_from"] = reuse_of["reused_from"]
        meta["reviews"] = reuse_of["reviews"]
        meta["wellformed"] = reuse_of["wellformed"]
        meta["notes"] = (
            f"Reused from {reuse_of['reused_from']} (baseline answered correctly); identical "
            "question text, so its red-team review, blind solve and well-formedness carry over."
        )
    entry = schema.Entry(meta, q2.TEMPLATE_BODY)
    path = q2.item_file(paths, draft)
    rec = q2.Record(path, entry, q2.record_sections(entry, draft)[0])
    q2._set_section(rec, "Question", prompt)
    q2._set_section(rec, "Reference Answer", answer)
    script_path = paths.root / script
    created = []
    try:
        for file, content in [
            (script_path, verifier(name, seed, section, draft)),
            (path, schema.serialize_entry(meta, entry.body)),
        ]:
            file.parent.mkdir(parents=True, exist_ok=True)
            with file.open("x", encoding="utf-8", newline="\n") as out:
                created.append(file)
                out.write(content)
        restored = q2._load(paths, draft)
        if (restored.text("Question"), restored.text("Reference Answer")) != (prompt, answer):
            raise ValueError("generated Markdown failed round-trip")
        problems = q2.check_record(paths, restored)
        if problems:
            raise ValueError("; ".join(i.message for i in problems))
        run = evidence.run_scripts(paths, [script])[0]
        if not run.passed:
            raise ValueError(run.output)
    except BaseException:
        for file in created:
            file.unlink()
        raise
    return path


def literal(answer):
    s = answer.strip()
    if inline := re.fullmatch(r"\$(.+)\$", s):
        s = inline[1]
    box = re.fullmatch(r"\\boxed\{(.+)\}", s)
    if box:
        s = box[1]
    if s.lower() in ("true", "false", "yes", "no"):
        return "boolean", s.lower() in ("true", "yes")
    latex = re.fullmatch(r"(-?)\\frac\{(-?\d+)\}\{(\d+)\}", s)
    if latex:
        s = "".join(latex.groups()[:2]) + "/" + latex[3]
    if re.fullmatch(r"[+-]?(?:\d+/\d+|(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?)", s):
        try:
            return "scalar", Fraction(s)
        except (ValueError, ZeroDivisionError):
            pass
    return None


def grade(paths, rec):
    kind = {"B1": "scalar", "B3": "boolean"}.get(rec.meta["labels"]["B"])
    if paths.section != "q2" or not kind or not rec.meta.get("generator"):
        raise q2.ActionError("human review required for this item")
    if hashes(paths, rec) != rec.meta.get("evidence"):
        raise q2.ActionError("run validate --run-verify --bind-evidence first")
    reference = literal(rec.text("Reference Answer"))
    if not reference or reference[0] != kind or reference != literal(rec.text("Model Answer")):
        raise q2.ActionError("reply is ambiguous or differs from reference; human review required")
    if "fail" in rec.meta["wellformed"].values():
        raise q2.ActionError("resolve failed well-formedness checks first")
    rec.meta["grade"].update(correct=True, method="exact literal match", graded_by="generator")
