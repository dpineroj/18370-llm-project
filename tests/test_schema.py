from __future__ import annotations

import copy
from pathlib import Path

import pytest

from tools import q1, schema

TIERS = {"easy": 7, "medium": 68, "hard": 72}

VALID_ANSWER = {
    "id": "1.3.medium",
    "tier": "medium",
    "number": 3,
    "answer_type": "numeric",
    "status": "drafted",
    "confidence": 0.5,
    "solved_by": [
        {"model": "fixture-model", "version": "0", "effort": None, "tools": ["python"]},
    ],
    "verification": {"method": "", "agrees": None},
    "topics": ["routh_hurwitz"],
    "twists": ["gain is 2, not the textbook's 1"],
    "deliverables_count": 2,
    "checks": {**dict.fromkeys(schema.CHECK_KEYS, "n/a"), "ab_agree": "pass"},
    "triage_rounds": 1,
    "verify_script": "verify/medium/03.py",
    "evidence_hashes": {},
    "notes": "",
}

VALID_PROBLEM = {
    "tier": "hard",
    "number": 72,
    "source_page": 52,
    "has_figure": True,
    "figure_notes": "Block diagram.",
    "computational": True,
    "transcription_status": "double_checked",
}


def _errors(issues):
    return [i for i in issues if i.is_error]


def test_valid_answer_meta_accepted():
    assert schema.check_answer_meta(VALID_ANSWER, "a.md", TIERS) == []
    assert schema.check_answer_meta(VALID_ANSWER, "a.md", TIERS, ("medium", 3)) == []


def test_blank_answer_meta_accepted():
    blank = {"id": "1.1.easy", "tier": "easy", "number": 1, **schema.BLANK_ANSWER_FIELDS}
    assert schema.check_answer_meta(blank, "a.md", TIERS, ("easy", 1)) == []


def test_valid_problem_meta_accepted():
    assert schema.check_problem_meta(VALID_PROBLEM, "p.md", TIERS, ("hard", 72)) == []


def test_valid_fixture_files_accepted(fixtures):
    answer, issues = q1.read_entry(fixtures / "answers/valid_verified.md", "a.md")
    assert issues == []
    assert schema.check_answer(answer, "a.md", TIERS, 40, ("easy", 1)) == []

    problem, issues = q1.read_entry(fixtures / "problems/valid_transcribed.md", "p.md")
    assert issues == []
    assert schema.check_problem(problem, "p.md", TIERS, ("easy", 1)) == []


def _set(key, value):
    def mutate(meta):
        meta[key] = value

    return mutate


def _set_nested(key, sub, value):
    def mutate(meta):
        meta[key][sub] = value

    return mutate


def _delete(key):
    def mutate(meta):
        del meta[key]

    return mutate


ANSWER_CASES = [
    (_set("status", "done"), "`status` must be one of"),
    (_set("status", None), "`status` must be one of"),
    (_set("tier", "expert"), "`tier` must be one of"),
    (_set("number", "3"), "`number` must be an integer"),
    (_set("number", True), "`number` must be an integer"),
    (_set("number", 69), "out of range for tier medium (1-68)"),
    (_set("number", 0), "out of range"),
    (_set("id", 5), "`id` must be a string"),
    (_set("id", "1.3.easy"), "`id` is '1.3.easy'"),
    (_set("answer_type", "essay"), "`answer_type` must be one of"),
    (_set("confidence", 1.5), "`confidence` must be a number between 0 and 1"),
    (_set("confidence", -0.1), "`confidence` must be a number between 0 and 1"),
    (_set("confidence", True), "`confidence` must be a number between 0 and 1"),
    (_set("confidence", "high"), "`confidence` must be a number between 0 and 1"),
    (_set("solved_by", "fixture-model"), "`solved_by` must be a list"),
    (_set("solved_by", ["fixture-model"]), "`solved_by` entry 1 must be a mapping"),
    (_set("solved_by", [{"model": "m"}]), "`solved_by` entry 1 is missing"),
    (
        _set("solved_by", [{"model": "", "version": None, "effort": None, "tools": []}]),
        "`model` must be a non-empty string",
    ),
    (
        _set("solved_by", [{"model": "m", "version": 4.5, "effort": None, "tools": []}]),
        "`version` must be a string or null",
    ),
    (
        _set("solved_by", [{"model": "m", "version": "1", "effort": None, "tools": "python"}]),
        "`tools` must be a list of strings",
    ),
    (
        _set(
            "solved_by",
            [{"model": "m", "version": "1", "effort": None, "tools": [], "date": "x"}],
        ),
        "has unknown `date`",
    ),
    (_set("verification", "checked"), "`verification` must be a mapping"),
    (_set_nested("verification", "agrees", "yes"), "`verification.agrees` must be true, false"),
    (_set_nested("verification", "agrees", 1), "`verification.agrees` must be true, false"),
    (_set_nested("verification", "method", None), "`verification.method` must be a string"),
    (_set("verification", {"method": ""}), "`verification` is missing `agrees`"),
    (_set("notes", None), "`notes` must be a string"),
    (_set("topics", "stability"), "`topics` must be a list of non-empty strings"),
    (_set("topics", [""]), "`topics` must be a list of non-empty strings"),
    (_set("twists", [None]), "`twists` must be a list of non-empty strings"),
    (_set("deliverables_count", 0), "`deliverables_count` must be an integer (1 or more)"),
    (_set("deliverables_count", "two"), "`deliverables_count` must be an integer (1 or more)"),
    (_set("checks", "all pass"), "`checks` must map each check name"),
    (_set_nested("checks", "ab_agree", "ok"), "`checks.ab_agree` must be pass | fail | n/a"),
    (_set_nested("checks", "ab_agree", True), "`checks.ab_agree` must be pass | fail | n/a"),
    (_set_nested("checks", "extra", "pass"), "`checks` has unknown `extra`"),
    (_set("checks", dict.fromkeys(schema.CHECK_KEYS[1:], "n/a")), "`checks` is missing `ab_agree`"),
    (_set("triage_rounds", -1), "`triage_rounds` must be an integer (0 or more)"),
    (_set("triage_rounds", None), "`triage_rounds` must be an integer (0 or more)"),
    (_set("verify_script", None), "`verify_script` must be a string"),
    (_delete("status"), "frontmatter is missing `status`"),
    (_set("stauts", "drafted"), "frontmatter has unknown `stauts`"),
]


