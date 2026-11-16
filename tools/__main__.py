"""Command line: ``python -m tools <command>``.

Commands: init, rasterize, status, validate, build. Each has --help; every
command that writes files has --dry-run.
"""

from __future__ import annotations

from pathlib import Path
from typing import Annotated, NoReturn

import typer
from rich.console import Console
from rich.text import Text

from tools import evidence, q1, sync
from tools.paths import DEFAULT_ROOT, RepoPaths
from tools.rasterize import MAX_DPI, MIN_DPI, rasterize_pdf

app = typer.Typer(
    help="Tooling for the 18-370 LLM project, Question 1.",
    no_args_is_help=True,
    add_completion=False,
    pretty_exceptions_enable=False,
)
console = Console(highlight=False)

DryRun = Annotated[
    bool,
    typer.Option("--dry-run", help="Show what would be written, without writing anything."),
]


def say(text: str = "", style: str | None = None) -> None:
    """Print plain text (never interpreted as rich markup)."""
    console.print(Text(text, style=style) if style else text, markup=False)


def fail(message: str, code: int = 1) -> NoReturn:
    say(f"ERROR {message}", style="bold red")
    raise typer.Exit(code)


def setup(ctx: typer.Context) -> tuple[RepoPaths, q1.Q1Config]:
    paths: RepoPaths = ctx.obj
    try:
        return paths, q1.load_config(paths)
    except q1.ConfigError as exc:
        fail(str(exc), code=2)


@app.callback()
def main(
    ctx: typer.Context,
    root: Annotated[
        Path | None,
        typer.Option(
            "--root",
            help="Repository root. Default: the repository that contains this package.",
            show_default=False,
        ),
    ] = None,
) -> None:
    """Tooling for the 18-370 LLM project, Question 1.

    Run any command with --help for details.
    """
    ctx.obj = RepoPaths(root.resolve() if root else DEFAULT_ROOT)


@app.command()
def init(ctx: typer.Context, dry_run: DryRun = False) -> None:
    """Create the 147 problem files and 147 answer files from the templates.

    Files are made from problems/_TEMPLATE.md and q1/_TEMPLATE.md with the
    right tier, number and id. Idempotent: an existing file is never
    overwritten or modified, only reported as skipped.
    """
    paths, cfg = setup(ctx)
    try:
        results = q1.init_entries(paths, cfg, dry_run=dry_run)
    except q1.TemplateError as exc:
        fail(str(exc))
    verb = "would create" if dry_run else "created"
    rows = (
        ("problems", paths.problems_dir, results["problems"]),
        ("answers", paths.answers_dir, results["answers"]),
    )
    for label, folder, result in rows:
        say(
            f"{label + ':':<10} {verb} {len(result.created):>3}, "
            f"skipped {len(result.skipped):>3} (already exist)   in {paths.rel(folder)}/"
        )
    if dry_run:
        say("Dry run: nothing was written.")


@app.command()
def rasterize(
    ctx: typer.Context,
    dpi: Annotated[
        int | None,
        typer.Option(
            min=MIN_DPI,
            max=MAX_DPI,
            help="Resolution in dots per inch. Default: rasterize_dpi in config/q1.yaml (200).",
            show_default=False,
        ),
    ] = None,
    force: Annotated[
        bool, typer.Option("--force", help="Re-render pages whose PNG already exists.")
    ] = False,
    dry_run: DryRun = False,
) -> None:
    """Render reference/problems.pdf to problems/_pages/page-NN.png.

    Pages that already have a PNG are skipped unless --force is given.
    """
    paths, cfg = setup(ctx)
    try:
        result = rasterize_pdf(
            paths.problems_pdf,
            paths.pages_dir,
            dpi=dpi or cfg.rasterize_dpi,
            force=force,
            dry_run=dry_run,
        )
    except (FileNotFoundError, ValueError) as exc:
        fail(str(exc))
    verb = "Would render" if dry_run else "Rendered"
    say(
        f"{paths.rel(paths.problems_pdf)}: {result.page_count} pages. "
        f"{verb} {len(result.rendered)} at {dpi or cfg.rasterize_dpi} dpi, "
        f"skipped {len(result.skipped)} (already exist)   in {paths.rel(paths.pages_dir)}/"
    )


@app.command()
def status(ctx: typer.Context) -> None:
    """Show progress: answer statuses, verified count, transcription, flagged list.

    Counts answers by status per tier and overall, compares the verified count
    with the threshold (80) and the total (147), shows transcription progress
    and the has_figure / computational counts, and lists every flagged answer.
    """
    paths, cfg = setup(ctx)
    q1.render_status(q1.status_report(paths, cfg), console)


