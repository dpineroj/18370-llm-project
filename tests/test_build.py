from __future__ import annotations

import re
import shutil

import pytest

from tools import evidence, q1, schema

# Copied by hand from reference/submission_template.md, so the build is checked
# against the template text independently of the code that extracts it.
TEMPLATE_INSTRUCTIONS = (
    "Record your final answer for each assigned problem. Derivations are not graded\n"
    "and are not needed here. Use one `### 1.N` heading per assigned problem,\n"
    "numbered to match the problem set, and add or remove headings so that the\n"
    "numbering matches."
)
EMPTY_SECTION = "## Question 1\n\n" + TEMPLATE_INSTRUCTIONS + "\n"
HEADING = re.compile(r"^### 1\.(\d+)\.(easy|medium|hard)$")


def set_answer(paths, tier, number, status, final, **meta):
    """Fill in an answer record the way a person would (test data only)."""
    path = paths.answer_file(tier, number)
    entry, _ = q1.read_entry(path, "x")
    entry.meta["status"] = status
    entry.meta["answer_type"] = "numeric"
    if status == "verified":
        entry.meta["solved_by"] = [
            {"model": "fixture-model", "version": "0", "effort": None, "tools": []}
        ]
        entry.meta["verification"] = {"method": "Synthetic test data.", "agrees": True}
        entry.meta["checks"].update(dict.fromkeys(schema.REQUIRED_FOR_VERIFIED, "pass"))
        script = paths.verify_script(tier, number)
        script.parent.mkdir(parents=True, exist_ok=True)
        script.write_text("def check(name, ok):\n    assert ok\nx = 1\ncheck('fixture', x == 1)\n")
        entry.meta["verify_script"] = paths.rel(script)
        problem, _ = q1.read_entry(paths.problem_file(tier, number), "p")
        problem.meta.update(transcription_status="double_checked", source_page=1)
        problem.body = "Synthetic test problem."
        q1.write_entry(paths.problem_file(tier, number), problem)
    entry.meta.update(meta)
    entry.body = f"## Final Answer\n\n{final}\n\n## Working\n\n## Verification"
    if status == "verified":
        entry.meta["evidence_hashes"] = evidence.hashes(paths, tier, number, entry)
    q1.write_entry(path, entry)


def test_empty_build_is_heading_and_instructions_only(initialized, cfg):
    result = q1.build_q1(initialized, cfg)

    data = result.output.read_bytes()
    assert result.written and result.output == initialized.root / "build/q1_section.md"
    assert data.decode("utf-8") == EMPTY_SECTION
    assert b"\r" not in data
    assert result.section.included == ()


def test_placeholder_headings_are_not_kept(initialized, cfg):
    set_answer(initialized, "easy", 1, "verified", "$K = 2$")
    text = q1.build_q1(initialized, cfg).output.read_text(encoding="utf-8")
    for n in range(1, 6):
        assert f"### 1.{n}\n" not in text
    assert [line for line in text.splitlines() if line.startswith("###")] == ["### 1.1.easy"]


def test_order_and_exact_block_format(initialized, cfg):
    # Written out of order on purpose; medium 10 must follow medium 2 (numeric order).
    for tier, number in [
        ("hard", 72),
        ("medium", 10),
        ("hard", 2),
        ("easy", 7),
        ("medium", 2),
        ("easy", 1),
    ]:
        set_answer(initialized, tier, number, "verified", f"$x_{{{tier}{number}}} = {number}$")

    result = q1.build_q1(initialized, cfg)
    text = result.output.read_bytes().decode("utf-8")

    ids = ["1.1.easy", "1.7.easy", "1.2.medium", "1.10.medium", "1.2.hard", "1.72.hard"]
    assert list(result.section.included) == ids
    headings = [line for line in text.split("\n") if line.startswith("###")]
    assert headings == [f"### {i}" for i in ids]
    assert all(HEADING.fullmatch(h) for h in headings)
    assert text.startswith(EMPTY_SECTION.rstrip("\n") + "\n\n### 1.1.easy\n")
    assert "### 1.1.easy\n\n**Answer:**\n$x_{easy1} = 1$\n\n### 1.7.easy\n" in text
    assert text.endswith("### 1.72.hard\n\n**Answer:**\n$x_{hard72} = 72$\n")


def test_only_configured_statuses_are_built(initialized, cfg):
    set_answer(initialized, "easy", 1, "verified", "$a = 1$")
    set_answer(initialized, "easy", 2, "drafted", "$b = 2$")
    set_answer(initialized, "easy", 3, "flagged", "$c = 3$")
    set_answer(initialized, "easy", 4, "unsolved", "$d = 4$")
    set_answer(initialized, "easy", 5, "omitted", "$e = 5$")

    default = q1.build_q1(initialized, cfg)
    assert default.section.included == ("1.1.easy",)

    with_drafts = q1.parse_config(
        {**_raw_config(initialized), "build_include_statuses": ["verified", "drafted"]}
    )
    widened = q1.build_q1(initialized, with_drafts)
    assert widened.section.included == ("1.1.easy", "1.2.easy")


def _raw_config(paths):
    import yaml

    return yaml.safe_load(paths.config_file.read_text(encoding="utf-8"))


@pytest.mark.parametrize("never", ["unsolved", "omitted"])
def test_config_cannot_include_unsolved_or_omitted(initialized, never):
    with pytest.raises(q1.ConfigError, match="must never include"):
        q1.parse_config({**_raw_config(initialized), "build_include_statuses": ["verified", never]})


def test_included_status_with_empty_final_answer_is_skipped(initialized, cfg):
    set_answer(initialized, "easy", 2, "drafted", "")
    with_drafts = q1.parse_config(
        {**_raw_config(initialized), "build_include_statuses": ["drafted"]}
    )
    result = q1.build_q1(initialized, with_drafts)
    assert result.section.included == ()
    assert result.section.skipped_empty == ("1.2.easy",)
    assert result.output.read_text(encoding="utf-8") == EMPTY_SECTION


def test_build_refuses_when_validation_fails(initialized, cfg, fixtures):
    shutil.copyfile(fixtures / "answers/unbalanced_inline.md", initialized.answer_file("easy", 1))
    with pytest.raises(q1.BuildError, match="validation found 1 error"):
        q1.build_q1(initialized, cfg)
    assert not initialized.q1_section_file.exists()


def test_dry_run_writes_nothing(initialized, cfg):
    result = q1.build_q1(initialized, cfg, dry_run=True)
    assert result.section.text == EMPTY_SECTION
    assert not result.written
    assert not initialized.build_dir.exists()


def test_render_is_pure_and_matches_the_file(initialized, cfg):
    """render_q1_section is the entry point a future full-file builder will call."""
    set_answer(initialized, "medium", 3, "verified", "$K = 3$")
    template = initialized.submission_template.read_text(encoding="utf-8")
    scan = q1.scan_tree(initialized, cfg)

    rendered = q1.render_q1_section(template, scan.answers, cfg)

    assert rendered.text == q1.build_q1(initialized, cfg).output.read_text(encoding="utf-8")
    lines = template.split("\n")
    start, end = q1.q1_section_bounds(lines)
    assert lines[start] == "## Question 1" and lines[end] == "## Question 2"


def test_template_byte_change_is_rejected(initialized, cfg):
    template = initialized.submission_template
    template.write_bytes(template.read_bytes().replace(b"\n", b"\r\n"))
    with pytest.raises(q1.BuildError, match="validation found"):
        q1.build_q1(initialized, cfg)
