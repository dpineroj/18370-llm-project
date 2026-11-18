"""Content binding and bounded verifier execution. Never promotes an answer."""

from __future__ import annotations

import ast
import hashlib
import os
import re
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass
from pathlib import Path

from tools import schema
from tools.paths import RepoPaths

HASH_KEYS = ("problem", "final_answer", "verify_script")


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def script_path(paths: RepoPaths, script: str) -> Path:
    path = (paths.root / script).resolve()
    if not path.is_relative_to(paths.verify_dir.resolve()) or path.suffix != ".py":
        raise ValueError("verify_script must be a Python file inside verify/")
    return path


def hashes(paths: RepoPaths, tier: str, number: int, entry: schema.Entry) -> dict[str, str]:
    sections, issues = schema.answer_sections(entry, "answer")
    if sections is None or any(i.is_error for i in issues):
        raise ValueError("cannot hash invalid answer sections")
    return {
        "problem": digest(paths.problem_file(tier, number).read_bytes()),
        "final_answer": digest(sections["Final Answer"].text.encode("utf-8")),
        "verify_script": digest(script_path(paths, entry.meta["verify_script"]).read_bytes()),
    }


def lint_script(path: Path) -> list[str]:
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    except (OSError, UnicodeError, SyntaxError) as exc:
        return [f"cannot parse verifier: {exc}"]
    calls = [
        n
        for n in ast.walk(tree)
        if isinstance(n, ast.Call)
        and (
            isinstance(n.func, ast.Attribute)
            and n.func.attr == "check"
            or isinstance(n.func, ast.Name)
            and n.func.id == "check"
        )
    ]
    errors = []
    if not calls:
        errors.append("verifier has zero check(...) calls")
    for call in calls:
        condition = (
            call.args[1]
            if len(call.args) > 1
            else next((kw.value for kw in call.keywords if kw.arg == "ok"), None)
        )
        if isinstance(condition, ast.Constant) and condition.value is True:
            errors.append(f"verifier line {call.lineno}: literal True check is not evidence")
    return errors


@dataclass(frozen=True)
class RunResult:
    script: str
    passed: bool
    output: str


def _run_one(job: tuple[str, str, float]) -> RunResult:
    root, script, timeout = job
    # Match the decoder below, including on Windows with a legacy console code
    # page or an inherited PYTHONIOENCODING override. Verifiers print math symbols.
    env = dict(
        os.environ,
        OPENBLAS_NUM_THREADS="1",
        OMP_NUM_THREADS="1",
        MKL_NUM_THREADS="1",
        PYTHONIOENCODING="utf-8",
    )
    try:
        result = subprocess.run(
            [sys.executable, script],
            cwd=root,
            env=env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
        )
    except subprocess.TimeoutExpired:
        return RunResult(script, False, f"timed out after {timeout:g} seconds")
    except OSError as exc:
        return RunResult(script, False, str(exc))
    output = result.stdout + result.stderr
    summary = re.search(r": PASS \(all ([1-9][0-9]*) checks passed\)", result.stdout)
    passed = result.returncode == 0 and summary is not None and not re.search(
        r"^FAIL\b", output, re.MULTILINE
    )
    if result.returncode == 0 and summary is None:
        output += "\nMissing nonempty Checks.finish() PASS summary.\n"
    return RunResult(script, passed, output)


def run_scripts(
    paths: RepoPaths, scripts: list[str], *, timeout: float = 60, workers: int = 4
) -> list[RunResult]:
    """Each subprocess gets its own timeout; queue time does not consume it."""
    jobs = [(str(paths.root), str(script_path(paths, s)), timeout) for s in sorted(set(scripts))]
    if not jobs:
        return []
    with ProcessPoolExecutor(max_workers=min(workers, len(jobs))) as pool:
        return list(pool.map(_run_one, jobs))


def audit(
    paths: RepoPaths, problems: dict, answers: dict, reference_hashes: dict[str, str]
) -> list[schema.Issue]:
    issues = []
    actual = {
        p.relative_to(paths.root).as_posix(): digest(p.read_bytes())
        for p in paths.reference_dir.rglob("*")
        if p.is_file()
    }
    for name in sorted(actual.keys() | reference_hashes.keys()):
        if actual.get(name) != reference_hashes.get(name):
            issues.append(
                schema.error(name, "reference digest mismatch (missing, added or changed file)")
            )
    for (tier, number), entry in answers.items():
        rel = paths.rel(paths.answer_file(tier, number))
        script = entry.meta.get("verify_script")
        if isinstance(script, str) and script.strip():
            try:
                path = script_path(paths, script)
                issues.extend(schema.error(rel, msg) for msg in lint_script(path))
            except ValueError as exc:
                issues.append(schema.error(rel, str(exc)))
        if entry.meta.get("status") != "verified":
            continue
        problem = problems.get((tier, number))
        if problem is None or problem.meta.get("transcription_status") != "double_checked":
            issues.append(
                schema.error(rel, "verified answer requires double_checked transcription")
            )
        try:
            expected = hashes(paths, tier, number, entry)
        except (OSError, ValueError, KeyError, TypeError) as exc:
            issues.append(schema.error(rel, f"cannot bind evidence: {exc}"))
            continue
        if entry.meta.get("evidence_hashes") != expected:
            issues.append(
                schema.error(
                    rel, "stale or missing evidence_hashes; reverify exact current content"
                )
            )
    return issues
