# Candidate diversity screen

Model: claude-opus-5-5 (fresh claude -p, no tools, one turn), 2026-11-30. N = 446: 430 accepted Q2 questions (numbers 1-430) plus candidates 431-446:

- 431: locus_rule_claims
- 432: positive_margins_claim
- 433: uncontrollable_eigenvalue_claim
- 434: lead_lag_classification
- 435: backward_euler_symbolic
- 436: discretization_stability_claims
- 437: cubic_scalar_stability
- 438: integrator_crossover_gain
- 439: interconnection_stability_claims
- 440: proportional_gain_step_error
- 441: locus_rhp_decision
- 442: torsional_tf_symbolic
- 443: linearization_claim
- 444: bode_corner_count
- 445: time_constant_from_pole
- 446: dc_gain_sign_decision

Candidates placed in near-duplicate clusters: ['dc_gain_sign_decision', 'integrator_crossover_gain', 'locus_rhp_decision']

## Reply

VERDICT: FAIL

COUNTS
  N = 446
  Axis A: A6=59, A8=56, A9=53, A1=49, A3=46, A10=42 (Lyapunov/nonlinear stability, describing functions, saturation/backlash/dead zone, robustness/small-gain, sector conditions, internal stability, switched/reset systems, actuator allocation), A7=40, A4=37, A5=37, A2=27
  Axis B: B1=150, B2=77, B4=66, B3=62, B5=57, B6=34
  Axis C: C2=194, C1=166, C3=86
  Axis D: D1=207, D3=98, D4=80, D2=61

RULES
  R1 PASS — 10 distinct Axis A labels used
  R2 PASS — largest Axis A share is A6 at 59/446 = 13.2%
  R3 PASS — largest Axis B share is B1 at 150/446 = 33.6%
  R4 PASS — largest Axis C share is C2 at 194/446 = 43.5%; C3 share is 86/446 = 19.3%
  R5 PASS — 4 distinct Axis D labels used
  R6 FAIL — 47/446 = 10.5% of questions sit in near-duplicate clusters; the largest cluster has 8 questions

NEAR-DUPLICATE CLUSTERS
  203, 222, 264, 265, 294, 369, 404, 430 — each asks for the stability boundary or stable interval of one gain or parameter, found from a Routh-type test on a given polynomial or loop (A4/B4)
  366, 377, 378 — each asks for the closed-loop RHP pole count Z from a tabulated continuous-time Nyquist locus (A6/B1)
  162, 364 — supremum of the stabilizing proportional gain for a loop with transport delay (A6/B4)
  31, 365 — largest tolerable delay before the loop loses stability (A6/B4)
  173, 207 — exact supremum of the stabilizing gain for a given second-order G(z) with one zero (A9/B4)
  177, 204 — steady-state error for a ramp reference plus a constant input load under P control (A3/B1)
  166, 206 — first-order compensator gain and parameter placing two poles at −2±2j, plus the third pole (A8/B5)
  161, 209 — numerical phase margin of a given loop to 4 significant figures (A6/B1)
  5, 175 — exact gain margin of a given third-order loop (A6/B1)
  4, 171 — real-axis breakaway point between two open-loop poles (A5/B1)
  48, 191 — real-axis intersection of the root-locus asymptotes (A5/B1)
  226, 384 — PD gains (k_p, k_d) placing a specified complex pole pair on a second-order plant (A8/B5)
  376, 380 — small-signal DC gain δy/δu of a nonlinear model linearized at an equilibrium (A1/B1)
  190, 413 — transfer function of a two-state companion-form state-space model (A7/B2)
  24, 211 — parameter value in the input vector that makes a two-state pair uncontrollable (A7/B4)
  249, 278 — phase contributed by a pure time delay at a given frequency (A6/B1)
  298, 438 — gain K for which K/s has unity magnitude at a given frequency (A8/B5)
  292, 441 — true/false: closed loop with a given L(s) is stable for every K > 0 (A4/B3)
  229, 289 — gain K that places a closed-loop pole at a specified real point (A5/B5)
  22, 210 — gain placing a complex pole pair on the locus at damping ratio 0.5 (A5/B5)

WHAT TO ADD
  - Fix R6. Cut the stability-boundary cluster (203, 222, 264, 265, 294, 369, 404, 430) to at most 3 questions by removing or replacing about 5. That alone brings the clustered share to roughly 42/446 = 9.4%.
  - For more margin, rewrite one member of 3–4 of the pairs listed above so it asks for a different quantity or task type. Do not just change the numbers.
  - Use the replacements to fill the thinnest areas:
    - about 3 questions on A2 (transfer functions, poles and zeros, currently 27 and the lowest topic count);
    - about 2 questions on A4 or A5 that ask the student to explain or justify (B6) rather than compute a threshold.
  - Give the replacements state-space (D2) or verbal (D4) settings where possible. Transfer-function models (D1) already make up 46% of the set.
  - Keep new questions off B1. Numerical-value questions are at 33.6%, close to the 35% cap; target B6 or B3 instead.
