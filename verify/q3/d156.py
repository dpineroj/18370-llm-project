from fractions import Fraction
from pathlib import Path
import sys

root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root))
from generators.design.commissioning_pi_pair import generate
from tools import q2
from tools.paths import RepoPaths
from verify._check import Checks

record = q2._load(RepoPaths(root, "q3"), "d156")
reference = record.text("Reference Answer")
item = generate(5, 3)[0]
checks = Checks("d156")
checks.check("question", record.text("Question") == item["question"])
checks.check("key", reference == item["reference_answer"])
checks.check("first edition table", str(Fraction(2) / Fraction(12, 5)) in reference)
checks.finish()
