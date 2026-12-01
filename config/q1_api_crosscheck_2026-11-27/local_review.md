# Q1 review of the submission answers

The November 30 review compared the main results of 67 saved blind replies with the Q1 answer records locally. It also checked the statements and answer records on the 33-problem priority list and used the repository's executable verifiers. The priority pass used the existing transcriptions and evidence. It was not a fresh, isolated solve from each page image.

## Changes to submitted text

| Problem | Finding and disposition |
|---|---|
| Easy 5 | The exact phase error at a band edge is arctan(0.1), or 5.710593 degrees. Replaced 5.7 degrees as a strict upper bound with the exact expression. |
| Easy 6 | The default blind PI settings give equal integral times of 10/3. The course convention gives 3 and 3.2, with frequency-method gain pi/5. The blind reply also lists this alternative. Kept the course coefficients and removed the explicit book, edition and table citation from the submitted text. |
| Medium 44 | The direct term for a sinusoid of amplitude A is DA sin(omega t). A zero at the forcing frequency cancels the apparent poles at +/- i omega. Corrected both steps. The steady-state result agrees with the blind reply. |
| Hard 2 | The step input proves a lower bound of 2. Added the matching upper bound for every unit-norm input to the submission itself. |
| Hard 55 | The limiting normalized gain is approximately 0.5439560894. Using the rounded 0.54396 as an inclusive upper bound gives a margin of approximately 0.59999746. Changed the sufficient decimal endpoint to 0.54395. The proposed gain of 0.5 meets the specification. |
| Hard 71 | Replaced a general claim about state-feedback robustness with the nominal Nyquist distance and actual gain boundary for the assigned system. The designed gains and numerical results stand. |

## Coverage and limits

The API returned HTTP 429 with error code `credit_balance_exhausted` on the comparison request, including the retry after resuming. No successful new API judge or solver results were received. The outstanding independent API solves are **Medium 13, 38, 51, 53, 58, 66, 67, 68 and Hard 1 through 72**. The existing [source-page review](../per_problem_review_2026-11-19/comparisons.md) and [correction record](../per_problem_review_2026-11-19/correction_report.md) give separate evidence for this group.

Medium 2 still depends on the intended sign convention. The submission states the literal counterexample and the normalized theorem. Several questions request sketches; the submission uses descriptions and numerical landmarks under the project's text-only format. Local checks cannot establish how the course grader will score these presentations.

## Main results in the saved replies

