# Q1 progress

Updated: 2026-11-16 (wave 1 done)

## Counts

| Tier | Total | Double-checked | Verified | Flagged | Unsolved |
|---|---|---|---|---|---|
| easy | 7 | 7 | 6 | 1 | 0 |
| medium | 68 | 68 | 15 | 0 | 53 |
| hard | 72 | 0 | 0 | 0 | 72 |
| **all** | **147** | **75** | **21** | **1** | **125** |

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

- 1.6.easy: needs one human check of the Ziegler-Nichols table constants in
  Astrom & Murray 2nd ed. (all agents recalled them from memory). If the book
  matches (step PI Ti = 3 tau; frequency PI 0.4 kc, 0.8 Tc), mark verified.

## Questions for the user

- 1.6.easy table constants (above).
- 1.23.medium: answered with physical time (states normalized, time not), as the
  problem is written; a textbook answer might also rescale time. In the
  cross-model packet.

## Cross-model packet

1.7.easy, 1.2.medium, 1.14.medium, 1.63.medium, 1.6.easy, 1.23.medium.

## Models used (submission header)

- Transcription: Claude Fable 5.1 (`claude-fable-5-1`), pages 1-15; Claude Opus 5.5
  (`claude-opus-5-5`), pages 16-26.
- Solving, verification, red team: Claude Opus 5.5 (`claude-opus-5-5`).

## Where to resume

1. Wave 2: Medium numeric/symbolic/boolean: 32, 45, 49, 52, 55, 57, 59, 60 (+ any
   other remaining numeric/symbolic ones), then proof/design/computational.
2. Start Hard transcription (pages 27-52) in parallel.
