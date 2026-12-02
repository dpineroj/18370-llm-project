# Candidate diversity screen

Model: claude-opus-5-5 (fresh claude -p, no tools, one turn), 2026-11-30. N = 510: 494 accepted Q2 questions (numbers 1-494) plus candidates 495-510:

- 495: d524
- 496: d525
- 497: d526
- 498: d527
- 499: d528
- 500: d529
- 501: d530
- 502: d531
- 503: d532
- 504: d533
- 505: d534
- 506: d535
- 507: d536
- 508: d537
- 509: d538
- 510: d539

Candidates placed in near-duplicate clusters: none

## Reply

VERDICT: PASS

COUNTS
  N = 510
  Axis A: A6=66, A3=65, A9=62, A1=56, A8=51, A10=51 (nonlinear and Lyapunov stability, anti-windup and saturation, describing functions, backlash and friction, sensitivity and robustness), A4=44, A7=44, A5=40, A2=31
  Axis B: B1=152, B3=105, B2=96, B4=70, B5=51, B6=36
  Axis C: C1=213, C2=209, C3=88
  Axis D: D1=231, D3=109, D4=102, D2=68

RULES
  R1 PASS — 10 distinct Axis A labels
  R2 PASS — largest Axis A share is A6, 66/510 = 12.9%
  R3 PASS — largest Axis B share is B1, 152/510 = 29.8%
  R4 PASS — largest Axis C share is C1, 213/510 = 41.8%; C3 share = 88/510 = 17.3%
  R5 PASS — 4 distinct Axis D labels
  R6 PASS — 47/510 = 9.2% in near-duplicate clusters; largest cluster has 3 questions

NEAR-DUPLICATE CLUSTERS
  2, 190, 413 — transfer function Y/U derived from two-state equations
  5, 175 — gain margin as a plain ratio for a given L(s)
  12, 172 — exact 2% settling time of a step response
  16, 230 — initial output y(0+) for a step input with direct feedthrough
  20, 374 — steady-state ramp tracking error for a unity-type loop
  22, 210 — gain placing root-locus complex poles at a specified damping ratio
  31, 365 — delay margin (largest stabilizing transport delay)
  48, 191 — real-axis centroid of root-locus asymptotes
  126, 229, 289 — gain that places a closed-loop root at a given real point
  161, 209 — numerical phase margin of a given loop to 4 significant figures
  162, 364 — supremum of stabilizing proportional gain with transport delay
  164, 178 — threshold gain K* and imaginary-axis crossing frequency for an open-loop-unstable plant
  166, 206 — compensator (K, zero or pole, s3) placing two poles at -2±2j
  170, 205 — Y/R reduction of an inner-loop/outer-loop block diagram
  173, 207 — supremum of stabilizing gain for a given discrete G(z)
  177, 204 — steady-state error under a ramp reference plus a constant input load
  203, 369 — supremum of stabilizing gain from a given L(s) to 4 significant figures
  226, 384 — PD gains placing closed-loop poles of a double-integrator-type plant
  249, 278 — phase contributed by a pure time delay at a given frequency
  366, 377, 378 — closed-loop RHP pole count Z from a tabulated Nyquist locus
  367, 368 — value at a given time of a signal exposed by an unstable pole-zero cancellation
  376, 380 — small-signal DC gain of a linearized nonlinear system

WHAT TO ADD
  Not applicable (verdict is PASS). Two rules are close to their limits:
  - R6 is near the 10% limit. Question 379 is a discrete-time version of the 366/377/378 tabulated-Nyquist cluster. If it is counted as a near-duplicate, that cluster reaches 4 questions and R6 fails.
  - B1 at 29.8% is approaching the 35% limit in R3.
