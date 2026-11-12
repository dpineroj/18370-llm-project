# 18-370 LLM project: Question 1 workspace

Private working repository for Question 1 ("The Model as Solver") of the 18-370
Fall 2026 course project, *LLMs in the Control Loop*. Q1 asks for a final answer
to each of the 147 problems in `reference/problems.pdf`; only the final answer is
graded, by an automated pipeline with an LLM grader. This repo holds a
transcription of every problem, one answer record per problem, and a small CLI
that validates the records and builds the Q1 section of the submission file.
Questions 2 and 3 are not set up yet.

## Setup (PowerShell)

```powershell
cd C:\Users\david\Documents\18370-llm-project
python -m venv .venv                      # Python 3.11 or newer
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
pytest                                     # all tests should pass
```

If PowerShell refuses to run `Activate.ps1`, allow local scripts once with
`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, or skip activation and
call the venv's interpreter directly: `.\.venv\Scripts\python.exe -m tools status`.

## Layout

| Path | What it holds |
|---|---|
| `reference/` | Official course files, byte-for-byte copies. Never edited. |
| `config/q1.yaml` | Q1 settings: build statuses, warning threshold, DPI, tier counts. |
| `problems/<tier>/NN.md` | Problem transcriptions (frontmatter + exact problem text). |
| `problems/_pages/` | PNG renders of `problems.pdf`, one per page (gitignored). |
| `q1/<tier>/NN.md` | Answer records: one per problem. |
| `*/_TEMPLATE.md` | Templates `init` creates entries from; they document every field. |
| `tools/` | The CLI: `python -m tools <command>`. |
| `tests/` | pytest suite and fixtures. |
| `build/` | Generated output (gitignored). Regenerate; never hand-edit. |
| `scratch/` | Personal scratch space (gitignored). |

Tiers and numbering: easy 1-7, medium 1-68, hard 1-72 (147 total). Numbering
restarts in each tier, so files are `problems/easy/01.md` ... `q1/hard/72.md` and
submission headings are `### 1.N.easy`, `### 1.N.medium`, `### 1.N.hard`
(format confirmed by the TA on Piazza).

## Q1 workflow

1. **Rasterize the pages.** `python -m tools rasterize` renders
   `reference/problems.pdf` to `problems/_pages/page-01.png` ... `page-52.png`.
   Read problems from these images. The PDF's text layer loses nearly all of
   the math, so never copy text out of the PDF.
2. **Transcribe each problem** into `problems/<tier>/NN.md`: the full statement
   in the body with exact LaTeX; `source_page`; `has_figure` plus a text
   description in `figure_notes`; `computational` if it is marked "Computational
   exercise". Set `transcription_status: transcribed`, and `double_checked` after
   a second, independent read against the page image.
3. **Solve and record** in `q1/<tier>/NN.md`: the answer under
   `## Final Answer`, prompts, model output and derivations under `## Working`.
   Fill in `answer_type`, `solved_by` (model, exact version, effort, tools),
   `confidence` if you have one, and set `status: drafted`.
4. **Verify independently**: a check that does not trust the solving run, such
   as a hand calculation, a numerical or symbolic recomputation, a simulation,
   a limiting case, or a fresh run of a different model compared answer to
   answer. Describe it under `## Verification`, summarize it in
   `verification.method`, and set `verification.agrees` to `true` or `false`.
5. **Mark verified**: set `status: verified` only after step 4 agreed. If the
   check disagrees or something is unclear, set `status: flagged` and explain in
   `notes`. No tool ever sets `verified`.
6. **Validate**: `python -m tools validate` (exits 1 on any error).
7. **Build**: `python -m tools build` writes `build/q1_section.md`, the
   `## Question 1` section of the submission. (Assembling the full submission
   file comes later.)

`python -m tools status` shows progress at any point.

### Answer statuses

| Status | Meaning | Built? |
|---|---|---|
| `unsolved` | No answer yet. | Never |
| `drafted` | An answer exists but is not independently verified. | Only if listed in config |
| `verified` | Independently verified, `verification.agrees: true`. | Yes (default) |
| `flagged` | Verification disagreed or something needs a human look. | Only if listed in config |
| `omitted` | Deliberately left out of the submission. | Never |

### Final Answer rules

The `## Final Answer` section is copied verbatim into the submission, so
`validate` enforces:

- math in LaTeX: inline `$...$`; display math with each `$$` alone on its own line;
- every `$` and `$$` balanced (write a literal dollar as `\$`);
- no images (`![`, `<img`), no URLs, no Markdown links;
- no Markdown headings, which would break the `### 1.N.<tier>` structure.

