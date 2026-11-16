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
- Solve the problem exactly as written in `problems.pdf`; the course staff changed
  details from the textbook versions. Never use solution manuals or published
  solutions.
- Every answer needs two independent solutions (A analytical, B a different
  numeric route) that agree, a red-team review framed as "this solution contains
  at least one error", and a verification script at `verify/<tier>/NN.py` that
  prints PASS/FAIL. Record each check in `checks` as pass | fail | n/a; `pass`
  only when the check actually ran.
- `status: verified` needs no `fail` in `checks`, `pass` for ab_agree,
  deliverables, conventions and red_team, and an existing `verify_script`.
- `solved_by.version` records what the environment reports, not what a prompt says.
- Final answers commit to ONE headline answer under the most standard reading, then
  brief supporting detail. Never present two competing answers.
- Red team prompts (template in the session scratchpad) also audit the conventions
  lock and the deliverables list against the raw problem text.
- Verify scripts must contain checks that could fail: independent recomputation,
  brute-force sweeps, counterexample search. Reject circular checks. Decide
  interval endpoints and boundary cases exactly (sympy), never by a float sign test.
- MODEL MEMORY IS NOT A SOURCE. Any answer that depends on a recalled
  textbook-specific table, constant, definition or named convention must be
  checked against the book (Astrom & Murray, Feedback Systems, 2nd ed., free PDF
  from the authors; Doyle-Francis-Tannenbaum) before it can be `verified`; until
  then it is `flagged`. Agreement between agents is not evidence: on 2026-11-16
  every agent recalled the same wrong Ziegler-Nichols PI constants (Easy 6).
  The authors' free preprint PDF can differ from the published edition (it does
  for Table 11.1); the published edition, as read by the user, is authoritative.
  Use the preprint for definitions, and ask the user when a table or constant matters.
- Subagents: at most 4 concurrent; every shell command wrapped in a timeout;
  verifiers use bounded time horizons, bounded frequency grids, and numeric
  rather than unbounded symbolic integration; retry once on a stall.
- Gate validation (2026-11-15): 6 planted errors; red team caught 6/6, verify
  scripts 5/6 (missed deliverable is the deliverables audit's job, by design).
- Keep `q1_progress.md` current; it says where to resume after an interruption.

## Quick reference

- Submission headings: `### 1.N.easy`, `### 1.N.medium`, `### 1.N.hard`.
  Numbering restarts per tier; this format is confirmed by the TA.
- Tier counts: easy 7, medium 68, hard 72 (147 total). The threshold is 80 correct.
- Files: `problems/<tier>/NN.md` and `q1/<tier>/NN.md` (two digits, e.g. `q1/medium/68.md`).
- Python: `.\.venv\Scripts\python.exe -m tools <init|rasterize|status|validate|build>`.
