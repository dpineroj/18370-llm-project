# Candidate diversity screen

Model: claude-opus-5-5 (fresh claude -p, no tools, one turn), 2026-11-30. N = 518: 509 accepted Q2 questions (numbers 1-509) plus candidates 510-518:

- 510: d540
- 511: d541
- 512: d542
- 513: d543
- 514: d544
- 515: d545
- 516: d546
- 517: d547
- 518: d548

Candidates placed in near-duplicate clusters: none

## Reply

VERDICT: FAIL

COUNTS
  N = 518
  Axis A: A6=70, A3=64, A1=63, A9=62, A8=60, A7=46, A4=44, A10=42, A5=39, A2=28
  Axis B: B1=166, B3=112, B2=97, B4=58, B5=50, B6=35
  Axis C: C1=221, C2=217, C3=80
  Axis D: D1=246, D3=115, D4=92, D2=65

RULES
  R1 PASS — 10 distinct Axis A labels used (need ≥6)
  R2 PASS — largest Axis A share is A6 at 70/518 = 13.5% (limit 25%)
  R3 PASS — largest Axis B share is B1 at 166/518 = 32.0% (limit 35%)
  R4 PASS — largest Axis C share is C1 at 221/518 = 42.7% (limit 60%); C3 is 80/518 = 15.4% (need ≥15%)
  R5 PASS — 4 distinct Axis D labels used (need ≥3)
  R6 FAIL — 49/518 = 9.5% of questions are in near-duplicate clusters (within the 10% limit), but the largest cluster has 5 questions (limit 3); a second cluster has 4

NEAR-DUPLICATE CLUSTERS
  264, 265, 294, 404, 430 — each finds the parameter range or bound for closed-loop stability from a low-order characteristic polynomial (Routh/Hurwitz)
  366, 377, 378, 379 — each counts closed-loop right-half-plane (or outside-unit-circle) poles Z from a tabulated Nyquist locus using Z = N + P
  167, 203, 369 — each finds the critical (supremum) stabilizing proportional gain for a rational loop
  2, 190, 413 — each derives Y(s)/U(s) from a two-state state-space model
  5, 175 — each computes the exact gain margin ratio of an all-pole loop
  161, 209 — each computes the phase margin to 4 significant figures
  162, 364 — each finds the supremum stabilizing gain of a loop with a transport delay
  173, 207 — each finds the supremum stabilizing gain of a second-order discrete loop K(z+a)/((z−b)(z−c))
  164, 178 — each finds the lower stabilizing gain K* and the crossing frequency for a plant with one RHP pole
  166, 206 — each solves for compensator parameters and the remaining pole so that −2±2j are closed-loop poles
  177, 204 — each computes the steady-state error for a ramp reference plus a constant input load with a P controller
  170, 205 — each reduces a nested inner/outer block diagram to Y(s)/R(s)
  367, 368 — each evaluates a signal at a given time after a step input disturbance, in a loop with an RHP pole–zero cancellation
  376, 380 — each linearizes a nonlinear system at an equilibrium and computes the small-signal DC gain
  373, 384 — each chooses PI/PD gains to place a given closed-loop complex pair
  6, 442 — each decides whether state feedback can stabilize a system with one uncontrollable mode
  137, 456 — each decides whether a 2×2 Jordan-type matrix is diagonalizable or similar to a scalar matrix
  293, 453 — each classifies stability for a system with poles on the imaginary axis
  4, 171 — each computes the real-axis breakaway point of a root locus
  48, 191 — each computes the root-locus asymptote centroid
  38, 382 — each computes the residue coefficient of one exponential mode in a response

WHAT TO ADD
  - Break up the 5-question Routh stability-range cluster (264, 265, 294, 404, 430). Replace or rewrite at least 2 of them as different task types, for example B6 explain/justify or B5 design to a specification. Alternatively, move them to under-used topics such as A2 or A5.
  - Break up the 4-question tabulated-Nyquist cluster (366, 377, 378, 379). Replace or rewrite at least 1, and preferably 2, as a different task, for example B5 (design gain or margin from the Nyquist plot) or B6 (justify an encirclement count).
  - Reduce each remaining size-3 and size-2 cluster to one member where possible. This brings duplicate coverage well below 10%. Use the freed slots as follows:
    - About 8–10 C3 questions. C3 is at 15.4%, just above the 15% floor.
    - Most replacements should not be B1. B1 is at 32%, close to the 35% cap. Prefer B6 (explain/justify, currently 35) and B5 (design, currently 50).
    - About 5 new A2 questions (transfer functions, poles and zeros). This is the least-covered topic at 28.
    - About 5 more D2 (state-space) representations. D2 is the least-used representation at 65.
