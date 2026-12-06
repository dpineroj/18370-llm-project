from fractions import Fraction
from pathlib import Path
import sys

root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root))
from generators.design.commissioning_pi_pair import generate
from tools import q2
from tools.paths import RepoPaths
from verify._check import Checks

record = q2._load(RepoPaths(root, "q3"), "d157")
reference = record.text("Reference Answer")
item = generate(5, 3)[1]
checks = Checks("d157")
checks.check("question", record.text("Question") == item["question"])
checks.check("key", reference == item["reference_answer"])
for k, wording in ((1, "the integral gain is"), (2, "it is")):
    gain = (Fraction(4, 5) + Fraction(31, 50) / k) / 3
    checks.check(f"static gain {k}", f"K={k} {wording} {gain}." in reference)
checks.finish()
