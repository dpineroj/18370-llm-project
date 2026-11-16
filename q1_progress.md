# Q1 progress

Updated: 2026-11-16 (Easy 6 book-checked; Hard 1-15 transcribed)

## Counts

| Tier | Total | Double-checked | Verified | Flagged | Unsolved |
|---|---|---|---|---|---|
| easy | 7 | 7 | 7 | 0 | 0 |
| medium | 68 | 68 | 15 | 0 | 53 |
| hard | 72 | 15 | 0 | 0 | 72 |
| **all** | **147** | **90** | **22** | **0** | **125** |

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

## Flagged problems

None.

## Book checks (rule: model memory is not a source)

- 1.6.easy: Ziegler-Nichols constants from the published 2nd ed. Table 11.1 (user
  read it). The authors' free preprint has different PI rows; published wins.
  Recomputed all six rows; verify 48/48; red team v2 clean. Verified.
- Re-audit of all verified problems: only Easy 6 depended on a recalled
  book-specific table. Definitions used elsewhere were checked in the preprint:
  minimum phase and its sign convention (Medium 2), 2% settling time (Easy 2),
  a and tau of the step method (Easy 6), motor-drive normalization (Medium 23).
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

## Where to resume

1. Wave 2 (max 4 concurrent subagents, timeouts, bounded methods): Medium
   numeric/symbolic/boolean: 32, 45, 49, 52, 55, 57, 59, 60, then
   proof/design/computational.
2. Hard transcription: pages 27-29 done (Hard 1-15). Next pages 30-52; page 38
   (Hard 42-44) was read for the Medium 23 check but is not loaded yet.
3. Ping the user at 80 verified.
