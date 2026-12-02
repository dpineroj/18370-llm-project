# Candidate diversity screen

Model: claude-opus-5-5 (fresh claude -p, no tools, one turn), 2026-11-30. N = 518: 518 accepted Q2 questions (numbers 1-518) plus candidates 519-518:



Candidates placed in near-duplicate clusters: none

## Reply

VERDICT: FAIL

COUNTS
  N = 518
  Axis A: A3=71, A6=66, A9=64, A1=59, A10=58 (nonlinear/Lyapunov analysis, robustness and sensitivity, saturation/anti-windup, describing functions), A8=50, A7=47, A5=40, A4=33, A2=30
  Axis B: B1=155, B3=122, B2=103, B4=60, B5=45, B6=33
  Axis C: C1=246, C2=193, C3=79
  Axis D: D1=235, D3=113, D4=101, D2=69

RULES
  R1 PASS — 10 distinct Axis A labels used
  R2 PASS — largest Axis A share is A3 at 71/518 = 13.7%
  R3 PASS — largest Axis B share is B1 at 155/518 = 29.9%
  R4 PASS — largest Axis C share is C1 at 246/518 = 47.5%; C3 share is 79/518 = 15.3%
  R5 PASS — 4 distinct Axis D labels used
  R6 FAIL — 54/518 = 10.4% of questions are in near-duplicate clusters; the largest cluster has 5 questions

NEAR-DUPLICATE CLUSTERS
  243, 244, 272, 373, 398 — Routh-Hurwitz stability range or boundary for one gain parameter, given a polynomial or simple loop (A4/B4)
  27, 155, 342 — largest transport delay keeping a unity-feedback loop stable (A6/B4)
  31, 195, 196 — constant input that holds a physical model at a given equilibrium (A1/B1)
  11, 210, 359 — choose gain(s) to give a repeated closed-loop pole (A8/B5)
  120, 208, 267 — choose loop gain to place a closed-loop pole at a given real point (A5/B5)
  161, 206, 219 — evaluate a step/impulse/free response at a given time instant (A3/B1)
  14, 190 — compute phase margin (A6/B1)
  19, 385 — squared frequency-response magnitude as a rational function of ω (A6/B2)
  224, 228 — phase lag added by a pure delay at a given frequency (A6/B1)
  260, 370 — count Nyquist encirclements of −1 (A6/B1)
  343, 351 — closed-loop RHP pole count Z from a tabulated Nyquist plot (A6/B1)
  262, 265 — root-locus arrival/departure angle at a complex zero/pole (A5/B1)
  270, 478 — decide whether the root locus stays in the LHP for all K>0 (A5/B3)
  99, 189 — state-feedback gains for prescribed closed-loop poles (A8/B5)
  204, 214 — zero location(s) of a PI/PID controller (A8/B1)
  56, 311 — input coefficient in the exact sampled update of a first-order plant (A9/B2)
  135, 411 — discretized transfer function via a substitution rule (bilinear/backward Euler) (A9/B2)
  377, 435 — decide whether a discrete-time system is stable (A9/B3)
  217, 348 — steady true tracking error with a non-unity sensor (A3/B1)
  182, 500 — steady output under a step/ramp disturbance (A3/B1)
  126, 452 — decide whether the final value theorem applies (A3/B3)
  241, 246 — solve a Lyapunov equation for a P entry (A10/B1)
  131, 423 — decide whether a 2×2 state matrix is diagonalizable (A7/B3)

WHAT TO ADD
  - Fix the oversized Routh cluster first. Rewrite at least 2 of questions 243, 244, 272, 373, 398 so they ask something other than "give the stability range or boundary." Good alternatives are a B6 justification of an auxiliary-polynomial or zero-row case, or a B5 design using Routh with a second simultaneous spec. This brings the cluster to 3 or fewer.
  - Bring near-duplicate membership down to 51 or fewer (≤10% of 518). After the two Routh rewrites, the total is 52, so rewrite at least one more cluster member as well. Breaking up a 2-question cluster is the cleanest option. Likely candidates are 14/190, 204/214, 377/435 and 126/452: change the task type (e.g. compute → justify or design) or the quantity asked. Rewriting about 5 members in total gives a safe margin.
  - Alternatively, add about 22 or more genuinely unique questions to dilute the share. This still requires the Routh-cluster rewrites above.
  - Protect R4: C3 is at 79, and the minimum is 78. Make every rewritten question C2 or C3, never C1. Converting about 10 C1 single-formula items (concentrated in 160–260 and 400–490) to C3 would give a comfortable margin.
  - Optional for balance: B6 (explain/justify) is the smallest task type at 33, and almost none appear after question 341. Using B6 for several of the rewrites would also reduce the heavy B1 and B3 tail in the later questions.
