# Candidate diversity screen

Model: claude-opus-5-5 (fresh claude -p, no tools, one turn), 2026-11-30. N = 545: 545 accepted Q2 questions (numbers 1-545) plus candidates 546-545:



Candidates placed in near-duplicate clusters: none

## Reply

VERDICT: PASS

COUNTS
  N = 545
  Axis A: A3=76, A6=71, A9=71, A1=64, A8=54, A10=53 (other: nonlinear systems, Lyapunov, robustness, saturation/anti-windup, describing functions), A7=51, A4=41, A5=41, A2=23
  Axis B: B1=159, B3=129, B2=111, B4=62, B5=50, B6=34
  Axis C: C2=277, C1=147, C3=121
  Axis D: D1=245, D3=123, D4=110, D2=67

RULES
  R1 PASS — 10 distinct Axis A labels used
  R2 PASS — most common Axis A label (A3) holds 76/545 = 13.9%
  R3 PASS — most common Axis B label (B1) holds 159/545 = 29.2%
  R4 PASS — most common Axis C label (C2) holds 277/545 = 50.8%; C3 holds 121/545 = 22.2%
  R5 PASS — 4 distinct Axis D labels used
  R6 PASS — 10/545 = 1.8% in near-duplicate clusters; largest cluster has 2 questions

NEAR-DUPLICATE CLUSTERS
  19, 383 — both derive the squared frequency-response magnitude of a given transfer function as a rational function of ω
  27, 340 — both find the largest delay that keeps a unity-feedback loop stable
  224, 228 — both compute the phase lag a pure time delay adds at a given frequency
  391, 437 — both decide whether a decaying impulse response implies BIBO stability
  426, 540 — both judge which state-space quantities are invariant under a similarity transformation
