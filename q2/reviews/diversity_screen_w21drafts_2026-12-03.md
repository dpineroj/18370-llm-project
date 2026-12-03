# Candidate diversity screen

Model: claude-opus-5-5 (fresh claude -p, no tools, one turn), 2026-11-30. N = 526: 516 accepted Q2 questions (numbers 1-516) plus candidates 517-526:

- 517: lead_max_phase_placement
- 518: ss_zeros_with_feedthrough
- 519: cubic_region_of_attraction
- 520: sensitivity_peak_guaranteed_margins
- 521: gear_reflected_inertia_time_constant
- 522: cascade_inner_integrator_claim
- 523: eigenvector_initial_condition_response
- 524: feedback_gain_variation_dc
- 525: two_loop_signal_flow_tf
- 526: closed_loop_pole_sum_third_pole

Candidates placed in near-duplicate clusters: ['cubic_region_of_attraction', 'lead_max_phase_placement']

## Reply

VERDICT: PASS

COUNTS
  N = 526
  Axis A: A3=76, A6=65, A1=63, A9=63, A10=60 (Other: nonlinear and Lyapunov stability, robustness, saturation and anti-windup, describing functions, switched and hybrid systems), A8=55, A7=50, A5=38, A4=32, A2=24
  Axis B: B1=155, B3=119, B2=105, B4=62, B5=51, B6=34
  Axis C: C1=226, C2=200, C3=100
  Axis D: D1=237, D3=116, D4=99, D2=74

RULES
  R1 PASS — 10 distinct Axis A labels
  R2 PASS — largest Axis A share is A3 at 76/526 = 14.4%
  R3 PASS — largest Axis B share is B1 at 155/526 = 29.5%
  R4 PASS — largest Axis C share is C1 at 226/526 = 43.0%; C3 is 100/526 = 19.0%
  R5 PASS — 4 distinct Axis D labels
  R6 PASS — 33/526 = 6.3% in clusters; largest cluster has 3 questions

NEAR-DUPLICATE CLUSTERS
  27, 155, 340 — delay margin: the supremum transport delay that keeps a unity-feedback loop stable
  243, 371, 396 — the parameter range that keeps a cubic characteristic polynomial Hurwitz (Routh test)
  31, 195, 196 — the constant actuator input that holds a physical model at a given equilibrium
  341, 349 — count closed-loop unstable poles Z from a tabulated Nyquist locus using Z=N+P
  259, 368 — the net clockwise encirclement count of -1 by a full Nyquist plot
  270, 382 — true/false: is a given characteristic polynomial Hurwitz
  271, 393 — true/false: is ẋ=Ax asymptotically stable for a given constant matrix
  131, 421 — true/false: can a two-state Jordan-type matrix be diagonalized by similarity
  236, 519 — the region of attraction of the origin for ẋ = -ax + x³
  472, 506 — classify an equilibrium of a second-order nonlinear oscillator as unstable or stable
  54, 509 — the smallest number of controller integrators needed for zero steady-state error to a polynomial reference
  258, 367 — the 0 dB crossing frequency of a straight-line Bode magnitude asymptote
  99, 189 — state-feedback gains that place closed-loop poles at specified locations
  18, 517 — place a lead compensator's zero and pole so maximum phase lead occurs at a given frequency
  11, 210 — choose a feedback gain that makes the closed loop critically damped (repeated real pole)
