"""Round 2 of Q3 bank authoring (2026-12-06): targeted questions with independent checks.

author  for each slot in slots.txt, one tool-free claude -p Opus call writes a concrete question,
        its full reference answer, labels and a Python check; stored in items/rNNN.md (cached).
check   runs each check (python -I, 120 s timeout) and records PASS/FAIL in items/rNNN.check.
bank    writes questions.md (## Question 3, ### R2-NNN, Question / Correct Answer / Topic)
        from the items whose check printed PASS as its last line.

Usage: author.py [--round roundN] author|check|bank   (default round2; roundN uses q3/roundN/)
"""

import importlib.util
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ROUND = "round2"
if len(sys.argv) > 2 and sys.argv[1] == "--round":
    ROUND = sys.argv[2]
    del sys.argv[1:3]
HERE = ROOT / "q3" / ROUND
PREFIX = "R" + ROUND.removeprefix("round") + "-"
ITEMS = HERE / "items"
spec = importlib.util.spec_from_file_location("sp", ROOT / "q3/proof_bank/sonnet_probe.py")
sp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sp)

TRAPS = {
    "CASES": "the correct answer is a complete family or set; a quick answer that finds only one member is wrong",
    "BOUND": "correctness depends on whether endpoints or edge cases are included; decide them exactly",
    "DEF": "the requested quantity is precisely defined in the question and is easy to confuse with a nearby standard quantity",
    "SIGN": "a sign, branch or orientation convention, stated in the question, decides the answer",
    "EXACT": "the answer needs several exact steps of arithmetic with no shortcut formula",
    "NUM": "the final decimal (4 significant figures) needs several transcendental evaluations "
           "(arctan, exp, ln, square roots of non-round numbers) or a numerical solve; no shortcut",
    "CHAIN": "three dependent stages, each feeding the next, so an early slip propagates",
    "MODEL": "the model must be derived from a physical description with stated coordinate and "
             "sign conventions",
    "COUNT": "a count that needs careful bookkeeping of several separate contributions",
}
PROMPT = """You are writing one exam question for an undergraduate feedback-control course
(Astrom & Murray level). Topic area: {area}. Task idea: {idea}.
Design feature: {trap}.

Requirements:
- Choose specific numbers. The question is self-contained: every parameter, sign convention,
  feedback convention and definition needed is stated. Text only (tables allowed as plain text).
- Exactly one correct answer up to equivalent forms; ask explicitly for the form (exact
  expression, set, or decimal to a stated number of significant figures).
- Moderate difficulty: a careful student solves it in 10-20 minutes by a standard method.
- Do not rely on any textbook-specific table, constant or named tuning rule.
- Never use a singular ("the value", "the mode") for something that might be plural: ask for
  "all" values when there could be more than one, and make sure the stated count is true.
- For decimals, say "to 4 significant figures" and make sure the reference value is not within
  1e-4 relative of a rounding boundary.
- Use LaTeX inside $...$ for math. Use \\leq and \\geq, never \\le or \\ge.
- The reference answer gives the derivation and states the final result clearly at the end.
- The check is a self-contained Python 3 script (numpy, scipy, sympy only; no files, no network,
  under 60 s) that recomputes the final result by a DIFFERENT route from the reference
  (brute-force sweep, simulation, numeric root finding, exact sympy evaluation of boundaries) and
  compares with the reference's final result hard-coded in the script. It must be able to fail.
  Its last printed line is exactly PASS or FAIL.

Reply with exactly these five sections and nothing else:
===QUESTION===
<question text>
===ANSWER===
<reference answer>
===TOPIC===
<short topic title, under 8 words>
===LABELS===
<one Axis A label (A1..A10), one Axis B label (B1 compute value, B2 derive expression, B3 decide, B4 range/condition, B5 design, B6 justify), one Axis C label (C1, C2, C3), one Axis D label (D1 transfer function, D2 state space, D3 ODE/physical, D4 verbal)>
===CHECK===
<python script, no code fences>
"""
SECTIONS = ("QUESTION", "ANSWER", "TOPIC", "LABELS", "CHECK")


def slots():
    out = []
    for line in (HERE / "slots.txt").read_text("utf-8").splitlines():
        if line.strip() and not line.startswith("#"):
            area, trap, idea = (p.strip() for p in line.split("|", 2))
            out.append((area, trap, idea))
    return out


def parse(text):
    parts = re.split(r"^===(QUESTION|ANSWER|TOPIC|LABELS|CHECK)===\s*$", text, flags=re.M)
    got = dict(zip(parts[1::2], (p.strip() for p in parts[2::2]), strict=True))
    if set(got) != set(SECTIONS) or not all(got.values()):
        raise ValueError("missing section")
    got["CHECK"] = re.sub(r"^```(?:python)?\s*|```\s*$", "", got["CHECK"], flags=re.M).strip()
    return got


def author():
    ITEMS.mkdir(exist_ok=True)
    work = Path(tempfile.mkdtemp(prefix=f"q3{ROUND}-author-"))
    cmd = [*sp.BASE, "--model", "opus"]

    def one(job):
        n, (area, trap, idea) = job
        f = ITEMS / f"r{n:03d}.md"
        if f.exists():
            return n, "cached"
        for _attempt in range(2):
            _, out = sp.call(cmd, PROMPT.format(area=area, idea=idea, trap=TRAPS[trap]), work)
            text = (out.get("result") or "").strip()
            try:
                parse(text)
            except ValueError:
                continue
            f.write_text(text + "\n", "utf-8", newline="\n")
            return n, "ok"
        return n, "FAILED"

    with ThreadPoolExecutor(int(sys.argv[2]) if len(sys.argv) > 2 else 2) as pool:
        for n, status in pool.map(one, enumerate(slots(), 1)):
            print(f"r{n:03d} {status}", flush=True)


def check():
    work = Path(tempfile.mkdtemp(prefix=f"q3{ROUND}-check-"))
    for f in sorted(ITEMS.glob("r*.md")):
        script = work / f"{f.stem}.py"
        script.write_text(parse(f.read_text("utf-8"))["CHECK"], "utf-8")
        try:
            p = subprocess.run([sys.executable, "-I", str(script)], capture_output=True,
                               text=True, timeout=120, cwd=work)
            lines = (p.stdout or "").strip().splitlines()
            result = lines[-1].strip() if lines and p.returncode == 0 else "ERROR"
        except subprocess.TimeoutExpired:
            result = "TIMEOUT"
        f.with_suffix(".check").write_text(result + "\n", "utf-8")
        print(f.stem, result, flush=True)


def bank():
    blocks = []
    for f in sorted(ITEMS.glob("r*.md")):
        c = f.with_suffix(".check")
        if not c.exists() or c.read_text("utf-8").strip() != "PASS":
            continue
        g = parse(f.read_text("utf-8"))
        if any(re.search(r"^\s*(#|\*\*(Question|Correct Answer|Topic|Answer):\*\*)", g[k], re.M)
               for k in ("QUESTION", "ANSWER", "TOPIC")):
            print(f"{f.stem}: skipped (heading or field marker inside the text)")
            continue
        blocks.append(f"### {PREFIX}{f.stem[1:]}\n\n**Question:**\n{g['QUESTION']}\n\n"
                      f"**Correct Answer:**\n{g['ANSWER']}\n\n**Topic:**\n{g['TOPIC']}\n")
    (HERE / "questions.md").write_text("## Question 3\n\n" + "\n".join(blocks), "utf-8",
                                       newline="\n")
    print(f"{len(blocks)} passing items -> questions.md")


if __name__ == "__main__":
    {"author": author, "check": check, "bank": bank}[sys.argv[1]]()
