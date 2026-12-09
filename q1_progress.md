<!-- BEGIN GENERATED Q1 PROGRESS -->

| Tier | Verified | Drafted | Flagged | Unsolved | Omitted |
|---|---:|---:|---:|---:|---:|
| easy | 7 | 0 | 0 | 0 | 0 |
| medium | 68 | 0 | 0 | 0 | 0 |
| hard | 72 | 0 | 0 | 0 | 0 |

Declared verified: 147/147; threshold: 80.
Double-checked transcriptions: 147/147.
Validation: 0 errors, 0 warnings.

<!-- END GENERATED Q1 PROGRESS -->

# Q1 progress

2026-12-05 Q2 finalized (Codex applied at 11:56, Claude checked at 12:26): 539 accepted, Q2-001..539 renumbered (Checkpoint 2 was not submitted, so renumbering was allowed). 20 withdrawn (see q2/reviews/openai_full_2026-12-04/final/withdrawals.md); 14 new pairs from d617-d632 accepted. Official diversity prompt PASS on the exact set (final/diversity.md; build/q2_diversity_input.md byte-identical to the judged input; R3 B share 34.7%, a thin margin). Independent well-formedness audit PASS for all 539 (final/wellformed.md). q2 validate --run-verify: 632/632 PASS, 0 errors; pytest 221 passed; ruff clean on tools/ and tests/ (313 pre-existing errors in q3/proof_bank and new generators). d621 was never graded; d625 was rejected. Nothing committed yet.

2026-12-03 Q3 checkpoint: 642 entries frozen at 97c6387. Reviewed 50; dropped 7 from this batch and held 43 for independent blind solving. Both key check scripts pass. See q3/proof_bank/review_2026-12-03.md. After blind comparison, run the official diversity prompt on the exact retained set including d101/d105, then assign sequential submission IDs. Two previously accepted records remain.

2026-11-22 Q2 scaffolding (Claude): tools/q2.py + `python -m tools q2`
(new/status/validate/send/record/accept/diversity/build), config/q2.yaml,
q2/README.md workflow, q2/PLAN.md targets (75 accepted). No Q2 items yet.
Open decision: which model answers Q2 single-shot. Branch
q1-correction-review-2026-11-22.

2026-11-22 Claude review of Codex's 2026-11-20 correction pass (14 records):
edits checked; H46 five peaks, M67 sweep ranges and M64 peak recomputed
independently and agree. Fixed: Codex solved_by entries now say GPT-6 Astra,
gpt-6-astra, medium effort (from its session log); M64 verifier mojibake;
M67 verifier gained 4 gain-sweep checks. Full gate rerun: 147/147 PASS, 0
errors; build regenerated. Not committed. Next: user works through
config/self_check_list_2026-11-22.md.

2026-11-20 authorized correction pass completed:
Source-image audit covers all147. Corrected14 records: M4,17,29,56,64,67;
H25,31,39,46,49,63,67,69. Six verifiers strengthened; five known old answers
rejected by targeted in-memory regression checks. Clean full gate:147/147
scripts pass, zero validation errors/warnings, evidence hashes rebound.
Submission, disclosures, cross-model packet and generated counts regenerated.
No commit/push performed. Source files remain unchanged.
Evidence and correction_report.md: config/per_problem_review_2026-11-19/.
The user's stronger goal remains unmet: this is not147 independent proof
certificates. Prior exposure, incomplete submitted-answer binding, numeric
versus universal proofs, and course/plot-format conventions remain limits.
Preparation: corrected147 answers frozen in independent_pass/comparison_baseline.json.
Fresh isolated-reviewer authorization requested and pending; none spawned.
Next: source-only independent review for all147, following
independent_review_manifest.json and independent_review_instructions.md.
Those new-pass checkboxes are intentionally incomplete; do not relabel prior
reviews or executable passes as fresh blind proofs. Current inherited statuses
reflect the existing evidence gate, not this stronger certification.

