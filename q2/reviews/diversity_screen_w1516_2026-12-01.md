# Candidate diversity screen

Model: claude-opus-5-5 (fresh claude -p, no tools, one turn), 2026-11-30. N = 534: 518 accepted Q2 questions (numbers 1-518) plus candidates 519-534:

- 519: d549
- 520: d550
- 521: d551
- 522: d552
- 523: d553
- 524: d554
- 525: d555
- 526: d556
- 527: d557
- 528: d558
- 529: d559
- 530: d560
- 531: d561
- 532: d562
- 533: d563
- 534: d564

Candidates placed in near-duplicate clusters: ['d549', 'd553']

## Reply

VERDICT: FAIL

COUNTS
  N = 534
  Axis A: A6=68, A3=65, A9=65, A10 (Other: nonlinear systems, Lyapunov, robustness/sensitivity, saturation and anti-windup, describing functions)=60, A1=55, A8=54, A7=51, A5=41, A4=40, A2=35
  Axis B: B1=167, B3=117, B2=102, B4=65, B5=50, B6=33
  Axis C: C1=239, C2=212, C3=83
  Axis D: D1=250, D3=120, D4=99, D2=65

RULES
  R1 PASS — 10 distinct Axis A labels
  R2 PASS — largest Axis A share is A6 at 68/534 = 12.7%
  R3 PASS — largest Axis B share is B1 at 167/534 = 31.3%
  R4 PASS — largest Axis C share is C1 at 239/534 = 44.8%; C3 is 83/534 = 15.5%
  R5 PASS — 4 distinct Axis D labels
  R6 FAIL — 74/534 = 13.9% of questions are in near-duplicate clusters; the largest cluster has 4 questions

NEAR-DUPLICATE CLUSTERS
  124, 163, 173, 207 — largest gain that keeps a sampled loop stable (unit-circle test)
  366, 377, 378, 379 — count closed-loop RHP poles Z from a tabulated Nyquist plot using Z=N+P
  3, 203, 369 — Routh upper gain limit for stability of a given L(s)
  164, 167, 178 — critical gain and imaginary-axis crossing frequency for proportional feedback
  226, 373, 384 — PD/PI gain pair that places a specified complex closed-loop pole pair
  2, 190, 413 — transfer function Y/U from a two-state state-space model
  162, 364 — supremum of a proportional gain for stability with a fixed transport delay
  180, 303 — root-locus imaginary-axis crossing gain and frequency
  161, 209 — numerical phase margin to 4 significant figures
  5, 175 — gain margin as a ratio at the phase crossover
  282, 401 — net clockwise encirclement count of −1
  4, 171 — real-axis breakaway point location
  48, 191 — real-axis centroid of the root-locus asymptotes
  166, 206 — (K, compensator parameter, third pole) for a specified pole pair
  104, 208 — state-feedback gains for specified closed-loop eigenvalues
  177, 204 — steady-state ramp error with a constant input load under P control
  20, 374 — steady-state error to a unit ramp
  170, 205 — inner/outer loop block diagram reduced to Y/R
  256, 263 — overall transfer function of cascaded/parallel simple blocks
  12, 172 — exact 2% settling time
  376, 380 — small-signal DC gain of a linearized nonlinear model
  24, 211 — parameter value that makes a pair uncontrollable
  84, 523 — Lyapunov derivative V̇ along trajectories
  262, 267 — solve a Lyapunov equation for a P entry
  17, 168 — number of RHP roots of a characteristic polynomial
  38, 382 — partial-fraction coefficient of one exponential in a response
  414, 519 — closed-form step response y(t)
  224, 235 — zero locations of a PI/PID controller
  249, 278 — phase lag of a pure delay at a given frequency
  11, 231 — gain giving a repeated (critically damped) closed-loop pole
  229, 289 — gain that puts a closed-loop pole at a given real point
  22, 210 — root-locus gain for damping ratio 0.5
  132, 485 — validity of the final value theorem

WHAT TO ADD
  - Remove or replace one question from each size-4 cluster: {124,163,173,207} and {366,377,378,379}. This leaves no cluster larger than 3.
  - Then dissolve at least 10 more near-duplicate pairs (aim for 11 to leave margin) by replacing one member of each. Each replacement removes 2 questions from the clustered count, which brings it from 74 to at most 52 (≤10% of N). Good candidates are the pairs that differ only in numbers, such as 161/209, 5/175, 48/191, 177/204, 249/278, 12/172, 4/171, 11/231, 229/289, 22/210 and 2/190/413.
  - Make the roughly 13 replacements mostly C3, because C3 is only just above the 15% floor. Make them B5 or B6 rather than B1, because B1 is already at 31% of the 35% cap.
  - Prefer the less-covered topics A2 (transfer functions, poles and zeros) and A4 (stability tests) for the replacements.
  - Prefer D2 (state-space) or D4 (verbal) representations, so D1 transfer-function questions (47% of the set) do not grow further.