## Command reference

Run from the repo root with the venv active. Every command has `--help`.

| Command | What it does |
|---|---|
| `python -m tools init [--dry-run]` | Creates all 147 problem files and 147 answer files from the templates. Never overwrites an existing file; reports created vs. skipped. Refuses a template that contains data. |
| `python -m tools rasterize [--dpi N] [--force] [--dry-run]` | Renders `reference/problems.pdf` to `problems/_pages/page-NN.png`. DPI defaults to `rasterize_dpi` (200). Skips existing pages unless `--force`. |
| `python -m tools status` | Tables of answer statuses per tier and overall, verified vs. 80 and vs. 147, transcription progress, `has_figure` / `computational` counts, and every flagged answer. |
| `python -m tools validate` | Checks every problem and answer file. Prints `path:line: message`; exits 1 on any error. |
| `python -m tools build [--dry-run]` | Validates, then writes `build/q1_section.md` with the statuses in `build_include_statuses` (default `verified`). |
| `python -m tools --root PATH <command>` | Runs against another copy of the repo (used by the tests). |

### Validation rules

Errors (exit 1):

- schema violations: missing or unknown fields, wrong types, values outside the allowed set;
- missing or extra files (exactly 147 problem and 147 answer files), unexpected folders;
- `id`, `tier` or `number` that do not match the file's location;
- a body without exactly `## Final Answer`, `## Working`, `## Verification`, in that order;
- `status: verified` with an empty Final Answer, with `verification.agrees` not `true`,
  or with an empty `verification.method`;
- Final Answer formatting, per the rules above;
- a problem marked `transcribed` or `double_checked` with an empty statement.

Warnings (reported, exit 0):

- Final Answer shorter than `short_answer_warning_chars` (40) for `proof`, `design`,
  `computational` or `multi_part` answers;
- `verified` answers with no `answer_type`, or no `solved_by` entry;
- `has_figure: true` on a transcribed problem with empty `figure_notes`;
- CRLF line endings or a byte-order mark (normalized when read).

The optional "drafted for more than N days" warning is not implemented: it
needs a date field the schema does not have, and file times are unreliable
under git.

## Design notes

- **`problems/_pages/` is gitignored.** The PNGs are derived entirely from
  `reference/problems.pdf`, which is committed, and one command regenerates them.
  52 pages at 200 DPI add several MB of binaries that would stay in git history
  for good, and re-renders at another DPI would add more. A `.gitkeep` keeps
  the folder in place.
- **Canonical entry files.** `init` reads each `_TEMPLATE.md` and writes entries
  in one fixed YAML style: template key order, no line wrapping, `""` for empty
  strings, and literal `|` blocks for multi-line strings. None of these styles
  escape backslashes, so LaTeX in frontmatter is stored verbatim, and load then
  save is byte-identical (tested). Comments in the templates are not copied into
  entries.
- **Byte-exact I/O.** Files are read as bytes and decoded as UTF-8 and written
  as UTF-8 with LF. `.gitattributes` keeps text files LF and stores `reference/`
  unconverted.
- **`build` validates first** and refuses to write while any error exists.
  `render_q1_section()` in `tools/q1.py` is a pure function that a future
  full-submission builder can call; `q1_section_bounds()` locates the
  `## Question 1` section in the template.

## Open questions

- **Can Q1 problems be omitted, or must all be listed?** The template says to
  "add or remove headings so that the numbering matches", and the handout
  guarantees 85% for "80 correct answers *without unqualifying answers*". That
  suggests a listed wrong answer could cost more than a missing one, which is
  why the default build includes only `verified` answers. Confirm with the TAs.
- **What counts as the final answer for proof and plotting problems?** Only text
  is allowed: no images or links. Is a short statement of the proven result
  enough? For "Computational exercise" problems, which numbers or features of
  the plot or simulation should the answer report?
- **Does a wrong answer at a checkpoint cost the bonus if fixed later?** The
  handout says bonuses are not retroactive (Checkpoint 1 is Nov 18, Checkpoint 2
  is Dec 4), but not whether an incorrect entry at a checkpoint disqualifies
  that checkpoint's threshold.
- **Heading text vs. instructions.** The template's Q1 paragraph still says "one
  `### 1.N` heading"; the TA confirmed `### 1.N.<tier>` on Piazza. The build
  keeps the paragraph unchanged and uses the confirmed headings.
