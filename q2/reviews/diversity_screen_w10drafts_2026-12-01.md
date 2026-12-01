# Candidate diversity screen

Model: claude-opus-5-5 (fresh claude -p, no tools, one turn), 2026-11-30. N = 474: 464 accepted Q2 questions (numbers 1-464) plus candidates 465-474:

- 465: impulse_area_symbolic
- 466: double_integrator_zero_interval
- 467: ode_to_tf_symbolic
- 468: state_feedback_zeros_claim
- 469: observer_charpoly_symbolic
- 470: lead_effect_claims
- 471: odd_nonlinearity_df_real_claim
- 472: zoh_zero_preservation_claim
- 473: breakaway_count_classification
- 474: tf_initial_condition_claim

Candidates placed in near-duplicate clusters: none

## Reply

VERDICT: PASS

COUNTS
  N = 474
  Axis A: A6=61, A9=58, A3=53, A10=52, A8=48, A7=47, A1=44, A4=38, A2=37, A5=36
  Axis B: B1=152, B2=85, B3=82, B4=66, B5=54, B6=35
  Axis C: C1=199, C2=190, C3=85
  Axis D: D1=220, D3=99, D4=89, D2=66

RULES
  R1 PASS — 10 distinct Axis A labels
  R2 PASS — largest Axis A share is A6 at 61/474 = 12.9%
  R3 PASS — largest Axis B share is B1 at 152/474 = 32.1%
  R4 PASS — largest Axis C share is C1 at 199/474 = 42.0%; C3 is 85/474 = 17.9%
  R5 PASS — 4 distinct Axis D labels
  R6 PASS — 44/474 = 9.3% in near-duplicate clusters; largest cluster has 3 questions

NEAR-DUPLICATE CLUSTERS
  2, 190 — the transfer function Y/U derived from a two-state state-space model
  4, 171 — the real-axis breakaway point of a root locus with one finite zero
  5, 175 — the gain margin as a ratio for a rational loop with three poles
  12, 172 — the exact 2% settling time of a closed-loop step response
  31, 365 — the largest delay keeping a unity-feedback loop stable
  47, 370 — the frequency of the sustained oscillation at the stability boundary
  48, 191 — the real-axis point where the root-locus asymptotes meet
  161, 209 — the phase margin in degrees to 4 significant figures
  162, 364 — the supremum stabilizing gain for a loop with a transport delay
  163, 173, 207 — the supremum stabilizing gain for a sampled-data loop
  164, 167, 178 — the critical gain and imaginary-axis crossing frequency, from Routh
  166, 206 — the compensator gain, the zero or pole, and the third pole that place two poles at −2±2j
  170, 205 — Y/R from a block diagram with nested inner and outer loops
  177, 204 — the steady-state error of a P-controlled type-1 loop under a ramp reference plus a constant input load
  203, 369 — the supremum stabilizing gain for a rational loop with one zero
  226, 384 — the PD gains that place the closed-loop poles of a second-order plant
  249, 278 — the phase lag of a pure time delay at a given frequency
  294, 404, 430 — the open interval of a parameter that gives a stable characteristic polynomial
  366, 377, 378 — the closed-loop RHP pole count Z from a tabulated Nyquist plot
  376, 380 — the small-signal DC gain of a nonlinear model linearized at an equilibrium
