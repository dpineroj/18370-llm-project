# Candidate diversity screen

Model: claude-opus-5-5 (fresh claude -p, no tools, one turn), 2026-11-30. N = 526: 518 accepted Q2 questions (numbers 1-518) plus candidates 519-526:

- 519: delay_phase_margin_value
- 520: duffing_equilibrium_class
- 521: time_varying_decay_class
- 522: ic_laplace_symbolic
- 523: controller_integrators_needed
- 524: sensor_delay_error_claim
- 525: discrete_pole_settling_time
- 526: impulse_mass_damper_final_position

Candidates placed in near-duplicate clusters: ['delay_phase_margin_value']

## Reply

VERDICT: FAIL

COUNTS
  N = 526
  Axis A: A6=72, A3=66, A9=65, A8=60, A1=57, A10=47 (nonlinear systems, Lyapunov analysis, robustness and sensitivity, saturation and switching), A7=46, A4=41, A5=41, A2=31
  Axis B: B1=153, B3=120, B2=98, B4=72, B5=53, B6=30
  Axis C: C1=243, C2=207, C3=76
  Axis D: D1=239, D3=115, D4=105, D2=67

RULES
  R1 PASS — 10 distinct Axis A labels used
  R2 PASS — largest Axis A share is A6, 72/526 = 13.7%
  R3 PASS — largest Axis B share is B1, 153/526 = 29.1%
  R4 FAIL — largest Axis C share is C1, 243/526 = 46.2% (within the limit), but C3 is 76/526 = 14.4%, below the 15% minimum
  R5 PASS — 4 distinct Axis D labels used
  R6 FAIL — 59/526 = 11.2% of questions sit in near-duplicate clusters (limit 10%); largest cluster has 4 questions (limit 3)

NEAR-DUPLICATE CLUSTERS
  15, 161, 209, 519 — compute the phase margin of a given loop (A6, B1)
  366, 377, 378, 379 — count closed-loop RHP poles Z from a tabulated Nyquist locus (A6, B1)
  124, 163, 173, 207 — find the upper stabilizing gain of a sampled/discrete loop (A9, B4)
  167, 203, 369 — find the upper stabilizing gain K of a continuous loop by Routh (A4, B4)
  2, 190, 413 — convert state equations to a transfer function Y/U (A2, B2)
  126, 229, 289 — choose the gain that puts a closed-loop pole at a given point (A5, B5)
  5, 175 — compute the gain margin as a ratio (A6, B1)
  162, 364 — supremum of stabilizing gain for a loop with transport delay (A6, B4)
  31, 365 — maximum tolerable delay before instability (A6, B4)
  164, 178 — threshold gain K* and crossing frequency for an open-loop unstable plant (A4, B4)
  48, 191 — real-axis intersection of root-locus asymptotes (A5, B1)
  4, 171 — real-axis breakaway point location (A5, B1)
  177, 204 — steady-state error for ramp reference plus constant input load under P control (A3, B1)
  20, 374 — steady-state ramp tracking error (A3, B1)
  12, 172 — exact 2% settling time of a step response (A3, B1)
  166, 206 — compensator (K, p or z) placing poles at -2±2j, plus the third pole (A8, B5)
  226, 384 — PD gains placing a specified complex pole pair (A8, B5)
  22, 210 — root-locus gain giving a specified damping ratio (A5, B5)
  170, 205 — reduce a nested block diagram to Y/R (A1, B2)
  256, 263 — reduce a series/parallel cascade of simple blocks to one TF (A1, B2)
  376, 380 — linearize a nonlinear model and compute the small-signal DC gain (A1, B1)
  249, 278 — phase contributed by a pure delay at a given frequency (A6, B1)
  24, 211 — parameter value at which a two-state pair loses controllability (A7, B4)
  293, 416 — decide whether a quartic characteristic polynomial is Hurwitz (A4, B3)
  262, 267 — solve a Lyapunov equation for an entry of P (A10, B1)

WHAT TO ADD
  - Break up the over-sized clusters. Replace one question in each 4-member cluster (phase margin 15/161/209/519; tabulated Nyquist Z 366/377/378/379; discrete stability gain 124/163/173/207). That brings each down to 3.
  - Lower the near-duplicate share to 10% or less. After the step above, also replace one member of at least three of the 2-member pairs. Good candidates are 177/204, 170/205 and 376/380. That cuts the clustered count from 59 to about 50, roughly 9.5% of 526.
  - Raise C3 to at least 15%. That means at least 79 of 526, so you need 3 or more net additional C3 questions. The 9 replacement questions above should all be C3 (combining two ideas or a nonstandard feature). Take the removed questions from C1/C2 members where possible, so that C3 ends near 16%.
  - Spend those replacement C3 slots on the thinnest topics. A2 (transfer functions, poles and zeros: 31) is the least represented, followed by A4 and A5 (41 each). Aim for about 4 C3 questions on A2 and 2–3 each on A4/A5.
  - Favor B6 (explain or justify: 30) and B5 (design: 53) for these replacements, rather than more B1 numeric computations.
  - Where practical, give the model in state-space matrix form (D2: 67, the least used representation).
