from __future__ import annotations

import pytest

from tools import q1, schema
from tools.paths import TIERS

COUNTS = {"easy": 7, "medium": 68, "hard": 72}
BLANK_ANSWER_BODY = "## Final Answer\n\n## Working\n\n## Verification"


def _entry_names(folder):
    return sorted(p.name for p in folder.iterdir())


def test_creates_exactly_147_plus_147_correctly_named_files(repo, cfg):
    results = q1.init_entries(repo, cfg)

    assert len(results["problems"].created) == 147
    assert len(results["answers"].created) == 147
    assert results["problems"].skipped == [] and results["answers"].skipped == []
    for tier, count in COUNTS.items():
        expected = [f"{n:02d}.md" for n in range(1, count + 1)]
        assert _entry_names(repo.problems_dir / tier) == expected
        assert _entry_names(repo.answers_dir / tier) == expected
    assert sum(1 for _ in repo.problems_dir.rglob("[0-9][0-9].md")) == 147
    assert sum(1 for _ in repo.answers_dir.rglob("[0-9][0-9].md")) == 147


def test_spot_check_names(initialized):
    assert (initialized.root / "problems/easy/01.md").is_file()
    assert (initialized.root / "q1/medium/68.md").is_file()
    assert (initialized.root / "q1/hard/07.md").is_file()
    assert (initialized.root / "q1/hard/72.md").is_file()
    assert not (initialized.root / "q1/easy/08.md").exists()
    assert not (initialized.root / "q1/medium/69.md").exists()
    assert not (initialized.root / "q1/hard/73.md").exists()


def test_frontmatter_is_correct_for_every_file(initialized, cfg):
    for tier, number in cfg.slots():
        problem, issues = q1.read_entry(initialized.problem_file(tier, number), "p")
        assert issues == []
        assert list(problem.meta) == list(schema.PROBLEM_KEYS)
        assert problem.meta == {
            "tier": tier,
            "number": number,
            "source_page": None,
            "has_figure": False,
            "figure_notes": "",
            "computational": False,
            "transcription_status": "todo",
        }
        assert problem.body == ""

        answer, issues = q1.read_entry(initialized.answer_file(tier, number), "a")
        assert issues == []
        assert list(answer.meta) == list(schema.ANSWER_KEYS)
        assert answer.meta == {
            "id": f"1.{number}.{tier}",
            "tier": tier,
            "number": number,
            "answer_type": None,
            "status": "unsolved",
            "confidence": None,
            "solved_by": [],
            "verification": {"method": "", "agrees": None},
            "topics": [],
            "twists": [],
            "deliverables_count": None,
            "checks": dict.fromkeys(schema.CHECK_KEYS, "n/a"),
            "triage_rounds": 0,
            "verify_script": "",
            "evidence_hashes": {},
            "notes": "",
        }
        assert answer.body == BLANK_ANSWER_BODY


def test_generated_file_text(initialized):
    text = (initialized.root / "q1/medium/68.md").read_bytes().decode("utf-8")
    assert text == (
        "---\n"
        'id: "1.68.medium"\n'
        "tier: medium\n"
        "number: 68\n"
        "answer_type: null\n"
        "status: unsolved\n"
        "confidence: null\n"
        "solved_by: []\n"
        "verification:\n"
        '  method: ""\n'
        "  agrees: null\n"
        "topics: []\n"
        "twists: []\n"
        "deliverables_count: null\n"
        "checks:\n"
        "  ab_agree: n/a\n"
        "  deliverables: n/a\n"
        "  twists: n/a\n"
        "  conventions: n/a\n"
        "  limiting_cases: n/a\n"
        "  units: n/a\n"
        "  red_team: n/a\n"
        "  type_specific: n/a\n"
        "  cross_problem: n/a\n"
        "triage_rounds: 0\n"
        'verify_script: ""\n'
        'evidence_hashes: {}\n'
        'notes: ""\n'
        "---\n"
        "\n"
        "## Final Answer\n"
        "\n"
        "## Working\n"
        "\n"
        "## Verification\n"
    )


def test_fresh_tree_validates_clean(initialized, cfg):
    scan = q1.scan_tree(initialized, cfg)
    assert scan.issues == []
    assert len(scan.problems) == 147 and len(scan.answers) == 147


def test_init_is_idempotent(repo, cfg):
    q1.init_entries(repo, cfg)
    before = {p: p.read_bytes() for p in repo.root.rglob("*.md")}

    again = q1.init_entries(repo, cfg)

    assert again["problems"].created == [] and again["answers"].created == []
    assert len(again["problems"].skipped) == 147 and len(again["answers"].skipped) == 147
    assert {p: p.read_bytes() for p in repo.root.rglob("*.md")} == before


def test_init_never_overwrites_and_fills_only_gaps(initialized, cfg):
    edited = initialized.answer_file("easy", 1)
    edited.write_bytes(b"hand-edited content, not even valid frontmatter\n")
    deleted = initialized.answer_file("hard", 72)
    deleted.unlink()
    deleted_problem = initialized.problem_file("medium", 5)
    deleted_problem.unlink()

    results = q1.init_entries(initialized, cfg)

    assert results["answers"].created == [deleted]
    assert results["problems"].created == [deleted_problem]
    assert len(results["answers"].skipped) == 146
    assert edited.read_bytes() == b"hand-edited content, not even valid frontmatter\n"
    assert deleted.is_file() and deleted_problem.is_file()


def test_dry_run_writes_nothing(repo, cfg):
    results = q1.init_entries(repo, cfg, dry_run=True)

    assert len(results["problems"].created) == 147
    assert len(results["answers"].created) == 147
    for tier in TIERS:
        assert not (repo.problems_dir / tier).exists()
        assert not (repo.answers_dir / tier).exists()


@pytest.mark.parametrize(
    ("template", "old", "new"),
    [
        ("q1/_TEMPLATE.md", "status: unsolved", "status: verified"),
        ("q1/_TEMPLATE.md", "  agrees: null", "  agrees: true"),
        ("q1/_TEMPLATE.md", "confidence: null", "confidence: 0.9"),
        ("q1/_TEMPLATE.md", "  ab_agree: n/a", "  ab_agree: pass"),
        ("q1/_TEMPLATE.md", 'verify_script: ""', "verify_script: verify/easy/01.py"),
        (
            "problems/_TEMPLATE.md",
            "transcription_status: todo",
            "transcription_status: transcribed",
        ),
    ],
)
def test_init_refuses_templates_that_contain_data(repo, cfg, template, old, new):
    path = repo.root / template
    text = path.read_bytes().decode("utf-8")
    assert old in text
    path.write_bytes(text.replace(old, new, 1).encode("utf-8"))

    with pytest.raises(q1.TemplateError):
        q1.init_entries(repo, cfg)
    assert not (repo.answers_dir / "easy").exists()
    assert not (repo.problems_dir / "easy").exists()
