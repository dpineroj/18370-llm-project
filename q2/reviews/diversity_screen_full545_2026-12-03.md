# Candidate diversity screen

Model: claude-opus-5-5 (fresh claude -p, no tools, one turn), 2026-11-30. N = 545: 545 accepted Q2 questions (numbers 1-545) plus candidates 546-545:



Candidates placed in near-duplicate clusters: none

## Reply

VERDICT: FAIL

COUNTS
  N = 545
  Axis A: A3=75, A6=72, A9=66, A1=62, A8=58, A10=58, A7=53, A5=43, A4=30, A2=28
  Axis B: B1=154, B3=129, B2=112, B4=60, B5=55, B6=35
  Axis C: C2=239, C1=226, C3=80
  Axis D: D1=248, D3=130, D4=96, D2=71

RULES
  R1 PASS — 10 distinct Axis A labels used (A10 items include Lyapunov analysis, describing functions, switched and hybrid systems, saturation and dead zone, sector bounds, small-gain and robustness, sensitivity, and internal stability or well-posedness)
  R2 PASS — most common Axis A label is A3 at 75/545 = 13.8%
  R3 PASS — most common Axis B label is B1 at 154/545 = 28.3%
  R4 FAIL — most common Axis C label is C2 at 239/545 = 43.9%, which is within the limit, but C3 is 80/545 = 14.7%, below the required 15% (the threshold is 81.75, so 82 are needed)
  R5 PASS — 4 distinct Axis D labels used
  R6 PASS — 24/545 = 4.4% of questions sit in near-duplicate clusters, and the largest cluster has 3 questions

NEAR-DUPLICATE CLUSTERS
  10, 516 — prefilter gain N that gives unit closed-loop DC gain with a non-unity sensor gain around a first-order plant
  19, 383 — squared frequency-response magnitude |G(jω)|² written as a rational function of ω
  27, 340 — supremum of the transport delay before closed-loop instability (delay margin)
  126, 450 — whether the final value theorem applies when Y(s) has imaginary-axis or RHP poles
  131, 421 — whether a matrix with a repeated eigenvalue and a Jordan block is diagonalizable or similar to a scaled identity
  204, 214 — finite zero locations of a given PID or PI controller
  213, 248, 514 — identifying a first-order G(s) from frequency-domain magnitude or phase data
  243, 371, 396 — Routh-Hurwitz stability interval of a single gain parameter in a cubic characteristic equation
  270, 382 — true/false decision on whether a given polynomial is Hurwitz
  271, 393 — true/false decision on asymptotic stability of a given numeric state matrix
  293, 403 — continuous unwrapped phase expression of a loop or factor as a function of ω

WHAT TO ADD
  - R4 is the only failing rule, and it fails narrowly. C3 is 2 short if you replace existing questions and 3 short if you only add new ones.
  - Simplest fix: rewrite or replace at least 2 C1 items as C3. Good candidates are the true/false single-fact questions in the 399–487 block, where 66 of 100 items are C1.
  - Or add at least 3 new C3 questions. Because the margin depends on difficulty judgments, aim for roughly 6–10 extra C3 questions so the set clears 15% comfortably.
  - Choose the new or rewritten C3 questions so they don't skew other axes:
    - Topics: prefer A2 (transfer functions, poles and zeros) and A4 (stability tests), the two least-used topics. For example, combine pole-zero structure with internal stability, or a Routh test with a nonstandard feature such as a parameter-dependent leading coefficient.
    - Task types: favor B6 (explain or justify, 35 items) and B5 (design, 55 items), not B1 or B3.
    - Representations: favor D2 (state-space, 71 items) and avoid adding more D1.
  - Optionally, cut the 11 near-duplicate clusters down to one member each and use the freed slots for the new C3 items. R6 already passes, so this is not required.
