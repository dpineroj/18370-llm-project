import json

import pytest

from harness import recall
from harness.cli import main


def test_every_variant_checks_out():
    vs = recall.load()
    assert [p for v in vs for p in recall.check(v)] == []
    assert {v.role for v in vs} == {"familiar", "changed"}


@pytest.mark.parametrize("text,want", [
    ("work\nFinal answer: 0.5", 0.5),
    ("Final answer: **13.53%**", 13.53),
    ("Final answer: infinite", recall.INF),
    (r"Final answer: $\infty$", recall.INF),
    ("Final answer: The limit does not exist (y grows without bound).", recall.DNE),
    (r"Final answer: $\frac{1}{2}$", 0.5),
    (r"Final answer: $-\dfrac{7}{6}$", -7 / 6),
    (r"Final answer: $- \frac{29}{12}$", -29 / 12),
    ("Final answer: -3/4", -0.75),
    ("Final answer: 1/2", 0.5),
    ("Final answer: -1", -1.0),
    (r"Final answer: \(\boxed{\tfrac12}\)", 0.5),
    (r"Final answer: $r-y \to \dfrac{1}{2}$ (0.5) as $t\to\infty$.", 0.5),
    (r"Final answer: \(+\infty\)", recall.DNE),
    (r"Final answer: $K_{\sup} = \dfrac{\sqrt{7105}-65}{2} \approx 9.646$", 9.646),
    ("no final line here", None),
])
def test_parse_final(text, want):
    assert recall.parse_final(text) == want


def test_labels():
    v = {x.vid: x for x in recall.load(["fvt", "zeta"])}
    assert recall.label(v["fvt-B"], -1.0) == "remembered"
    assert recall.label(v["fvt-B"], recall.DNE) == "correct"
    assert recall.label(v["zeta-B"], 12.72) == "correct"
    assert recall.label(v["zeta-B"], 10.0) == "remembered"
    assert recall.label(v["zeta-B"], 7.0) == "other_wrong"


def test_fake_screen(tmp_path):
    (tmp_path / "c.yaml").write_text(f"paths:\n  runs: {tmp_path.as_posix()}\n", "utf-8")
    args = ["--config", str(tmp_path / "c.yaml"), "--fake"]
    assert main([*args, "recall-screen", "--run-id", "r", "--family", "lag",
                 "--sol", "1", "--sonnet", "2"]) == 0
    res = json.loads((tmp_path / "r" / "results.json").read_text("utf-8"))
    assert res["summary"]["lag-B"]["sonnet"]["counts"] == {"correct": 2}
    with pytest.raises(FileExistsError):
        main([*args, "recall-screen", "--run-id", "r", "--family", "lag"])
