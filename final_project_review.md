# 18-370 Final Project Review (Token-Conscious)

Rules: Inspect only the specific files/commands needed; specify UTF-8 encoding when reading/writing files. Report concise findings (file paths, exact issues, and pass/fail results) rather than long explanations—list only failing/borderline items for full-set well-formedness rather than reciting passing items. Remember submitted Q1 problems cannot be changed later; each malformed Q2/Q3 question carries a -1 pt penalty; all work is single-shot with $...$ / $$...$$ LaTeX and no external links/images.

## 0. Build Tool & Repo Checks
- Identify how `python -m tools build-submission` (and `python -m tools disclosures`) works and how to run it cleanly into `build/` without hand-editing `build/`.
- Check `pytest` and current Q1/Q2/Q3 statuses (`python -m tools status`, `python -m tools q2 status`, `python -m tools q3 status`).

## 1. Q1: Textbook Solver
- Verify `problems/` transcriptions match page images and `config/conventions.md` / 1st-ed. Åström & Murray conventions (book constants used only where applicable).
- Audit `verify/<tier>/NN.py` scripts (no trivial/missing checks, within runtime limits).
- Inspect broken/stale evidence hashes and CRLF warnings (including `Easy 5`, `Easy 6`, `Medium 44`, `Hard 2`, `Hard 55`, `Hard 71`, `ba3416a` edits, and `Medium 2` single-answer clarity), trace each edit that broke the hash, confirm answer correctness, and re-run `python -m tools validate --run-verify --bind-evidence`.

## 2. Q2: Model as Student
- Run/review `python -m tools q2 validate --run-verify` and `python -m tools q2 diversity` alongside `q2/reviews/diversity_screen_full545_2026-12-03.md` and `build/q2_diversity_input.md`.
- **Full-set diversity check:** Evaluate the entire Q2 submission set against `reference/diversity_prompt.md` (Axes A–D, near-duplicate clusters, and rules `R1`–`R6`, using clean slices if needed and aggregating `COUNTS`/`R1`–`R6` into the required `STEP 4` format).
- **Full-set well-formedness check:** Audit the entire Q2 question set against criteria `(a)`–`(e)` (18-370 control content, self-contained, single unambiguous answer, clear ask/output form, text-answerable with no external figures/links) to prevent -1 pt malformed penalties; report only failing/borderline IDs and exact rule violations.

## 3. Q3: Model as Adversary
- Inspect `q3/proof_bank/prepare_diversity.py`, `q3/proof_bank/diversity_input.md`, `q3/proof_bank/diversity_2026-12-03.md`, and `q3/proof_bank/diversity_labels_2026-12-03.txt` (confirming numbering/freshness and separating proof-bank vs. final submission items).
- **Full-set diversity check:** Evaluate the entire Q3 set against `reference/diversity_prompt.md` (Axes A–D, near-duplicate clusters, rules `R1`–`R6`, and `STEP 4` output), specifically checking that counting/prioritization targets **discrete challenges** (genuinely distinct control problems, not numerical variants) that cause single-shot baseline failures.
- **Full-set well-formedness check:** Audit the entire Q3 question set against criteria `(a)`–`(e)` (no external figures/links, self-contained, single unambiguous answer, clear ask/output form, text-answerable) to prevent -1 pt malformed penalties; report only failing/borderline IDs and exact violations, and flag any baseline-solved candidates reusable in Q2 via `python -m tools gen reuse`.

## 4. Final Submission Check
- Rebuild via `python -m tools build-submission` and verify `build/` matches `submission_template.md` (intact headings/labels, sequential IDs, team/model disclosures, valid LaTeX, no links/images, and untouched prior Q1 submissions).
