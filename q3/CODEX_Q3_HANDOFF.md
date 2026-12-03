# Q3 handoff for Codex (2026-12-03)

Read this, then `CLAUDE.md` (repo rules apply to you). Keep it short: do the steps, record results, commit.

## Where things are

- Bank: `q3/all_q3_questions.md`, 642 entries (`### Q3-001` .. `Q3-642`), built by `q3/proof_bank/generate.py`.
  Your own reviews: `q3/proof_bank/expansion_*_checks.md`, `expansion_review.md`, `audit.md`.
- Pipeline records (separate): `q3/items/dNNN.md`, 126 records, 2 accepted (their own Q3-001, Q3-002).
- README status table counts the bank automatically on every commit; do not edit it by hand.
- A Claude Code session is running Q2 waves (`q2/items/d601+`, `generators/*`, `logs/q2-*`). Do not touch Q2 files.
  Stage only your own paths when you commit (`git add q3/...`), never `git add -A`.

## Decision (user, 2026-12-03)

Strategy: submit many hard, well-formed questions; the course baseline will miss some. A question the
baseline answers correctly scores 0, so a baseline miss is NOT an acceptance gate.
**Well-formedness is the gate**: each malformed question costs -1 (spec section 4), uncapped.

## Holes to close before anything goes in the submission

1. Self-review is not independent. Every bank entry you wrote has only your own "local verdict pass".
   Each submitted entry needs an independent red team ("this question is malformed in at least one way;
   find it", criteria (a)-(e) of spec 1.2) and a blind solve by a different model from the question text
   alone, recorded per entry.
2. Answer keys must be right. A wrong key can turn a correct baseline answer into a scored error. Keep an
   executable check per entry where the math allows (`q3/proof_bank/verify.py`); prose-only keys get the
   blind solve as their check.
3. Ambiguity risks to fix or drop, not argue: "find all feasible X or prove none exists", "distinguish the
   limiting/unattainable case", multi-part asks without a stated answer form, anything whose answer depends
   on an unstated convention. Prefer one well-defined deliverable per question.
4. Diversity is judged on the whole submitted set (R6 near-duplicate limit 10%). Shared case-study plant
   data makes clusters likely; run `reference/diversity_prompt.md` on the candidate set and cut clusters.
5. Volume past the threshold (30 successes) earns little; malformed entries keep costing. Submit a reviewed
   subset sized to clear 30 with margin, not all 642.
6. Numbering clash: bank IDs restart at Q3-001 and collide with accepted `q3/items` IDs. Renumber when
   merging into the submission so IDs are unique and sequential.

Optional, cheap (~$0.006 per question): one single-shot stand-in send per entry
(`claude -p --model sonnet --tools "" --strict-mcp-config --no-session-persistence`, receipt in `logs/`).
Use it only to triage: easy solves can be dropped, and a reply that reads the question differently from
the key is a malformedness signal. Send each entry at most once and record every reply.

## Next steps

1. Stop growing the bank. Freeze it at its current count and commit `q3/all_q3_questions.md` + `q3/proof_bank/`.
2. Triage pass: flag entries matching hole 3; fix the wording (new ID) or drop them.
3. Independent review of the survivors (hole 1), in batches; record verdicts in a per-entry table
   (`q3/proof_bank/review_<date>.md`): id, red team verdict, blind-solve agrees y/n, key check, keep/drop.
4. Diversity cut (hole 4), then pick the submission subset (hole 5) and renumber (hole 6).
5. Commit after each batch with a message saying how many were kept/dropped. Update `q1_progress.md`
   (the shared handoff note) with where you stopped.

Checkpoint 2 is **Dec 4, 23:59**; final is Dec 9.
