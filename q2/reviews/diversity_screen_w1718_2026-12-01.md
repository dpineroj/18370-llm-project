# Candidate diversity screen

Model: claude-opus-5-5 (fresh claude -p, no tools, one turn), 2026-11-30. N = 549: 532 accepted Q2 questions (numbers 1-532) plus candidates 533-549:

- 533: d565
- 534: d566
- 535: d567
- 536: d568
- 537: d569
- 538: d570
- 539: d571
- 540: d572
- 541: d573
- 542: d574
- 543: d575
- 544: d576
- 545: d577
- 546: d578
- 547: d579
- 548: d580
- 549: d581

Candidates placed in near-duplicate clusters: ['d567', 'd571']

## Reply

VERDICT: FAIL

COUNTS
  N = 549
  Axis A: A3=76, A9=73, A6=68, A8=60, A1=59, A7=51, A10=46, A4=45, A5=40, A2=31
  Axis B: B1=165, B3=123, B2=103, B4=68, B5=57, B6=33
  Axis C: C2=258, C1=189, C3=102
  Axis D: D1=261, D3=114, D4=101, D2=73

RULES
  R1 PASS — 10 distinct Axis A labels used (minimum 6)
  R2 PASS — largest Axis A share is A3 = 76/549 = 13.8% (maximum 25%)
  R3 PASS — largest Axis B share is B1 = 165/549 = 30.1% (maximum 35%)
  R4 PASS — largest Axis C share is C2 = 258/549 = 47.0% (maximum 60%); C3 = 102/549 = 18.6% (minimum 15%)
  R5 PASS — 4 distinct Axis D labels used (minimum 3)
  R6 FAIL — 46/549 = 8.4% of N is in near-duplicate clusters (maximum 10%, so this part passes), but the largest cluster has 5 questions (maximum 3)

NEAR-DUPLICATE CLUSTERS
  264, 265, 294, 404, 430 — each finds the interval or limit of one loop parameter for asymptotic stability using Routh/Hurwitz on a low-order characteristic polynomial (A4, B4)
  366, 377, 378 — each finds the number of closed-loop RHP poles Z from a tabulated continuous-time Nyquist locus (A6, B1)
  48, 191, 405 — each finds the real-axis centroid of the root-locus asymptotes (A5, B1)
  240, 535, 539 — each finds a first-order or second-order step-type response at one specified time (A3, B1)
  4, 171 — each finds the root-locus real-axis breakaway point between two open-loop poles (A5, B1)
  22, 210 — each finds the gain that puts the root-locus complex pair at damping ratio 0.5 (A5, B5)
  17, 168 — each counts the characteristic roots in the right half-plane using the Routh array (A4, B1)
  161, 209 — each computes the phase margin to 4 significant figures for a given loop (A6, B1)
  162, 364 — each finds the supremum proportional gain for stability of a delayed loop (A6, B4)
  173, 207 — each finds the supremum gain for stability of a second-order discrete loop G(z) (A9, B4)
  203, 369 — each finds the supremum stable proportional gain of a higher-order continuous loop (A4, B4)
  166, 206 — each chooses a first-order compensator's gain and zero or pole to place closed-loop poles at −2±2j and reports the third pole (A8, B5)
  226, 384 — each chooses PD gains to place both closed-loop poles exactly (A8, B5)
  177, 204 — each finds the steady-state error under a ramp reference plus a constant plant-input load with a P controller (A3, B1)
  170, 205 — each reduces an outer-loop / inner-loop block diagram to Y/R (A2, B2)
  367, 368 — each finds a signal value at a fixed time after an input-disturbance step in a loop with an RHP pole-zero cancellation (A3, B1)
  376, 380 — each finds the small-signal DC gain δy/δu of a linearized nonlinear model (A1, B1)
  38, 382 — each finds one partial-fraction coefficient of an exponential mode in a time response (A3, B1)
  249, 278 — each finds the phase lag of a 0.1 s pure delay at one frequency (A6, B1)
  196, 528 — each finds the time at which a second-order response reaches its extremum (A3, B1)

WHAT TO ADD
  - Break up the 5-question Routh stability-range cluster (264, 265, 294, 404, 430). Remove or rewrite at least 2 of them so the cluster has at most 3 questions. Rewrite them into different task types on the same topic, for example:
    - one B6 question that explains why a Routh sign pattern implies a given conclusion;
    - one B3 classify question built on a characteristic polynomial with a special-case row (zero first-column element or all-zero row);
    - one D2 or D3 question where the characteristic polynomial must first be derived from state-space matrices or a physical model.
  - Optionally reduce near-duplicate exposure further, since 8.4% is close to the 10% ceiling. Diversify the three 3-member clusters by changing what each question asks for. For example:
    - In the Nyquist-table cluster (366/377/378), turn one into a B4 question about the gain range that keeps Z = 0.
    - In the asymptote-centroid cluster (48/191/405), turn one into a B6 justification question.
    - In the response-at-a-time cluster (240/535/539), turn one into a B2 question that derives the closed-form response.
