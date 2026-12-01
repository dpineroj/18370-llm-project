# Candidate diversity screen

Model: claude-opus-5-5 (fresh claude -p, no tools, one turn), 2026-11-30. N = 475: 464 accepted Q2 questions (numbers 1-464) plus candidates 465-475:

- 465: d492
- 466: d493
- 467: d494
- 468: d495
- 469: d496
- 470: d497
- 471: d498
- 472: d499
- 473: d500
- 474: d501
- 475: d502

Candidates placed in near-duplicate clusters: ['d499', 'd502']

## Reply

VERDICT: FAIL

COUNTS
  N = 475
  Axis A: A6=62, A8=59, A9=58, A3=54, A1=52, A4=50, A7=44, A5=39, A10=31, A2=26
  Axis B: B1=150, B2=84, B3=84, B4=70, B5=53, B6=34
  Axis C: C1=219, C2=192, C3=64
  Axis D: D1=222, D3=108, D4=87, D2=58

RULES
  R1 PASS — 10 distinct Axis A labels
  R2 PASS — largest Axis A share is A6 = 62/475 = 13.1%
  R3 PASS — largest Axis B share is B1 = 150/475 = 31.6%
  R4 FAIL — largest Axis C share is C1 = 219/475 = 46.1%, but C3 = 64/475 = 13.5%, below the 15% floor
  R5 PASS — 4 distinct Axis D labels
  R6 FAIL — 48/475 = 10.1% of N sits in near-duplicate clusters, and the largest cluster has 4 questions

NEAR-DUPLICATE CLUSTERS
  2, 190, 413 — derive Y(s)/U(s) from given state equations with an output map
  6, 442 — decide whether state feedback can stabilize a two-state system with one uncontrollable mode
  22, 210 — choose the root-locus gain that gives a specified damping ratio for the complex pair
  23, 417 — write |G(jω)|² as a rational function of ω for a first-order-type transfer function
  24, 211 — find the parameter value in B that makes a two-state pair uncontrollable
  31, 365 — find the largest loop delay before closed-loop stability is lost
  38, 382 — find one exponential coefficient in an impulse or step response by partial fractions
  48, 191 — compute the real-axis centroid of the root-locus asymptotes
  161, 209 — compute the phase margin of a given loop numerically to 4 significant figures
  162, 364 — find the supremum of the proportional gain for a loop with a pure delay
  163, 173, 207 — find the supremum of the proportional gain for a sampled or discrete loop
  164, 178 — find K* above which an open-loop unstable plant is stabilized, plus the imaginary-axis crossing frequency
  166, 206 — choose the lead/lag compensator parameters (K plus pole or zero) to place −2±2j and report the third pole
  177, 204 — find the steady-state error for a ramp reference plus a constant input load under P control
  203, 369 — find the supremum of the proportional gain for closed-loop stability via Routh on a higher-order loop
  249, 278 — compute the phase of a pure time delay at a given frequency
  294, 404 — find the open interval of a gain parameter that makes a characteristic polynomial Hurwitz
  306, 419 — derive the time constant of a linearized first-order physical model symbolically
  366, 377, 378, 379 — count closed-loop RHP poles Z from a tabulated Nyquist plot using Z=N+P
  367, 368 — evaluate a signal at a given time under an input-disturbance step when an unstable pole/zero cancellation is present
  376, 380 — compute the small-signal DC gain of a nonlinear model linearized about an equilibrium
  411, 472 — derive the closed-loop transfer function for a plant with a non-unity feedback-path element

WHAT TO ADD
  - Difficulty (R4): C3 is short by about 9 questions. Add at least 9 questions labeled C3, or upgrade a similar number of existing C1 questions so they combine two or more ideas or include a nonstandard feature.
    - Good candidates to upgrade are the single-step true/false classification items in 433–475.
    - Aim these C3 questions at the thinner areas: A2 (transfer functions, poles and zeros; only 26 questions) and A10. Give them task types B5 (design) or B6 (explain/justify), and state-space (D2) or verbal (D4) representations.
  - Near-duplicates (R6): The Nyquist-table cluster (366, 377, 378, 379) has 4 members, which exceeds the limit of 3. Replace at least one of them with a non-duplicate question, for example a Nyquist question that asks for a stability gain range rather than Z. This brings the cluster to 3 or fewer and the clustered share to 47/475, which is under 10%.
  - Replacing more pairs would add margin. The best candidates are 161/209, 162/364, 203/369, 177/204 and 163/173/207. In each case, keep one member and change what the other asks for, rather than only its numbers.
  - Task type (no rule failure, but the closest to its limit): B1 (compute a number) is at 31.6%. Making the new or replacement questions B5 or B6 rather than B1 will keep R3 safely passing.
