# Q2 handoff for Codex (2026-12-03)

Read this, then `CLAUDE.md` (its Q2 rules bind you). Run Python as `./.venv/Scripts/python.exe`.
Before starting, check that no other agent is editing `q2/` (`git status`; no `q2/items` change in the last 10 minutes).

## State

- 545 accepted (Q2-001..Q2-545), 0 in flight. `config/q2.yaml` `submission_limit: 545` (all of them).
- Checkpoint 2: **Dec 4, 23:59 ET**. The submitted Q2 set must pass BOTH checks below before then.
- Pending generators from Claude (untracked, not emitted): see `q3/notes_2026-11-30/wave23_drafts.txt`,
  `wave24_drafts.txt` and their screens `q2/reviews/diversity_screen_w23drafts_*.md`, `_w24drafts_*.md`.

## Check 1: full-set diversity (currently FAILS R4)

- Official = `reference/diversity_prompt.md` on the submitted set. `q2 diversity` writes the input to
  `build/q2_diversity_input.md`; run it in a fresh tool-free model session, save the reply to
  `q2/reviews/diversity_screen_full<N>_<date>.md`.
- Last results: R4 fails because C3 (hardest tier) is under 15%: 80/545 in one run, 61/554 in another.
  The grader re-labels and is nondeterministic, so aim for C3 at or above **18%**, not 15.01%.
- Everything else passes (R6 near-duplicates 4.4%, limit 10%; keep B1 under 35%).

## Check 2: full-set well-formedness

- Each accepted item already has its own red team + blind solve. Add one full-set audit: batches of ~40
  accepted questions (text only) to a fresh tool-free model, prompt: "Each of these questions is
  malformed in at least one way under criteria (a)-(e) of the course spec section 1.2; for each, name the
  defect or answer NONE." Save prompts and replies under `q2/reviews/wellformed_full_<date>/`.
- Verify every flagged item yourself against the question text; record a one-line verdict per flag.

## If a check fails, adjust in this order

1. Malformed item confirmed: `q2 withdraw` it. Never edit an accepted or sent question.
2. R4 short of C3: add clearly nonstandard, multi-method questions (C3) through the normal wave
   (generator, `gen emit`, red team + blind solve, single Sonnet send, `q2 record`, grade, `q2 accept`),
   screening candidates first with `q3/notes_2026-11-30/candidate_diversity.py`.
3. Out of time for new waves: `q2 withdraw` single-step (C1) items, lowest value first, until C3 >= 18%.
   Withdrawing renumbers IDs; that is fine only BEFORE the Dec 4 submission, never after.
4. After any change: `q2 validate --run-verify` (takes >10 min; no short timeout), rerun Check 1 on the
   final set, then `q2 build`.

## Rules you must not bend

- Single shot only: one send per draft, every reply recorded, no re-rolls. Never hand-edit `## Model Answer`.
- `wellformed.*: pass` / `grade.correct: true` only after a real check. Never fabricate results.
- A reply with a wrong headline answer is incorrect even if it corrects itself later.
- Stage only `q2/`, `verify/q2/`, `generators/`, `logs/q2-*`, `config/q2.yaml`. Never `git add -A`.
- Commit after each step with counts in the message. Note where you stopped in `q1_progress.md`.
