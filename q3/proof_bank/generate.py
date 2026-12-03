"""Build the 500-question Q3 section from checked model examples and written case studies."""

import re
from collections import Counter, defaultdict
from dataclasses import replace
from pathlib import Path

import extensions
import feedback
import filters
import loci
import mechanics
import networks
import perturbations
from common import Item

from verify import CHECKS

HERE = Path(__file__).resolve().parent
GROUPS = [
    (networks, extensions.network),
    (filters, extensions.line),
    (loci, perturbations.locus),
    (mechanics, perturbations.spring),
    (feedback, perturbations.loop),
]


def validate_text(value):
    assert value.strip() and not any(ord(v) < 32 and v != "\n" for v in value), repr(value)
    assert value.count("$") % 2 == 0 and "http" not in value and "![" not in value
    for expression in value.split("$")[1::2]:
        assert expression.strip()
        depth = 0
        for c in re.sub(r"\\[{}]", "", expression):
            depth += (c == "{") - (c == "}")
            assert depth >= 0, expression
        assert depth == 0, expression


def study_records():
    for path in sorted((HERE / "studies").glob("*.txt")):
        topic = setup = ""
        for line in path.read_text("utf-8").splitlines():
            if line.startswith("# "):
                axes, topic = line[2:].split(" | ")
                topic_axis, representation = axes.split()
                setup = ""
            elif not setup:
                setup = line
            else:
                axes, task, proof = line.split(" | ")
                task_axis, difficulty = axes.split()
                yield Item(
                    topic,
                    (topic_axis, task_axis, difficulty, representation),
                    setup + "\n\n" + task,
                    proof,
                )


def build():
    records = []
    for (domain, extras), check in zip(GROUPS, CHECKS, strict=True):
        rows = list(domain.generate())
        for case in range(10):
            check(case)
            row = rows[case * 10 + case]
            question, answer = list(extras(case))[(case + 3) % 10]
            records.append(
                replace(
                    row,
                    question=row.question + "\n\n(b) " + question,
                    proof="(a) " + row.proof + "\n\n(b) " + answer,
                )
            )
    records.extend(study_records())
    assert len(records) == 500
    primary_tasks = set()
    for row in records:
        validate_text(row.question)
        validate_text(row.proof)
        primary = row.question.split("\n\n")[1].removeprefix("(a) ")
        primary_tasks.add(re.sub(r"\$[^$]+\$|\d+", "_", primary))
    assert len(primary_tasks) == len(records), (
        "Repeated primary task after removing formulas and numbers"
    )
    counts = [Counter(r.labels[i] for r in records) for i in range(4)]
    A, B, C, D = counts
    assert len(A) >= 6 and max(A.values()) <= 125 and max(B.values()) <= 175
    assert max(C.values()) <= 300 and C["C3"] >= 75 and len(D) >= 3
    blocks = []
    for i, r in enumerate(records, 1):
        blocks.append(
            f"### Q3-{i:03d}\n\n**Question:**\n{r.question}\n\n**Correct Answer:**\n{r.proof}\n\n**Topic:**\n{r.topic}\n"
        )
    bank = "## Question 3\n\n" + "\n".join(blocks)
    # Use the same field parser as the official repository submission builder.
    import sys

    sys.path.insert(0, str(HERE.parents[1]))
    from tools.submission import read_fields

    assert read_fields(bank, 3) == [
        (f"Q3-{i:03d}", r.question, r.proof, r.topic) for i, r in enumerate(records, 1)
    ]
    (HERE / "questions.md").write_text(bank, encoding="utf-8", newline="\n")
    rubric = (HERE.parents[1] / "reference/diversity_prompt.md").read_text("utf-8")
    checker = (
        rubric.split("````", 2)[1]
        .strip()
        .replace(
            "<paste your questions here, numbered 1, 2, 3, ...>",
            "\n\n".join(f"{i}. {r.question}" for i, r in enumerate(records, 1)),
        )
    )
    assert checker.count("=== QUESTION SET ===") == 2
    assert len(re.findall(r"^\d+\. ", checker, re.M)) == len(records)
    (HERE / "diversity_input.md").write_text(checker + "\n", encoding="utf-8", newline="\n")
    by_setup = defaultdict(list)
    for number, row in enumerate(records, 1):
        setup, task = row.question.split("\n\n", 1)
        by_setup[setup].append(f"Q3-{number:03d} {task}")
    review_prompt = (
        "Evaluate every ID against the course well-formedness criteria: "
        "(a) control theory within the course, (b) all necessary data and conventions, "
        "(c) exactly one correct answer up to equivalent forms and stated rounding, (d) clear requested "
        "output and form, (e) text-only solvability. Each ID inherits only the immediately "
        "preceding SETUP and its own task. Do not assume it sees neighboring tasks. "
        "Distinguish a unique mathematical conclusion with several valid proofs from a request for an underdetermined result. "
        "Give PASS/FAIL by criterion, the number checked, and exact IDs and reasons for "
        "any genuine failures. Flag substantive ambiguity, missing data, false premises, "
        "and output requests with competing readings.\n\n"
    )
    review_prompt += "\n\n".join(
        "SETUP: " + setup + "\n" + "\n".join(tasks) for setup, tasks in by_setup.items()
    )
    assert set(re.findall(r"^Q3-(\d{3}) ", review_prompt, re.M)) == {
        f"{number:03d}" for number in range(1, 501)
    }
    (HERE / "wellformed_input.md").write_text(review_prompt + "\n", encoding="utf-8", newline="\n")
    audit = [
        "# Q3 proof bank audit",
        "",
        "This standalone Q3 section contains 500 entries with a question, a reference proof and a topic. Its IDs start at Q3-001. The existing submission has its own numbering. The authoring model was Codex (GPT-6). The course checker with numbered questions is in diversity_input.md.",
        "",
        "The bank retains one representative of each original main task (50 entries). The remaining 450 have individually authored primary questions and proofs. Some case studies share plant data; their mathematical objectives differ.",
        "",
        "| Rule | Local assessment |",
        "|---|---|",
        f"| R1 and R2, topics | {len(A)} labels. Largest {max(A.values())}/500. |",
        f"| R3, tasks | Largest {max(B.values())}/500. |",
        f"| R4, difficulty | {C['C1']} single-step, {C['C2']} standard multi-step and {C['C3']} nonstandard or combined-method. |",
        f"| R5, representations | {len(D)} labels. |",
        "| R6, near-duplicates | All 500 primary tasks remain textually distinct after removing the setup, formulas, and numbers. See the independent semantic review for actual clusters. |",
        "",
        "The labels below are author classifications. The executable checks test exact identities, numerical dynamics, signal calculations, primary-task uniqueness, the numerical diversity thresholds and submission-field round-tripping. They do not simulate a course evaluator or certify every prose argument. No baseline calls were used.",
        "",
        "Rebuild from the project root with "
        + chr(96)
        + r".\.venv\Scripts\python.exe q3\proof_bank\generate.py"
        + chr(96)
        + ". The sections below map every entry to its proposed rubric labels.",
        "",
        "| Entry | Topic | Task | Difficulty | Representation |",
        "|---|---|---|---|---|",
    ]
    audit.extend(f"| Q3-{i:03d} | " + " | ".join(r.labels) + " |" for i, r in enumerate(records, 1))
    (HERE / "audit.md").write_text("\n".join(audit) + "\n", encoding="utf-8", newline="\n")
    print(f"Verified {len(records)} entries. Axes: {counts}")


if __name__ == "__main__":
    build()
