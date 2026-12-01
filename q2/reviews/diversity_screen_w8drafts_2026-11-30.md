# Candidate diversity screen

Model: claude-opus-5-5 (fresh claude -p, no tools, one turn), 2026-11-30. N = 454: 440 accepted Q2 questions (numbers 1-440) plus candidates 441-454:

- 441: system_class_lti
- 442: lossy_integrator_opamp
- 443: stability_type_classification
- 444: damping_class
- 445: trace_det_claim
- 446: diagonalizable_decision
- 447: pid_term_claims
- 448: zoh_integrator_symbolic
- 449: phase_portrait_class
- 450: unstable_cancellation_claim
- 451: similarity_claims
- 452: superposition_ic_claim
- 453: negative_axis_crossing
- 454: settling_comparison

Candidates placed in near-duplicate clusters: ['lossy_integrator_opamp']

## Reply

VERDICT: FAIL

COUNTS
  N = 454
  Axis A: A6=64, A8=55, A1=52, A3=52, A9=51, A10=46 (nonlinear/Lyapunov/robustness/switched systems), A7=38, A5=36, A4=32, A2=28
  Axis B: B1=155, B2=78, B3=69, B4=67, B5=50, B6=35
  Axis C: C2=190, C1=186, C3=78
  Axis D: D1=209, D3=101, D4=82, D2=62

RULES
  R1 PASS — 10 distinct Axis A labels
  R2 PASS — largest Axis A share is A6 = 64/454 = 14.1%
  R3 PASS — largest Axis B share is B1 = 155/454 = 34.1% (just under the 35% limit)
  R4 PASS — largest Axis C share is C2 = 190/454 = 41.9%; C3 = 78/454 = 17.2%
  R5 PASS — 4 distinct Axis D labels
  R6 FAIL — 60/454 = 13.2% of questions sit in near-duplicate clusters, and two clusters have 4 questions

NEAR-DUPLICATE CLUSTERS
  124, 163, 173, 207 — supremum or maximum proportional gain for stability of a discrete-time loop (A9, B4)
  366, 377, 378, 379 — closed-loop RHP pole count Z from a tabulated Nyquist locus (A6, B1)
  245, 249, 278 — phase contributed by a pure delay at a given frequency (A6, B1)
  48, 191, 405 — root-locus asymptote centroid (A5, B1)
  2, 190, 413 — transfer function from given state equations (A2, B2)
  294, 404, 430 — open stability interval of a parameter from Routh conditions (A4, B4)
  203, 369 — supremum proportional gain for stability of a delay-free continuous loop (A4, B4)
  164, 178 — threshold K* and imaginary-axis crossing frequency for an open-loop-unstable plant (A4, B4)
  264, 265 — infimum of a parameter for stability from Routh conditions (A4, B4)
  162, 364 — supremum gain for stability of a loop with transport delay (A6, B4)
  31, 365 — delay margin (supremum delay for stability) (A6, B4)
  161, 209 — numerical phase margin from a given loop (A6, B1)
  5, 175 — gain margin as a ratio at the phase crossover (A6, B1)
  4, 171 — real-axis breakaway point of the root locus (A5, B1)
  166, 206 — lead-type compensator gain, zero or pole, plus third pole, to place a pair at -2±2j (A8, B5)
  226, 384 — PD gains to place closed-loop poles (A8, B5)
  229, 289 — gain placing a closed-loop pole at a specified real point (A5, B5)
  177, 204 — steady-state ramp error with a constant input load under P control (A3, B1)
  170, 205 — block-diagram reduction of nested inner and outer loops to Y/R (A1, B2)
  376, 380 — small-signal DC gain of a linearized nonlinear model (A1, B1)
  12, 172 — exact 2% settling time of a step response (A3, B1)
  24, 211 — parameter value making a state-space pair uncontrollable (A7, B4)
  223, 442 — op-amp circuit transfer function Vo/Vi (A1, B2)
  293, 416 — classify whether a given characteristic polynomial is stable (A4, B3)
  295, 427 — classify asymptotic stability from a given state matrix (A4, B3)
  262, 267 — entry of a Lyapunov-equation solution P (A10, B1)

WHAT TO ADD
  - Over-represented: near-duplicates. The cap is 45 clustered questions (10% of 454), so take at least 15 questions out of clusters. Also break up both 4-question clusters.
    - Keep at most 3 of 124/163/173/207, and at most 3 of 366/377/378/379. Ideally keep only 1–2 of each.
    - Keep 1 member of each of these clusters: delay-phase (245/249/278), centroid (48/191/405), state-space-to-TF (2/190/413) and Routh-interval (294/404/430).
    - Remove one member from at least 5 of the two-question clusters, for example 369, 365, 209, 206 and 204.
  - Replace the removed questions with non-duplicate questions. Point them at the thinnest categories so the other rules do not slip:
    - About 6 questions on A2 (transfer functions, poles and zeros), the least-used topic at 28. Examples: pole-zero cancellation effects, effect of zero location on response, residues, relative degree.
    - About 5 questions of task type B6 (explain or justify), the least-used task type at 35. Spread them over A2, A4 and A8, which currently have few or no B6 items.
    - About 5 questions given in D2 form (explicit A, B, C, D matrices), the least-used representation at 62. Spread them over A4, A8 and A9 rather than A7.
    - Make most replacements C3, to keep the C3 share above 15%.
  - Task type B1 (compute a number) is at 34.1%, just under the 35% cap, so none of the replacements should be B1. For a safe margin, also convert about 10 of the remaining single-number questions to B3, B4 or B6 versions. Good candidates are the many "give the exact value" items in A3, A6 and A1.
