"""Content binding and bounded verifier execution. Never promotes an answer."""

from __future__ import annotations

import ast
import builtins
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
_BUILTIN_NAMES = set(dir(builtins))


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


def lint_script(path: Path, *, prompt: str | None = None) -> list[str]:
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    except (OSError, UnicodeError, SyntaxError) as exc:
        return [f"cannot parse verifier: {exc}"]
    if prompt is not None:
        visitor = _NameBindings()
        visitor.visit(tree)
        return visitor.generator_errors(tree, prompt)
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
    assigned = _assigned_names_by_line(tree)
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
        elif isinstance(condition, ast.Constant) and condition.value is False:
            continue
        elif condition is not None and not _uses_computed_name(condition, assigned, call.lineno):
            errors.append(
                f"verifier line {call.lineno}: check condition uses no computed variable"
            )
    return errors


class _NameBindings(ast.NodeVisitor):
    def __init__(self) -> None:
        self.assigned: dict[str, int] = {}
        self.imported: set[str] = set()

    def bind(self, name: str, line: int) -> None:
        if name not in self.imported:
            self.assigned[name] = min(line, self.assigned.get(name, line))

    def generator_errors(self, tree: ast.Module, prompt: str) -> list[str]:
        errors = []
        declarations = [n.value for n in tree.body if isinstance(n, ast.Assign)
                        and any(isinstance(t, ast.Name) and t.id == "CONVENTIONS"
                                for t in n.targets)]
        if len(declarations) != 1 or not isinstance(declarations[0], ast.Dict):
            errors.append("declare a literal CONVENTIONS dictionary")
        else:
            for key in declarations[0].keys:
                if (not isinstance(key, ast.Constant) or not isinstance(key.value, str)
                        or not key.value or key.value not in prompt):
                    errors.append("each CONVENTIONS key must appear explicitly in the prompt")
        solves = [n for n in tree.body if isinstance(n, ast.FunctionDef)
                  and n.name == "solve_numeric"]
        if not any(isinstance(n, ast.ImportFrom) and n.module
                   and n.module.startswith("verify._lib.") for f in solves for n in ast.walk(f)):
            errors.append("solve_numeric must import its shared numerical helper from verify._lib")
        if "config/conventions.md" not in (ast.get_docstring(tree) or ""):
            errors.append("reference config/conventions.md in the generator docstring")
        return errors

    def bind_target(self, target: ast.AST, line: int) -> None:
        for node in ast.walk(target):
            if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store):
                self.bind(node.id, line)

    def visit_Import(self, node: ast.Import) -> None:
        for alias in node.names:
            self.imported.add(alias.asname or alias.name.split(".")[0])

    def visit_ImportFrom(self, node: ast.ImportFrom) -> None:
        for alias in node.names:
            self.imported.add(alias.asname or alias.name)

    def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
        self.bind(node.name, node.lineno)
        for arg in [*node.args.posonlyargs, *node.args.args, *node.args.kwonlyargs]:
            self.bind(arg.arg, node.lineno)
        if node.args.vararg is not None:
            self.bind(node.args.vararg.arg, node.lineno)
        if node.args.kwarg is not None:
            self.bind(node.args.kwarg.arg, node.lineno)
        self.generic_visit(node)

    def visit_AsyncFunctionDef(self, node: ast.AsyncFunctionDef) -> None:
        self.visit_FunctionDef(node)

    def visit_ClassDef(self, node: ast.ClassDef) -> None:
        self.bind(node.name, node.lineno)
        self.generic_visit(node)

    def visit_Assign(self, node: ast.Assign) -> None:
        for target in node.targets:
            self.bind_target(target, node.lineno)
        self.generic_visit(node)

    def visit_AnnAssign(self, node: ast.AnnAssign) -> None:
        self.bind_target(node.target, node.lineno)
        self.generic_visit(node)

    def visit_AugAssign(self, node: ast.AugAssign) -> None:
        self.bind_target(node.target, node.lineno)
        self.generic_visit(node)

    def visit_For(self, node: ast.For) -> None:
        self.bind_target(node.target, node.lineno)
        self.generic_visit(node)

    def visit_AsyncFor(self, node: ast.AsyncFor) -> None:
        self.visit_For(node)

    def visit_With(self, node: ast.With) -> None:
        for item in node.items:
            if item.optional_vars is not None:
                self.bind_target(item.optional_vars, node.lineno)
        self.generic_visit(node)

    def visit_AsyncWith(self, node: ast.AsyncWith) -> None:
        self.visit_With(node)


def _assigned_names_by_line(tree: ast.AST) -> dict[str, int]:
    bindings = _NameBindings()
    bindings.visit(tree)
    return bindings.assigned


def _uses_computed_name(condition: ast.AST, assigned: dict[str, int], line: int) -> bool:
    for node in ast.walk(condition):
        if (
            isinstance(node, ast.Name)
            and isinstance(node.ctx, ast.Load)
            and node.id not in _BUILTIN_NAMES
            and assigned.get(node.id, line + 1) < line
        ):
            return True
    return False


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
    paths: RepoPaths, scripts: list[str], *, timeout: float = 900, workers: int = 4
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
