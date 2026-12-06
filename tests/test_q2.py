"""Question 2 tooling: record lifecycle, integrity checks, normalization, diversity, build."""

from __future__ import annotations

import shutil

import pytest

from tools import q2
from tools.paths import DEFAULT_ROOT, RepoPaths
from tools.q1 import read_entry, write_entry

QUESTION = (
    "For the unity negative-feedback loop with open-loop transfer function\n"
    "$G(s) = \\dfrac{4}{s(s+2)}$, find the closed-loop damping ratio. Give one number."
)


@pytest.fixture
def q2repo(repo: RepoPaths) -> RepoPaths:
    shutil.copyfile(DEFAULT_ROOT / "config" / "q2.yaml", repo.root / "config" / "q2.yaml")
    return repo


def _fill(paths: RepoPaths, draft: str, *, labels=("A3", "B1", "C1", "D1"), family="zeta") -> None:
    path = q2.item_file(paths, draft)
    entry, _ = read_entry(path, "x")
    entry.meta.update(
        topic="Time-domain response",
        labels=dict(zip("ABCD", labels, strict=True)),
        family=family,
    )
    rec = q2.Record(path, entry, q2.record_sections(entry, "x")[0])
    q2._set_section(rec, "Question", QUESTION)
    q2._set_section(rec, "Reference Answer", "$\\zeta = 0.5$")
    write_entry(path, rec.entry)
    script = paths.root / "verify" / "q2" / f"{draft}.py"
    script.write_text(
        "import pathlib, sys\n"
        "sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))\n"
        "from _check import Checks\n"
        "c = Checks('q2')\nz = 2 / (2 * 2)\nc.check('zeta', abs(z - 0.5) < 1e-12)\nc.finish()\n",
        encoding="utf-8",
    )


def _grade(paths: RepoPaths, draft: str, correct: bool) -> None:
    path = q2.item_file(paths, draft)
    entry, _ = read_entry(path, "x")
    entry.meta["wellformed"] = {k: "pass" for k in q2.WELLFORMED_KEYS}
    entry.meta["reviews"] = {"red_team": "fixture review", "blind_second_model": "fixture solve"}
    entry.meta["grade"] = {"correct": correct, "method": "compared zeta", "graded_by": "test"}
    write_entry(path, entry)


def _answered(paths: RepoPaths, tmp_path, reply: str = "So $\\zeta = 0.5$.") -> str:
    q2.new_record(paths)
    _fill(paths, "d001")
    q2.freeze_prompt(paths, "d001")
    reply_file = tmp_path / "reply.md"
    reply_file.write_text(reply, encoding="utf-8")
    q2.record_response(paths, "d001", reply_file, "Model", "model-1", "2026-11-22")
    return "d001"


def test_new_record_is_valid_draft(q2repo):
    path, script = q2.new_record(q2repo)
    assert path.name == "d001.md" and script.is_file()
    _fill(q2repo, "d001")
    result = q2.scan(q2repo)
    assert result.errors == []
    assert q2.next_draft(q2repo) == "d002"


def test_full_lifecycle_accept_and_build(q2repo, tmp_path):
    draft = _answered(q2repo, tmp_path)
    assert (q2.raw_file(q2repo, draft)).read_text(encoding="utf-8") == "So $\\zeta = 0.5$."
    _grade(q2repo, draft, True)
    assert q2.accept(q2repo, draft) == "Q2-001"
    result = q2.scan(q2repo)
    assert result.errors == []
    text = q2.render_section(result.accepted())
    assert text.startswith("### Q2-001\n\n**Question:**\n")
    assert "**Model answer:**\nSo $\\zeta = 0.5$." in text
    assert text.rstrip().endswith("**Topic:**\nTime-domain response")


def test_submission_limit_preserves_accepted_ids(q2repo, tmp_path):
    import yaml

    config = q2repo.root / "config" / "q2.yaml"
    settings = yaml.safe_load(config.read_text(encoding="utf-8"))
    settings["submission_limit"] = 1
    config.write_text(yaml.safe_dump(settings), encoding="utf-8")
    first = _answered(q2repo, tmp_path)
    _grade(q2repo, first, True)
    assert q2.accept(q2repo, first) == "Q2-001"

    q2.new_record(q2repo)
    _fill(q2repo, "d002")
    second = q2._load(q2repo, "d002")
    question = QUESTION.replace("Give one number.", "Give the exact ratio.")
    q2._set_section(second, "Question", question)
    write_entry(second.path, second.entry)
    q2.freeze_prompt(q2repo, "d002")
    q2.record_response(q2repo, "d002", tmp_path / "reply.md", "Model", "model-1", "2026-11-30")
    _grade(q2repo, "d002", True)
    assert q2.accept(q2repo, "d002") == "Q2-002"

    scan = q2.scan(q2repo)
    assert len(scan.accepted()) == 2
    assert [r.meta["submission_id"] for r in q2.submission_records(q2repo, scan)] == ["Q2-001"]


