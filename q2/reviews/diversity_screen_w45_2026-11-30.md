# Candidate diversity screen

Model: claude-opus-5-5 (fresh claude -p, no tools, one turn), 2026-11-30. N = 435: 413 accepted Q2 questions (numbers 1-413) plus candidates 414-435:

- 414: d432
- 415: d433
- 416: d434
- 417: d435
- 418: d436
- 419: d437
- 420: d438
- 421: d439
- 422: d440
- 423: d441
- 424: d442
- 425: d443
- 426: d444
- 427: d445
- 428: d446
- 429: d448
- 430: d449
- 431: d450
- 432: d451
- 433: d452
- 434: d453
- 435: d455

Candidates placed in near-duplicate clusters: ['d435', 'd437', 'd442', 'd452', 'd455']

## Reply

VERDICT: FAIL

COUNTS
  N = 435
  Axis A: A6=61, A8=52, A3=50, A9=50, A1=43, A7=42, A10=38 (Other: Lyapunov/nonlinear analysis, robustness/sensitivity, actuator nonlinearities), A5=37, A4=35, A2=27
  Axis B: B1=147, B2=72, B4=72, B5=57, B3=52, B6=35
  Axis C: C2=183, C1=180, C3=72
  Axis D: D1=202, D3=103, D4=73, D2=57

RULES
  R1 PASS — 10 distinct Axis A labels
  R2 PASS — largest is A6 = 61/435 = 14.0%
  R3 PASS — largest is B1 = 147/435 = 33.8%
  R4 PASS — largest is C2 = 183/435 = 42.1%; C3 = 72/435 = 16.6%
  R5 PASS — 4 distinct Axis D labels
  R6 FAIL — 60/435 = 13.8% in 28 clusters (24 of size 2, 4 of size 3); largest cluster has 3

NEAR-DUPLICATE CLUSTERS
  2, 190, 413 — convert given state equations to a transfer function
  4, 171 — real-axis breakaway point of a root locus
  5, 175 — gain margin as a ratio for a given rational L(s)
  17, 168 — count right-half-plane roots from Routh data
  20, 297 — steady-state error of a type-N loop to a polynomial reference
  22, 417 — gain of K/[s(s+a)] giving a specified damping ratio
  24, 211 — parameter value that makes an input pair uncontrollable
  38, 382 — partial-fraction coefficient of one mode in a response
  47, 370 — frequency of the sustained oscillation at marginal stability
  104, 208 — state-feedback gains for specified closed-loop eigenvalues
  161, 209 — numerical phase margin of a given loop
  162, 364 — supremum stabilizing gain for a loop with a transport delay
  163, 173, 207 — supremum stabilizing gain for a sampled or discrete loop
  164, 178 — threshold K* and crossing frequency for a conditionally stable loop with an unstable plant
  166, 206 — compensator gain, zero, and third pole placing two closed-loop poles at -2±2j
  170, 205 — reduce a two-loop block diagram to Y/R
  174, 433 — full-order observer gain for specified error poles
  177, 204 — steady-state error for ramp reference plus constant input load under P control
  203, 369 — supremum stabilizing gain from a rational loop via Routh
  226, 419 — PD gains for a specified natural frequency and damping ratio
  249, 278 — phase lag of a pure delay at a given frequency
  264, 435 — infimum position-feedback gain for stability
  282, 401 — net clockwise encirclements of -1 by a Nyquist plot
  294, 404, 424 — open interval of a parameter for stability from a characteristic polynomial
  366, 377, 378 — closed-loop RHP pole count Z from a tabulated Nyquist plot
  373, 384 — PI/PD gains placing closed-loop poles at a given complex pair
  376, 380 — small-signal DC gain of a linearized nonlinear model

WHAT TO ADD
  - Fix R6 by rewriting at least 9 questions, more safely 12–15. In each rewrite, take one member of a pair (or one or two members of a 3-cluster) and make it ask for a different quantity or a different task type. For example, change "compute" to "explain", "classify", or "design". Clusters of size 3 should lose at least one member. A combination that works is one member from each of the four 3-clusters plus one member from at least five of the pairs.
  - Do not turn the rewritten questions into B1 (compute a numerical value). B1 is already at 33.8%, close to the 35% limit. Most clusters are B1, so the rewrites should shift weight toward B6 (explain or justify), which is the least used task type at 8%, and toward B3 (classify or decide).
  - Where a rewrite changes the system representation, prefer D2 (state-space matrices), the least used representation at 13%. Where it changes the topic, prefer A2 (transfer functions, poles and zeros), the least used topic at 6%.
  - Make about half of the rewrites C3 (combining ideas or handling a nonstandard feature). C3 is at 16.6%, just above the 15% floor, and replacing items could lower it.
