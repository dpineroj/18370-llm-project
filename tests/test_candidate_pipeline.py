"""Single-shot delivery, grade isolation, and section-specific export regressions."""

import json
import shutil
from unittest.mock import Mock

import pytest

from tools import api_runner, gen, q2, submission
from tools.paths import DEFAULT_ROOT, RepoPaths
from tools.q1 import write_entry


@pytest.fixture
def proxy(tmp_path, monkeypatch):
    paths = RepoPaths(tmp_path, "q3")
    (tmp_path / "config").mkdir()
    shutil.copy(DEFAULT_ROOT / "config/q3.yaml", tmp_path / "config/q3.yaml")
    path, _ = q2.new_record(paths)
    rec = q2._load(paths, path.stem)
    q2._set_section(rec, "Question", "Is the system stable? Answer true or false.")
    q2._set_section(rec, "Reference Answer", "false")
    write_entry(path, rec.entry)
    monkeypatch.setenv("OPENAI_API_KEY", "test-only")
    return paths


def reply(reason="stop"):
    return {
        "model": "gpt-6.2-sol",
        "choices": [{"finish_reason": reason, "message": {"content": "true"}}],
    }


def test_proxy_retry_capture_and_export(proxy, monkeypatch):
    post = Mock(side_effect=[TimeoutError("no response"), reply()])
    monkeypatch.setattr(api_runner, "post", post)
    with pytest.raises(ValueError, match="transport"):
        api_runner.run(proxy, "d001")
    api_runner.run(proxy, "d001")
    api_runner.run(proxy, "d001")
    assert post.call_count == 2
    assert post.call_args_list[0] == post.call_args_list[1]
    event = json.loads((proxy.root / "logs/api_calls.jsonl").read_bytes())
    assert event["request"]["reasoning_effort"] == "medium"
    assert "temperature" not in event["request"]
    assert event["transport_errors"][0]["type"] == "TimeoutError"
    rec = q2._load(proxy, "d001")
    assert rec.meta["status"] == "answered"
    assert rec.meta["solved_by"][0]["effort"] == "medium"
    assert rec.text("Model Answer") == "true"
    rec.meta.update(submission_id="Q3-001", topic="Stability")
    assert submission.read_fields(q2.render_section([rec], "q3"), 3)[0][2] == "false"


def test_alias_resolved_to_dated_snapshot_is_recorded(proxy, monkeypatch):
    dated = reply()
    dated["model"] = "gpt-6.2-sol-2026-09-30"
    monkeypatch.setattr(api_runner, "post", Mock(return_value=dated))
    api_runner.run(proxy, "d001")
    rec = q2._load(proxy, "d001")
    assert rec.meta["status"] == "answered"
    assert rec.meta["single_shot"]["version"] == "gpt-6.2-sol-2026-09-30"


@pytest.mark.parametrize("returned", ["gpt-6.2-sol-mini", "gpt-4.1-2025-04-14", None])
def test_other_served_model_is_refused(proxy, monkeypatch, returned):
    other = reply()
    other["model"] = returned
    monkeypatch.setattr(api_runner, "post", Mock(return_value=other))
    with pytest.raises(ValueError, match="mismatch"):
        api_runner.run(proxy, "d001")
    assert q2._load(proxy, "d001").meta["status"] == "sent"


def test_retry_budget(proxy, monkeypatch):
    post = Mock(side_effect=TimeoutError())
    monkeypatch.setattr(api_runner, "post", post)
    for _ in range(3):
        with pytest.raises(ValueError):
            api_runner.run(proxy, "d001")
    assert post.call_count == 2
    assert q2._load(proxy, "d001").meta["status"] == "sent"


def test_truncation_rejected_with_receipt(proxy, monkeypatch):
    post = Mock(return_value=reply("length"))
    monkeypatch.setattr(api_runner, "post", post)
    with pytest.raises(ValueError, match="length"):
        api_runner.run(proxy, "d001")
    rec = q2._load(proxy, "d001")
    assert rec.meta["status"] == "rejected"
    assert "finish_reason=length" in rec.meta["notes"]
    assert q2.raw_file(proxy, "d001").read_bytes() == b"true"
    api_runner.run(proxy, "d001")
    post.assert_called_once()