| Saved reply | Local comparison |
|---|---|
| [easy-01](solve/easy-01.json) | Unit impulse-response norm is 1. |
| [easy-02](solve/easy-02.json) | Rise time is tau ln 9. The three settling times follow from tau ln(1/p). |
| [easy-03](solve/easy-03.json) | The summed output hides the antisymmetric state. |
| [easy-04](solve/easy-04.json) | The transfer is 1/(s-a). At resonance the forced term is t exp(at). |
| [easy-05](solve/easy-05.json) | Same Bode asymptotes. Corrected the strict phase-error bound in the submitted explanation. |
| [easy-06](solve/easy-06.json) | Different PI tuning convention. The blind reply gives the submitted values as an alternate convention. |
| [easy-07](solve/easy-07.json) | The signed disturbance and noise paths agree. Treating Fr as an input absorbs the prefilter. |
| [medium-01](solve/medium-01.json) | Only the first functional is a seminorm. |
| [medium-02](solve/medium-02.json) | Same sign ambiguity. The replies put different conventions first. |
| [medium-03](solve/medium-03.json) | Both norms are invariant under translation on the full real line. |
| [medium-04](solve/medium-04.json) | Tonelli and translation invariance give the L1 convolution inequality. |
| [medium-05](solve/medium-05.json) | PS and CS suffice under the realization assumptions. |
| [medium-06](solve/medium-06.json) | The same gain stabilizes plants with different unstable pole counts. |
| [medium-07](solve/medium-07.json) | Equivalent phase-margin expressions, independent of natural frequency. |
| [medium-08](solve/medium-08.json) | The stability threshold and critical upper and lower gain multipliers agree. |
| [medium-09](solve/medium-09.json) | The robust interval is k > 5/3. |
| [medium-10](solve/medium-10.json) | Same controller, repeated poles at -1 and zero ramp error. |
| [medium-11](solve/medium-11.json) | Different feasible controllers. The submitted design gives eight poles at -2. |
| [medium-12](solve/medium-12.json) | Different feasible controllers. The submitted design gives three poles at -1 and zero DC disturbance gain. |
| [medium-14](solve/medium-14.json) | The real-coefficient Poisson bound is approximately 4.36e-6. |
| [medium-15](solve/medium-15.json) | Different feasible lead designs. The submitted low-band maximum is 0.03263 and global peak is 1.2837. |
| [medium-16](solve/medium-16.json) | Infimum 6, approached but never attained. |
| [medium-17](solve/medium-17.json) | Finite controller output and the stated error limits imply zero steady error. |
| [medium-18](solve/medium-18.json) | Same derivative-state realization and coefficient order. |
| [medium-19](solve/medium-19.json) | Same step sequence tending to 8/3. |
| [medium-20](solve/medium-20.json) | Same state matrices and fourfold equilibrium spending multiplier. |
| [medium-21](solve/medium-21.json) | Same normalized oscillator and dimensionless damping. |
| [medium-22](solve/medium-22.json) | Same normalized swing equation and dimensionless input. |
| [medium-23](solve/medium-23.json) | Same physical-time equations with normalized speeds. |
| [medium-24](solve/medium-24.json) | Time translation preserves the autonomous initial-value problem. |
| [medium-25](solve/medium-25.json) | The invariant subset of the zero-dissipation set is the origin. |
| [medium-26](solve/medium-26.json) | Repeated roots at gains 1 and 9, imaginary crossing at 3. |
| [medium-27](solve/medium-27.json) | Same quadratic and cubic Hurwitz conditions. |
| [medium-28](solve/medium-28.json) | Differentiation commutes with the LTI convolution under the stated regularity. |
| [medium-29](solve/medium-29.json) | Same causal impulse decomposition and convolution. |
| [medium-30](solve/medium-30.json) | Same forced response, Schur condition, frequency response and local model. |
| [medium-31](solve/medium-31.json) | Same decaying oscillation and 10% long-run increase. |
| [medium-32](solve/medium-32.json) | Same equilibrium and linearized dynamics. |
| [medium-33](solve/medium-33.json) | Same two intervals, endpoint (1,1) at time 3/2. |
| [medium-34](solve/medium-34.json) | Same reachable-target shift by the free response. |
| [medium-35](solve/medium-35.json) | Identical input leaves the difference state uncontrolled. |
| [medium-36](solve/medium-36.json) | Same characteristic polynomial and input derivative order. |
| [medium-37](solve/medium-37.json) | Same upper triangular Toeplitz inverse. |
| [medium-39](solve/medium-39.json) | Same observability transformation. |
| [medium-40](solve/medium-40.json) | Same observability-based similarity transformation. |
| [medium-41](solve/medium-41.json) | Same augmented observer and integral cancellation of the input offset. |
| [medium-42](solve/medium-42.json) | Single-output pole assignment is unique. Multiple outputs admit counterexamples. |
| [medium-43](solve/medium-43.json) | Same noiseless derivative reconstruction and noise limitation. |
| [medium-44](solve/medium-44.json) | Same steady-state sinusoid. Corrected a feedthrough amplitude and removable poles in the submitted proof. |
| [medium-45](solve/medium-45.json) | Same inverted-pendulum transfer. |
| [medium-46](solve/medium-46.json) | Same numerator coefficient convolution. |
| [medium-47](solve/medium-47.json) | Same disturbance and noise transfers. |
| [medium-48](solve/medium-48.json) | Same nonminimality conclusion. The example can lose either reachability or observability. |
| [medium-49](solve/medium-49.json) | Same stable reference transfer and unstable disturbance transfer. |
| [medium-50](solve/medium-50.json) | Same positive gain interval, critical gain and oscillation frequency. |
| [medium-52](solve/medium-52.json) | Same spiral, first crossover and critical gain exp(pi). |
| [medium-54](solve/medium-54.json) | Equivalent phase, gain and stability margins. |
| [medium-55](solve/medium-55.json) | Same two step responses and opposite initial slopes. |
| [medium-56](solve/medium-56.json) | Same transfer functions. The problem permits different example gains, giving different overshoots. |
| [medium-57](solve/medium-57.json) | Same pole-sum restriction and PI gains. |
| [medium-59](solve/medium-59.json) | Same signed two-by-two Gang of Four matrix. |
| [medium-60](solve/medium-60.json) | Same critically damped command transfer with original DC gain. |
| [medium-61](solve/medium-61.json) | Same partial derivatives with respect to prefilter and controller. |
| [medium-62](solve/medium-62.json) | Same closed-loop to open-loop disturbance ratio S. |
| [medium-63](solve/medium-63.json) | Same frequency-by-frequency residual and constant drift residual. |
| [medium-64](solve/medium-64.json) | Same unit-frequency amplitude 1/sqrt(122) and approximately 20.86 dB improvement. |
| [medium-65](solve/medium-65.json) | Same sign condition for additive and multiplicative paths, either sign for feedback. |
