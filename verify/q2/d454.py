from pathlib import Path
import sys

root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root))
from verify._check import Checks  # noqa: E402
from tools.gen import replay  # noqa: E402
from tools.paths import RepoPaths  # noqa: E402

checks = Checks("q2.d454")
matches = replay(RepoPaths(root, "q2"), "d454", "sampling.discrete_proportional_pole_placement", 42)
checks.check("prompt, reference and independent solvers", matches)
checks.finish()