def test_exact_grade_preserves_reviews_and_checks(proxy, monkeypatch):
    rec = q2._load(proxy, "d001")
    rec.meta.update(generator={"name": "test.example"}, evidence={"generator": "abc"})
    rec.meta["labels"]["B"] = "B3"
    q2._set_section(rec, "Model Answer", "false")
    monkeypatch.setattr(gen, "hashes", lambda *_: rec.meta["evidence"])
    old = rec.meta["wellformed"].copy()
    gen.grade(RepoPaths(proxy.root), rec)
    assert rec.meta["grade"]["correct"] is True
    assert rec.meta["wellformed"] == old
    q2._set_section(rec, "Model Answer", "true, probably false")
    with pytest.raises(q2.ActionError, match="human review"):
        gen.grade(RepoPaths(proxy.root), rec)


def test_proxy_model_floor(proxy):
    cfg = proxy.root / "config/q3.yaml"
    cfg.write_text(
        cfg.read_text("utf-8").replace("gpt-6.2-sol", "gpt-4.1-2025-04-14"),
        encoding="utf-8",
        newline="\n",
    )
    with pytest.raises(ValueError, match="Sol-class"):
        api_runner.model_id(proxy)


def test_baseline_versions_include_configured_extras(proxy):
    cfg = proxy.root / "config/q3.yaml"
    assert api_runner.baseline_versions(proxy) >= {"gpt-6.2-sol", "claude-sonnet-5-5"}
    text = cfg.read_text("utf-8")
    start = text.index("baseline_versions:")
    cfg.write_text(text[:start] + "baseline_versions: claude-sonnet-5-5\n", "utf-8", newline="\n")
    with pytest.raises(ValueError, match="list of model version strings"):
        api_runner.baseline_versions(proxy)
    cfg.write_text(text[:start], "utf-8", newline="\n")
    assert api_runner.baseline_versions(proxy) == {"gpt-6.2-sol"}


@pytest.mark.parametrize(
    ("section", "generator"), [("q2", "feedback.static_gain"), ("q3", "sampling.blind_horizon")]
)
def test_certified_lifecycle_in_isolation(tmp_path, section, generator):
    from typer.testing import CliRunner

    from tools.__main__ import app

    paths = RepoPaths(tmp_path, section)
    for folder in ("tools", "generators", "verify/_lib"):
        shutil.copytree(
            DEFAULT_ROOT / folder, tmp_path / folder, ignore=shutil.ignore_patterns("__pycache__")
        )
    shutil.copy(DEFAULT_ROOT / "verify/_check.py", tmp_path / "verify/_check.py")
    (tmp_path / "config").mkdir()
    shutil.copy(DEFAULT_ROOT / f"config/{section}.yaml", tmp_path / f"config/{section}.yaml")
    runner = CliRunner()

    def invoke(*args):
        result = runner.invoke(app, ["--root", str(tmp_path), *args])
        assert result.exit_code == 0, (result.output, result.exception)

    invoke("gen", "emit", generator)
    invoke(section, "validate", "--run-verify", "--bind-evidence")
    with pytest.raises(ValueError, match="already emitted"):
        gen.emit(paths, generator, 42)
    rec = q2._load(paths, "d001")
    answer = rec.text("Reference Answer")
    reply_file = tmp_path / "fixture.txt"
    reply_file.write_text(
        answer if section == "q2" else str(answer != "true").lower(), "utf-8", newline="\n"
    )
    invoke(section, "send", "d001")
    invoke(
        section,
        "record",
        "d001",
        "--model",
        "fixture",
        "--version",
        api_runner.model_id(paths),
        "--date",
        "2026-11-24",
        "--response",
        str(reply_file),
    )
    with pytest.raises(q2.ActionError, match="well-formedness"):
        q2.accept(paths, "d001", auto_grade=section == "q2")
    rec = q2._load(paths, "d001")
    rec.meta["reviews"] = {"red_team": "fixture review", "blind_second_model": "fixture solve"}
    rec.meta["wellformed"] = dict.fromkeys(q2.WELLFORMED_KEYS, "pass")
    if section == "q3":
        rec.meta["grade"].update(correct=False, method="fixture comparison")
    write_entry(rec.path, rec.entry)
    invoke(section, "accept", "d001", *(["--auto-grade"] if section == "q2" else []))
    invoke(section, "build")
    body = q2.q2_section_file(paths).read_text("utf-8")
    assert submission.read_fields(body, int(section[1]))[0][2] == answer
    script = gen.source(paths, generator)
    with script.open("a", encoding="utf-8", newline="\n") as out:
        out.write("# fixture source mutation\n")
    assert any("stale" in issue.message for issue in q2.scan(paths).errors)


