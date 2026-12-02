# Candidate diversity screen

Model: claude-opus-5-5 (fresh claude -p, no tools, one turn), 2026-11-30. N = 503: 494 accepted Q2 questions (numbers 1-494) plus candidates 495-503:

- 495: passive_lead_network_symbolic
- 496: complex_pair_locus_crossing_decision
- 497: gain_phase_margin_trend_claim
- 498: observability_velocity_decision
- 499: fir_poles_at_origin_claim
- 500: linearization_symbolic_sqrt
- 501: cancellation_values_tuple
- 502: resonance_decision
- 503: tf_state_count_claim

Candidates placed in near-duplicate clusters: none

## Reply

VERDICT: PASS

COUNTS
  N = 503
  Axis A: A6=67, A9=63, A3=57, A8=55, A7=51, A10=47 (Lyapunov/nonlinear analysis, actuator nonlinearities, robustness/sensitivity, fundamental limitations), A1=46, A2=41, A5=39, A4=37
  Axis B: B1=158, B3=103, B2=90, B4=70, B5=47, B6=35
  Axis C: C2=219, C1=184, C3=100
  Axis D: D1=239, D3=109, D4=86, D2=69

RULES
  R1 PASS — 10 distinct Axis A labels
  R2 PASS — largest Axis A share: A6 = 67/503 = 13.3%
  R3 PASS — largest Axis B share: B1 = 158/503 = 31.4%
  R4 PASS — largest Axis C share: C2 = 219/503 = 43.5%; C3 = 100/503 = 19.9%
  R5 PASS — 4 distinct Axis D labels
  R6 PASS — 38/503 = 7.6% in near-duplicate clusters; largest cluster has 3 questions

NEAR-DUPLICATE CLUSTERS
  2, 190, 413 — transfer function derived from given state equations
  5, 175 — exact gain margin ratio for a given rational loop
  6, 442 — true/false: is a two-state system with one unstable uncoupled mode stabilizable by state feedback
  31, 365 — largest delay that keeps a given loop stable
  48, 191 — real-axis intersection point (centroid) of root-locus asymptotes
  161, 209 — phase margin to 4 significant figures for a given loop
  162, 364 — supremum proportional gain for a loop with transport delay
  166, 206 — choose compensator gain and pole/zero so closed-loop poles are −2±2j, report (K, parameter, third pole)
  170, 205 — reduce a two-loop block diagram to a single closed-loop transfer function
  173, 207 — supremum gain for stability of a given discrete G(z) in unity feedback
  177, 204 — steady-state error for a ramp reference plus a constant input load under P control
  203, 369 — supremum stabilizing gain for a given higher-order rational loop
  215, 216 — constant input needed to hold a first-order physical model at a specified equilibrium
  226, 384 — PD gains for prescribed closed-loop pole locations on a double-pole plant
  249, 278 — phase contributed by a pure delay at a given frequency
  294, 404 — open interval of a gain parameter for stability from a parameterized characteristic polynomial
  366, 377, 378 — count of closed-loop RHP poles from a tabulated Nyquist locus
  376, 380 — small-signal DC gain of a model linearized about a given equilibrium
