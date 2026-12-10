"""Template-format pass over the round 2-4 Q3 banks (user decision 2026-12-09: follow the template).

Formatting only; no mathematical content changes:
  1. A display formula written on one line as $$...$$ is split so each $$ is alone on its line
     (template rule 4).
  2. A content line that is only a bold label such as **Result:** becomes plain "Result:", so
     nothing inside an entry looks like a template field label.
  3. The two plain-text code blocks in R2-005 (Routh tables, key) and in R2-032 (Nyquist sample
     table, question) become LaTeX arrays with the same entries (all mathematics in LaTeX).
Re-pins each bank's LF SHA-256 in q3/proof_bank/submission_selection.json.

Usage (repo root): python q3/notes_2026-12-09/template_format.py [--check]
"""

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SEL = ROOT / "q3/proof_bank/submission_selection.json"

ROUTH_1 = """```
s^5 :  1                 2      6
s^4 :  3                 6      9
s^3 :  (3*2-1*6)/3 = 0   (3*6-1*9)/3 = 3
```"""
ROUTH_1_TEX = r"""$$
\begin{array}{l|ll}
s^5 & 1 & 2 \quad 6 \\
s^4 & 3 & 6 \quad 9 \\
s^3 & \dfrac{3\cdot 2-1\cdot 6}{3} = 0 & \dfrac{3\cdot 6-1\cdot 9}{3} = 3
\end{array}
$$"""
ROUTH_2 = """```
s^3 :  eps                         3
s^2 :  (6*eps - 3*3)/eps = 6 - 9/eps     9
s^1 :  3 - 9*eps/(6 - 9/eps) = 3 - 9*eps^2/(6*eps - 9)
s^0 :  9
```"""
ROUTH_2_TEX = r"""$$
\begin{array}{l|ll}
s^3 & \epsilon & 3 \\
s^2 & \dfrac{6\epsilon - 3\cdot 3}{\epsilon} = 6 - \dfrac{9}{\epsilon} & 9 \\
s^1 & 3 - \dfrac{9\epsilon}{6 - 9/\epsilon} = 3 - \dfrac{9\epsilon^2}{6\epsilon - 9} & \\
s^0 & 9 &
\end{array}
$$"""
NYQ = """```
 omega      P(j omega)
 0          -4/3
 1          -51/41 - (8/41) j
 sqrt(3)    -1
 2          -24/29 + (2/29) j
 3          -1/3
 4          -732/4177 - (364/4177) j
 -> inf     -> 0  (approaches 0 from below, P(j omega) ~ -j/omega)
```"""
NYQ_TEX = r"""$$
\begin{array}{c|c}
\omega & P(j\omega) \\
\hline
0 & -\tfrac{4}{3} \\
1 & -\tfrac{51}{41} - \tfrac{8}{41}\,j \\
\sqrt{3} & -1 \\
2 & -\tfrac{24}{29} + \tfrac{2}{29}\,j \\
3 & -\tfrac{1}{3} \\
4 & -\tfrac{732}{4177} - \tfrac{364}{4177}\,j \\
\to\infty & \to 0 \ \text{(approaches 0 from below, } P(j\omega) \sim -j/\omega\text{)}
\end{array}
$$"""
BLOCKS = {"q3/round2/questions.md": [(ROUTH_1, ROUTH_1_TEX), (ROUTH_2, ROUTH_2_TEX), (NYQ, NYQ_TEX)]}
LABELS = ("Question", "Correct Answer", "Topic", "Answer", "Model answer")


def reformat(text, blocks):
    for old, new in blocks:
        if old not in text and text.count(new) == 1:
            continue  # already converted on an earlier run
        if text.count(old) != 1:
            raise SystemExit(f"code block not found exactly once: {old[:40]!r}")
        text = text.replace(old, new)
    out = []
    for line in text.split("\n"):
        s = line.strip()
        if s.startswith("$$") and s.endswith("$$") and len(s) > 4 and s.count("$$") == 2:
            out += ["$$", s[2:-2].strip(), "$$"]
            continue
        m = re.fullmatch(r"\*\*([^*]+:)\*\*\s*", line)
        if m and m[1][:-1] not in LABELS:
            out.append(m[1])
            continue
        out.append(line)
    return "\n".join(out)


def main(check):
    sel = json.loads(SEL.read_text("utf-8"))
    for rel in sel["extra_banks"]:
        path = ROOT / rel
        old = path.read_text("utf-8")
        new = reformat(old, BLOCKS.get(rel, []))
        chosen = {e["bank_id"] for e in sel["entries"]}
        for bid, blk in re.findall(r"^### (R\d-\d+)\n(.*?)(?=^### |\Z)", new, re.S | re.M):
            if bid in chosen and "```" in blk:
                raise SystemExit(f"{rel}: code fence left in selected entry {bid}")
        print(f"{rel}: {'changed' if new != old else 'unchanged'}")
        if not check:
            path.write_text(new, "utf-8", newline="\n")
            sel["extra_banks"][rel] = hashlib.sha256(new.encode()).hexdigest()
    if not check:
        SEL.write_text(json.dumps(sel, indent=2, ensure_ascii=False) + "\n", "utf-8", newline="\n")


if __name__ == "__main__":
    main("--check" in sys.argv)
