"""Copy rejected Q2 records the Sonnet stand-in answered wrongly into fresh Q3 drafts.

Usage (repo root): python q3/notes_2026-11-30/promote_q2_to_q3.py d394 d509 ...
User decision 2026-12-03: a Sonnet single-shot reply recorded for a Q2 send counts as the Q3
baseline reply for the identical question text, so nothing is resent. The Q3 draft gets the
identical question and reference, the Q2 labels, family, topic, well-formedness and review
records (they judged this exact text) and solved_by. Its verify script replays the Q2
generator against the Q2 record and checks that the Q3 text is identical. The draft then goes
through `q3 send` (prompt hash must equal the Q2 one), `q3 record` with q2/raw/dNNN.md, and
`q3 accept`.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from tools import q2  # noqa: E402
from tools.paths import RepoPaths  # noqa: E402
from tools.q1 import write_entry  # noqa: E402

VERIFY = """from pathlib import Path
import sys

root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root))
from verify._check import Checks  # noqa: E402
from tools import q2  # noqa: E402
from tools.gen import replay  # noqa: E402
from tools.paths import RepoPaths  # noqa: E402

# Q3 {draft} (promoted from rejected Q2 {src}): same question text, same reference.
checks = Checks("q3.{draft}")
checks.check(
    "Q2 source: prompt, reference and independent solvers",
    replay(RepoPaths(root, "q2"), "{src}", "{gen}", {seed}),
)
a = q2._load(RepoPaths(root, "q3"), "{draft}")
b = q2._load(RepoPaths(root, "q2"), "{src}")
checks.check("question text identical to Q2 {src}", a.text("Question") == b.text("Question"))
checks.check(
    "reference identical to Q2 {src}", a.text("Reference Answer") == b.text("Reference Answer")
)
checks.finish()
"""

q2_paths, q3_paths = RepoPaths(ROOT, "q2"), RepoPaths(ROOT, "q3")
for src_id in sys.argv[1:]:
    src = q2._load(q2_paths, src_id)
    sm = src.meta
    assert sm["status"] == "rejected" and sm["grade"].get("correct") is False, src_id
    assert all((sm.get("reviews") or {}).get(k) for k in ("red_team", "blind_second_model")), src_id
    assert all(v == "pass" for v in sm["wellformed"].values()), src_id
    assert "Sonnet" in sm["single_shot"]["model"], src_id
    gen = sm["generator"]
    # A question already sent as Q3 has its own baseline reply; a second (Q2) reply must not
    # replace it (that would cherry-pick). See the 2026-12-03 d394/d117 case.
    assert not gen.get("reused_from"), f"{src_id} was already sent as {gen['reused_from']}"
    path, script = q2.new_record(q3_paths)
    draft = path.stem
    rec = q2._load(q3_paths, draft)
    m = rec.meta
    m.update(
        topic=sm["topic"],
        labels=dict(sm["labels"]),
        family=sm["family"],
        wellformed=dict(sm["wellformed"]),
        reviews={
            k: f"Carried over from q2/{src_id} (identical question text). {v}"
            for k, v in sm["reviews"].items()
        },
        solved_by=list(sm["solved_by"]),
        notes=(
            f"Promoted from rejected Q2 {src_id} (generator {gen['name']}, seed {gen['seed']}). "
            f"Its single Sonnet send (logs/q2-{src_id}-sonnet.json, q2/raw/{src_id}.md) is this "
            "question's baseline reply (user decision 2026-12-03); not resent. "
            f"Q2 grading: {src.text('Grading').strip()}"
        ),
    )
    q2._set_section(rec, "Question", src.text("Question"))
    q2._set_section(rec, "Reference Answer", src.text("Reference Answer"))
    write_entry(rec.path, rec.entry)
    body = VERIFY.format(draft=draft, src=src_id, gen=gen["name"], seed=gen["seed"])
    script.write_text(body, encoding="utf-8", newline="\n")
    print(f"q2/{src_id} -> q3/{draft}")
