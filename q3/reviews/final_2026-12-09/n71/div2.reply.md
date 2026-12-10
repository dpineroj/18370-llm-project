VERDICT: FAIL

COUNTS
  N = 71
  Axis A: A6=16, A3=13, A9=10, A1=8, A7=7, A8=6, A5=5, A10=3, A2=2, A4=1
  Axis B: B1=25, B4=17, B2=16, B5=8, B3=5
  Axis C: C3=42, C2=28, C1=1
  Axis D: D1=45, D3=11, D4=8, D2=7

RULES
  R1 PASS — 10 distinct Axis A labels
  R2 PASS — 16/71 = 22.54%
  R3 FAIL — 25/71 = 35.21%
  R4 PASS — max share 42/71 = 59.15%; C3 share 42/71 = 59.15%
  R5 PASS — 4 distinct Axis D labels
  R6 FAIL — 4/71 = 5.63% in clusters; largest cluster size = 4

NEAR-DUPLICATE CLUSTERS
  1, 2, 7, 8
    All are Nyquist-criterion questions asking for Z, the number of closed-loop unstable poles, from a given loop transfer function plus a frequency-response table.

WHAT TO ADD
  - Replace 1 of Questions 1, 2, 7, 8 with a non-near-duplicate question. To break the cluster, it should not ask for Nyquist-based Z from a lookup table.
  - Make that replacement a non-B1 task, preferably B2, B3, or B6. One such replacement is enough to bring B1 below 35% and also fix the oversized near-duplicate cluster.
  - Best targets for the replacement are lighter areas such as A2 or A4, ideally using D2 or D3 rather than another D1 transfer-function-only setup.