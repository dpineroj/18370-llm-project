# Candidate diversity screen

Model: claude-opus-5-5 (fresh claude -p, no tools, one turn), 2026-11-30. N = 478: 464 accepted Q2 questions (numbers 1-464) plus candidates 465-478:

- 465: parallel_difference_symbolic
- 466: rate_feedback_symbolic
- 467: impulse_decay_bibo_claim
- 468: cubic_decay_stability_class
- 469: relay_describing_function_symbolic
- 470: system_type_classification
- 471: minimal_realization_decision
- 472: tustin_first_order_symbolic
- 473: fir_cancellation_bibo_decision
- 474: breakaway_gain_symbolic
- 475: schur_matrix_decision
- 476: undershoot_decision
- 477: isolated_equilibria_claim
- 478: impulse_area_symbolic

Candidates placed in near-duplicate clusters: ['cubic_decay_stability_class', 'impulse_area_symbolic', 'tustin_first_order_symbolic']

## Reply

VERDICT: FAIL

COUNTS
  N = 478
  Axis A: A6=65, A9=59, A1=56, A3=54, A8=53, A10=48 (Other: Lyapunov/nonlinear analysis, robustness/sensitivity, saturation/backlash/relays), A7=43, A4=40, A5=37, A2=23
  Axis B: B1=155, B2=87, B3=84, B4=70, B5=48, B6=34
  Axis C: C1=201, C2=199, C3=78
  Axis D: D1=225, D3=110, D4=83, D2=60

RULES
  R1 PASS — 10 distinct Axis A labels used
  R2 PASS — largest Axis A label is A6 at 65/478 = 13.6%
  R3 PASS — largest Axis B label is B1 at 155/478 = 32.4%
  R4 PASS — largest Axis C label is C1 at 201/478 = 42.1%; C3 is 78/478 = 16.3%
  R5 PASS — 4 distinct Axis D labels used
  R6 FAIL — 64/478 = 13.4% in near-duplicate clusters; largest cluster has 4 questions

NEAR-DUPLICATE CLUSTERS
  366, 377, 378, 379 — read a tabulated Nyquist locus and report closed-loop RHP pole count Z = N + P
  163, 173, 207 — supremum of stabilizing gain K for a sampled/discrete unity-feedback loop
  123, 446, 468 — whether the equilibrium of ẋ = −c·x³ is asymptotically or exponentially stable
  162, 364 — supremum of proportional gain K for a second-order loop with transport delay
  31, 365 — delay margin: largest transport delay before loss of closed-loop stability
  161, 209 — phase margin of a given loop, reported to 4 significant figures
  5, 175 — exact gain margin 1/|L(jω₁₈₀)| of a third-order loop
  166, 206 — choose (K, compensator parameter) to place −2±2j and report the third pole
  177, 204 — steady-state error of a type-1 loop under ramp reference plus constant input load
  22, 210 — root-locus gain giving a specified damping ratio for the complex pair
  376, 380 — small-signal DC gain δy/δu of a linearized nonlinear model
  38, 382 — coefficient of one exponential mode in a partial-fraction time response
  226, 384 — PD gains (kp, kd) placing the closed-loop poles at specified locations
  282, 401 — net clockwise encirclements of −1 by a full Nyquist plot
  367, 368 — response at a fixed time to a step input disturbance, in a loop with an unstable pole-zero cancellation
  48, 191 — real-axis centroid of the root-locus asymptotes
  4, 171 — real-axis breakaway point between two open-loop poles
  12, 172 — exact 2% settling time of a step response
  20, 374 — steady-state tracking error to a unit ramp
  23, 417 — squared magnitude |G(jω)|² as a rational function of ω
  190, 413 — transfer function from given state-space matrices
  141, 472 — bilinear (Tustin) discretization of a continuous transfer function
  294, 404 — open interval of a gain parameter giving a Hurwitz characteristic polynomial
  6, 442 — true/false: can state feedback stabilize a two-state system with one uncontrollable mode
  137, 456 — whether a Jordan-type 2×2 state matrix is diagonalizable by similarity
  24, 211 — parameter value making a two-state input pair uncontrollable
  47, 370 — frequency of the sustained oscillation at the marginal-stability gain
  170, 205 — Y/R of a nested inner/outer loop block diagram
  256, 263 — Y/R of a cascade or parallel combination of simple blocks
  203, 369 — supremum of stabilizing proportional gain for a loop with one finite zero

WHAT TO ADD
  - The only failing rule is R6. Adding new questions alone is not a practical fix: with 64 clustered questions, N would have to reach about 640 for the cluster share to fall to 10%.
  - Break up the 4-question Nyquist-table cluster (366, 377, 378, 379). Replace at least one of them with a question on a different topic or task type, for example an explanation (B6) or a design (B5) task. That brings the cluster to size 3 and the clustered count to 61.
  - Then dissolve at least 7 of the 2-question clusters, so the clustered count falls to 47 or fewer (≤10% of 478). Do this by replacing one member of each pair with a question that asks for a different quantity or uses a different task type. Good candidates are the pairs that merely re-pose an earlier question with distractor text: 161/209, 162/364, 166/206, 177/204, 173/207, 203/369, 22/210, 376/380 and 226/384. Also shrink the 163/173/207 and 123/446/468 triples to pairs or singletons.
  - Choose the replacements so the near-pass margins on other rules are protected:
    - B1 is at 32.4% against a 35% cap, so do not make the replacements numerical-computation (B1) questions. Prefer B6 (explain/justify, only 34 questions), B5 (design, 48) or B4 (parameter range/condition).
    - C3 is at 16.3% against a 15% floor, so make roughly half of the replacements C3. Avoid C1.
    - Where it fits, use A2 (transfer functions, poles and zeros; least-used topic at 23) and D2 (state-space given; least-used representation at 60).
