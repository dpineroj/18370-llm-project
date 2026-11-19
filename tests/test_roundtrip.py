"""LaTeX (backslashes, $, $$) survives load -> save -> build byte for byte."""

from __future__ import annotations

import shutil

from test_validate import _with_script

from tools import q1, schema


def _final_answer_bytes(raw: bytes) -> bytes:
    start = raw.index(b"## Final Answer\n\n") + len(b"## Final Answer\n\n")
    end = raw.index(b"\n\n## Working")
    return raw[start:end]


def test_fixture_load_save_is_byte_identical(tmp_path, fixtures):
    for name in (
        "answers/latex_roundtrip.md",
        "answers/valid_verified.md",
        "problems/valid_transcribed.md",
    ):
        source = fixtures / name
        entry, issues = q1.read_entry(source, name)
        assert issues == []
        target = tmp_path / source.name
        q1.write_entry(target, entry)
        assert target.read_bytes() == source.read_bytes(), name


def test_latex_values_are_exact_after_load(fixtures):
    entry, _ = q1.read_entry(fixtures / "answers/latex_roundtrip.md", "x")
    assert entry.meta["notes"].startswith("Backslashes in YAML: \\zeta, \\omega_n, \\frac{1}{s+1}")
    assert "\\\\ and \\$." in entry.meta["notes"]
    assert entry.meta["verification"]["method"].startswith("Synthetic fixture: checks \\frac, \\\\")
    final = schema.final_answer(entry)
    assert "T(s) = \\frac{\\omega_n^2}{s^2 + 2\\zeta\\omega_n s + \\omega_n^2}" in final
    assert "\\begin{bmatrix} 0 & 1 \\\\ -\\omega_n^2" in final
    assert "ζ = ½" in final


def test_load_save_build_is_byte_identical(initialized, cfg, fixtures):
    source = fixtures / "answers/latex_roundtrip.md"
    target = initialized.answer_file("easy", 1)
    shutil.copyfile(source, target)
    script = initialized.verify_script("easy", 1)
    script.parent.mkdir(parents=True, exist_ok=True)
    script.write_text("x = 1\nprint('PASS: fixture', x)\n")

    entry, _ = q1.read_entry(target, "x")  # load
    q1.write_entry(target, entry)  # save
    assert target.read_bytes() == source.read_bytes()

    _with_script(initialized)
    output = q1.build_q1(initialized, cfg).output.read_bytes()  # build
    final = _final_answer_bytes(source.read_bytes())
    assert b"### 1.1.easy\n\n**Answer:**\n" + final + b"\n" in output
    assert output.endswith(final + b"\n")


def test_programmatic_round_trip_of_awkward_strings():
    meta = {
        "tier": "medium",
        "number": 12,
        "source_page": 7,
        "has_figure": True,
        "figure_notes": "Two loops:\n  inner $G_1 = \\frac{1}{s}$\n  outer $H(s) = K\\,e^{-sT}$\n",
        "computational": False,
        "transcription_status": "transcribed",
    }
    for tricky in [
        "\\",
        "\\\\",
        "$$",
        "'",
        '"',
        "a: b",
        "# not a comment",
        "null",
        "1.5",
        "true",
        "- dash",
        "trailing \\",
        "  leading spaces",
        "tab\there",
    ]:
        meta["figure_notes"] = tricky
        text = schema.serialize_entry(meta, "Body with $x$ and \\$.")
        parsed = schema.parse_entry(text)
        assert parsed.meta == meta, tricky
        assert parsed.body == "Body with $x$ and \\$."
        assert schema.serialize_entry(parsed.meta, parsed.body) == text
