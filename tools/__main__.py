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

from tools import api_runner, evidence, gen, q1, q2, q3, submission, sync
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
        for section in ("q2", "q3"):
            for rec in q2.scan(RepoPaths(paths.root, section)).records:
                if rec.meta.get("status") in ("draft", "sent", "answered"):
                    text += f"\n## {section.upper()} {rec.path.stem}\n\n{rec.text('Question')}\n"
    elif name == "sync-progress":
        output = paths.root / "q1_progress.md"
        text = sync.render_progress(
            scan, cfg, output.read_text(encoding="utf-8") if output.exists() else ""
        )
    else:
        output = paths.build_dir / "model_disclosures.md"
        text = submission.disclosures(paths, scan, cfg)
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


# --------------------------------------------------------------------------
# Question 2: python -m tools q2 <command>

q2_app = typer.Typer(
    help="Question 2 (the model as student): records, single-shot capture, diversity, build.",
    no_args_is_help=True,
)
app.add_typer(q2_app, name="q2")
app.add_typer(q2_app, name="q3", help="Question 3 single-shot baseline challenges.")


def _q2_paths(ctx: typer.Context) -> RepoPaths:
    return q3.paths_for_proxy(ctx.obj) if ctx.parent.info_name == "q3" else ctx.obj


def _q2_config(paths: RepoPaths) -> q2.Q2Config:
    try:
        return q2.load_config(paths)
    except q2.ConfigError as exc:
        fail(str(exc), code=2)


@q2_app.command("new")
def q2_new(ctx: typer.Context, dry_run: DryRun = False) -> None:
    """Create the next draft and its verification stub."""
    paths = _q2_paths(ctx)
    path, script = q2.new_record(paths, dry_run=dry_run)
    say(f"{'Would create' if dry_run else 'Created'} {paths.rel(path)} and {paths.rel(script)}")


@q2_app.command("status")
def q2_status(ctx: typer.Context) -> None:
    """Count records by status and compare accepted pairs with the threshold."""
    paths = _q2_paths(ctx)
    cfg = _q2_config(paths)
    result = q2.scan(paths)
    counts: dict[str, int] = {}
    for rec in result.records:
        counts[rec.meta.get("status")] = counts.get(rec.meta.get("status"), 0) + 1
    for status in q2.STATUSES:
        say(f"{status:<9} {counts.get(status, 0):>4}")
    accepted = len(result.accepted())
    say(f"Accepted {accepted} / threshold {cfg.threshold} (target {cfg.target}).")
    if result.errors:
        say(
            f"{len(result.errors)} validation error(s); run `python -m tools q2 validate`.",
            style="red",
        )


@q2_app.command("validate")
def q2_validate(
    ctx: typer.Context,
    bind_evidence: bool = False,
    run_verify: Annotated[
        bool, typer.Option("--run-verify", help="Also run every record's verify script.")
    ] = False,
) -> None:
    """Validate this section and optionally run and bind its verifiers."""
    paths = _q2_paths(ctx)
    result = q2.scan(paths)
    if bind_evidence and not run_verify:
        fail("--bind-evidence requires --run-verify")
    failed = 0
    snapshots = {}
    if bind_evidence:
        for rec in result.records:
            if rec.meta.get("generator"):
                try:
                    snapshots[rec.meta["verify_script"]] = (rec, gen.hashes(paths, rec))
                except (ValueError, OSError, KeyError) as exc:
                    fail(str(exc))
    if run_verify:
        scripts = [
            r.meta["verify_script"]
            for r in result.records
            if r.meta.get("verify_script") and (paths.root / r.meta["verify_script"]).is_file()
        ]
        results = evidence.run_scripts(paths, scripts)
        for run in results:
            say(f"{'PASS' if run.passed else 'FAIL'} {paths.rel(Path(run.script))}")
            if not run.passed:
                failed += 1
                say(run.output)
        if bind_evidence and not failed:
            pending = []
            for rec, original in snapshots.values():
                fresh = q2._load(paths, rec.path.stem)
                if original != gen.hashes(paths, fresh):
                    fail("item changed during verification")
                fresh.meta["evidence"] = original
                pending.append(fresh)
            for fresh in pending:
                q1.write_entry(fresh.path, fresh.entry)
    if bind_evidence:
        result = q2.scan(paths)
    for issue in result.issues:
        say(str(issue), style="red" if issue.is_error else "yellow")
    errors = len(result.errors) + failed
    say(
        f"Checked {len(result.records)} {paths.section.upper()} record(s): {errors} error(s).",
        style="bold red" if errors else "bold green",
    )
    raise typer.Exit(1 if errors else 0)


@q2_app.command("send")
def q2_send(ctx: typer.Context, draft: str) -> None:
    """Freeze a draft prompt and record its hash.

    Paste that file's text, and nothing else, as ONE prompt into a fresh chat
    with no examples and no follow-up turns. Save the full reply to a file.
    """
    paths = _q2_paths(ctx)
    try:
        out = q2.freeze_prompt(paths, draft)
    except q2.ActionError as exc:
        fail(str(exc))
    say(f"Prompt frozen: {paths.rel(out)}. Send it single-shot in a fresh conversation.")


@q2_app.command("record")
def q2_record(
    ctx: typer.Context,
    draft: str,
    response: Annotated[Path, typer.Option(help="File holding the model's full, unedited reply.")],
    model: Annotated[str, typer.Option(help="Model name as the provider reports it.")],
    version: Annotated[str, typer.Option(help="Model version/id as the environment reports it.")],
    date: Annotated[str, typer.Option(help="Date the prompt was sent, YYYY-MM-DD.")],
) -> None:
    """Store a single-shot reply verbatim and fill the Model Answer section."""
    paths = _q2_paths(ctx)
    try:
        q2.record_response(paths, draft, response, model, version, date)
    except (q2.ActionError, OSError) as exc:
        fail(str(exc))
    say(f"Recorded {draft}: status answered. Grade it against the Reference Answer next.")


