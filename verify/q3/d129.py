from pathlib import Path
import sys

root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root))
from verify._check import Checks  # noqa: E402
from tools import q2  # noqa: E402
from tools.gen import replay  # noqa: E402
from tools.paths import RepoPaths  # noqa: E402

# Q3 d129 (promoted from rejected Q2 d529): same question text, same reference.
checks = Checks("q3.d129")
checks.check(
    "Q2 source: prompt, reference and independent solvers",
    replay(RepoPaths(root, "q2"), "d529", "design.pd_ramp_error_unchanged_claim", 42),
)
a = q2._load(RepoPaths(root, "q3"), "d129")
b = q2._load(RepoPaths(root, "q2"), "d529")
checks.check("question text identical to Q2 d529", a.text("Question") == b.text("Question"))
checks.check(
    "reference identical to Q2 d529", a.text("Reference Answer") == b.text("Reference Answer")
)
checks.finish()
