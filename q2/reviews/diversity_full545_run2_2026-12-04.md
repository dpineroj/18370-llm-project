# Candidate diversity screen

Model: claude-opus-5-5 (fresh claude -p, no tools, one turn), 2026-11-30. N = 545: 545 accepted Q2 questions (numbers 1-545) plus candidates 546-545:



Candidates placed in near-duplicate clusters: none

## Reply

VERDICT: FAIL

COUNTS
  N = 545
  Axis A: A3=77, A9=69, A6=68, A1=62, A10=58 (Other: nonlinear/Lyapunov analysis, saturation/anti-windup, backlash/dead zone, describing functions, robustness/sensitivity, switched/reset systems), A7=54, A8=50, A5=41, A4=36, A2=30
  Axis B: B1=168, B3=128, B2=112, B4=55, B5=48, B6=34
  Axis C: C1=243, C2=221, C3=81
  Axis D: D1=251, D3=109, D4=104, D2=81

RULES
  R1 PASS — 10 distinct Axis A labels used
  R2 PASS — largest Axis A share is A3 at 77/545 = 14.1%
  R3 PASS — largest Axis B share is B1 at 168/545 = 30.8%
  R4 FAIL — largest Axis C share is C1 at 243/545 = 44.6% (OK), but C3 is only 81/545 = 14.9%, below the 15% floor
  R5 PASS — 4 distinct Axis D labels used
  R6 PASS — 12/545 = 2.2% of N sits in near-duplicate clusters; largest cluster has 2 questions

NEAR-DUPLICATE CLUSTERS
  27, 340 — both find the largest transport delay that keeps a unity-feedback loop stable (delay margin), differing only in L(s)
  126, 450 — both ask whether the final value theorem correctly gives lim y(t) for a given Y(s)
  259, 368 — both ask for the net number of clockwise Nyquist encirclements of −1 for a given L(s)
  270, 382 — both ask true/false whether every root of a given characteristic polynomial has negative real part
  271, 393 — both ask true/false whether ẋ = Ax is asymptotically stable for a given numeric matrix A
  371, 396 — both ask for the open interval of a gain parameter giving closed-loop stability via Routh-Hurwitz

WHAT TO ADD
  - R4 is the only failing rule, and it fails narrowly. C3 sits at 81/545. Reaching 15% needs at least 82 C3 questions at the current N.
  - For a safe margin, add about 5 new C3 questions. That gives 86/550 = 15.6%. Each one should combine two or more ideas or include a nonstandard feature.
  - Alternatively, rewrite about 3–5 existing C1 questions to C3 level.
  - The best places to upgrade are in questions 401–500. That range is almost entirely single-step true/false items: 70/100 are C1 and 0 are C3.
  - Aim the new C3 questions at the least-used topics: A2 (transfer functions, poles and zeros; 30) and A4 (stability tests; 36).
  - Where possible, give these questions state-space models (D2, the least-used representation at 81). Use derive/explain tasks (B2 or B6) rather than true/false (B3) or compute (B1).
  - This keeps B1 (30.8%) and B3 (23.5%) from creeping toward the 35% cap.
  - Do not add C1 items. They would dilute the C3 share further.
