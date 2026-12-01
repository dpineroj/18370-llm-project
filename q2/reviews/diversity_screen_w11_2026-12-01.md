# Candidate diversity screen

Model: claude-opus-5-5 (fresh claude -p, no tools, one turn), 2026-11-30. N = 494: 483 accepted Q2 questions (numbers 1-483) plus candidates 484-494:

- 484: d513
- 485: d514
- 486: d515
- 487: d516
- 488: d517
- 489: d518
- 490: d519
- 491: d520
- 492: d521
- 493: d522
- 494: d523

Candidates placed in near-duplicate clusters: none

## Reply

VERDICT: FAIL

COUNTS
  N = 494
  Axis A: A6=66, A9=60, A3=58, A10=54 (nonlinear/Lyapunov stability, anti-windup/saturation, robustness/small-gain, describing functions, switched/reset systems), A8=49, A7=47, A1=44, A4=39, A5=39, A2=38
  Axis B: B1=153, B3=97, B2=89, B4=67, B5=55, B6=33
  Axis C: C1=209, C2=194, C3=91
  Axis D: D1=233, D3=107, D4=89, D2=65

RULES
  R1 PASS — 10 distinct Axis A labels
  R2 PASS — largest Axis A share is A6 = 66/494 = 13.4%
  R3 PASS — largest Axis B share is B1 = 153/494 = 31.0%
  R4 PASS — largest Axis C share is C1 = 209/494 = 42.3%; C3 = 91/494 = 18.4%
  R5 PASS — 4 distinct Axis D labels
  R6 FAIL — 52/494 = 10.5% in near-duplicate clusters; largest cluster has 4 questions

NEAR-DUPLICATE CLUSTERS
  366, 377, 378, 379 — count closed-loop RHP poles Z from a tabulated Nyquist locus using Z = N + P
  163, 173, 207 — supremum of proportional gain K for a stable sampled/discrete unity-feedback loop
  294, 404, 430 — open stability interval of one parameter from a cubic or quadratic characteristic polynomial
  162, 364 — supremum of gain K for stability of a loop with pure delay
  164, 178 — threshold K* and imaginary-axis crossing frequency for an open-loop unstable plant under P control
  203, 369 — supremum of K for stability of a higher-order loop with one zero
  166, 206 — compensator gain/pole-or-zero and third pole to place poles at −2 ± 2j
  30, 373 — PI gains to place a required closed-loop pole or pole pair
  226, 384 — PD gains to place a closed-loop pole pair
  177, 204 — steady-state error with a ramp reference plus a constant plant-input load under P control
  20, 374 — steady-state error to a unit ramp
  170, 205 — reduce a block diagram with an inner loop to Y/R
  161, 209 — numerical phase margin of a given loop
  5, 175 — gain margin as a ratio at the phase crossover
  4, 171 — root-locus breakaway point between two real poles
  48, 191 — root-locus asymptote centroid
  22, 210 — gain placing the root-locus complex pair at a given damping ratio
  12, 172 — exact 2% settling time from its definition
  24, 211 — parameter value that makes a two-state pair uncontrollable
  376, 380 — small-signal DC gain of a linearized nonlinear model
  249, 278 — phase of a pure time delay at a given frequency
  264, 265 — infimum of a parameter for closed-loop asymptotic stability
  6, 442 — whether state feedback can stabilize a system with an uncontrollable mode (true/false)
  38, 382 — coefficient of one exponential mode in a partial-fraction time response

WHAT TO ADD
  - R6 (the only failing rule): rewrite or replace one question in the Nyquist table cluster (366/377/378/379) so no cluster has more than 3 questions. Then rewrite one member of at least 2 more pair clusters, so at most 49 of 494 questions (≤10%) sit in clusters. For safety margin, rewrite one member of 4–6 pairs. Good candidates are the gain-supremum and pole-placement pairs (162/364, 203/369, 166/206, 30/373, 226/384, 177/204).
  - Each replacement must differ from the original in topic or task type, not just in numbers.
  - Avoid making replacements B1 (compute a number): B1 is already at 31%, close to the 35% cap. Prefer B6 (explain or justify, currently 33) or B4/B5.
  - Where possible, write replacements as C3 and give the system as state-space matrices (D2, the least-used representation at 65). This keeps R4 and R5 comfortably satisfied.