def test_withdraw_renumbers_without_gaps(q2repo, tmp_path):
    (tmp_path / "reply.md").write_text("So $\\zeta = 0.5$.", encoding="utf-8")
    for i, ending in enumerate(("Give one number.", "Give the exact ratio.", "Give a decimal."), 1):
        draft = f"d{i:03d}"
        q2.new_record(q2repo)
        _fill(q2repo, draft)
        rec = q2._load(q2repo, draft)
        q2._set_section(rec, "Question", QUESTION.replace("Give one number.", ending))
        write_entry(rec.path, rec.entry)
        q2.freeze_prompt(q2repo, draft)
        q2.record_response(q2repo, draft, tmp_path / "reply.md", "Model", "model-1", "2026-12-02")
        _grade(q2repo, draft, True)
        assert q2.accept(q2repo, draft) == f"Q2-{i:03d}"

    with pytest.raises(q2.ActionError):
        q2.withdraw(q2repo, ["d002"], "  ")
    with pytest.raises(q2.ActionError):
        q2.withdraw(q2repo, ["d009"], "near-duplicate")
    assert q2.withdraw(q2repo, ["d002"], "near-duplicate of Q2-001") == {
        "d002": "withdrawn", "d003": "Q2-002"}

    scan = q2.scan(q2repo)
    assert scan.errors == []
    assert [(r.meta["draft"], r.meta["submission_id"]) for r in scan.accepted()] == [
        ("d001", "Q2-001"), ("d003", "Q2-002")]
    gone = q2._load(q2repo, "d002").meta
    assert gone["status"] == "withdrawn" and gone["submission_id"] is None
    assert "was Q2-002" in gone["notes"]
    assert len(q2.submission_records(q2repo, scan)) == 2


def test_accept_refuses_incorrect_or_unreviewed(q2repo, tmp_path):
    draft = _answered(q2repo, tmp_path)
    with pytest.raises(q2.ActionError, match="well-formedness"):
        q2.accept(q2repo, draft)
    _grade(q2repo, draft, False)
    with pytest.raises(q2.ActionError, match="grade.correct"):
        q2.accept(q2repo, draft)


def test_question_edit_after_send_is_detected(q2repo):
    q2.new_record(q2repo)
    _fill(q2repo, "d001")
    q2.freeze_prompt(q2repo, "d001")
    path = q2.item_file(q2repo, "d001")
    path.write_text(path.read_text(encoding="utf-8").replace("one number", "two numbers"),
                    encoding="utf-8")
    assert any("prompt_sha256" in i.message for i in q2.scan(q2repo).errors)


def test_hand_edited_model_answer_is_detected(q2repo, tmp_path):
    _answered(q2repo, tmp_path)
    path = q2.item_file(q2repo, "d001")
    path.write_text(path.read_text(encoding="utf-8").replace("0.5$.", "0.50$."), encoding="utf-8")
    assert any("normalized raw response" in i.message for i in q2.scan(q2repo).errors)


def test_change_after_accept_is_stale(q2repo, tmp_path):
    draft = _answered(q2repo, tmp_path)
    _grade(q2repo, draft, True)
    q2.accept(q2repo, draft)
    path = q2.item_file(q2repo, draft)
    path.write_text(path.read_text(encoding="utf-8").replace("$\\zeta = 0.5$\n", "$\\zeta=1/2$\n"),
                    encoding="utf-8")
    assert any("accepted_hashes stale" in i.message for i in q2.scan(q2repo).errors)


def test_question_formatting_rules(q2repo):
    q2.new_record(q2repo)
    _fill(q2repo, "d001")
    path = q2.item_file(q2repo, "d001")
    text = path.read_text(encoding="utf-8").replace(
        "Give one number.", "See https://example.com and $$x$$ here."
    )
    path.write_text(text, encoding="utf-8")
    messages = [i.message for i in q2.scan(q2repo).errors]
    assert any("URL" in m for m in messages)
    assert any("`$$` must be alone" in m for m in messages)


def test_normalize_answer_mechanical_only():
    assert q2.normalize_answer("- \\[x=1\\]") == "$$\nx=1\n$$"
    raw = "## Step 1\nWe get \\(K>2\\) and\n\\[ s^2+2s+4=0 \\]\n---\nFinal: $$K=3$$ done"
    out = q2.normalize_answer(raw)
    assert out.split("\n")[0] == "**Step 1**"
    assert "$K>2$" in out
    assert "$$\ns^2+2s+4=0\n$$" in out
    assert "---" not in out
    assert "Final:\n$$\nK=3\n$$\ndone" in out
    assert q2.normalize_answer(out) == out


def test_submission_ids_must_be_sequential(q2repo, tmp_path):
    draft = _answered(q2repo, tmp_path)
    _grade(q2repo, draft, True)
    q2.accept(q2repo, draft)
    path = q2.item_file(q2repo, draft)
    path.write_text(path.read_text(encoding="utf-8").replace("Q2-001", "Q2-002"),
                    encoding="utf-8")
    assert any("submission ids" in i.message for i in q2.scan(q2repo).errors)


def test_diversity_rules(q2repo):
    cfg = q2.load_config(q2repo)
    def rec(a, b, c, d, fam):
        e = q2.Entry({"labels": dict(A=a, B=b, C=c, D=d), "family": fam, "draft": fam}, "")
        return q2.Record(q2repo.root / f"{fam}.md", e, {})
    varied = [rec(f"A{i % 8 + 1}", f"B{i % 4 + 1}", "C3" if i % 4 == 0 else f"C{i % 2 + 1}",
                  f"D{i % 3 + 1}", f"f{i}") for i in range(40)]
    rules, _ = q2.diversity(varied, cfg)
    assert all(r.passed for r in rules), rules
    same = [rec("A3", "B1", "C1", "D1", "zeta") for _ in range(5)]
    rules, detail = q2.diversity(same, cfg)
    failed = {r.rule for r in rules if not r.passed}
    assert {"R1", "R2", "R3", "R4", "R5", "R6"} <= failed
    assert len(detail["clusters"]) == 1


def test_diversity_input_uses_official_prompt(q2repo):
    q2.new_record(q2repo)
    _fill(q2repo, "d001")
    recs = q2.scan(q2repo).records
    text = q2.diversity_input(q2repo, recs)
    assert "=== QUESTION SET ===" in text and text.rstrip().endswith("Give one number.")
    assert "1. For the unity" in text
