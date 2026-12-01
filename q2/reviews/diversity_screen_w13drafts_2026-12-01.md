# Candidate diversity screen

Model: claude-opus-5-5 (fresh claude -p, no tools, one turn), 2026-11-30. N = 492: 483 accepted Q2 questions (numbers 1-483) plus candidates 484-492:

- 484: positive_feedback_symbolic
- 485: peak_time_symbolic
- 486: cubic_marginal_decision
- 487: first_order_ss_tf_symbolic
- 488: p_gain_step_error_claim
- 489: zoh_first_order_symbolic
- 490: pendulum_equilibrium_class
- 491: thermal_rc_symbolic
- 492: sampling_period_destabilize_claim

Candidates placed in near-duplicate clusters: ['cubic_marginal_decision', 'first_order_ss_tf_symbolic', 'zoh_first_order_symbolic']

## Reply

VERDICT: FAIL

COUNTS
  N = 492
  Axis A: A6=63, A9=63, A3=57, A8=55, A7=49, A4=46, A1=45, A5=40, A10=40 (Other: nonlinear and Lyapunov analysis, describing functions, saturation and backlash, robustness and sensitivity), A2=34
  Axis B: B1=153, B3=93, B2=90, B4=66, B5=55, B6=35
  Axis C: C1=210, C2=206, C3=76
  Axis D: D1=220, D3=108, D4=99, D2=65

RULES
  R1 PASS — 10 distinct Axis A labels (at least 6 required)
  R2 PASS — largest Axis A share is A6 or A9 at 63/492 = 12.8% (limit 25%)
  R3 PASS — largest Axis B share is B1 at 153/492 = 31.1% (limit 35%)
  R4 PASS — largest Axis C share is C1 at 210/492 = 42.7% (limit 60%); C3 is 76/492 = 15.4% (minimum 15%)
  R5 PASS — 4 distinct Axis D labels (at least 3 required)
  R6 FAIL — 65/492 = 13.2% of questions sit in near-duplicate clusters (limit 10%); three clusters have 4 questions (limit 3)

NEAR-DUPLICATE CLUSTERS
  366, 377, 378, 379 — find the closed-loop RHP pole count Z from a tabulated Nyquist locus
  2, 190, 413, 487 — derive Y(s)/U(s) from given state equations
  124, 163, 173, 207 — find the largest stabilizing proportional gain of a sampled or discrete loop
  293, 416, 486 — decide whether a given characteristic polynomial or ODE is asymptotically stable
  162, 364 — find the supremum stabilizing gain of a delayed loop K e^{-τs}/(second-order)
  31, 365 — find the delay margin (supremum stabilizing delay) of a given loop
  203, 369 — find the supremum stabilizing gain of a continuous unity-feedback loop
  164, 178 — find K* and the crossing frequency for a plant with one RHP pole that is stable for K>K*
  177, 204 — find the steady-state error under a ramp reference plus a constant input load with P control
  166, 206 — choose K and the compensator zero or pole to place -2±2j, and report the third pole
  226, 384 — choose PD gains to place a specified closed-loop pole pair
  104, 208 — choose state-feedback gains for specified closed-loop eigenvalues
  170, 205 — reduce a block diagram with an inner loop to Y(s)/R(s)
  256, 263 — combine series, parallel or inner-loop blocks into one transfer function
  161, 209 — compute the phase margin numerically
  5, 175 — compute the gain margin as a ratio
  4, 171 — find the real-axis breakaway point of a root locus
  48, 191 — find the root-locus asymptote centroid
  458, 489 — derive the ZOH pulse transfer function of a first-order plant
  376, 380 — find the small-signal DC gain of a linearized nonlinear model
  306, 419 — derive the time constant of a linearized first-order nonlinear model
  38, 382 — find the coefficient of one exponential mode in a time response
  169, 240 — evaluate the output at a given time from a transfer function
  12, 172 — find the exact 2% settling time
  24, 211 — find the parameter value that makes an input pair uncontrollable
  262, 267 — solve a Lyapunov equation for an entry of P
  266, 425 — decide BIBO stability from a given impulse response
  249, 278 — compute the phase of a pure delay at a given frequency
  295, 427 — decide asymptotic stability of ẋ=Ax from a given matrix

WHAT TO ADD
  - R6 is the only failing rule. Cut near-duplicates from 65 questions to at most 49, which means removing or substantively rewriting at least 16 cluster members.
  - Every cluster must end up with at most 3 questions. Remove at least one question from each of the four-question clusters: Nyquist-table Z count, state-space to transfer function, discrete maximum gain.
  - A rewrite only counts if it changes the Axis A topic, the Axis B task type, or the quantity asked for. Changing numbers or wording leaves the question a duplicate.
  - Keep the other rules passing while you do this:
    - C3 is only 2 questions above the 15% floor. Any cluster member you delete that is C3 (for example 364, 365, 366, 377, 378, 379, 172) needs a C3 replacement.
    - Make most replacements (about 10 of 16) C3.
    - B1 is at 31% against a 35% cap, and most cluster members are B1. Write replacements mainly as B6 (explain or justify, about 5), B4 (range or condition, about 4) or B5 (design, about 4), with few or no new B1.
    - D2 (state-space given) is the least used representation at 13%. Set about 4 replacements in state-space form.
    - A2 (transfer functions, poles and zeros) is the least used topic at 7%. About 3 replacements on A2 would balance it.
