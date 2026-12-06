from decimal import Decimal

import pytest

from harness.banks import load_q2, load_riddles
from harness.config import load_config
from harness.text import contains_quote, extract_json, missing_givens, numbers, render


def test_render_requires_every_placeholder_and_value():
    assert render("a {{x}} b {{y}}", x=1, y="$2$") == "a 1 b $2$"
    with pytest.raises(KeyError):
        render("a {{x}} {{y}}", x=1)
    with pytest.raises(KeyError):
        render("a {{x}}", x=1, z=2)


def test_render_does_not_reinterpret_values():
    # values containing braces or placeholders are inserted literally
    assert render("{{q}}", q="\\frac{1}{s+2} {{x}}") == "\\frac{1}{s+2} {{x}}"


@pytest.mark.parametrize("text", [
    '{"a": 1}',
    'Sure. ```json\n{"a": 1}\n```',
    'prefix {"a": 1} suffix {"b": 2}',
    '{"a": 1, "s": "brace } inside"}',
])
def test_extract_json(text):
    assert extract_json(text)["a"] == 1


def test_extract_json_rejects_text_without_object():
    with pytest.raises(ValueError):
        extract_json("no json here {unbalanced")


def test_numbers_normalize_and_skip_subscripts():
    vals = numbers(r"$G(s)=\frac{26}{s+1}$, gain 0.50, x_1 and \omega_2, 1e-3, s^2+2s")
    assert {Decimal("26"), Decimal("1"), Decimal("0.5"), Decimal("0.001"),
            Decimal("2")} <= vals
    assert Decimal("0.50") in vals  # same value as 0.5


def test_missing_givens_detects_changed_value():
    base = r"Plant $P(s)=26/(s+1)$ with unity feedback; gain 0.5."
    assert missing_givens(base, r"Riddle text 7. $P(s)=\frac{26}{s+1}$, gain 0.50.") == []
    assert missing_givens(base, r"$P(s)=27/(s+1)$, gain 0.5") == ["26"]


def test_contains_quote_ignores_whitespace_and_case():
    q = "The loop is   stable.\nFind K."
    assert contains_quote(q, "the loop is stable.")
    assert not contains_quote(q, "the loop is unstable")
    assert not contains_quote(q, "   ")


def test_real_q2_bank_loads_accepted_records_with_answers():
    cfg = load_config()
    q2 = load_q2(cfg.path("q2_items"))
    assert len(q2) > 500
    item = next(iter(q2.values()))
    assert item.question and item.answer and item.draft.startswith("d")


def test_placeholder_riddles_are_complete_and_marked():
    riddles = load_riddles(load_config().path("riddles"))
    assert len(riddles) >= 8
    assert all(r.placeholder for r in riddles.values())


def test_riddle_bank_rejects_missing_fields(tmp_path):
    p = tmp_path / "r.yaml"
    p.write_text("riddles:\n  - id: X1\n    name: n\n", encoding="utf-8")
    with pytest.raises(ValueError, match="missing"):
        load_riddles(p)


def test_hint_phrases():
    from harness.text import hint_phrases
    assert hint_phrases("The sensor reports $2y$. Find N.") == []
    assert hint_phrases("A familiar shortcut sets N=2, but it does not apply.") == [
        "shortcut", "does not apply"]
    assert hint_phrases("Unlike the classic case, beware of the trap.") != []


def test_memorized_bank_loads():
    from harness.banks import load_riddles
    from harness.config import HARNESS_DIR
    bank = load_riddles(HARNESS_DIR / "riddles" / "memorized.yaml")
    assert len(bank) == 22 and not any(r.placeholder for r in bank.values())
