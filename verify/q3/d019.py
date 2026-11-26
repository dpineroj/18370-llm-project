from pathlib import Path
import sys

root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root))
from verify._check import Checks  # noqa: E402
from tools.gen import replay  # noqa: E402
from tools.paths import RepoPaths  # noqa: E402

checks = Checks("q3.d019")
matches = replay(RepoPaths(root, "q3"), "d019", "transfer.left_sided_kernel", 0)
checks.check("prompt, reference and independent solvers", matches)
checks.finish()