Current release (2026-11-18): all 147 records are marked verified (7 easy, 68 medium, 72 hard). The post-pull review corrections have passed the full executable evidence-binding gate: 147/147 scripts, zero validation errors/warnings. The 30 corrected Final Answer sections are bound to current problem and verifier hashes. All 168 tooling tests passed; Ruff is clean. Reference hashes are unchanged.

This is an executable-evidence release, not a claim of 147 mathematically certain answers. The user will assign the final independent mathematical verification next. Review history, provenance limitations, and the corrected-record inventory are in config/review_release_2026-11-18.md. In particular, Medium 67's inherited corrections lack a separately attributed review narrative, and earlier review-independence concerns remain recorded below.

The submission, model disclosures and blind review packet have been regenerated from current records. Build files are ignored by Git and must be regenerated after cloning; use the README commands. Preserve the current answers and review history during the next audit, record any new corrections, and rerun the evidence gate before release.

The notes below are historical unless replaced by generated counts; pending Easy 6/52/57 statements are superseded.

## Historical Claude handoff (2026-11-16, 16:30 ET; superseded by continuation above)

- User confirmed: Easy 6 1st-edition constants were authorized by the user (the
  verified record stands). Keep every model that touched a record in `solved_by`
  so `disclosures` lists it (Astra entries on Easy 2, Medium 4/7/9/22 stay).
- Declared verified: 54 (Easy 7, Medium 39, Hard 1-8). Hard 9-16 drafted.
- Batches 2 and 3 done (16 verified): Medium 12, 16, 18, 20, 21, 27, 31, 33, 36, 37,
  39, 42, 44, 47, 61, 62. Red-team catches applied: 31 (consumption rises three
  steps, not two), 39 (matrix row breaks lost in typesetting), 62 (well-posedness is
  1+P(inf)C(inf) != 0, not 1+PC !== 0; counterexample P=1, C=-s/(s+1)), 16/33/42
  wording. Session scratchpad: wave2b/, wave3/ (analysis, solve, packets, spec.py).
- Tooling lesson: Bash heredocs and `python -c` collapse double backslashes here.
  Write LaTeX or escape-heavy files with the Write/Edit tools; the scan script
  (scratchpad scripts/scan_latex.py) checks for lost matrix row breaks and tabs.
- Open review point (not yet requested by the user): Easy 6, Medium 52/57 red teams
  were same-agent reviews; Hard 1-8 Solver B was a proof review, not an independent
  solution. Candidates for an independent re-check after the 80 threshold.
- RESUME HERE: Medium batch 4 = 17, 24, 25, 29, 30, 34, 40, 46 (all proofs). The
  analysis/conventions lock is written (session scratchpad wave4/analysis.md); the
  four solver agents were stopped at the user's request before producing anything,
  so restart from the solvers (A/B per group of four: 17/24/25/29 and 30/34/40/46).
  Then verifiers, red teams, records, `python -m tools validate --run-verify
  --bind-evidence`. Remaining unsolved Medium after batch 4: 05 11 13 15 19 28 35 38
  41 43 48 51 53 54 56 58 64 65 66 67 68. Hard 9-16 are drafted (need B, verifier,
  red team). 26 more verified answers needed to reach 80.

Updated: 2026-11-16 (edition check done; Easy 6 flagged; wave 2 batch 1: 6 verified; Hard 16-72 transcribed)

## Historical counts before this execution

| Tier | Total | Double-checked | Verified | Flagged | Unsolved |
|---|---|---|---|---|---|
| easy | 7 | 7 | 6 | 1 | 0 |
| medium | 68 | 68 | 21 | 0 | 47 |
| hard | 72 | 15 | 0 | 0 | 72 |
| **all** | **147** | **90** | **27** | **1** | **119** |

Threshold: 80 verified. Checkpoint 1: Nov 18, 23:59 ET.

## Pipeline (per problem)

Orchestrator analysis (deliverables, twists, conventions lock) -> Solver A
(analytical) and Solver B (different numerical route) in separate subagents ->
independent verifier subagent writes `verify/<tier>/NN.py` from the problem and
the proposed answer only -> red team (also audits conventions lock and
deliverables against the raw problem) -> orchestrator runs and reviews every
script, writes the record. Gate validated by mutation test (6/6 caught).

