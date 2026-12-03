# Candidate diversity screen

Model: claude-opus-5-5 (fresh claude -p, no tools, one turn), 2026-11-30. N = 554: 545 accepted Q2 questions (numbers 1-545) plus candidates 546-554:

- 546: damping_spec_gain_then_peak_time
- 547: inverted_equilibrium_feedback_threshold
- 548: zoh_integrator_gain_limit
- 549: state_space_gain_at_frequency
- 550: lyapunov_quadratic_cost
- 551: deadbeat_state_feedback_gains
- 552: output_mean_square_sinusoid
- 553: cubic_equilibrium_eigenvalues
- 554: breakaway_point_gain

Candidates placed in near-duplicate clusters: ['breakaway_point_gain', 'deadbeat_state_feedback_gains', 'lyapunov_quadratic_cost']

## Reply

VERDICT: FAIL

COUNTS
  N = 554
  Axis A: A3=80, A6=71, A9=67, A1=64, A8=61, A4=59, A7=53, A5=42, A2=34, A10=23 (A10 covers nonlinear elements, robustness/sensitivity, saturation/backlash/dead zone, describing functions)
  Axis B: B1=176, B3=130, B2=110, B4=60, B5=44, B6=34
  Axis C: C1=260, C2=233, C3=61
  Axis D: D1=248, D3=130, D4=107, D2=69

RULES
  R1 PASS — 10 distinct Axis A labels used
  R2 PASS — largest Axis A share is A3 at 80/554 = 14.4%
  R3 PASS — largest Axis B share is B1 at 176/554 = 31.8%
  R4 FAIL — largest Axis C share is C1 at 260/554 = 46.9% (within limit), but C3 is only 61/554 = 11.0% (below the 15% minimum)
  R5 PASS — 4 distinct Axis D labels used
  R6 PASS — 17/554 = 3.1% of questions are in near-duplicate clusters; largest cluster has 3 questions

NEAR-DUPLICATE CLUSTERS
  27, 340 — both ask for the delay margin (largest stable transport delay) of a unity-feedback loop with given L(s)
  53, 486 — both ask whether putting the derivative term on the measurement removes the derivative kick at a reference step
  126, 450 — both ask whether the final value theorem prediction is valid for a given Y(s) with imaginary-axis or right-half-plane poles
  158, 551 — both ask for deadbeat state-feedback gains for a 2-state discrete-time system
  245, 550 — same A matrix, same Lyapunov equation; the requested integral in 550 equals P11 asked for in 245
  262, 554 — both ask for the gain at the real-axis breakaway point of K/[s(s+a)...]
  10, 516 — both ask for the prefilter gain giving unit closed-loop DC gain with a non-unity sensor gain
  243, 371, 396 — each asks for the Routh-Hurwitz stability bound or interval on a single parameter in a cubic characteristic polynomial

WHAT TO ADD
  - The only failing rule is the C3 share. C3 questions (combining two or more ideas, or handling a nonstandard feature) are 11.0%; they must reach at least 15%.
    - Fix by adding: add at least 26 new C3 questions, since (61+26)/(554+26) = 15.0%.
    - Fix by converting: alternatively, rewrite at least 23 existing C1 questions into C3 versions, which keeps N = 554.
  - C1 is the most over-represented level at 46.9%. Prefer converting or replacing C1 items rather than adding on top of them.
    - Good candidates are the many one-step true/false claims in 401–500 and the single-formula numeric items in 170–260.
  - Spread the new C3 items across topics where C3 is currently scarce:
    - A2 transfer functions/poles/zeros: about 4
    - A7 state-space: about 4
    - A8 controller design: about 4
    - A10 nonlinear and robustness: about 3
    - A9 discrete-time: about 3
    - A6 frequency response: about 3
    - A5 root locus: about 3
    - A1 modeling: about 2
  - Watch Axis B. B1 (compute a number) is already at 31.8%, close to the 35% cap.
    - Write most new C3 items as B2 (derive), B5 (design), B6 (justify) or B4 (range/condition), not plain numeric computation.
    - Adding 26 more B1 items would push B1 to about 34.8%.
  - Optional: trim the small near-duplicate clusters listed above. They do not currently break R6, but each replaced duplicate is a good slot for one of the new C3 questions.