@pytest.mark.parametrize(
    "name",
    ["transfer.interstage_map", "response.post_impulse_waveform", "frequency.delay_residue_set"],
)
def test_direct_answer_rejects_incomplete_reconstruction(name):
    import sympy as sp

    paths = RepoPaths(DEFAULT_ROOT, "q3")
    module = gen.load(paths, name)
    _, answer = gen.evaluate(paths, name, module, 0)
    if name == "frequency.delay_residue_set":
        assert answer == r"$\{1, 5, 7, 11\}$"
        module.solve_numeric = lambda n: sp.FiniteSet(1, 5)
    else:
        # This perturbation preserves the DC value or the waveform at t=0,
        # but the full expression must disagree.
        correct = module.solve_numeric

        def altered(n):
            expr = correct(n)
            return expr + next(iter(expr.free_symbols))

        module.solve_numeric = altered
    with pytest.raises(ValueError, match="disagree"):
        gen.evaluate(paths, name, module, 0)


def test_q3_expression_requires_b2():
    paths = RepoPaths(DEFAULT_ROOT, "q3")
    module = gen.load(paths, "transfer.interstage_map")
    module.META = {**module.META, "axis_b": "B4"}
    with pytest.raises(ValueError, match="discrete answer"):
        gen.evaluate(paths, "transfer.interstage_map", module, 0)


def test_integer_set_rejects_nonintegers():
    import sympy as sp

    paths = RepoPaths(DEFAULT_ROOT, "q3")
    module = gen.load(paths, "frequency.delay_residue_set")
    module.solve_symbolic = module.solve_numeric = lambda n: sp.FiniteSet(1, sp.Rational(1, 2))
    with pytest.raises(ValueError, match="nonintegers"):
        gen.evaluate(paths, "frequency.delay_residue_set", module, 0)


def test_reuse_baseline_solved_q3_as_q2(tmp_path):
    from typer.testing import CliRunner

    from tools.__main__ import app

    for folder in ("tools", "generators", "verify/_lib"):
        shutil.copytree(
            DEFAULT_ROOT / folder, tmp_path / folder, ignore=shutil.ignore_patterns("__pycache__")
        )
    shutil.copy(DEFAULT_ROOT / "verify/_check.py", tmp_path / "verify/_check.py")
    (tmp_path / "config").mkdir()
    for section in ("q2", "q3"):
        shutil.copy(DEFAULT_ROOT / f"config/{section}.yaml", tmp_path / f"config/{section}.yaml")
    runner = CliRunner()

    def invoke(*args, ok=True):
        result = runner.invoke(app, ["--root", str(tmp_path), *args])
        assert (result.exit_code == 0) == ok, (result.output, result.exception)
        return result.output

    name = "sampling.blind_horizon"
    invoke("gen", "emit", name)
    q3 = RepoPaths(tmp_path, "q3")
    # Not yet answered or rejected: reuse is refused.
    assert "baseline answered correctly" in invoke("gen", "reuse", name, ok=False)
    rec = q2._load(q3, "d001")
    rec.meta["status"] = "rejected"
    rec.meta["grade"].update(correct=True, method="fixture", graded_by="fixture")
    rec.meta["reviews"] = {"red_team": "fixture review", "blind_second_model": "fixture solve"}
    rec.meta["wellformed"] = dict.fromkeys(q2.WELLFORMED_KEYS, "pass")
    write_entry(rec.path, rec.entry)

    invoke("gen", "reuse", name)
    copy = q2._load(RepoPaths(tmp_path, "q2"), "d001")
    assert copy.text("Question") == rec.text("Question")
    assert copy.text("Reference Answer") == rec.text("Reference Answer")
    assert copy.meta["generator"]["reused_from"] == "q3/d001"
    assert copy.meta["reviews"] == rec.meta["reviews"]
    assert copy.meta["wellformed"] == rec.meta["wellformed"]
    assert copy.meta["status"] == "draft" and copy.meta["solved_by"] == []
    invoke("q2", "validate", "--run-verify", "--bind-evidence")
    assert "already emitted" in invoke("gen", "reuse", name, ok=False)
    # A Q3 generator replayed in Q2 without the reuse marker must not verify.
    assert not gen.replay(RepoPaths(tmp_path, "q2"), "d001", "feedback.static_gain", 0)


