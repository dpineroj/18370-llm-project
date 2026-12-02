# Candidate diversity screen

Model: claude-opus-5-5 (fresh claude -p, no tools, one turn), 2026-11-30. N = 536: 532 accepted Q2 questions (numbers 1-532) plus candidates 533-536:

- 533: identified_plant_closed_loop_tau
- 534: identify_first_order_from_phase
- 535: pd_closed_loop_initial_jump
- 536: prefilter_with_sensor_gain_symbolic

Candidates placed in near-duplicate clusters: none

## Reply

VERDICT: FAIL

COUNTS
  N = 536
  Axis A: A6=71, A3=68, A9=65, A8=61, A7=53, A1=49, A10=46 (Lyapunov/nonlinear analysis, robustness and small-gain, describing functions, saturation/backlash/hysteresis, switched and reset systems), A4=44, A5=43, A2=36
  Axis B: B1=157, B3=116, B2=103, B4=69, B5=56, B6=35
  Axis C: C1=252, C2=209, C3=75
  Axis D: D1=257, D3=119, D4=94, D2=66

RULES
  R1 PASS — 10 distinct Axis A labels used
  R2 PASS — largest Axis A label is A6 at 71/536 = 13.2%
  R3 PASS — largest Axis B label is B1 at 157/536 = 29.3%
  R4 FAIL — largest Axis C label is C1 at 252/536 = 47.0% (≤60%, OK), but C3 is only 75/536 = 14.0% (<15%)
  R5 PASS — 4 distinct Axis D labels used
  R6 FAIL — 44/536 = 8.2% of N sits in clusters (≤10%, OK), but the largest cluster has 4 questions (>3)

NEAR-DUPLICATE CLUSTERS
  366, 377, 378, 379 — count closed-loop RHP poles Z from a tabulated Nyquist locus using Z = N + P
  5, 175 — gain margin as a ratio, 1/|L| at the phase crossover
  12, 172 — exact 2% settling time of a step response
  22, 210 — root-locus gain that gives a specified damping ratio
  24, 211 — parameter value that makes a pair (A,B) uncontrollable
  31, 365 — supremum of transport delay before loss of stability
  48, 191 — real-axis intersection of root-locus asymptotes
  161, 209 — phase margin to 4 significant figures
  162, 364 — supremum proportional gain for a loop with transport delay
  164, 178 — threshold gain K* for an open-loop unstable plant, plus the imaginary-axis crossing frequency
  166, 206 — compensator gain and zero/pole that place two poles at −2±2j, plus the third pole
  170, 205 — block-diagram reduction to Y(s)/R(s) with nested loops
  173, 207 — supremum gain for discrete-time unity-feedback stability
  177, 204 — steady-state error to a ramp reference with a constant input load
  190, 413 — transfer function from given state-space matrices
  203, 369 — supremum proportional gain for continuous-time stability
  226, 384 — PD gains that place the closed-loop poles at specified locations
  229, 289 — gain that places a closed-loop pole at a given real point
  249, 278 — phase contributed by a pure delay at a given frequency
  367, 368 — time value of a signal in a loop with an unstable pole-zero cancellation
  376, 380 — small-signal DC gain of a linearized nonlinear model

WHAT TO ADD
  - Raise the share of C3 to at least 15%. Either add about 7–10 new C3 questions, or rewrite about 6 existing C1 questions as C3 so they combine two or more ideas or include a nonstandard feature.
  - Place the new C3 items where coverage is thinnest:
    - Task types: B6 (explain/justify, 35 questions) and B5 (design, 56 questions).
    - Topics: A2 (transfer functions, poles and zeros), A5 (root locus) and A4 (stability tests).
    - System representation: D2 (state-space matrices, 66 questions).
  - Break up the four-question Nyquist-table cluster (366, 377, 378, 379). Remove at least one of them, or change it to ask for a substantively different quantity, such as the critical gain or the frequency of a sustained oscillation.
  - Consider diversifying a few of the 20 pairs listed above, especially the many "supremum gain for stability" variants (162/364, 203/369, 173/207, 31/365). This keeps the set safely below the 10% duplicate limit.
  - Shift slightly away from single-step C1 true/false items (B3 at C1 is very common in questions 433–522). Replace about 5–10 of them with multi-step C2 or C3 items.
