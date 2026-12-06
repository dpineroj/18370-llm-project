import json

import pytest

from harness import sweep
from harness.cli import main

GEN = "frequency.nyquist_table_imaginary_axis_poles"


@pytest.mark.parametrize("ans,want", [("$4$", 4.0), ("$-540$", -540.0), ("true", "true"),
                                      ("$109.9$", 109.9)])
def test_reference(ans, want):
    assert sweep.reference(ans) == want


def test_grade():
    assert sweep.grade(4.0, "work\nFinal answer: Z = 4") == ("correct", 4.0)
    assert sweep.grade(4.0, "Final answer: Z = 3") == ("wrong", 3.0)
    assert sweep.grade(4.0, "I'll compute this in Python.") == ("no_answer", None)
    assert sweep.grade("false", "Final answer: **False**") == ("correct", "false")
    assert sweep.grade("false", "Final answer: True") == ("wrong", "true")


def test_instances_are_fresh_and_verified():
    its = sweep.instances(GEN, 2, 41)
    assert 42 not in [it["seed"] for it in its]   # d117's seed is already used
    assert all(isinstance(it["ref"], float) for it in its)


def test_fake_screen_confirm_report(tmp_path, capsys):
    (tmp_path / "c.yaml").write_text(f"paths:\n  runs: {tmp_path.as_posix()}\n", "utf-8")
    args = ["--config", str(tmp_path / "c.yaml"), "--fake"]
    assert main([*args, "sweep-screen", "--run-id", "s", "--generator", GEN, "--count", "2",
                 "--sol", "1", "--sonnet", "1"]) == 0
    res = json.loads((tmp_path / "s" / "results.json").read_text("utf-8"))
    assert len(res["summary"]) == 2
    assert not any(v["candidate"] for v in res["summary"].values())
    # plant one wrong reply, then confirm resends only that instance
    calls = (tmp_path / "s" / "calls.jsonl").read_text("utf-8").splitlines()
    row = json.loads(calls[0])
    row["text"] = "Final answer: 999"
    calls[0] = json.dumps(row)
    (tmp_path / "s" / "calls.jsonl").write_text("\n".join(calls) + "\n", "utf-8")
    assert main([*args, "sweep-confirm", "--run-id", "c", "--from", "s", "--n", "2"]) == 0
    sent = [json.loads(x) for x in (tmp_path / "c" / "calls.jsonl").read_text().splitlines()]
    assert {r["iid"] for r in sent} == {row["iid"]} and len(sent) == 4
    capsys.readouterr()
    assert main([*args, "sweep-report", "--run-id", "s"]) == 0
    rep = json.loads(capsys.readouterr().out)
    assert rep[row["iid"]]["candidate"] is True and "gen emit" in rep[row["iid"]]["emit"]


def test_pin_renders_a_used_seed(tmp_path):
    it = sweep.pinned(f"{GEN}:42")  # d117's seed: --pin renders it anyway
    assert it["seed"] == 42 and it["iid"].endswith("-s42") and isinstance(it["ref"], float)
    (tmp_path / "c.yaml").write_text(f"paths:\n  runs: {tmp_path.as_posix()}\n", "utf-8")
    assert main(["--config", str(tmp_path / "c.yaml"), "--fake", "sweep-screen", "--run-id",
                 "p", "--pin", f"{GEN}:42", "--sol", "0", "--sonnet", "1"]) == 0
    res = json.loads((tmp_path / "p" / "results.json").read_text("utf-8"))
    assert list(res["summary"]) == [it["iid"]]