@pytest.mark.parametrize(("mutate", "expected"), ANSWER_CASES)
def test_invalid_answer_meta_rejected(mutate, expected):
    meta = copy.deepcopy(VALID_ANSWER)
    mutate(meta)
    issues = schema.check_answer_meta(meta, "q1/medium/03.md", TIERS)
    errors = _errors(issues)
    assert len(errors) == 1, [str(e) for e in issues]
    assert expected in errors[0].message
    assert str(errors[0]).startswith("ERROR q1/medium/03.md: ")


def _verified_entry(**checks):
    answer, _ = q1.read_entry(FIXTURE_ANSWERS / "valid_verified.md", "a.md")
    answer.meta["checks"].update(checks)
    return answer


FIXTURE_ANSWERS = Path(__file__).parent / "fixtures" / "answers"


@pytest.mark.parametrize("key", schema.REQUIRED_FOR_VERIFIED)
def test_verified_requires_each_required_check_to_pass(key):
    entry = _verified_entry(**{key: "n/a"})
    errors = _errors(schema.check_answer(entry, "a.md", TIERS, 40, ("easy", 1)))
    assert len(errors) == 1, [str(e) for e in errors]
    assert f"`{key}` must be `pass`" in errors[0].message


@pytest.mark.parametrize("key", schema.CHECK_KEYS)
def test_verified_rejects_any_failed_check(key):
    entry = _verified_entry(**{key: "fail"})
    errors = _errors(schema.check_answer(entry, "a.md", TIERS, 40, ("easy", 1)))
    assert any(f"`{key}` failed in `checks`" in e.message for e in errors), [str(e) for e in errors]


def test_drafted_may_have_failed_checks_and_no_script():
    entry = _verified_entry(ab_agree="fail")
    entry.meta["status"] = "flagged"
    entry.meta["verify_script"] = ""
    assert _errors(schema.check_answer(entry, "a.md", TIERS, 40, ("easy", 1))) == []


PROBLEM_CASES = [
    (_set("transcription_status", "done"), "`transcription_status` must be one of"),
    (_set("has_figure", "no"), "`has_figure` must be true or false"),
    (_set("computational", 1), "`computational` must be true or false"),
    (_set("source_page", 0), "`source_page` must be a page number"),
    (_set("source_page", "3"), "`source_page` must be a page number"),
    (_set("figure_notes", None), "`figure_notes` must be a string"),
    (_set("tier", "Hard"), "`tier` must be one of"),
    (_set("number", 73), "out of range for tier hard (1-72)"),
    (_delete("has_figure"), "frontmatter is missing `has_figure`"),
    (_set("id", "1.72.hard"), "frontmatter has unknown `id`"),
]


@pytest.mark.parametrize(("mutate", "expected"), PROBLEM_CASES)
def test_invalid_problem_meta_rejected(mutate, expected):
    meta = copy.deepcopy(VALID_PROBLEM)
    mutate(meta)
    errors = _errors(schema.check_problem_meta(meta, "problems/hard/72.md", TIERS))
    assert len(errors) == 1, [str(e) for e in errors]
    assert expected in errors[0].message


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("no frontmatter here\n", "must start with a `---` line"),
        ("---\ntier: easy\n", "not closed"),
        ("---\ntier: [easy\n---\n", "not valid YAML"),
        ("---\n- a\n- b\n---\n", "must be a YAML mapping"),
    ],
)
def test_unparseable_entries_rejected(text, expected):
    with pytest.raises(schema.EntryParseError, match=expected.replace("`", ".")):
        schema.parse_entry(text)


def test_math_only_bullet_is_not_a_setext_underline():
    from tools.schema import check_final_answer

    bullets = "Gains:\n- $K_p = 9$\n- $K_d = 3$"
    assert not [i for i in check_final_answer(bullets, 1, "x") if "heading" in i.message]
    underline = "Answer\n---"
    assert [i for i in check_final_answer(underline, 1, "x") if "heading" in i.message]
