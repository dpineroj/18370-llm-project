# Standing rules for this repo

Question 1 of the 18-370 F26 LLM project. Q2 and Q3 are not set up; don't
scaffold them unless asked. See README.md for the workflow and commands.

## Rules

- Never edit anything in `reference/`. These are the official course files, kept byte-identical.
- Never hand-edit files in `build/`; regenerate them with `python -m tools build`.
- Never fabricate answers, verification results, model runs, `solved_by` entries,
  or confidence values. Anything not known from real work stays null or empty.
- Never set `status: verified` unless independent verification was actually done
  and recorded: a `## Verification` section, `verification.method`, and
  `verification.agrees: true`. Tools never set it.
- Run `python -m tools validate` after editing entries, and `pytest` (plus
  `ruff check .`) after editing `tools/`.
- Read problems from `problems/_pages/page-NN.png`. Never take text from the
  `problems.pdf` text layer; it loses the math.
- Only `## Final Answer` is submitted. It must use LaTeX math, with each `$$` alone
  on its line, and contain no images, links, URLs or headings.

## Quick reference

- Submission headings: `### 1.N.easy`, `### 1.N.medium`, `### 1.N.hard`.
  Numbering restarts per tier; this format is confirmed by the TA.
- Tier counts: easy 7, medium 68, hard 72 (147 total). The threshold is 80 correct.
- Files: `problems/<tier>/NN.md` and `q1/<tier>/NN.md` (two digits, e.g. `q1/medium/68.md`).
- Python: `.\.venv\Scripts\python.exe -m tools <init|rasterize|status|validate|build>`.
