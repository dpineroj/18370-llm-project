# Candidate diversity screen

Model: claude-opus-5-5 (fresh claude -p, no tools, one turn), 2026-11-30. N = 464: 451 accepted Q2 questions (numbers 1-451) plus candidates 452-464:

- 452: d479
- 453: d480
- 454: d481
- 455: d482
- 456: d483
- 457: d484
- 458: d485
- 459: d486
- 460: d487
- 461: d488
- 462: d489
- 463: d490
- 464: d491

Candidates placed in near-duplicate clusters: none

## Reply

VERDICT: PASS

COUNTS
  N = 464
  Axis A: A6=62, A8=59, A1=56, A9=56, A3=52, A7=43, A10=43 (Other: nonlinear/Lyapunov stability, describing functions, saturation/backlash/dead zone, sensitivity and robustness, switched/hybrid systems), A4=38, A5=34, A2=21
  Axis B: B1=151, B3=80, B2=79, B4=66, B5=57, B6=31
  Axis C: C2=210, C1=164, C3=90
  Axis D: D1=207, D3=107, D4=93, D2=57

RULES
  R1 PASS — 10 distinct Axis A labels used
  R2 PASS — largest Axis A share is A6, 62/464 = 13.4%
  R3 PASS — largest Axis B share is B1, 151/464 = 32.5%
  R4 PASS — largest Axis C share is C2, 210/464 = 45.3%; C3 share is 90/464 = 19.4%
  R5 PASS — 4 distinct Axis D labels used
  R6 PASS — 39/464 = 8.4% of questions sit in near-duplicate clusters; largest cluster has 3 questions

NEAR-DUPLICATE CLUSTERS
  5, 175 — gain margin as a plain ratio for a given rational loop transfer function
  161, 209 — phase margin to 4 significant figures for a given loop transfer function
  162, 364 — supremum of proportional gain for stability of a loop with a transport delay
  173, 207 — exact supremum of gain for stability of a given discrete-time loop G(z)
  203, 369 — supremum of proportional gain for stability of a higher-order rational loop
  294, 404 — open stability interval of a gain from a given characteristic polynomial
  366, 377, 378 — number of closed-loop RHP poles Z read from a tabulated continuous-time Nyquist plot
  48, 191 — real-axis centroid of the root-locus asymptotes
  166, 206 — lead/lag compensator gains placing poles at −2±2j, plus the remaining pole
  226, 384 — PD gains placing closed-loop poles at specified locations
  177, 204 — steady-state error for a ramp reference with a constant input load under a proportional controller
  367, 368 — value at a given time of an internal signal in a loop with a hidden pole-zero cancellation, driven by a step input disturbance
  170, 205 — Y/R reduction of a block diagram with an inner loop
  376, 380 — small-signal DC gain of a nonlinear model linearized about a given equilibrium
  190, 413 — transfer function from given 2-state companion-form state-space matrices
  249, 278 — phase of a pure time delay at a given frequency
  23, 417 — squared frequency-response magnitude as a rational function of ω
  24, 211 — parameter value in the input matrix making a 2-state pair uncontrollable
  6, 442 — true/false: can static state feedback stabilize a given 2-state system
