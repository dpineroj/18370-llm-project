from pathlib import Path
import sys

root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root))
from verify._check import Checks  # noqa: E402
from tools.gen import replay  # noqa: E402
from tools.paths import RepoPaths  # noqa: E402

checks = Checks("q3.d072")
matches = replay(RepoPaths(root, "q3"), "d072", "locus.third_pole_crossing_v2", 0)
checks.check("prompt, reference and independent solvers", matches)
checks.finish()
