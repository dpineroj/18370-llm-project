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

from tools import q1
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
def validate(ctx: typer.Context) -> None:
    """Check every problem and answer file; exit 1 if there is any error.

    Errors: schema violations; missing or extra files; tier, number or id that
    do not match the file's location; verified answers with an empty Final
    Answer, without agrees: true, or without a verification method; Final
    Answer formatting (unbalanced $ or $$, $$ not alone on its line, images,
    links, URLs, headings). Warnings are reported but do not fail.
    """
    paths, cfg = setup(ctx)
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


if __name__ == "__main__":
    app(prog_name="python -m tools")
