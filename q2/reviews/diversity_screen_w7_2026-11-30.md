# Candidate diversity screen

Model: claude-opus-5-5 (fresh claude -p, no tools, one turn), 2026-11-30. N = 452: 440 accepted Q2 questions (numbers 1-440) plus candidates 441-452:

- 441: d467
- 442: d468
- 443: d469
- 444: d470
- 445: d471
- 446: d472
- 447: d473
- 448: d474
- 449: d475
- 450: d476
- 451: d477
- 452: d478

Candidates placed in near-duplicate clusters: ['d478']

## Reply

VERDICT: FAIL

COUNTS
  N = 452
  Axis A: A6=60, A9=56, A8=50, A1=49, A3=49, A10=49, A4=39, A7=38, A5=37, A2=25
  Axis B: B1=152, B2=79, B4=68, B3=55, B5=53, B6=45
  Axis C: C2=193, C1=183, C3=76
  Axis D: D1=204, D3=99, D4=89, D2=60

RULES
  R1 PASS — 10 distinct Axis A labels (A10 covers Lyapunov methods, describing functions, anti-windup, backlash/dead zone, sector bounds, sensitivity, identifiability, and similar)
  R2 PASS — largest Axis A share is A6 at 60/452 = 13.3%
  R3 PASS — largest Axis B share is B1 at 152/452 = 33.6% (close to the 35% limit)
  R4 PASS — largest Axis C share is C2 at 193/452 = 42.7%; C3 is 76/452 = 16.8%
  R5 PASS — 4 distinct Axis D labels
  R6 FAIL — 59/452 = 13.1% of questions are in near-duplicate clusters (limit 10%); the largest cluster has 4 questions (limit 3)

NEAR-DUPLICATE CLUSTERS
  4, 171 — compute the real-axis breakaway point of a positive-gain root locus
  48, 191 — compute the root-locus asymptote centroid from given poles and zeros
  162, 364 — supremum of proportional gain for a delayed loop L = K e^{-τs}/(…)
  31, 365 — supremum of transport delay before loss of stability
  5, 175 — compute the gain margin ratio 1/|L(jω180)| for a given loop
  15, 161, 209 — compute the phase margin at the gain crossover
  163, 173, 207 — supremum of gain K for a sampled/discrete unity-feedback loop
  164, 178 — threshold gain K* (stable for K > K*) and crossing frequency for an open-loop unstable plant
  203, 369 — supremum of gain K for stability of a continuous rational loop
  294, 404 — open interval of a parameter for which a given characteristic polynomial is stable
  47, 167, 370 — frequency of the sustained oscillation at the stability boundary
  12, 172 — exact 2% settling time of a step response
  20, 177, 204, 374 — steady-state error to a ramp reference in unity-type feedback (177 and 204 also add a constant input load)
  166, 206 — choose compensator K and pole or zero to place two closed-loop poles at −2±2j and report the third pole
  226, 384 — choose PD gains (Kp, Kd) to place a specified closed-loop pole pair
  170, 205 — reduce a nested inner/outer-loop block diagram to Y(s)/R(s)
  190, 413 — convert a two-state companion-form state-space model to a transfer function
  366, 377, 378 — count closed-loop RHP poles Z from a tabulated Nyquist locus
  24, 211 — parameter value making a two-state pair uncontrollable
  249, 278 — phase lag of a pure delay at a given frequency
  23, 417 — symbolic squared magnitude |G(jω)|² as a rational function of ω
  22, 210 — root-locus gain giving a closed-loop complex pair with damping ratio 0.5
  17, 168 — count right-half-plane roots from Routh information
  293, 416 — true/false: are all roots of a given quartic in the open LHP
  35, 215, 216 — constant input that holds a physical system at a specified equilibrium
  376, 380 — small-signal DC gain of a linearized nonlinear model

WHAT TO ADD
  - Cut the near-duplicate share from 59 to at most 45 questions. Replace questions with new, distinct ones rather than deleting them, so N stays near 452.
  - Break up the 4-question ramp-error cluster (20, 177, 204, 374) by replacing two of its members, for example 204 and 374. Good replacement topics are A2 or A7, which are the least represented areas.
  - Dissolve about 6 more pairs by replacing one member of each. Candidates include 171, 191, 364, 365, 175, 206, 384, 205, 413, 278, 417, 210, 168, 416 and 380. Removing one member of a pair takes 2 questions out of clusters.
  - Optionally, also replace one member of each 3-question cluster (161/209, 173/207, 370, 378, 216) to add margin.
  - All replacements should avoid task type B1 (compute a number), because B1 is already at 33.6%, just under the 35% cap. Prefer:
    - B6 (explain or justify) and B3 (classify or decide), at roughly 4–6 questions each.
    - A few B5 (design) questions in under-used topic and representation combinations, such as state-space design (D2) and verbal-specification design (D4).
  - Make about half of the replacements C3 (combining ideas or a nonstandard feature). This keeps the C3 share comfortably above 15%, which is currently 16.8%.
  - Favor topic A2 (transfer functions, poles and zeros, 25 questions) and D2 representations (60 questions), and avoid adding more A6 frequency-response or A9 discrete-time computations.
