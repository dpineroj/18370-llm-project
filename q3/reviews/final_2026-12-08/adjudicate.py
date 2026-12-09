"""Neutral adjudication of the well-formedness flags in wellformed.md (gpt-5.4, high).

The audit prompt told the model every question had a defect, so each flag is re-judged
without that framing. Replies cached as adj_Q3-NNN.reply.md; summary in adjudication.md.
"""

import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from run_checks import OUT, ask, items  # noqa: E402

PROMPT = """You are the course grader for an undergraduate control-systems project. Students submit exam-style questions; a question is MALFORMED if it fails any of:
(a) control-systems content from such a course;
(b) completely self-contained, every parameter, transfer function and convention given;
(c) exactly one correct answer up to equivalent forms and stated rounding (no competing readings that give different answers);
(d) states clearly what is asked and in what form;
(e) answerable purely in text, with no figure, image, link or file.
Questions that ask the student to prove, derive or explain are allowed, provided the conclusions they must reach are determinate. Mentioning a plot or log whose content is fully stated in the text does not violate (e).

A reviewer raised the objection below. Decide whether it is a real defect that would make you mark the question malformed, or whether the question is well-formed despite it. Also check the authors' answer.

QUESTION:
{q}

AUTHORS' ANSWER:
{a}

REVIEWER'S OBJECTION:
{flag}

Reply with one first line, exactly "VERDICT: MALFORMED" or "VERDICT: WELL-FORMED" (append "; ANSWER WRONG" if the authors' answer is incorrect), then at most three sentences of reasons."""


def main():
    rows = {i: (q, a) for i, q, a in items()}
    flags = dict(re.findall(r"(?m)^- (Q3-\d+): (.+)$", (OUT / "wellformed.md").read_text("utf-8")))
    flags = {k: v for k, v in flags.items() if v.strip().upper() != "NONE"}
    ids = sorted(flags)
    prompts = [PROMPT.format(q=rows[i][0], a=rows[i][1], flag=flags[i]) for i in ids]
    with ThreadPoolExecutor(3) as ex:
        replies = list(ex.map(ask, prompts, [f"adj_{i}" for i in ids]))
    lines = ["# Neutral adjudication of well-formedness flags (gpt-5.4, high), 2026-12-08", ""]
    for i, r in zip(ids, replies, strict=True):
        lines.append(f"- {i}: {' '.join(r.split())}")
    (OUT / "adjudication.md").write_text("\n".join(lines) + "\n", "utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
