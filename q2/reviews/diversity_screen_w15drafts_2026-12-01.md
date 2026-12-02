# Candidate diversity screen

Model: claude-opus-5-5 (fresh claude -p, no tools, one turn), 2026-11-30. N = 520: 509 accepted Q2 questions (numbers 1-509) plus candidates 510-520:

- 510: repeated_pole_step_symbolic
- 511: wn_scaling_claim
- 512: delay_bode_claim
- 513: observer_error_input_claim
- 514: derivative_kick_claim
- 515: discrete_feedback_symbolic
- 516: discrete_dc_gain_claim
- 517: lyapunov_derivative_symbolic
- 518: motor_constant_claim
- 519: sensitivity_symbolic
- 520: nyquist_circle_decision

Candidates placed in near-duplicate clusters: none

## Reply

VERDICT: FAIL

COUNTS
  N = 520
  Axis A: A9=70, A6=69, A1=65, A3=64, A8=58, A4=46, A10=43 (Other: Lyapunov and nonlinear analysis, describing functions, saturation, dead zone and backlash, actuator constraints, sensitivity and robustness), A7=41, A5=39, A2=25
  Axis B: B1=152, B3=113, B2=98, B4=70, B5=52, B6=35
  Axis C: C1=252, C2=197, C3=71
  Axis D: D1=245, D3=118, D4=91, D2=66

RULES
  R1 PASS — 10 distinct Axis A labels (A1 to A10)
  R2 PASS — largest Axis A share is A9 at 70/520 = 13.5%
  R3 PASS — largest Axis B share is B1 at 152/520 = 29.2%
  R4 FAIL — largest Axis C share is C1 at 252/520 = 48.5% (passes), but C3 is 71/520 = 13.7%, below the 15% minimum of 78
  R5 PASS — 4 distinct Axis D labels
  R6 PASS — 44/520 = 8.5% of questions are in near-duplicate clusters; the largest cluster has 3 questions

NEAR-DUPLICATE CLUSTERS
  4, 171 — real-axis breakaway point for a positive-gain root locus
  5, 175 — gain margin as a ratio at the phase crossover of a rational loop
  12, 172 — exact 2% settling time of a closed-loop step response
  22, 210 — gain on the root locus for complex poles with damping ratio 0.5
  31, 365 — delay endpoint at which a delayed loop first loses stability
  48, 191 — numeric real-axis intersection of the root-locus asymptotes
  104, 208 — state-feedback gains placing the closed-loop eigenvalues at specified locations
  161, 209 — phase margin to 4 significant figures (209 adds a delay)
  162, 364 — supremum stabilizing gain for a proportional loop with transport delay
  163, 173, 207 — supremum stabilizing gain of a sampled unity-feedback loop
  164, 178 — threshold gain K* and imaginary-axis crossing frequency for an open-loop-unstable plant
  166, 206 — compensator (K, zero or pole, third pole) placing two poles at -2±2j
  170, 205 — inner/outer block-diagram reduction to Y(s)/R(s)
  177, 204 — steady-state error under a ramp reference plus a constant input load
  203, 369 — supremum stabilizing proportional gain for a rational loop with one zero
  226, 384 — PD gains (kp, kd) placing a closed-loop pole pair
  249, 278 — phase of a pure time delay at a given frequency
  282, 401 — net clockwise encirclements of -1 on the Nyquist contour
  366, 377, 378 — closed-loop RHP pole count Z from a tabulated Nyquist locus
  367, 368 — value of a signal at a fixed time in a loop with an unstable pole-zero cancellation
  376, 380 — small-signal DC gain of a linearized nonlinear model

WHAT TO ADD
  - Difficulty (R4): the set needs more C3 questions. Either add at least 9 new C3 questions (N=529 needs 80), or convert at least 7 existing C1/C2 questions to C3, which brings C3 to 78/520. Aim for 12 to 15 to leave margin, because R4 is close to the threshold.
  - Where to take conversions from: questions 431 to 520 are almost entirely C1 classify or true/false items. Replacing several of them with C3 items also lowers the C1 share.
  - Topics for the new C3 questions: A2 (transfer functions, poles and zeros) is the thinnest topic at 25 and has almost no C3. A7 (state-space) and A5 (root locus) are also light on C3. About 3 to 4 C3 questions in each of A2, A7 and A5 would fill this.
  - Task type for the new questions: use B5 (design) or B6 (explain/justify), not B1. B6 is the least-used task type at 35, and B1 is already at 29%, so new numeric-compute questions would push R3 toward its limit.
  - Near-duplicates (R6 passes but is close at 44 of the 52 allowed): replace one member of several clusters with different question kinds. Good candidates are the delay-margin and delayed-gain pairs, the sampled-loop gain triple, and the tabulated-Nyquist triple. Do not add new variants of these patterns.
