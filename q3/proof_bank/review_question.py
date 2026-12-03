"""Print a section 1.2 review prompt for one frozen bank ID."""

import argparse
from pathlib import Path

from tools.submission import read_fields


BANK = Path(__file__).resolve().parents[1] / "all_q3_questions.md"
RUBRIC = """Review this question under sections 1.2 and 4 of the 18-370 project.
Assume the question is malformed in at least one way and try to find the defect.
Could a competent human answer and grade it unambiguously using this text alone?
(a) Does it test control theory drawn from this course?
(b) Does it supply consistent premises and every parameter, transfer function,
state matrix, initial condition and convention needed for the requested result?
(c) Is exactly one answer correct up to equivalent forms and stated rounding?
(d) Does it specify both the requested result and its form, including units where needed?
(e) Can it be answered in text using only material reproduced in the question?
Give a pass or fail and a concrete reason for each criterion. Any failure makes
the question malformed. For a suspected ambiguity, show the competing readings.
A multipart request can pass when the complete answer is uniquely gradeable."""


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bank_id", help="e.g. Q3-003")
    args = parser.parse_args()
    questions = {i: q for i, q, _, _ in read_fields(BANK.read_text("utf-8"), 3)}
    if args.bank_id not in questions:
        parser.error(f"unknown bank ID {args.bank_id}")
    print(RUBRIC, args.bank_id, questions[args.bank_id], sep="\n\n")
