from pathlib import Path

import pytest
from test_build import set_answer

from tools import evidence, q1, sync


@pytest.mark.parametrize("target", ["problem", "final", "script"])
def test_mutation_invalidates_verified_evidence(initialized, cfg, target):
    set_answer(initialized, "easy", 1, "verified", "$x=2$")
    assert not q1.scan_tree(initialized, cfg).errors
    path = {
        "problem": initialized.problem_file("easy", 1),
        "final": initialized.answer_file("easy", 1),
        "script": initialized.verify_script("easy", 1),
    }[target]
    content = path.read_text(encoding="utf-8")
    content = content.replace("$x=2$", "$x=3$") if target == "final" else content + "\n# changed\n"
    path.write_bytes(content.encode())
    assert any("stale" in i.message for i in q1.scan_tree(initialized, cfg).errors)


def test_verified_requires_visual_double_check(initialized, cfg):
    set_answer(initialized, "easy", 1, "verified", "$x=2$")
    path = initialized.problem_file("easy", 1)
    entry, _ = q1.read_entry(path, "p")
    entry.meta["transcription_status"] = "transcribed"
    q1.write_entry(path, entry)
    assert any("double_checked" in i.message for i in q1.scan_tree(initialized, cfg).errors)


@pytest.mark.parametrize(
    "source",
    [
        "print('PASS')",
        "c.check('x', True)",
        "check(name='x', ok=True)",
        "c.check('x', -1.0 < 0)",
        "c.check('x', abs(-0.7) < 3.0)",
    ],
)
def test_ast_rejects_vacuous_scripts(tmp_path, source):
    path = tmp_path / "bad.py"
    path.write_text(source)
    assert evidence.lint_script(path)


@pytest.mark.parametrize(
    "source",
    [
        "x = -1.0\nc.check('x', x < 0)",
        "def stable(a):\n    return a < 0\nc.check('x', stable(-1.0))",
        "xs = [-1.0, -2.0]\nc.check('x', all(x < 0 for x in xs))",
    ],
)
def test_ast_accepts_computed_check_conditions(tmp_path, source):
    path = tmp_path / "ok.py"
    path.write_text(source)
    assert not evidence.lint_script(path)


def test_paths_cannot_escape_verify(initialized):
    with pytest.raises(ValueError):
        evidence.script_path(initialized, "../outside.py")


def test_parallel_runner_reports_failure_and_timeout(initialized):
    scripts = {
        "pass.py": "print('fixture: PASS (all 1 checks passed)')",
        "empty.py": "print('PASS')",
        "fail.py": "raise RuntimeError('bad')",
        "slow.py": "import time; time.sleep(5)",
    }
    initialized.verify_dir.mkdir(exist_ok=True)
    for name, source in scripts.items():
        (initialized.verify_dir / name).write_text(source)
    results = evidence.run_scripts(
        initialized, [f"verify/{n}" for n in scripts], timeout=0.5, workers=2
    )
    by_name = {Path(r.script).name: r for r in results}
    assert by_name["pass.py"].passed
    assert not by_name["fail.py"].passed
    assert not by_name["empty.py"].passed
    assert "timed out" in by_name["slow.py"].output


def test_reference_changes_are_blocked(initialized, cfg):
    initialized.submission_template.write_bytes(b"changed")
    assert any(
        "reference digest mismatch" in i.message for i in q1.scan_tree(initialized, cfg).errors
    )


@pytest.mark.parametrize("failing", [False, True])
def test_runner_unicode_output_with_legacy_parent_encoding(tmp_path, monkeypatch, failing):
    monkeypatch.setenv("PYTHONIOENCODING", "cp1252")
    script = tmp_path / "unicode_check.py"
    script.write_text(
        "print('PASS approximation \\u2248 and bounds \\u2264')\n"
        + ("print('FAIL negative control \\u2260')\n" if failing else "")
        + "print('fixture: PASS (all 1 checks passed)')\n",
        encoding="utf-8",
    )
    result = evidence._run_one((str(tmp_path), str(script), 5))
    assert result.passed is not failing
    assert "approximation \u2248 and bounds \u2264" in result.output
    assert "UnicodeEncodeError" not in result.output


def test_sync_selection_blindness_and_preservation(initialized, cfg):
    set_answer(initialized, "easy", 1, "verified", "$secret=2$", confidence=0.96)
    scan = q1.scan_tree(initialized, cfg)
    packet = sync.render_packet(scan, cfg, initialized)
    assert "1.1.easy" in packet and "Synthetic test problem" in packet
    assert "secret" not in packet
    existing = "Personal notes remain.\n"
    progress = sync.render_progress(scan, cfg, existing)
    assert progress.endswith(existing)
    assert sync.render_progress(scan, cfg, progress) == progress
    disclosures = sync.render_disclosures(scan, cfg)
    assert disclosures.count('"model": "fixture-model"') == 1
