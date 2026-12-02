# Candidate diversity screen

Model: claude-opus-5-5 (fresh claude -p, no tools, one turn), 2026-11-30. N = 520: 509 accepted Q2 questions (numbers 1-509) plus candidates 510-520:

- 510: observer_controller_charpoly_symbolic
- 511: integral_state_feedback_symbolic
- 512: saturated_p_loop_steady_state
- 513: nonunity_sensor_step_error
- 514: two_tone_steady_state_symbolic
- 515: z_pole_damping_ratio
- 516: undershoot_time
- 517: ramp_error_stability_infimum
- 518: discrete_frequency_response_amplitude
- 519: gm_then_step_error
- 520: critical_gain_settling

Candidates placed in near-duplicate clusters: ['nonunity_sensor_step_error']

## Reply

VERDICT: FAIL

COUNTS
  N = 520
  Axis A: A6=67, A3=66, A9=64, A1=57, A8=53, A10=53, A7=49, A5=40, A4=39, A2=32
  Axis B: B1=163, B3=106, B2=98, B4=68, B5=50, B6=35
  Axis C: C1=228, C2=213, C3=79
  Axis D: D1=245, D3=106, D4=98, D2=71

  A10 topics include Lyapunov/energy methods, nonlinear equilibria and finite escape, saturation/anti-windup, backlash, dead zone, describing functions, sensitivity, small-gain/sector/passivity, switched/reset systems, actuator allocation and tracking limitations.

RULES
  R1 PASS — 10 distinct Axis A labels used (need ≥6)
  R2 PASS — largest Axis A share is A6 = 67/520 = 12.9% (limit 25%)
  R3 PASS — largest Axis B share is B1 = 163/520 = 31.3% (limit 35%)
  R4 PASS — largest Axis C share is C1 = 228/520 = 43.8% (limit 60%); C3 = 79/520 = 15.2% (need ≥15%, passes only narrowly)
  R5 PASS — 4 distinct Axis D labels used (need ≥3)
  R6 FAIL — 40/520 = 7.7% in near-duplicate clusters (limit 10%), but one cluster has 4 questions (limit 3)

NEAR-DUPLICATE CLUSTERS
  366, 377, 378, 379 — closed-loop RHP pole count Z from a tabulated Nyquist locus via Z=N+P (size 4)
  2, 190, 413 — transfer function Y/U derived from given state equations (size 3)
  294, 404, 430 — open stability interval of a gain parameter from a characteristic polynomial / Routh (size 3)
  162, 364 — supremum stabilizing gain for a loop with pure transport delay
  31, 365 — maximum tolerable delay before loss of stability
  164, 178 — threshold gain K* and imaginary-axis crossing frequency for a plant with an RHP pole
  166, 206 — compensator gain/zero/pole triple placing two poles at −2±2j, plus the remaining pole
  177, 204 — steady-state error under ramp reference plus constant input-load disturbance, P control
  173, 207 — supremum stabilizing gain for a given discrete G(z) loop
  170, 205 — block-diagram reduction with inner loop and feedforward/outer sensor to Y/R
  48, 191 — real-axis intersection point of root-locus asymptotes
  12, 172 — exact 2% settling time of a step response
  22, 210 — gain placing root-locus complex poles at a specified damping ratio
  47, 370 — frequency of the sustained oscillation at the stability boundary
  238, 513 — steady-state true error r−y with non-unity sensor in the feedback path
  203, 369 — supremum stabilizing gain from a high-order loop transfer function
  249, 278 — phase lag of a pure time delay at a given frequency
  376, 380 — small-signal DC gain of a linearized nonlinear system

WHAT TO ADD
  - Fix R6 (required): break up the 4-question Nyquist-table cluster (366, 377, 378, 379). Replace at least 1 of them, preferably 2, with questions on a different Axis A topic or a different Axis B task. For example, a B6 justification of the encirclement count, or a B5 design asking for a gain range from a Nyquist table. This brings the cluster to 3 or fewer questions.
  - Strengthen R4 (strongly recommended): C3 sits at 15.2%, only about 1 question above the threshold. Swapping in a C1/C2 replacement for a removed C3 Nyquist item would push the set to FAIL. Make any replacement C3, and convert about 5–10 C1 items into C3 items.
    - Good candidates for conversion are the true/false items in 433–500 and the one-line Bode/root-locus lookups in 191–200 and 277–290.
    - Ways to convert them include combining two topics (for example, sampling plus root locus, or delay plus steady-state error) or adding a nonstandard feature (an RHP zero, a non-unity sensor, a nonlinearity).
  - Optional balance improvements (not needed to pass):
    - B1 (31.3%) is the most common task type. Shifting about 10 B1 items toward B5 (design) or B6 (justify) would add margin under the 35% cap. B6 is thin in questions 101–300 and 401–520.
    - Pruning duplicates of size 2 (for example, one each from 162/364, 31/365 and 173/207) would lower the 7.7% near-duplicate share.
