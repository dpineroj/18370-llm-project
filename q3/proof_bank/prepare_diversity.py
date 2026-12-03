"""Build exact numbered course-checker input and its SHA-256 receipt from a Q3 section."""

import argparse
import hashlib
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
FIELDS = [b"**Question:**", b"**Correct Answer:**", b"**Topic:**"]
PLACEHOLDER = b"<paste your questions here, numbered 1, 2, 3, ...>"


def questions_from_bank(bank):
    bank.decode("utf-8")  # Reject corrupt input without re-encoding any field.
    entries = re.split(rb"^(?=[ \t]*#{1,6}[ \t])", bank, flags=re.M)
    if len(entries) < 3 or entries[0].strip() or entries[1].strip() != b"## Question 3":
        raise ValueError("expected a standalone ## Question 3 section with entries")

    questions = []
    for number, entry in enumerate(entries[2:], 1):
        heading, _, block = entry.partition(b"\n")
        expected_id = f"Q3-{number:03d}"
        if heading.removesuffix(b"\r") != f"### {expected_id}".encode():
            raise ValueError(f"expected heading ### {expected_id}, got {heading!r}")
        fields = re.split(rb"^([ \t]*\*\*[^\r\n]*?:\*\*[ \t]*)\r?$", block, flags=re.M)
        if fields[0].strip() or fields[1::2] != FIELDS:
            raise ValueError(f"{expected_id}: fields missing, repeated, renamed or out of order")
        contents = [value.strip(b"\r\n") for value in fields[2::2]]
        if any(not value.strip() for value in contents):
            raise ValueError(f"{expected_id}: empty field")
        questions.append(contents[0])
    return questions


def prepare(bank_path, prompt_path, output, expected_count=None):
    receipt = output.with_name(output.name + ".json")
    if len({p.resolve() for p in (bank_path, prompt_path, output, receipt)}) != 4:
        raise ValueError("input, prompt, output and receipt paths must be distinct")
    bank = bank_path.read_bytes()
    prompt_file = prompt_path.read_bytes()
    questions = questions_from_bank(bank)
    if expected_count is not None and len(questions) != expected_count:
        raise ValueError(f"expected {expected_count} entries, found {len(questions)}")
    fences = re.split(rb"^\x60{4}\r?\n?", prompt_file, flags=re.M)
    if len(fences) != 3 or fences[1].count(PLACEHOLDER) != 1:
        raise ValueError("expected one fenced course prompt containing one set placeholder")
    prompt = fences[1]
    newline = b"\r\n" if b"\r\n" in prompt else b"\n"
    numbered = (2 * newline).join(
        f"{i}. ".encode() + question for i, question in enumerate(questions, 1)
    )
    payload = prompt.replace(PLACEHOLDER, numbered)
    metadata = {
        "entries": len(questions),
        "first_id": "Q3-001",
        "last_id": f"Q3-{len(questions):03d}",
        "bank_sha256": hashlib.sha256(bank).hexdigest(),
        "course_prompt_file_sha256": hashlib.sha256(prompt_file).hexdigest(),
        "review_input_sha256": hashlib.sha256(payload).hexdigest(),
    }
    output.write_bytes(payload)
    receipt.write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8", newline="\n")
    return metadata


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="review input; sibling .json records its hashes")
    parser.add_argument("--bank", type=Path, default=ROOT / "q3/all_q3_questions.md")
    parser.add_argument("--prompt", type=Path, default=ROOT / "reference/diversity_prompt.md")
    parser.add_argument("--expected-count", type=int)
    args = parser.parse_args()
    print(json.dumps(prepare(args.bank, args.prompt, args.output, args.expected_count), indent=2))
