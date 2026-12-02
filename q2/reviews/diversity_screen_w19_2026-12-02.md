# Candidate diversity screen

Model: claude-opus-5-5 (fresh claude -p, no tools, one turn), 2026-11-30. N = 551: 547 accepted Q2 questions (numbers 1-547) plus candidates 548-551:

- 548: d582
- 549: d583
- 550: d584
- 551: d585

Candidates placed in near-duplicate clusters: none

## Reply

VERDICT: FAIL

COUNTS
  N = 551
  Axis A: A3=74, A6=71, A9=70, A8=56, A7=52, A1=49, A4=47, A10=47 (Other: Lyapunov and nonlinear stability, saturation and anti-windup, describing functions, backlash and dead zone, sensitivity and robustness), A2=44, A5=41
  Axis B: B1=166, B3=122, B2=105, B4=69, B5=54, B6=35
  Axis C: C1=244, C2=203, C3=104
  Axis D: D1=256, D3=119, D4=108, D2=68

RULES
  R1 PASS — 10 distinct Axis A labels (A1–A10)
  R2 PASS — largest Axis A label is A3 = 74/551 = 13.4%
  R3 PASS — largest Axis B label is B1 = 166/551 = 30.1%
  R4 PASS — largest Axis C label is C1 = 244/551 = 44.3%; C3 = 104/551 = 18.9%
  R5 PASS — 4 distinct Axis D labels (D1–D4)
  R6 FAIL — 94/551 = 17.1% of questions sit in near-duplicate clusters (limit 10%); largest cluster has 3 questions (limit met)

NEAR-DUPLICATE CLUSTERS
  2, 190 — transfer function Y/U from a 2-state state-space model
  4, 171 — real-axis breakaway point between two open-loop poles
  5, 175 — gain margin of a third-order loop, given as a ratio
  6, 442 — can state feedback stabilize a 2-state system with an uncontrolled mode (true/false)
  12, 172 — exact 2% settling time of a step response
  17, 168 — count roots in the right half-plane from Routh data or a polynomial
  22, 210 — root-locus gain that gives a specified damping ratio
  23, 417 — squared frequency-response magnitude as a rational function of ω
  24, 211 — parameter value that makes a 2-state pair uncontrollable
  30, 373 — PI gains that place a specified closed-loop pole or pair
  31, 365 — delay margin (largest delay that keeps the loop stable)
  38, 382 — coefficient of one exponential mode in an impulse or step response
  47, 167, 370 — frequency of the sustained oscillation at the stability boundary
  58, 521 — does derivative-on-measurement produce a kick or impulse at a reference step (true/false)
  104, 208 — state-feedback gains for prescribed closed-loop eigenvalues
  124, 242 — gain or parameter bound for a stable second-order discrete characteristic polynomial
  132, 485 — is the final-value theorem prediction valid (true/false)
  137, 456 — is the Jordan-block matrix similar to or diagonalizable as a diagonal form (true/false)
  161, 209 — phase margin to 4 significant figures for a given loop
  162, 364 — supremum of the stabilizing gain for a loop with transport delay
  164, 178 — K* and imaginary-axis crossing frequency for a loop with an open-loop RHP pole
  166, 206 — compensator (K, zero or pole, third pole) placing poles at −2±2j
  169, 240 — evaluate a step or transform response at a given time
  170, 205 — reduce a nested inner/outer block diagram to Y/R
  173, 207 — supremum of K for a discrete loop G(z)=K(z+a)/((z−b)(z−c))
  177, 204 — steady-state error for a ramp reference plus a constant input load under P control
  203, 369 — supremum of the stabilizing proportional gain for a given rational loop
  215, 216 — constant input that holds a first-order physical model at a steady operating point
  224, 235 — zero locations of a PI or PID controller
  226, 384 — PD gains for a specified closed-loop pole pair
  256, 263 — reduce a parallel or cascade arrangement of blocks to one transfer function
  262, 267 — solve a Lyapunov equation for the P entry
  264, 265 — infimum of a parameter for asymptotic stability
  266, 425, 472 — is a system BIBO stable judged from its impulse response (true/false)
  281, 400 — 0 dB crossing frequency of a straight-line Bode asymptote
  282, 401 — net clockwise Nyquist encirclements of −1
  292, 534 — is the loop stable for every K>0 (true/false)
  294, 404 — open interval of stabilizing gain from a parametrized characteristic polynomial
  295, 427 — is ẋ=Ax asymptotically stable for a given matrix (true/false)
  366, 377, 378 — closed-loop RHP pole count Z from a tabulated Nyquist locus
  367, 368 — internal signal at a given time when a controller cancels an unstable plant pole
  376, 380 — small-signal DC gain of a linearized nonlinear model
  412, 507, 541 — classify the stability of a nonlinear equilibrium by linearization

WHAT TO ADD
  - R6 is the only failing rule. 45 clusters hold 94 questions, and the limit at N=551 is 55. Adding unique questions alone would need N≥940, so revise or replace instead.
  - Replace one member of every two-question cluster (41 questions) and two members of each three-question cluster (8 questions). That leaves 0% duplication. At minimum, replace about 40 questions, mainly from the pairs.
  - Do not let the replacements become clusters themselves. Avoid adding more stability-range or supremum-gain questions (A4/A6 with B4), Nyquist-count questions, block-diagram reductions, or true/false stability checks.
  - Use the replacements to strengthen thin categories:
    - About 15 should be B6 (explain or justify). It is the smallest task type at 6.4%.
    - About 10 should give the model as state-space matrices (D2, the least-used representation at 12.3%).
    - About 8 should be root locus (A5, the smallest topic at 7.4%), using constructions not already in the set.
    - Make about 15 of the replacements C3 so the C3 share stays above 15%.
  - Optional: shift about 15 single-step numerical questions (B1, C1) toward B4 or B5. Neither type is over its limit, but they currently dominate.
