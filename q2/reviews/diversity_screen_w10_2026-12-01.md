# Candidate diversity screen

Model: claude-opus-5-5 (fresh claude -p, no tools, one turn), 2026-11-30. N = 484: 474 accepted Q2 questions (numbers 1-474) plus candidates 475-484:

- 475: d503
- 476: d504
- 477: d505
- 478: d506
- 479: d507
- 480: d508
- 481: d509
- 482: d510
- 483: d511
- 484: d512

Candidates placed in near-duplicate clusters: none

## Reply

VERDICT: PASS

COUNTS
  N = 484
  Axis A: A6=63, A9=61, A3=57, A8=52, A7=47, A1=46, A10=46, A5=40, A4=39, A2=33
  Axis B: B1=156, B2=87, B3=87, B4=68, B5=52, B6=34
  Axis C: C2=232, C1=157, C3=95
  Axis D: D1=227, D3=107, D4=84, D2=66

RULES
  R1 PASS — 10 distinct Axis A labels (A10 = nonlinear/Lyapunov/robustness/switched/saturation topics)
  R2 PASS — largest Axis A share is A6 at 63/484 = 13.0%
  R3 PASS — largest Axis B share is B1 at 156/484 = 32.2%
  R4 PASS — largest Axis C share is C2 at 232/484 = 47.9%; C3 share = 95/484 = 19.6%
  R5 PASS — 4 distinct Axis D labels
  R6 PASS — 40/484 = 8.3% in near-duplicate clusters; largest cluster has 3 questions

NEAR-DUPLICATE CLUSTERS
  5, 175 — gain margin as a ratio, 1/|L| at the phase crossover, for a rational loop
  31, 365 — maximum delay before closed-loop instability, for a delayed loop
  161, 209 — phase margin in degrees, computed numerically for a given loop
  162, 364 — supremum of proportional gain for stability, for a delayed loop
  163, 173, 207 — supremum of gain for stability of a sampled/discrete unity-feedback loop
  164, 178 — threshold gain K* (stable above it) and imaginary-axis crossing frequency, for a plant with an RHP pole
  166, 206 — first-order compensator (K, zero/pole, third pole) placing a pair at −2±2j
  177, 204 — steady-state error under a ramp reference plus a constant input load, with a P controller
  203, 369 — supremum of K for stability, for a rational loop with one zero
  294, 404 — open stability interval of a gain parameter in a characteristic polynomial
  170, 205 — reduced Y/R for a block diagram with nested inner/outer loops
  366, 377, 378 — Nyquist count Z from a tabulated L(jω), for an open-loop-unstable plant
  48, 191 — real-axis centroid of the root-locus asymptotes
  22, 210 — gain placing locus poles at a specified damping ratio
  226, 384 — PD gains (kp, kd) for prescribed closed-loop poles on a double-pole plant
  190, 413 — transfer function from a two-state state-space model with output matrix
  249, 278 — phase of a pure time delay at a given frequency in degrees
  376, 380 — small-signal DC gain of a nonlinear model linearized at an equilibrium
  38, 382 — partial-fraction coefficient of one exponential mode in a response
