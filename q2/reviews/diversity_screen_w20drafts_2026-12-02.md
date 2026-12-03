# Candidate diversity screen

Model: claude-opus-5-5 (fresh claude -p, no tools, one turn), 2026-11-30. N = 535: 516 accepted Q2 questions (numbers 1-516) plus candidates 517-535:

- 517: series_cancellation_structure_choice
- 518: pi_load_error_integral
- 519: resonant_peak_to_overshoot
- 520: smith_predictor_claims
- 521: measured_disturbance_feedforward
- 522: two_mass_antiresonance
- 523: motor_speed_load_offset
- 524: state_feedback_reference_gain
- 525: transition_matrix_to_tf
- 526: first_order_sensitivity_bound_claim
- 527: phase_margin_gain_then_ramp_error
- 528: bode_asymptote_identification
- 529: impulse_response_gain_at_frequency
- 530: linearized_input_loses_control
- 531: parameter_locus_form
- 532: negative_gain_locus_claim
- 533: sensitivity_spec_minimum_gain
- 534: ode_with_input_derivative_output_matrix
- 535: discrete_integrator_ramp_error

Candidates placed in near-duplicate clusters: ['bode_asymptote_identification', 'measured_disturbance_feedforward', 'ode_with_input_derivative_output_matrix', 'sensitivity_spec_minimum_gain']

## Reply

VERDICT: FAIL

COUNTS
  N = 535
  Axis A: A3=75, A6=75, A9=64, A1=55, A8=54, A7=52, A10=51 (nonlinear/Lyapunov analysis, describing functions, saturation/backlash/dead zone, switched and reset systems, robustness and sensitivity), A5=39, A4=36, A2=34
  Axis B: B1=164, B3=127, B2=113, B4=56, B5=41, B6=34
  Axis C: C1=250, C2=212, C3=73
  Axis D: D1=246, D3=116, D4=101, D2=72

RULES
  R1 PASS — 10 distinct Axis A labels used
  R2 PASS — largest Axis A share is A3 (tied with A6): 75/535 = 14.0%
  R3 PASS — largest Axis B share is B1: 164/535 = 30.7%
  R4 FAIL — largest Axis C share is C1: 250/535 = 46.7% (within limit), but C3 is only 73/535 = 13.6%, below the 15% minimum
  R5 PASS — 4 distinct Axis D labels used
  R6 PASS — 27/535 = 5.0% of questions sit in near-duplicate clusters; the largest cluster has 3 questions

NEAR-DUPLICATE CLUSTERS
  240, 533 — smallest K for L=K/s so that |S(j1)| ≤ 0.1 (the two questions are effectively identical)
  224, 228 — phase lag in degrees of a pure delay e^{-sτ} at a given frequency
  248, 528 — recover a minimum-phase G(s) from a straight-line Bode magnitude asymptote
  208, 266 — choose the root-locus gain K that puts a closed-loop pole at a specified real point
  270, 382 — decide whether a given numeric characteristic polynomial is asymptotically stable
  271, 393 — decide whether ẋ=Ax is asymptotically stable for a given numeric matrix A
  53, 486 — whether derivative-on-measurement avoids an impulse (derivative kick) at a reference step
  341, 349 — closed-loop RHP pole count Z from a tabulated Nyquist locus via Z=N+P (continuous vs discrete)
  167, 279 — gain and frequency at which root-locus branches cross the imaginary axis
  243, 371, 396 — stability interval or infimum of a single parameter from a third-order characteristic polynomial (Routh)
  19, 383 — |G(jω)|² as a rational function of ω for a given transfer function
  291, 521 — feedforward F(s) that cancels a measured disturbance's effect on the output
  193, 534 — output row (c0, c1) of a controllable-canonical realization

WHAT TO ADD
  - Difficulty (R4): C3 questions are under-represented at 73/535. Add at least 9 new C3 questions, which gives 82/544 = 15.1%. Alternatively, rewrite about 9 existing C1 questions into C3 versions. The C1 items are concentrated in questions 401–535, mostly single-step true/false claims and one-formula computations.
  - Topic for the new C3 questions: put them in the topics that have the fewest C3 items now: A2 transfer functions/poles/zeros, A4 stability tests, A5 root locus and A8 controller design. For example, use problems that combine two ideas or include a nonstandard feature such as a hidden cancellation, a parameter-dependent structure, or a combined spec.
  - Task type for the new C3 questions: favor B5 design-to-spec (41) and B6 explain/justify (34), which are the least used task types. Avoid B1 and B3, which are already the largest at 30.7% and 23.7%.
  - Representation for the new C3 questions: give the model as state-space matrices (D2), the least used representation at 72, where it suits the question.
  - Optional cleanup: merge or vary one member of each near-duplicate pair listed above, especially 240/533, which are identical. R6 currently passes, so this is not required.