@app.command()
def validate(ctx: typer.Context, run_verify: bool = False, bind_evidence: bool = False) -> None:
    """Check every problem and answer file; exit 1 if there is any error.

    Errors: schema violations; missing or extra files; tier, number or id that
    do not match the file's location; verified answers with an empty Final
    Answer, without agrees: true, or without a verification method; Final
    Answer formatting (unbalanced $ or $$, $$ not alone on its line, images,
    links, URLs, headings). Warnings are reported but do not fail.
    """
    paths, cfg = setup(ctx)
    scan = q1.scan_tree(paths, cfg)
    if bind_evidence and not run_verify:
        fail("--bind-evidence requires --run-verify")
    if run_verify:
        # Stale hashes may be refreshed only after a successful current-content run.
        blocking = [i for i in scan.errors if "stale or missing evidence_hashes" not in i.message]
        if blocking:
            for issue in blocking:
                say(str(issue), style="red")
            fail("Fix validation errors before executing verifiers.")
        candidates = [(key, e) for key, e in scan.answers.items() if e.meta.get("verify_script")]
        snapshots = {key: evidence.hashes(paths, *key, e) for key, e in candidates}
        results = evidence.run_scripts(paths, [e.meta["verify_script"] for _, e in candidates])
        by_path = {r.script: r for r in results}
        for result in results:
            say(f"{'PASS' if result.passed else 'FAIL'} {result.script}")
            if not result.passed:
                say(result.output)
        if any(not r.passed for r in results):
            fail("Verifier execution failed; no evidence was bound.")
        pending = []
        for key, old_entry in candidates:
            path = paths.answer_file(*key)
            current, issues = q1.read_entry(path, paths.rel(path))
            if current is None or issues or evidence.hashes(paths, *key, current) != snapshots[key]:
                fail(f"Content changed during verification: {paths.rel(path)}; rerun.")
            result = by_path[str(evidence.script_path(paths, old_entry.meta["verify_script"]))]
            if bind_evidence and result.passed:
                current.meta["evidence_hashes"] = snapshots[key]
                pending.append((path, current))
        # Check every snapshot before writing any new binding.
        for path, current in pending:
            q1.write_entry(path, current)
        scan = q1.scan_tree(paths, cfg)
    for issue in scan.issues:
        say(str(issue), style="red" if issue.is_error else "yellow")
    errors, warnings = len(scan.errors), len(scan.warnings)
    summary = (
        f"Checked {len(scan.problems)} problem files and {len(scan.answers)} answer files: "
        f"{errors} error(s), {warnings} warning(s)."
    )
    say(summary, style="bold red" if errors else "bold green")
    raise typer.Exit(1 if errors else 0)


@app.command()
def build(ctx: typer.Context, dry_run: DryRun = False) -> None:
    """Write build/q1_section.md, the Question 1 section of the submission.

    Runs validation first and refuses to build if there is any error. Includes
    only answers whose status is in build_include_statuses (config/q1.yaml;
    default: verified only), ordered easy 1-7, medium 1-68, hard 1-72, each as
    a `### 1.N.<tier>` heading followed by **Answer:** and the Final Answer.
    """
    paths, cfg = setup(ctx)
    try:
        result = q1.build_q1(paths, cfg, dry_run=dry_run)
    except q1.BuildError as exc:
        fail(str(exc))
    section = result.section
    statuses = ", ".join(cfg.build_include_statuses)
    if dry_run:
        say(section.text.rstrip("\n"))
        say()
        say(
            f"Dry run: would write {paths.rel(result.output)} with "
            f"{len(section.included)} answer block(s) (statuses: {statuses})."
        )
    else:
        say(
            f"Wrote {paths.rel(result.output)} with {len(section.included)} answer block(s) "
            f"(statuses: {statuses})."
        )
    if section.skipped_empty:
        say(
            f"Skipped {len(section.skipped_empty)} with an empty Final Answer: "
            + ", ".join(section.skipped_empty),
            style="yellow",
        )


def _sync_output(ctx: typer.Context, name: str, dry_run: bool) -> None:
    paths, cfg = setup(ctx)
    scan = q1.scan_tree(paths, cfg)
    if scan.errors:
        fail("Fix validation errors before generating review/submission metadata.")
    if name == "packet":
        output = paths.root / "cross_model_packet.md"
        text = sync.render_packet(scan, cfg, paths)
    elif name == "sync-progress":
        output = paths.root / "q1_progress.md"
        text = sync.render_progress(
            scan, cfg, output.read_text(encoding="utf-8") if output.exists() else ""
        )
    else:
        output = paths.build_dir / "model_disclosures.md"
        text = sync.render_disclosures(scan, cfg)
    if dry_run:
        say(text)
    else:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_bytes(text.encode("utf-8"))
        say(f"Wrote {paths.rel(output)}")


@app.command()
def packet(ctx: typer.Context, dry_run: DryRun = False) -> None:
    """Generate a blind independent-review packet."""
    _sync_output(ctx, "packet", dry_run)


@app.command()
def sync_progress(ctx: typer.Context, dry_run: DryRun = False) -> None:
    """Refresh generated progress counts, preserving surrounding notes."""
    _sync_output(ctx, "sync-progress", dry_run)


@app.command()
def disclosures(ctx: typer.Context, dry_run: DryRun = False) -> None:
    """Generate recorded model disclosures for included answers."""
    _sync_output(ctx, "disclosures", dry_run)


if __name__ == "__main__":
    app(prog_name="python -m tools")
