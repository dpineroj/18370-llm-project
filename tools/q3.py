"""Question 3 submission sources: accepted proxy records and reviewed bank entries."""

import hashlib
import json

from tools.paths import RepoPaths


def paths_for_proxy(paths: RepoPaths) -> RepoPaths:
    return RepoPaths(paths.root, "q3")


def reviewed_records(paths, accepted):
    """Append the reviewed subset in its certified order without inventing proxy trials."""
    from tools import q2, schema
    from tools.submission import read_fields

    manifest = paths.root / "q3/proof_bank/submission_selection.json"
    if not manifest.exists():
        return []
    selection = json.loads(manifest.read_text("utf-8"))
    bank_path = paths.root / "q3/all_q3_questions.md"
    bank = bank_path.read_text("utf-8")
    if hashlib.sha256(bank.encode()).hexdigest() != selection["bank_sha256_lf"]:
        raise ValueError("Q3 bank differs from the reviewed snapshot")
    rows = {i: (q, a, t) for i, q, a, t in read_fields(bank, 3)}
    sources = dict.fromkeys(rows, bank_path)
    # Later authored banks (e.g. q3/round2/questions.md), each pinned by its own LF hash.
    for rel, digest in selection.get("extra_banks", {}).items():
        extra_path = paths.root / rel
        extra = extra_path.read_text("utf-8")
        if hashlib.sha256(extra.encode()).hexdigest() != digest:
            raise ValueError(f"Q3 bank {rel} differs from the reviewed snapshot")
        for i, q, a, t in read_fields(extra, 3):
            if i in rows:
                raise ValueError(f"bank ID {i} appears in more than one Q3 bank")
            rows[i] = (q, a, t)
            sources[i] = extra_path
    questions = [r.text("Question") for r in accepted]
    prefix = [rows[i][0] for i in selection["accepted_prefix"]]
    if questions[: len(prefix)] != prefix:
        raise ValueError("Q3 accepted prefix changed; reconcile numbering and diversity")
    result = []
    seen = set(questions)
    for position, item in enumerate(selection["entries"], len(accepted) + 1):
        bank_id = item["bank_id"]
        question, answer, topic = rows[bank_id]
        if question in seen or item["submission_id"] != f"Q3-{position:03d}":
            raise ValueError(f"duplicate question or invalid submission ID for {bank_id}")
        seen.add(question)
        meta = {
            "submission_id": item["submission_id"],
            "topic": topic,
            "labels": dict(zip("ABCD", item["labels"], strict=True)),
            "family": bank_id,
            # The shared models wrote and reviewed the original bank only.
            "solved_by": (selection["models"] if sources[bank_id] == bank_path else [])
            + item.get("models", []),
        }
        sections = {k: schema.Section(k, v, 0, 0)
                    for k, v in (("Question", question), ("Reference Answer", answer))}
        result.append(q2.Record(sources[bank_id], schema.Entry(meta, ""), sections))
    return result
