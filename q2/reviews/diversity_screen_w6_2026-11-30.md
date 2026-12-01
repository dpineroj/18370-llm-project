# Candidate diversity screen

Model: claude-opus-5-5 (fresh claude -p, no tools, one turn), 2026-11-30. N = 425: 413 accepted Q2 questions (numbers 1-413) plus candidates 414-425:

- 414: modeling.two_tank_series_symbolic
- 415: design.spring_stiffness_for_frequency
- 416: transfer.properness_classification
- 417: transfer.closed_loop_zero_claim
- 418: response.zero_overshoot_decision
- 419: stability.positive_coefficient_claim
- 420: locus.complex_point_membership
- 421: frequency.phase_expression_symbolic
- 422: frequency.loop_gain_above_unity_band
- 423: design.integral_action_claims
- 424: sampling.sampled_exponential_ztransform
- 425: sampling.aliasing_decision

Candidates placed in near-duplicate clusters: ['locus.complex_point_membership']

## Reply

VERDICT: FAIL

COUNTS
  N = 425
  Axis A: A6=58, A9=53, A8=50, A3=47, A1=46, A7=38, A4=35, A5=35, A10=33, A2=30
  Axis B: B1=145, B2=73, B4=63, B3=55, B5=55, B6=34
  Axis C: C2=181, C1=169, C3=75
  Axis D: D1=197, D3=98, D4=75, D2=55

RULES
  R1 PASS — 10 distinct Axis A labels used
  R2 PASS — most common Axis A label is A6 at 58/425 = 13.6%
  R3 PASS — most common Axis B label is B1 at 145/425 = 34.1%
  R4 PASS — most common Axis C label is C2 at 181/425 = 42.6%; C3 is 75/425 = 17.6%
  R5 PASS — 4 distinct Axis D labels used
  R6 FAIL — 59/425 = 13.9% of questions are in near-duplicate clusters; the largest cluster has 3 questions

NEAR-DUPLICATE CLUSTERS
  2, 190, 413 — transfer function Y/U from a two-state state-space model
  164, 178, 303 — threshold gain K* (stable exactly above it) and imaginary-axis crossing frequency for an open-loop-unstable plant
  366, 377, 378 — count of closed-loop RHP poles Z from a tabulated Nyquist plot
  4, 171 — numerical root-locus breakaway point between two real poles
  5, 175 — gain margin as a ratio 1/|L(jω180)| for a third-order loop
  8, 327 — whether the exact inverse of a biproper transfer function with a RHP zero is causal and BIBO stable
  14, 420 — whether a given point lies on the positive-gain root locus
  22, 210 — gain (and pole location) on the root locus at damping ratio 0.5
  24, 211 — parameter value that makes a two-state pair uncontrollable
  31, 365 — maximum transport delay before loss of closed-loop stability
  38, 382 — partial-fraction coefficient of a given exponential mode in a time response
  48, 191 — real-axis centroid of the root-locus asymptotes
  124, 242 — stability bound on a parameter of a discrete second-order characteristic polynomial
  161, 209 — numerical phase margin of a given loop
  162, 364 — supremum of proportional gain for a loop with a transport delay
  166, 206 — gain, compensator zero/pole and third pole for placing closed-loop poles at −2±2j
  170, 205 — reduce an inner-loop/outer-loop block diagram to Y(s)/R(s)
  173, 207 — supremum of gain for a discrete second-order loop G(z) with one zero
  177, 204 — steady-state error for a ramp reference plus a constant input load under P control
  203, 369 — supremum of stabilizing proportional gain for a higher-order loop (Routh)
  215, 216 — constant actuator input that holds a first-order physical model at a steady state
  224, 235 — finite zero(s) of a PI/PID controller
  226, 384 — PD gains that place closed-loop poles at a specified location
  229, 289 — gain that puts a closed-loop pole at a specified real point
  249, 278 — phase contributed by a pure delay at a given frequency
  282, 401 — net clockwise encirclements of −1 by a full Nyquist plot
  294, 404 — open interval of a gain parameter that gives a stable characteristic polynomial
  376, 380 — small-signal DC gain of a linearized nonlinear model about an equilibrium

WHAT TO ADD
  - Near-duplicates (R6): 59 questions sit in clusters, and the limit is 42 at N = 425. Replace one member of at least 9 of the two-question clusters, or reduce the three-question clusters to one member each and replace a further 6 pairs. Each replacement should ask for a different quantity, not the same quantity with new numbers. The most repetitive families are the supremum-gain or stability-range questions (162/364, 173/207, 203/369, 294/404, 124/242, 164/178/303) and the tabulated-Nyquist Z questions (366/377/378). Replace these first.
  - Task type: B1 (compute a number) is 34.1%, just under the 35% cap. Replacements should not be B1. Prefer B6 (explain or justify, currently the rarest at 8%), B5 (design to a specification) or B3 (classify or decide). About 10 to 15 of the replacements should be B6 or B5.
  - Difficulty: keep C3 at or above 15%. Make about half of the replacements C3, for example by combining two topics or adding a nonstandard feature.
  - Representation: D2 (state-space matrices) is the least used at 13%. Give about 5 replacements in state-space form, especially for the controllability, observability and design families.
  - Topic: A2 (transfer functions, poles and zeros) and A10 are the least used topics. When you replace cluster members drawn from A4, A5 or A6, move a few of them toward A2 or A7.
