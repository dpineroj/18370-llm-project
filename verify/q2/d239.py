from pathlib import Path
import sys

root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root))
from verify._check import Checks  # noqa: E402
from tools.gen import replay  # noqa: E402
from tools.paths import RepoPaths  # noqa: E402

checks = Checks("q2.d239")
matches = replay(RepoPaths(root, "q2"), "d239", "response.critically_damped_free_value_w1a", 0)
checks.check("prompt, reference and independent solvers", matches)
checks.finish()
