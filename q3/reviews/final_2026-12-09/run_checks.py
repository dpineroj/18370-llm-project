"""Final Q3 checks (2026-12-08): official diversity prompt and a well-formedness audit.

Model: gpt-5.4, reasoning_effort high, the same as the final Q2 diversity and
well-formedness runs (q2/reviews/openai_full_2026-12-04/final). Reads
build/q3_diversity_input.md (official prompt plus the set, from `tools q3 diversity`)
and build/q3_section.md. Replies are cached in this folder, so it can be rerun.

Usage: python run_checks.py [diversity|wellformed|all]
"""

import json
import os
import re
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
MODEL = "gpt-5.4"
CHUNK = 10

AUDIT = """You are auditing questions written for an undergraduate control-systems course project. Each question below is malformed in at least one way under these criteria; find the defect:
(a) it is control-systems content from such a course;
(b) it is completely self-contained, with every parameter, transfer function and convention given;
(c) it has exactly one mathematically correct answer up to stated rounding (no competing readings);
(d) it states clearly what is asked and in what form;
(e) it is answerable purely in text, with no figure, image, link or file.
Each question is followed by the answer the authors give as correct. Solve the question yourself and also say if that answer is wrong.

Reply with exactly one line per question, in order, in this form:
<ID>: NONE
or
<ID>: <criterion letter(s) or WRONG-ANSWER> - <the concrete defect in one sentence>
If after checking you find no real defect, write NONE; do not invent one. No other text.
"""


def ask(prompt, name):
    path = OUT / f"{name}.reply.md"
    if path.exists() and path.stat().st_size:
        return path.read_text("utf-8")
    (OUT / f"{name}.prompt.md").write_text(prompt, "utf-8")
    body = {"model": MODEL, "reasoning_effort": "high", "max_completion_tokens": 60000,
            "messages": [{"role": "user", "content": prompt}]}
    req = urllib.request.Request(
        "https://api.openai.com/v1/chat/completions", data=json.dumps(body).encode(),
        headers={"Authorization": "Bearer " + os.environ["OPENAI_API_KEY"],
                 "Content-Type": "application/json"})
    for attempt in range(2):  # retry once on a stall
        try:
            with urllib.request.urlopen(req, timeout=1200) as r:
                data = json.loads(r.read())
            break
        except Exception as e:  # noqa: BLE001
            print(f"{name}: attempt {attempt + 1} failed: {e}", flush=True)
            if attempt:
                raise
    (OUT / f"{name}.raw.json").write_text(json.dumps(
        {k: data.get(k) for k in ("id", "model", "usage")}, indent=2), "utf-8")
    text = data["choices"][0]["message"]["content"]
    path.write_text(text, "utf-8")
    print(f"{name}: done ({data['model']}, finish {data['choices'][0]['finish_reason']})", flush=True)
    return text


def items():
    s = (ROOT / "build/q3_section.md").read_text("utf-8")
    parts = re.split(r"(?m)^### (Q3-\d+)\s*$", s)[1:]
    out = []
    for qid, body in zip(parts[::2], parts[1::2], strict=True):
        q = re.search(r"\*\*Question:\*\*\n(.*?)\n\*\*Correct Answer:\*\*", body, re.S).group(1)
        a = re.search(r"\*\*Correct Answer:\*\*\n(.*?)\n\*\*Topic:\*\*", body, re.S).group(1)
        out.append((qid, q.strip(), a.strip()))
    return out


def wellformed():
    rows = items()
    chunks = [rows[i:i + CHUNK] for i in range(0, len(rows), CHUNK)]
    prompts = [AUDIT + "".join(f"\n=== {i} ===\nQUESTION:\n{q}\n\nGIVEN ANSWER:\n{a}\n"
                               for i, q, a in c) for c in chunks]
    with ThreadPoolExecutor(3) as ex:
        replies = list(ex.map(ask, prompts, [f"wf_{k + 1:02d}" for k in range(len(chunks))]))
    verdicts = {}
    for text in replies:
        for m in re.finditer(r"(?m)^\s*\**(Q3-\d+)\**\s*:\s*(.+)$", text):
            verdicts[m.group(1)] = m.group(2).strip()
    lines = ["# Q3 well-formedness audit (gpt-5.4, high), 2026-12-08", ""]
    flagged = 0
    for qid, _, _ in rows:
        v = verdicts.get(qid, "MISSING")
        if v.upper() != "NONE":
            flagged += 1
        lines.append(f"- {qid}: {v}")
    lines[1:1] = ["", f"{len(rows) - flagged} of {len(rows)} NONE; {flagged} flagged or missing."]
    (OUT / "wellformed.md").write_text("\n".join(lines) + "\n", "utf-8")
    print(lines[2])


def diversity():
    text = ask((ROOT / "build/q3_diversity_input.md").read_text("utf-8"), "diversity")
    (OUT / "diversity.md").write_text(text, "utf-8")
    print(text.splitlines()[0])


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    with ThreadPoolExecutor(2) as ex:
        jobs = []
        if what in ("diversity", "all"):
            jobs.append(ex.submit(diversity))
        if what in ("wellformed", "all"):
            jobs.append(ex.submit(wellformed))
        for j in jobs:
            j.result()
