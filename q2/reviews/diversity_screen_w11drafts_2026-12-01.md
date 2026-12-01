# Candidate diversity screen

Model: claude-opus-5-5 (fresh claude -p, no tools, one turn), 2026-11-30. N = 485: 474 accepted Q2 questions (numbers 1-474) plus candidates 475-485:

- 475: allpass_decision
- 476: fvt_applicability_decision
- 477: jordan_zero_stability_classification
- 478: zero_error_controller_choice
- 479: inverse_ztransform_symbolic
- 480: rc_ladder_symbolic
- 481: transmission_zero_blocking_decision
- 482: pi_form_conversion_symbolic
- 483: discrete_causality_decision
- 484: error_class_choice
- 485: bibo_vs_internal_decision

Candidates placed in near-duplicate clusters: none

## Reply

VERDICT: FAIL

COUNTS
  N = 485
  Axis A: A6=68, A9=60, A3=58, A8=54, A1=51, A4=45, A7=43, A5=38, A10=38, A2=30
  Axis B: B1=164, B3=91, B2=86, B4=60, B5=50, B6=34
  Axis C: C1=222, C2=194, C3=69
  Axis D: D1=226, D3=102, D4=89, D2=68

RULES
  R1 PASS — 10 distinct Axis A labels used
  R2 PASS — most common Axis A label is A6 at 68/485 = 14.0%
  R3 PASS — most common Axis B label is B1 at 164/485 = 33.8%
  R4 FAIL — most common Axis C label is C1 at 222/485 = 45.8%; C3 is 69/485 = 14.2%, below the 15% minimum
  R5 PASS — 4 distinct Axis D labels used
  R6 FAIL — 49/485 = 10.1% of questions sit in near-duplicate clusters; the largest cluster has 4 questions

NEAR-DUPLICATE CLUSTERS
  366, 377, 378, 379 — count closed-loop RHP poles Z from a tabulated Nyquist locus using Z = N + P
  163, 173, 207 — supremum of stabilizing proportional gain for a sampled/discrete loop
  2, 190, 413 — derive Y(s)/U(s) from a two-state state-space model
  294, 404, 430 — exact open interval of a parameter giving closed-loop stability
  162, 364 — supremum of stabilizing gain K for a loop with pure delay
  203, 369 — supremum of stabilizing gain K via Routh for a rational loop
  164, 178 — threshold gain K* and imaginary-axis crossing frequency for an open-loop-unstable plant
  5, 175 — gain margin as a plain ratio for a rational loop
  161, 209 — phase margin to 4 significant figures for a given L(s)
  48, 191 — real-axis intersection of root-locus asymptotes
  4, 171 — real-axis breakaway point between two open-loop poles
  180, 303 — gain and frequency at which root-locus branches cross the imaginary axis
  177, 204 — steady-state error for a ramp reference plus constant input load under P control
  166, 206 — lead-type compensator (K, pole/zero, s3) placing two poles at −2 ± 2j
  226, 384 — PD gains for specified closed-loop pole locations
  170, 205 — reduce a block diagram with inner loop and feedforward/outer loop to Y/R
  249, 278 — phase contributed by a pure delay at a given frequency
  282, 401 — net clockwise encirclements of −1 for a given L(s)
  376, 380 — small-signal DC gain of a nonlinear model linearized at an equilibrium
  264, 265 — infimum of a parameter for closed-loop stability (low-order polynomial)
  6, 442 — can state feedback stabilize a system with one uncontrollable mode (true/false)
  295, 427 — is a given state matrix's origin asymptotically stable (true/false)

WHAT TO ADD
  - Difficulty (R4): add at least 4 C3 questions to reach 15%. Aim for about 10–15 so the set has some margin. Many of questions 433–485 are single-step C1 true/false items. Replace some of those with C3 items rather than only adding.
  - Where to put the new C3 questions: Root locus (A5), transfer functions (A2), discrete-time (A9) and controller design (A8) are thin at C3. Good fits are design problems (B5) or justify problems (B6) that combine two ideas. Examples are a design that must satisfy a frequency spec and a time-domain spec together, or a stability argument that has to handle a hidden or cancelled mode.
  - Task type (R3): B1 is at 33.8%, just under the 35% cap. Don't make the new questions B1 numerical computations. Favor B5, B6 and B4.
  - Near-duplicates, cluster size (R6): break up the 4-question Nyquist-table cluster (366/377/378/379). Rewrite one or two of them to ask for something else, such as the gain range for stability from the table, or a gain/phase margin read from the table.
  - Near-duplicates, overall share (R6): rewrite or remove at least one more question from the two-member clusters to get at or below 10%. About 6–10 is safer. Rewrite rather than delete, so the C3 fix is not undone. The easiest candidates are the repeated "supremum stabilizing gain" items (162/364, 203/369, 163/173/207) and the repeated "derive TF from state space" items (2/190/413). Give them different task types (design, justify, or find a range) instead of the same computed quantity.
