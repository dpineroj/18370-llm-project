# Candidate diversity screen

Model: claude-opus-5-5 (fresh claude -p, no tools, one turn), 2026-11-30. N = 493: 483 accepted Q2 questions (numbers 1-483) plus candidates 484-493:

- 484: unit_dc_gain_tf_symbolic
- 485: ramp_response_symbolic
- 486: locus_symmetry_claim
- 487: bode_gain_phase_claim
- 488: canonical_form_property_claim
- 489: pd_ramp_error_unchanged_claim
- 490: s_to_z_mapping_claims
- 491: base_excitation_tf_symbolic
- 492: force_voltage_analogy_choice
- 493: added_zero_overshoot_claim

Candidates placed in near-duplicate clusters: none

## Reply

VERDICT: FAIL

COUNTS
  N = 493
  Axis A: A6=68, A9=60, A3=58, A4=57, A8=56, A1=50, A7=45, A5=38, A10=31, A2=30
  Axis B: B1=156, B3=96, B2=89, B4=67, B5=50, B6=35
  Axis C: C1=222, C2=181, C3=90
  Axis D: D1=224, D3=103, D4=98, D2=68

RULES
  R1 PASS — 10 distinct Axis A labels used
  R2 PASS — most common Axis A label is A6, at 68/493 = 13.8%
  R3 PASS — most common Axis B label is B1, at 156/493 = 31.6%
  R4 PASS — most common Axis C label is C1, at 222/493 = 45.0%; C3 share = 90/493 = 18.3%
  R5 PASS — 4 distinct Axis D labels used
  R6 FAIL — 63/493 = 12.8% of questions sit in near-duplicate clusters (limit 10%); the largest cluster has 3 questions (within the limit)

NEAR-DUPLICATE CLUSTERS
  4, 171 — real-axis breakaway point between two open-loop poles of a root locus
  5, 175 — gain margin of a given rational loop transfer function, as a plain ratio
  6, 442 — true/false: can state feedback stabilize a two-state system with one uncontrollable mode
  11, 231 — feedback gain that gives a repeated (critically damped) closed-loop pole
  12, 172 — exact 2% settling time of a given closed-loop step response
  20, 374 — steady-state error to a unit ramp in a feedback loop
  22, 210 — root-locus gain that puts the complex pair at a specified damping ratio
  23, 417 — squared frequency-response magnitude as a rational function of ω
  24, 211 — parameter value at which a two-state pair loses controllability
  31, 365 — delay margin, the largest transport delay that keeps the loop stable
  38, 382 — partial-fraction coefficient of one exponential mode in a time response
  47, 370 — frequency of the sustained oscillation at the marginal-stability gain
  48, 191 — real-axis intersection (centroid) of root-locus asymptotes
  104, 208 — state-feedback gains placing closed-loop poles at specified locations
  161, 209 — numerical phase margin of a given loop
  162, 364 — supremum stabilizing proportional gain for a loop with transport delay
  164, 178 — unstable-plant Routh problem: threshold gain K* and imaginary-axis crossing frequency
  166, 206 — compensator gain and zero/pole placing two closed-loop poles at −2±2j, plus the remaining pole
  170, 205 — block-diagram reduction with inner and outer loops to Y/R
  173, 207 — exact supremum stabilizing gain for a second-order discrete loop with one zero
  176 — (not clustered)
  190, 413 — state-space model to transfer function for a two-state companion-form system
  203, 369 — supremum stabilizing gain via Routh, to 4 significant figures
  226, 384 — PD gains placing a specified closed-loop pole pair around a double-integrator-type plant
  229, 289 — root-locus gain that puts a closed-loop pole at a specified real point
  249, 278 — phase contributed by a pure time delay at a given frequency
  294, 404 — open interval of a parameter for which a characteristic polynomial is Hurwitz
  306, 419 — time constant of a model linearized about an equilibrium
  366, 377, 378 — closed-loop RHP pole count Z from a tabulated continuous-time Nyquist locus
  367, 368 — value of an internal signal at a fixed time after an unstable pole-zero cancellation, under an input-disturbance step
  376, 380 — small-signal DC gain of a nonlinear model linearized about an equilibrium

WHAT TO ADD
  - R6 is the only failing rule. 63 questions sit in clusters, and at most 49 may (10% of 493).
  - Rewrite at least 7 questions, preferably 8 for a safety margin. Each should be one member of a different pair listed above, changed to ask a different quantity or task type.
    - Each rewrite takes 2 questions out of cluster membership.
    - If you delete questions instead of rewriting them, you need at least 8 deletions.
  - Break up the 366/377/378 Nyquist-table triple. Rewrite at least one member as something other than "find Z from the table", for example:
    - reading a gain or phase margin from the table, or
    - a B6 justification of the encirclement count.
  - Point the rewrites at the thinnest categories, so the other rules gain margin:
    - B6 (explain/justify) is only 35/493 = 7.1%. Turn about 4 of the rewrites into explain/justify tasks.
    - D2 (state-space matrices) is the least-used representation at 68. Give about 3 of the rewrites an explicit state-space model.
    - Make about 3 of the rewrites C3 (combining ideas or handling a nonstandard feature). C3 currently passes at 18.3%, so this keeps it above 15% with room to spare.
  - Good candidates to rewrite are pairs in the over-represented Axis A topics A6 (frequency response) and A9 (discrete-time). Examples: 249/278, 161/209, 162/364, 173/207.
