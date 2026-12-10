# Standing rules for this repo

Questions 1, 2 and 3 of the 18-370 F26 LLM project. See README.md and q2/README.md for workflows and commands.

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
  checked against the book (Astrom & Murray, Feedback Systems; Doyle-Francis-
  Tannenbaum) before it can be `verified`; until then it is `flagged`. Agreement
  between agents is not evidence: on 2026-11-16 every agent recalled the same
  Ziegler-Nichols PI constants (Easy 6).
- AUTHORITATIVE EDITION = the edition the problem set follows, determined by its
  figure numbering, not by which edition is newest or published. problems.pdf
  follows the 1st edition (2008): Figs. 3.10, 3.17, 6.3, 7.2, 8.7, 10.1, 11.1-11.3
  and 12.8 match the 1st-ed. captions and none match the 2nd ed. (chapters shift
  by +1 there; PID is ch. 10, ZN is Table 10.1). Use the authors' free 1st-ed.
  PDF (cds.caltech.edu/~murray/books/AM08/pdf/am08-complete_28Sep12.pdf) and read
  tables from the rendered page image, not the text layer. The 2019-2020
  `fbs-*` chapter PDFs are 2nd-ed. drafts, not the 1st ed. When editions
  differ on a table or constant that changes an answer, flag the problem and
  ask the user. Re-check this rule if a problem cites a figure that fits only
  one other edition.
- Subagents: at most 4 concurrent; every shell command wrapped in a timeout;
  verifiers use bounded time horizons, bounded frequency grids, and numeric
  rather than unbounded symbolic integration; retry once on a stall.
- Gate validation (2026-11-15): 6 planted errors; red team caught 6/6, verify
  scripts 5/6 (missed deliverable is the deliverables audit's job, by design).
- Keep `q1_progress.md` current; it says where to resume after an interruption.

## Question 3 rules (user decision 2026-12-04: bare bones)

- `experiment-harness/` runs as designed: it may reword and resend questions to the stand-in
  as often as its loop calls for. No send-once or no-resend limits apply to Q3.
- Only the course requirements apply to what is submitted: each question is self-contained,
  its correct answer is right, and it is not malformed (a malformed question costs -1).
- Baseline stand-in (user decision 2026-12-06): the course baseline "sits roughly at the level
  of a mid-tier general-purpose model such as Claude Sonnet 5 or GPT Sol. It is not a frontier
  system, and it answers single-shot with no tools or web access." Screen with Claude Sonnet 5,
  extended thinking OFF (Messages API `thinking: {"type": "disabled"}`). Qualify a question when
  at least 2 of 3 thinking-off tries are wrong; record the thinking-on result where known.
  Only different control problems count (numbers-only variants count once), so each accepted
  question needs its own generator.

## Question 2 rules (scaffolded 2026-11-22; see q2/README.md, q2/PLAN.md)

- One record per question: `q2/items/dNNN.md` + `verify/q2/dNNN.py`. Draft
  numbers are never reused; `Q2-NNN` ids are assigned only by `q2 accept` and
  are never renumbered after a checkpoint submission.
- Model answers must be genuinely single-shot: the frozen `build/q2_prompts/dNNN.txt`
  text alone, as one prompt, in a fresh conversation, no examples, no follow-up.
  Never fabricate, edit or re-roll-and-cherry-pick silently: every reply sent is
  recorded (a wrong reply means `rejected`, possibly a Q3 candidate).
- Never hand-edit `## Model Answer`; it must equal the mechanical normalization
  of `q2/raw/dNNN.md`. Never edit a sent question without sending it again.
- `wellformed.*: pass` and `grade.correct: true` only after a real check; the
  reference answer needs its own verify script with checks that could fail.
  Reviewers must record the red-team review and blind second-model solve. Tools never
  mark well-formedness checks pass. Q2 auto-grade may record an exact certified grade.
- Run `python -m tools q2 validate --run-verify` after editing Q2 records and
  `q2 diversity` before any submission; the official diversity prompt result
  (build/q2_diversity_input.md) is what counts.
- Diversity in waves (user decision 2026-11-30): the official prompt re-labels questions and
  is nondeterministic. Screen new candidates with it before acceptance
  (`q3/notes_2026-11-30/candidate_diversity.py`, accepted set plus candidates) and do not
  accept a candidate it places in a near-duplicate cluster. Accepted pairs are kept; the target
  is about 550 so clustered questions stay under the 10% R6 limit. Keep B1 under 35%.
- A reply that states a wrong headline answer and corrects itself later is graded incorrect.

## Quick reference

- Submission headings: `### 1.N.easy`, `### 1.N.medium`, `### 1.N.hard`.
  Numbering restarts per tier. NOT TA-confirmed (user, 2026-12-09): it is our choice because
  plain `### 1.N` would repeat across tiers; the template shows only `### 1.N`.
- Tier counts: easy 7, medium 68, hard 72 (147 total). The threshold is 80 correct.
- Files: `problems/<tier>/NN.md` and `q1/<tier>/NN.md` (two digits, e.g. `q1/medium/68.md`).
- Python: `.\.venv\Scripts\python.exe -m tools <init|rasterize|status|validate|build|packet|sync-progress|disclosures>`.
- Verified records carry `evidence_hashes`; after writing or editing one, run
  `python -m tools validate --run-verify --bind-evidence` (see README evidence gate).
- `solved_by` lists every model that touched a record, including verifier
  maintenance (user decision 2026-11-16); `disclosures` builds the model list from it.
