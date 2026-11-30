# Q2 submission diversity audit

GPT-6.2 Sol applied the course prompt to Q2-001 through Q2-235 on November 30, 2026. The SHA-256 of the UTF-8 prompt with LF line endings is 6084bf4214968eb81ba501dff24b68907144b7e475a44d19a3493b5bf22455c3.

VERDICT: PASS

COUNTS  
  N = 235  
  Axis A: A8=38, A3=32, A4=26, A6=26, A9=26, A2=22, A7=22, A1=19, A5=19, A10=5 (nonlinear control and hybrid dynamics)  
  Axis B: B1=77, B5=41, B4=38, B2=36, B3=35, B6=8  
  Axis C: C2=123, C3=62, C1=50  
  Axis D: D1=106, D3=53, D2=44, D4=32

RULES  
  R1 PASS — 10 distinct Axis A labels  
  R2 PASS — A8 holds 38/235 (16.17%)  
  R3 PASS — B1 holds 77/235 (32.77%)  
  R4 PASS — C2 holds 123/235 (52.34%), and C3 holds 62/235 (26.38%)  
  R5 PASS — 4 distinct Axis D labels  
  R6 PASS — 20/235 questions (8.51%) are in clusters, with a maximum cluster size of 2

NEAR-DUPLICATE CLUSTERS  
  2, 190 — Derive the reduced input-to-output transfer function from a two-state realization.  
  4, 171 — Find the real-axis breakaway point between two open-loop poles.  
  5, 175 — Compute the gain margin as a ratio at the −180° phase crossing.  
  12, 172 — Compute the 2% step settling time using the all-subsequent-times definition.  
  24, 211 — Find input-vector parameter values that make a two-state system uncontrollable.  
  48, 191 — Compute the real-axis intersection of the root-locus asymptotes.  
  161, 209 — Compute phase margin at the unique unity-gain crossover of a given loop transfer function.  
  170, 205 — Reduce a nested feedback block diagram to the reference-to-output transfer function.  
  173, 207 — Find the supremum of stabilizing positive gains for a second-order discrete-time unity-feedback loop.  
  177, 204 — Compute signed steady-state tracking error for a ramp reference and a constant plant-input disturbance.