def test_reuse_refuses_q2_generator():
    with pytest.raises(ValueError, match="only Q3"):
        gen.reuse(RepoPaths(DEFAULT_ROOT, "q2"), "feedback.static_gain")


def test_rounded_decimal_answers():
    import math

    assert gen.rounded(math.pi, math.pi, 4, 0) == "3.142"
    assert gen.rounded(0.5, 0.5, 3, 0) == "0.500"
    assert gen.rounded(12.0, 12.0, 4, 0) == "12.00"
    with pytest.raises(ValueError, match="disagree"):
        gen.rounded(1.2341, 1.2342, 4, 0)
    with pytest.raises(ValueError, match="rounding boundary"):
        gen.rounded(1.23449, 1.23449, 4, 0)
    with pytest.raises(ValueError, match="exponent"):
        gen.rounded(1.2e-7, 1.2e-7, 2, 0)


def test_tuple_components():
    import sympy as sp

    assert gen.exact_component(sp.Rational(3, 2), 1.5, 0) == r"\frac{3}{2}"
    assert gen.exact_component(sp.sqrt(2), 2**0.5, 0) == r"\sqrt{2}"
    with pytest.raises(ValueError, match="disagrees"):
        gen.exact_component(True, False, 0)
    with pytest.raises(ValueError, match="disagree"):
        gen.exact_component(sp.Integer(3), 3.1, 0)
    with pytest.raises(ValueError, match="exact real"):
        gen.exact_component(sp.Symbol("s"), 0.0, 0)


def test_reemit_after_rejection_is_recorded(tmp_path):
    from typer.testing import CliRunner

    from tools.__main__ import app

    for folder in ("tools", "generators", "verify/_lib"):
        shutil.copytree(
            DEFAULT_ROOT / folder, tmp_path / folder, ignore=shutil.ignore_patterns("__pycache__")
        )
    shutil.copy(DEFAULT_ROOT / "verify/_check.py", tmp_path / "verify/_check.py")
    (tmp_path / "config").mkdir()
    shutil.copy(DEFAULT_ROOT / "config/q3.yaml", tmp_path / "config/q3.yaml")
    runner = CliRunner()

    def invoke(*args, ok=True):
        result = runner.invoke(app, ["--root", str(tmp_path), *args])
        assert (result.exit_code == 0) == ok, (result.output, result.exception)
        return result.output

    paths = RepoPaths(tmp_path, "q3")
    name = "sampling.blind_horizon"
    invoke("gen", "emit", name)
    assert "already emitted" in invoke("gen", "emit", name, "--seed", "7", ok=False)
    # The first record is still open, so a re-emit is refused.
    assert "rejected" in invoke("gen", "emit", name, "--seed", "7", "--reemit", ok=False)
    rec = q2._load(paths, "d001")
    rec.meta["status"] = "rejected"
    write_entry(rec.path, rec.entry)
    assert "seed not used" in invoke("gen", "emit", name, "--seed", "0", "--reemit", ok=False)
    invoke("gen", "emit", name, "--seed", "7", "--reemit")
    new = q2._load(paths, "d002")
    assert new.meta["generator"] == {"name": name, "seed": 7, "reemit_of": ["d001"]}
    assert "d001" in new.meta["notes"]
    invoke("q3", "validate", "--run-verify")
    # A second open record from the same generator is caught by validation.
    rec.meta["status"] = "draft"
    write_entry(rec.path, rec.entry)
    assert "more than one item per generator" in invoke("q3", "validate", ok=False)
