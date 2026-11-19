"""The validator catches each error class it reports (one fixture each)."""

from __future__ import annotations

import shutil

import pytest
from typer.testing import CliRunner

from tools import evidence, q1
from tools.__main__ import app

ANSWER_ERROR_CASES = [
    ("schema_violation.md", "`status` must be one of"),
    ("id_mismatch.md", "`id` is '1.2.easy' but this file must have id '1.1.easy'"),
    ("tier_mismatch.md", "`tier` is 'medium' but the file is in the easy/ folder"),
    ("number_mismatch.md", "`number` is 2 but the file name is 01.md"),
    ("verified_empty_final.md", "status is `verified` but `## Final Answer` is empty"),
    ("verified_not_agreed.md", "`verification.agrees` is false; it must be true"),
    ("verified_failed_check.md", "status is `verified` but `units` failed in `checks`"),
    ("verified_script_missing.md", "`verify_script` 'verify/easy/99.py' does not exist"),
    ("unbalanced_inline.md", "unbalanced `$`"),
    ("unbalanced_display.md", "unbalanced `$$`"),
    ("display_not_own_line.md", "`$$` must be alone on its own line"),
    ("image_markdown.md", "image syntax `![`"),
    ("image_html.md", "`<img>` tag"),
    ("url.md", "URL is not allowed"),
    ("markdown_link.md", "Markdown link is not allowed"),
    ("heading_in_final.md", "Markdown heading in the Final Answer"),
    ("body_structure.md", "body must contain exactly the headings"),
]


def _with_script(paths):
    """The verified fixtures record verify/easy/01.py; make it exist."""
    script = paths.verify_script("easy", 1)
    script.parent.mkdir(parents=True, exist_ok=True)
    script.write_text("def check(name, ok):\n    assert ok\nx = 1\ncheck('fixture', x == 1)\n")
    problem, _ = q1.read_entry(paths.problem_file("easy", 1), "p")
    problem.meta.update(transcription_status="double_checked", source_page=1)
    problem.body = "Synthetic test problem."
    q1.write_entry(paths.problem_file("easy", 1), problem)
    path = paths.answer_file("easy", 1)
    entry, _ = q1.read_entry(path, "a")
    if entry.meta.get("status") == "verified":
        try:
            entry.meta["evidence_hashes"] = evidence.hashes(paths, "easy", 1, entry)
        except (ValueError, OSError):
            pass
        q1.write_entry(path, entry)


@pytest.mark.parametrize(("fixture", "expected"), ANSWER_ERROR_CASES)
def test_answer_error_classes(initialized, cfg, fixtures, fixture, expected):
    shutil.copyfile(fixtures / "answers" / fixture, initialized.answer_file("easy", 1))
    _with_script(initialized)

    scan = q1.scan_tree(initialized, cfg)

    assert any(e.path == "q1/easy/01.md" and expected in e.message for e in scan.errors), "\n".join(
        map(str, scan.issues)
    )


PROBLEM_ERROR_CASES = [
    ("schema_violation.md", "`transcription_status` must be one of"),
    ("number_mismatch.md", "`number` is 3 but the file name is 01.md"),
    ("transcribed_empty.md", "the problem statement is empty"),
]


@pytest.mark.parametrize(("fixture", "expected"), PROBLEM_ERROR_CASES)
def test_problem_error_classes(initialized, cfg, fixtures, fixture, expected):
    shutil.copyfile(fixtures / "problems" / fixture, initialized.problem_file("easy", 1))

    scan = q1.scan_tree(initialized, cfg)

    assert len(scan.errors) == 1, "\n".join(map(str, scan.issues))
    assert scan.errors[0].path == "problems/easy/01.md"
    assert expected in scan.errors[0].message


def test_error_messages_carry_line_numbers(initialized, cfg, fixtures):
    shutil.copyfile(
        fixtures / "answers/display_not_own_line.md", initialized.answer_file("easy", 1)
    )
    (error,) = q1.scan_tree(initialized, cfg).errors
    assert error.line == 33  # the line in the file, so editors can jump to it
    assert str(error).startswith("ERROR q1/easy/01.md:33: ")


def test_missing_files(initialized, cfg):
    initialized.answer_file("hard", 72).unlink()
    initialized.answer_file("hard", 70).unlink()
    initialized.problem_file("medium", 5).unlink()

    errors = q1.scan_tree(initialized, cfg).errors

    messages = {e.path: e.message for e in errors}
    assert len(errors) == 2
    assert messages["q1/hard/"] == "missing 2 answer file(s): 70.md, 72.md"
    assert messages["problems/medium/"] == "missing 1 problem file(s): 05.md"


@pytest.mark.parametrize(
    "extra",
    ["q1/medium/69.md", "q1/easy/1.md", "q1/easy/notes.md", "problems/easy/08.md"],
)
def test_extra_files(initialized, cfg, extra):
    shutil.copyfile(initialized.answer_file("easy", 1), initialized.root / extra)

    errors = q1.scan_tree(initialized, cfg).errors

    assert len(errors) == 1, [str(e) for e in errors]
    assert errors[0].path == extra
    assert errors[0].message.startswith("extra file")


def test_unexpected_folder(initialized, cfg):
    (initialized.answers_dir / "expert").mkdir()
    (error,) = q1.scan_tree(initialized, cfg).errors
    assert error.path == "q1/expert"
    assert "unexpected folder" in error.message


def test_valid_complex_answer_passes(initialized, cfg, fixtures):
    shutil.copyfile(fixtures / "answers/valid_verified.md", initialized.answer_file("easy", 1))
    _with_script(initialized)
    assert q1.scan_tree(initialized, cfg).issues == []


WARNING_CASES = [
    ("short_proof.md", "Final Answer is only 12 characters for answer_type `proof`"),
    ("verified_no_type.md", "verified answer has no `answer_type`"),
]


@pytest.mark.parametrize(("fixture", "expected"), WARNING_CASES)
def test_warning_classes(initialized, cfg, fixtures, fixture, expected):
    shutil.copyfile(fixtures / "answers" / fixture, initialized.answer_file("easy", 1))
    _with_script(initialized)

    scan = q1.scan_tree(initialized, cfg)

    assert scan.errors == []
    assert len(scan.warnings) == 1, "\n".join(map(str, scan.issues))
    assert expected in scan.warnings[0].message


def test_crlf_is_a_warning_and_normalized(initialized, cfg):
    path = initialized.answer_file("easy", 1)
    path.write_bytes(path.read_bytes().replace(b"\n", b"\r\n"))

    scan = q1.scan_tree(initialized, cfg)

    assert scan.errors == []
    assert [w.message for w in scan.warnings] == [
        "file has CRLF line endings; the repo uses LF (normalized when read)"
    ]


def test_validate_command_exit_codes(initialized, fixtures):
    runner = CliRunner()
    ok = runner.invoke(app, ["--root", str(initialized.root), "validate"])
    assert ok.exit_code == 0, ok.output
    assert "0 error(s), 0 warning(s)" in ok.output

    shutil.copyfile(fixtures / "answers/url.md", initialized.answer_file("easy", 1))
    bad = runner.invoke(app, ["--root", str(initialized.root), "validate"])
    assert bad.exit_code == 1
    assert "ERROR q1/easy/01.md:33: URL is not allowed" in bad.output