@q2_app.command("accept")
def q2_accept(ctx: typer.Context, draft: str, auto_grade: bool = False) -> None:
    """Accept a reviewed item and allocate its permanent sequential ID."""
    paths = _q2_paths(ctx)
    try:
        sid = q2.accept(paths, draft, auto_grade)
    except q2.ActionError as exc:
        fail(str(exc))
    say(f"Accepted {draft} as {sid}.")


@q2_app.command("withdraw")
def q2_withdraw(ctx: typer.Context, drafts: list[str],
                reason: str = typer.Option(..., help="Why these leave the submission.")) -> None:
    """Withdraw accepted items from the submission and renumber the rest without gaps."""
    paths = _q2_paths(ctx)
    try:
        changed = q2.withdraw(paths, drafts, reason)
    except q2.ActionError as exc:
        fail(str(exc))
    out = sorted(d for d, v in changed.items() if v == "withdrawn")
    say(f"Withdrew {len(out)}: {', '.join(out)}; renumbered "
        f"{sum(v != 'withdrawn' for v in changed.values())} others.")


@q2_app.command("diversity")
def q2_diversity(
    ctx: typer.Context,
    include_pending: Annotated[
        bool,
        typer.Option("--include-pending", help="Also count draft, sent and answered records."),
    ] = False,
) -> None:
    """Estimate the official diversity rules from our labels; write the paste-ready prompt.

    The estimate uses our own axis labels. The official check is the course prompt,
    written with the questions to build/q2_diversity_input.md; run it before submitting.
    """
    paths = _q2_paths(ctx)
    cfg = _q2_config(paths)
    result = q2.scan(paths)
    records = q2.submission_records(paths, result)
    if include_pending:
        pending = {"draft", "sent", "answered"}
        records.extend(r for r in result.records if r.meta.get("status") in pending)
    if not records:
        fail("no records to check")
    rules, detail = q2.diversity(records, cfg)
    for axis, counts in detail["counts"].items():
        ordered = sorted(counts.items(), key=lambda kv: (-kv[1], str(kv[0])))
        say(f"Axis {axis}: " + ", ".join(f"{k}={v}" for k, v in ordered))
    for cell, count in detail["cells"].items():
        say(f"{' x '.join(map(str, cell))}: {count}")
    for rule in rules:
        say(
            f"{rule.rule} {'PASS' if rule.passed else 'FAIL'} - {rule.value}",
            style="green" if rule.passed else "red",
        )
    for cluster in detail["clusters"]:
        say(f"near-duplicates: {', '.join(cluster)}", style="yellow")
    out = paths.build_dir / f"{paths.section}_diversity_input.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(q2.diversity_input(paths, records).encode("utf-8"))
    say(f"Wrote {paths.rel(out)} (official prompt + {len(records)} questions).")


@q2_app.command("build")
def q2_build(ctx: typer.Context, dry_run: DryRun = False) -> None:
    """Build this section from accepted records in submission order."""
    paths = _q2_paths(ctx)
    result = q2.scan(paths)
    if result.errors:
        for issue in result.errors:
            say(str(issue), style="red")
        fail(f"Fix {paths.section.upper()} validation errors before building.")
    records = q2.submission_records(paths, result)
    text = q2.render_section(records, paths.section)
    out = q2.q2_section_file(paths)
    if dry_run:
        say(text)
        return
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(text.encode("utf-8"))
    say(f"Wrote {paths.rel(out)} with {len(records)} pair(s).")


gen_app = typer.Typer(no_args_is_help=True)
app.add_typer(gen_app, name="gen")


@gen_app.command("emit")
def gen_emit(
    ctx: typer.Context,
    name: str,
    seed: int = 0,
    reemit: Annotated[bool, typer.Option(
        help="New seed for a generator whose every earlier record was rejected; recorded in "
             "generator.reemit_of.")] = False,
) -> None:
    """Compile topic.slug into one verified candidate."""
    try:
        say(str(gen.emit(ctx.obj, name, seed, reemit=reemit)))
    except (ValueError, OSError, KeyError) as exc:
        fail(str(exc))


@gen_app.command("reuse")
def gen_reuse(ctx: typer.Context, name: str) -> None:
    """Re-emit a Q3 generator the baseline solved as a fresh Q2 draft."""
    try:
        say(str(gen.reuse(ctx.obj, name)))
    except (ValueError, OSError, KeyError) as exc:
        fail(str(exc))


@q2_app.command("next-cell")
def next_cell(ctx: typer.Context) -> None:
    paths = _q2_paths(ctx)
    records = [r for r in q2.scan(paths).records if r.meta["status"] != "rejected"]
    say(" ".join(q2.next_cell(records, _q2_config(paths))))


@q2_app.command("run-api")
def run_api(ctx: typer.Context, draft: str) -> None:
    try:
        api_runner.run(_q2_paths(ctx), draft)
    except (q2.ActionError, OSError, ValueError) as exc:
        fail(str(exc))


@app.command("build-submission")
def build_submission(ctx: typer.Context) -> None:
    try:
        say(str(submission.build(*setup(ctx))))
    except (q1.BuildError, ValueError, OSError) as exc:
        fail(str(exc))


if __name__ == "__main__":
    app(prog_name="python -m tools")
