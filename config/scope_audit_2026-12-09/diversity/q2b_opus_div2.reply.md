VERDICT: PASS

COUNTS
  N = 458
  Axis A: A3=65, A9=58, A6=50, A10=48, A1=47, A7=47, A8=45, A5=40, A4=30, A2=28
  Axis B: B3=121, B1=113, B2=105, B5=47, B4=43, B6=29
  Axis C: C2=191, C1=186, C3=81
  Axis D: D1=219, D3=107, D4=73, D2=59

RULES
  R1 PASS — 10 distinct Axis A labels used (A10 = Lyapunov/nonlinear stability, anti-windup/bumpless transfer, robustness/sensitivity, fundamental limits, internal stability)
  R2 PASS — largest Axis A label is A3 at 65/458 = 14.2%
  R3 PASS — largest Axis B label is B3 at 121/458 = 26.4%
  R4 PASS — largest Axis C label is C2 at 191/458 = 41.7%; C3 = 81/458 = 17.7%
  R5 PASS — 4 distinct Axis D labels used
  R6 PASS — 16/458 = 3.5% in near-duplicate clusters; largest cluster has 2 questions

NEAR-DUPLICATE CLUSTERS
  10, 423 — prefilter gain N that gives unit closed-loop DC gain with a non-unity sensor (A8/B5)
  11, 170 — single gain that makes a second-order closed loop have a repeated (critically damped) pole (A8/B5)
  84, 154 — state-feedback gains that place closed-loop eigenvalues at given locations (A8/B5)
  169, 209 — gain that puts a closed-loop pole at a given real point on the locus (A5/B5)
  212, 408 — true/false: is the unity-feedback loop stable for every K>0 (A4/B3)
  213, 298 — true/false: are all roots of a given quartic characteristic polynomial in the LHP (A4/B3)
  214, 309 — true/false: is ẋ=Ax asymptotically stable for a given numeric matrix (A4/B3)
  287, 312 — exact open interval of a gain for closed-loop stability via Routh (A4/B4)