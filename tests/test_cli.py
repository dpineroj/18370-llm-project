from __future__ import annotations

import pytest
from typer.testing import CliRunner

from tools.__main__ import app

runner = CliRunner()
COMMANDS = ["init", "rasterize", "status", "validate", "build"]


@pytest.mark.parametrize("command", COMMANDS)
def test_every_command_has_help(command):
    result = runner.invoke(app, [command, "--help"])
    assert result.exit_code == 0, result.output
    assert "Usage" in result.output


@pytest.mark.parametrize("command", ["init", "rasterize", "build"])
def test_writing_commands_have_dry_run(command):
    assert "--dry-run" in runner.invoke(app, [command, "--help"]).output


def test_end_to_end_on_a_fresh_skeleton(repo):
    root = ["--root", str(repo.root)]

    dry = runner.invoke(app, [*root, "init", "--dry-run"])
    assert dry.exit_code == 0 and "would create 147" in dry.output
    assert not (repo.answers_dir / "easy").exists()

    first = runner.invoke(app, [*root, "init"])
    assert first.exit_code == 0, first.output
    assert "problems:  created 147, skipped   0" in first.output
    assert "answers:   created 147, skipped   0" in first.output

    second = runner.invoke(app, [*root, "init"])
    assert "created   0, skipped 147" in second.output

    status = runner.invoke(app, [*root, "status"])
    assert status.exit_code == 0, status.output
    assert "Verified: 0 / 80 threshold" in status.output
    assert "Flagged answers: none" in status.output

    assert runner.invoke(app, [*root, "validate"]).exit_code == 0

    build = runner.invoke(app, [*root, "build"])
    assert build.exit_code == 0, build.output
    assert (repo.root / "build/q1_section.md").is_file()


def test_bad_config_exits_2(repo):
    repo.config_file.write_text("threshold: 80\n", encoding="utf-8")
    result = runner.invoke(app, ["--root", str(repo.root), "status"])
    assert result.exit_code == 2
    assert "missing keys" in result.output
