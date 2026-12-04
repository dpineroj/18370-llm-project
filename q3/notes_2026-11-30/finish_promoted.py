"""Record the Q2 Sonnet reply as the baseline reply of a promoted Q3 draft and carry the grade.

Usage (repo root): python q3/notes_2026-11-30/finish_promoted.py d127=d394 ...
Run after `q3 send`. Refuses unless the frozen Q3 prompt hash equals the Q2 one. Records
q2/raw/<src>.md with the Q2 model, version and date, checks the normalized Model Answer is
identical to the Q2 one, then copies the Q2 grade (incorrect) with a carried-over note.
"""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from tools import q2  # noqa: E402
from tools.paths import RepoPaths  # noqa: E402
from tools.q1 import write_entry  # noqa: E402

q2_paths, q3_paths = RepoPaths(ROOT, "q2"), RepoPaths(ROOT, "q3")
for pair in sys.argv[1:]:
    draft, src_id = pair.split("=")
    src = q2._load(q2_paths, src_id)
    ss = src.meta["single_shot"]
    rec = q2._load(q3_paths, draft)
    assert rec.meta["status"] == "sent", (draft, rec.meta["status"])
    assert rec.meta["single_shot"]["prompt_sha256"] == ss["prompt_sha256"], draft
    subprocess.run(
        [
            sys.executable,
            "-m",
            "tools",
            "q3",
            "record",
            draft,
            "--response",
            str(ROOT / "q2" / "raw" / f"{src_id}.md"),
            "--model",
            ss["model"],
            "--version",
            ss["version"],
            "--date",
            str(ss["date"]),
        ],
        cwd=ROOT,
        check=True,
        timeout=120,
    )
    rec = q2._load(q3_paths, draft)
    assert rec.text("Model Answer") == src.text("Model Answer"), draft
    rec.meta["grade"] = {
        "correct": False,
        "method": src.meta["grade"]["method"] + f" (carried over from q2/{src_id}, same reply)",
        "graded_by": src.meta["grade"]["graded_by"],
    }
    q2._set_section(
        rec, "Grading", f"Carried over from q2/{src_id}. " + src.text("Grading").strip()
    )
    write_entry(rec.path, rec.entry)
    print(f"{draft}: recorded from q2/{src_id}, graded incorrect")