## Wave 1 (Easy 3-6; Medium 1, 3, 4, 9, 22, 23)

- 9 verified, 1 flagged (Easy 6).
- Red-team catches: Medium 22 (analogy wrong for the undamped equation:
  center + saddle; |mu| < 1 does not guarantee synchronism) and Easy 3 (rigor:
  2n block rows). Both corrected.
- Verifier/infra issues: 6 agents stalled at once (no progress for 600 s); retried
  or finished their scripts by hand. Fixed three agent-written scripts (unbounded
  sympy integral, unbounded ODE horizon, root on a grid boundary) without
  loosening checks.

## Wave 2, batch 1 (Medium 32, 45, 49, 52, 55, 57, 59, 60)

- Solvers batched 4 problems per agent (A1/B1, A2/B2) to stay at 4 concurrent agents;
  A and B stay separate per problem. Verifiers and red teams 2 problems per agent.
- Verified: 32, 45, 49, 55, 59, 60. 52 and 57: A/B agree, verifier pending, red team not run.
- Red-team catches: 49 (overstatement: "any nonzero disturbance" excites e^t),
  59 (derivation lines missing from Final Answer), 60 (static-gain reading; headline
  kept, scaling remark added, confidence 0.85). All applied.
- Working files: session scratchpad wave2/ (analysis.md, solve/, packets/, spec.py).

## Flagged problems

- 1.6.easy: edition conflict, waiting on the user. The answer uses the 2nd ed. published
  Table 11.1; the problem set follows the 1st ed., whose Table 10.1 has different PI
  rows (step Ti = 3 tau; freq kp = 0.4kc, Ti = 0.8Tc). Both answer sets are in the
  record's notes. Do not change the Final Answer until the user decides.

## Book checks (rule: model memory is not a source)

- Edition: problems.pdf follows the 1st ed. (2008) figure numbering (10 figure
  references checked against both editions). The authoritative edition is the 1st;
  see CLAUDE.md. The earlier "preprint" was the 2nd ed. draft chapters.
- 1.6.easy: flagged (see above). 1st ed. Table 10.1 read from the rendered page.
- Re-audit of all verified problems: only Easy 6 depended on a recalled
  book-specific table. Definitions re-checked in the 1st ed. on 2026-11-16, all consistent:
  minimum phase (Medium 2; Sec. 9.4 p. 283, but the 1st ed. is silent on the sign
  convention), 2% settling and 10-90% rise (Easy 2; Sec. 5.3 p. 151), a and tau of
  the step method (Easy 6; p. 302), motor-drive normalization (Medium 23; Ex. 2.10).
  The rest use definitions stated in the problem or standard ones.
- 1.23.medium: physical time kept. Book exercise normalizes states only; Hard 43
  matrices match the formula (omega0 = 1 there, so they are consistent but do not
  separate the readings). Confidence 0.95.

## Cross-model packet

1.7.easy, 1.2.medium, 1.14.medium, 1.63.medium, 1.6.easy, 1.23.medium.

## Models used (submission header)

- Transcription: Claude Fable 5.1 (`claude-fable-5-1`), pages 1-15; Claude Opus 5.5
  (`claude-opus-5-5`), pages 16-26.
- Solving, verification, red team: Claude Opus 5.5 (`claude-opus-5-5`).

## Historical resume list (superseded)

1. Wave 2: finish 52 and 57 (verifier, then red team, then records). Then the
   next Medium batch (proof/design/computational).
2. Hard transcription: all 72 transcribed (16-72 at `transcribed`). Blind second
   transcription of pages 30-52 is running; compare and mark `double_checked`.
3. Easy 6: waiting on the user's edition decision (see Flagged).
4. Ping the user at 80 verified.

## Q2 review, 2026-12-05

The Q2 build contains 539 accepted pairs. GPT-5.4 passed all six diversity rules and the independent audit passed every retained pair. The submission section is in build/q2_section.md. The exact selection, item verdicts, and batch receipts are in q2/reviews/openai_full_2026-12-04/final/.
