# Q2 plan: 75 accepted pairs that pass the diversity rules with margin

These are targets for ACCEPTED pairs. Some drafts will be rejected (the model
answers wrong; those are Q3 candidates), so draft about 85-90.

## Axis A: topic (rule R2: no label above 25%, i.e. 18 of 75)

| Label | Topic | Target |
|---|---|--:|
| A1 | Modeling, block diagrams, linearization | 8 |
| A2 | Transfer functions, poles and zeros | 8 |
| A3 | Time response, steady-state error, final value | 9 |
| A4 | Stability tests (Routh, BIBO, pole location) | 8 |
| A5 | Root locus | 7 |
| A6 | Frequency response (Bode, Nyquist, margins) | 9 |
| A7 | State space (controllability, observability, canonical forms) | 9 |
| A8 | Controller design (PID, lead/lag, pole placement) | 9 |
| A9 | Discrete time and sampling | 6 |
| A10 | Other: robustness, sensitivity, nonlinear/Lyapunov | 2 |

## Axis B: task (R3: no label above 35%, i.e. 26)

B1 compute a value 24 · B2 derive an expression 10 · B3 classify/decide 13 ·
B4 range or condition on a parameter 13 · B5 design to a spec 11 · B6 explain/justify 4.
B5 and B6 need care for rule (c): one correct answer. Pin designs down
(e.g. "the gain K that places both closed-loop poles at -2") and phrase
B6 as a decision with a single justification target.

## Axis C: difficulty (R4: no label above 60%; C3 at least 15%)

C1 single step 18 (24%) · C2 multi-step standard 37 (49%) · C3 combines ideas 20 (27%).
C3 is where the model is likeliest to fail, so draft extra C3 questions.

## Axis D: representation (R5: at least 3 labels)

D1 transfer function 32 · D2 state-space matrices 18 · D3 ODE or physical description 17 ·
D4 verbal specification 8.

## Near-duplicates (R6: at most 10% in clusters, no cluster above 3)

Give every record a distinct `family`. Allow at most 2 records per family,
and keep the total in shared families under 7.

## Answering model

Only pairs the model answers correctly count, so use the strongest model
available for single-shot answers and record its name and version exactly as
the environment reports them. Pick one model if possible, which keeps the
disclosure simple.

## Pacing (today 2026-11-22; Checkpoint 2 Dec 4; final Dec 9)

- Nov 23-26: first 30 drafts (all A labels; mix of C levels), sent and graded.
- Nov 27-Dec 1: drafts 31-75; first official diversity check at 40 accepted.
- Dec 2-3: fill gaps reported by the diversity check; red-team well-formedness.
- Dec 4: Checkpoint 2 submission with at least 60 accepted.
