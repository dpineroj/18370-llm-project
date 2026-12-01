"""Copy reviewed, baseline-solved Q3 records that have no generator into fresh Q2 drafts.

Usage (repo root): python q3/notes_2026-11-30/copy_q3_to_q2.py d087 d088 ...
The Q2 draft gets the identical question text and reference answer, the Q3 labels, family,
topic, well-formedness and review records (they judged this exact text), the Q3 solved_by
list, and a copy of the Q3 verify script retargeted to the new draft. The Q2 answer still
needs its own single-shot run (`q2 send`, then the Sonnet runner) before grading.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from tools import q2  # noqa: E402
from tools.paths import RepoPaths  # noqa: E402
from tools.q1 import write_entry  # noqa: E402

q3_paths, q2_paths = RepoPaths(ROOT, "q3"), RepoPaths(ROOT, "q2")
for src_id in sys.argv[1:]:
    src = q2._load(q3_paths, src_id)
    sm = src.meta
    assert sm["status"] == "rejected" and sm["grade"].get("correct") is True, src_id
    assert all((sm.get("reviews") or {}).get(k) for k in ("red_team", "blind_second_model"))
    assert all(v == "pass" for v in sm["wellformed"].values()), src_id
    assert not sm.get("generator"), f"{src_id} has a generator; use gen reuse"
    path, script = q2.new_record(q2_paths)
    draft = path.stem
    rec = q2._load(q2_paths, draft)
    m = rec.meta
    m.update(topic=sm["topic"], labels=dict(sm["labels"]), family=sm["family"],
             wellformed=dict(sm["wellformed"]),
             reviews={k: f"Carried over from q3/{src_id} (identical question text). {v}"
                      for k, v in sm["reviews"].items()},
             solved_by=list(sm["solved_by"]),
             notes=(f"Copied from rejected Q3 {src_id} (baseline answered correctly); identical "
                    "question text, so its red-team review, blind solve and well-formedness "
                    "carry over. Needs its own single-shot Q2 answer."))
    q2._set_section(rec, "Question", src.text("Question"))
    q2._set_section(rec, "Reference Answer", src.text("Reference Answer"))
    write_entry(rec.path, rec.entry)
    body = (ROOT / sm["verify_script"]).read_text(encoding="utf-8")
    assert f'Checks("q3.{src_id}")' in body, src_id
    body = body.replace(f'Checks("q3.{src_id}")', f'Checks("q2.{draft}")')
    body = body.replace(f"Q3 {src_id}:", f"Q2 {draft} (copied from Q3 {src_id}):", 1)
    script.write_text(body, encoding="utf-8", newline="\n")
    print(f"q3/{src_id} -> q2/{draft}")
