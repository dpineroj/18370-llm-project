# Candidate diversity screen

Model: claude-opus-5-5 (fresh claude -p, no tools, one turn), 2026-11-30. N = 531: 518 accepted Q2 questions (numbers 1-518) plus candidates 519-531:

- 519: ramp_disturbance_pi_offset
- 520: lead_double_integrator_decision
- 521: ramp_hold_response_value
- 522: ic_plus_step_symbolic
- 523: sampling_rate_from_bandwidth
- 524: feedforward_plus_feedback_symbolic
- 525: delayed_step_response_value
- 526: filtered_derivative_hf_gain_symbolic
- 527: minimum_phase_from_ode_decision
- 528: multi_input_repeated_eigen_decision
- 529: saturated_feedback_equilibrium_class
- 530: state_choice_validity_decision
- 531: time_constant_design_step_error

Candidates placed in near-duplicate clusters: ['minimum_phase_from_ode_decision', 'multi_input_repeated_eigen_decision', 'saturated_feedback_equilibrium_class']

## Reply

VERDICT: FAIL

COUNTS
  N = 531
  Axis A: A6=72, A3=67, A9=67, A1=57, A8=56, A7=49, A10=46, A5=42, A4=41, A2=34
  Axis B: B1=157, B3=117, B2=101, B4=72, B5=50, B6=34
  Axis C: C1=257, C2=197, C3=77
  Axis D: D1=239, D3=119, D4=110, D2=63

RULES
  R1 PASS — 10 distinct Axis A labels used (A10 here covers nonlinear, Lyapunov, robustness, saturation and switching)
  R2 PASS — most common Axis A label is A6 with 72/531 = 13.6%
  R3 PASS — most common Axis B label is B1 with 157/531 = 29.6%
  R4 FAIL — most common Axis C label is C1 with 257/531 = 48.4% (passes), but C3 is only 77/531 = 14.5% (below 15%)
  R5 PASS — 4 distinct Axis D labels used
  R6 FAIL — 62/531 = 11.7% of questions sit in near-duplicate clusters (above 10%); the largest cluster has 3 questions (passes)

NEAR-DUPLICATE CLUSTERS
  2, 190, 413 — state-space model converted to a transfer function Y/U
  4, 171 — real-axis breakaway point of a root locus
  5, 175 — gain margin as a ratio for a three-pole loop
  6, 442 — can state feedback stabilize a system with an uncontrollable mode (true/false)
  12, 172 — exact 2% settling time of a step response
  24, 211 — parameter value that makes the (A,B) pair uncontrollable
  31, 365 — maximum transport delay before closed-loop instability
  38, 382 — partial-fraction coefficient of one exponential mode in a time response
  48, 191 — real-axis centroid of the root-locus asymptotes
  104, 208 — state-feedback gains that place specified closed-loop poles
  161, 209 — numerical phase margin of a given loop
  162, 364 — supremum of the stabilizing proportional gain for a loop with delay
  164, 178 — threshold gain K* and imaginary-axis crossing frequency for an open-loop unstable plant
  166, 206 — compensator gain and zero/pole that place poles at −2±2j, plus the third pole
  170, 205 — reduced Y/R for a block diagram with an inner loop
  173, 207 — supremum of the stabilizing gain for a given discrete G(z) with one zero and two poles
  177, 204 — steady-state error under a ramp reference plus a constant input load
  203, 369 — supremum of the stabilizing proportional gain for a rational loop, to 4 significant figures
  224, 235 — zeros of a PI/PID controller
  226, 384 — PD gains that give specified closed-loop pole locations
  249, 278 — phase contributed by a pure delay at one frequency
  252, 527 — minimum-phase classification of a transfer function
  282, 401 — net clockwise Nyquist encirclements of −1
  294, 404, 430 — open interval of a parameter that gives Routh stability
  366, 377, 378 — closed-loop RHP pole count Z from a tabulated Nyquist plot
  367, 368 — value at a given time of an internal signal after an input-disturbance step, with a cancelled unstable pole
  376, 380 — small-signal DC gain of a linearized nonlinear model
  402, 528 — controllability of a given (A,B) pair (true/false)
  486, 507, 529 — Lyapunov classification of an equilibrium with the same three answer options

WHAT TO ADD
  - Difficulty (R4): C3 is short by about 3 questions. With N = 531, C3 needs at least 80. You can fix this by adding about 6 new C3 questions, or by turning about 3–4 existing C1 questions into C3. C3 is especially thin in A2 (transfer functions), A7 (state-space) and A8 (controller design). Questions 401–531 contain no C3 at all.
  - Near-duplicates (R6): cluster membership has to come down from 62 to at most 53. Rewrite (or delete) one member of at least 5 of the two-question clusters listed above, so the rewritten question asks for a different quantity or uses a different task type. Good candidates are 204, 206, 207, 209, 365, 380 and 384.
  - Efficient combined fix: rewrite about 6 near-duplicate members as new C3 questions. Give them task types other than B1 (preferably B5 design or B6 justification) and a topic from A2, A7 or A8. That would bring C3 to about 83 (15.6%) and cluster membership to about 50 (9.4%), which passes both rules.
  - Optional balance: B1 (29.6%) and B3 (22%) are within limits but dominant. When you rewrite or add questions, favour B5 and B6 over more B1 or true/false items. Also favour D2 (state-space matrices), which is the least used representation at 63.
