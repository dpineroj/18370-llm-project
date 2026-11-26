# Generator batch 3 | Supervisor review

Prepared November 25, 2026 for Claude Code on `q1-correction-review-2026-11-22`. Claude checked all 55 original reference answers and found each correct. Three drafts were rejected before sending. Q2 d076 replaces d054 for ambiguity, Q2 d077 replaces d070 for course scope, and Q3 d032 replaces d019 for course scope. The active batch contains 40 Q2 and 15 Q3 candidates. The replacement generators each emitted once at seed zero and passed the 20-seed dual-solver replay. The working Q2 target is 200 accepted pairs by December 9.

## Batch coverage

| Section | Topics | Task types | Difficulty | Representation |
|---|---|---|---|---|
| Q2, 40 drafts | Exactly 4 each in A1–A10 | Supervisor tally B1–B6 respectively 12, 7, 7, 5, 6, 3 | C1 10, C2 16, C3 14 | D1 9, D2 5, D3 11, D4 15 |
| Q3, 15 drafts | 9 topics, spanning A1–A4 and A6–A10 | Supervisor tally B1 3, B2 3, B3 5, B4 2, B5 2 | C2 10, C3 5 | D1 6, D2 3, D3 5, D4 1 |

## Cumulative diversity

Margins are in percentage points (pp) and use exact counts before rounding. The official checker labels questions independently.

| Rule | Q2, 72 non-rejected | Q3, 27 non-rejected |
|---|---|---|
| R1, at least six topics | 10, margin 4 | 10, margin 4 |
| R2, largest topic share ≤25% | 9/72, margin 12.50 pp | 4/27, margin 10.19 pp |
| R3, largest task-type share ≤35% | 21/72 (29.17%), margin 5.83 pp | 7/27, margin 9.07 pp |
| R4, largest difficulty share ≤60% | 31/72, margin 16.94 pp | 14/27, margin 8.15 pp |
| R4, C3 share ≥15% | 24/72, margin 18.33 pp | 12/27, margin 29.44 pp |
| R5, at least three representations | 4, margin 1 | 4, margin 1 |
| R6, clustered share ≤10%, cluster size ≤3 | 0/72, margins 10 pp and 3 items | 0/27, margins 10 pp and 3 items |

**Likely relabel.** Q2 d037, d043 and d075 (B6), Q2 d063 (B4) and Q3 d026 (B5) each ask for a single numeric result. In the supervisor tally each counts as B1. Running the repository diversity rules on those five changes in memory gave R1 through R6 PASS in both sections. The cumulative Q2 B1 through B6 counts were 21, 11, 10, 11, 13 and 6. Q3 had 7, 5, 7, 4, 4 and 0. Q3 B1 ties B3 at 7/27 (25.93%). The adjusted batch exceeds its Q2 B1 planning cap by three (12 versus 9) and meets its Q3 B1 cap of three. The stored labels give 8 Q2 and 2 Q3 B1 items in this batch.

For future B6 drafts, state the claim explicitly and ask for a justification with one checkable conclusion. Use course notation such as `delta[k - k0]` for sampled impulses and name one design target at a specified gain or frequency.

## Items for closer review

- Q2 d037 received a supervisor-authorized wrap of a single prompt string literal. Q2 d065 already used a named local function before emission.

- Q2 d063's numeric check may emit a complex-to-real casting warning. Its two real eigendirections have slopes 7 and −2 at seed zero. Some equation comments in the new sources contain ASCII question marks in place of mathematical symbols. The displayed equations and reference answers are taken directly from the draft records below.
- Q3 d020 tests a familiar exception to the final-value theorem. A baseline that checks imaginary-axis poles may answer it correctly. All Q3 trap answers below are predictions pending a supervised single shot.
- Q2 d074 uses a supplied describing-function approximation, and Q3 d021 uses a periodic scalar stability bound. Claude should check course fit for these two topics. The relay question asks about the amplitude equation only.

## Family list check

The pre-batch inventory contains 51 generator files and 47 distinct META family values, including rejected and superseded generators. The original 55 new family values are distinct from one another and from this inventory. The d054 replacement retains its design family. The two course-scope replacements introduce `step-sample-overshoot` and `plant-from-closed-loop`. The per-draft entries below identify each new task and the quantity or decision it asks for. Related topics were compared by task, including pole placement at a plant zero versus selecting a compensator zero, identifying a sampled state versus motion inside one hold interval, and ordinary settling versus existence of a final value.

| Axis A | Existing generator | META family |
|---|---|---|
| A8 | `design.active_damping` | `critical-active-damping` |
| A8 | `design.lead_peak` | `lead-peak` |
| A8 | `design.locus_zero_target` | `locus-zero-target` |
| A8 | `design.pi_ramp_pole` | `pi-ramp-pole` |
| A8 | `design.reference_scaling` | `reference-prefilter-gain` |
| A8 | `design.velocity_damper` | `critical-active-damping` |
| A2 | `feedback.static_gain` | `closed-loop-dc-gain` |
| A6 | `frequency.cosine_delay_classes` | `cosine-delay-classes` |
| A6 | `frequency.delay_residue_set` | `cosine-delay-classes` |
| A6 | `frequency.delay_window` | `delay-window` |
| A6 | `frequency.margin_ratio` | `negative-real-crossing-margin` |
| A6 | `frequency.phase_reserve` | `phase-reserve` |
| A6 | `frequency.power_response` | `power-response` |
| A6 | `frequency.sensitivity_winding` | `sensitivity-winding-around-one` |
| A5 | `locus.damping_ray` | `damping-ray` |
| A5 | `locus.real_axis_membership` | `real-axis-membership` |
| A5 | `locus.real_departure` | `locus-breakaway-abscissa` |
| A5 | `locus.triple_stationary` | `triple-stationary` |
| A1 | `modeling.equilibrium_fold` | `equilibrium-fold` |
| A1 | `modeling.series_relaxation` | `series-relaxation` |
| A1 | `modeling.tangent_stiffness` | `incremental-spring-stiffness` |
| A10 | `modeling.uniform_decay` | `uniform-decay` |
| A3 | `response.first_order_settling` | `first-order-closed-loop-2pct-settling` |
| A3 | `response.half_life` | `residual-fraction-after-half-lives` |
| A3 | `response.impulse_derivative` | `impulse-derivative` |
| A3 | `response.inverse_step_reason` | `inverse-step-reason` |
| A3 | `response.overshoot_band` | `overshoot-band` |
| A3 | `response.post_impulse_waveform` | `impulse-derivative` |
| A3 | `response.ramp_offset` | `ramp-offset` |
| A9 | `sampling.alternating_cycle` | `limiting-cycle-least-period` |
| A7 | `sampling.blind_horizon` | `periodic-observability` |
| A9 | `sampling.delay_impulse` | `delay-impulse` |
| A9 | `sampling.euler_limit` | `euler-stable-step-interval` |
| A9 | `sampling.held_deadbeat` | `held-deadbeat` |
| A3 | `sampling.rest_to_rest` | `two-hold-acceleration-amplitude` |
| A4 | `stability.bounded_subspace` | `bounded-initial-data-dimension` |
| A4 | `stability.integer_schur` | `integer-schur` |
| A4 | `stability.masked_input` | `masked-input` |
| A4 | `stability.robust_gain` | `robust-cubic-gain-bound` |
| A4 | `stability.routh_changes` | `routh-changes` |
| A7 | `statespace.common_actuator` | `common-actuator-stabilizability` |
| A7 | `statespace.correct_then_predict` | `correct-then-predict` |
| A7 | `statespace.functional_recovery` | `minimum-derivative-functional-recovery` |
| A7 | `statespace.input_alignment` | `input-alignment` |
| A7 | `statespace.step_jump` | `step-jump` |
| A7 | `statespace.transient_energy` | `transient-energy` |
| A2 | `transfer.decay_pole` | `decay-pole` |
| A2 | `transfer.interstage_disturbance` | `interstage-disturbance` |
| A2 | `transfer.interstage_map` | `interstage-disturbance` |
| A2 | `transfer.inverse_stability` | `stable-causal-inverse` |
| A2 | `transfer.sensor_bypass` | `parallel-sensor-transfer` |

## Q2 candidates

### Q2 d036 | Motor-side equivalent inertia

[Draft](../../q2/items/d036.md) | [modeling.reflected_inertia](../../generators/modeling/reflected_inertia.py) | Family `reflected-inertia` | A1 / B1 / C1 / D3

> A lossless gear makes load speed equal motor speed divided by 5. The load inertia is 75 kg m squared and motor inertia is 2 kg m squared. Neglect other inertia. Using kinetic energy equivalence, give the exact total inertia referred to the motor in kg m squared.

**Reference answer**  $5$

**Difficulty**  Apply the reflected-inertia rule once.

**Stated conventions**  `lossless` — Ideal rigid transmission. `kinetic energy` — Equality at the same motor speed.

**Uniqueness**  Kinetic energy at each motor speed fixes one quadratic coefficient.

### Q2 d037 | Conservation in a two-body thermal model

[Draft](../../q2/items/d037.md) | [modeling.isolated_heat_balance](../../generators/modeling/isolated_heat_balance.py) | Family `isolated-heat-balance` | A1 / B6 / C3 / D3

**Supervisor tally**  likely B1.

> Two bodies are thermally isolated from their surroundings. Their heat capacities are 2 and 10 J/K. Heat flows from body 1 to body 2 at a rate of 3 W/K times their temperature difference. Justify the existence of a conserved mean by finding the linear invariant $aT_1+bT_2$ that equals the common temperature when $T_1=T_2$. Show the heat balance and end with the exact coefficient $b$.

**Reference answer**  $\frac{5}{6}$

**Difficulty**  Combine internal heat exchange, conservation and normalization of a left zero mode.

**Stated conventions**  `thermally isolated` — No external heat flow. `linear invariant` — Conserved for all initial temperatures.

**Uniqueness**  Equal-temperature normalization fixes the scale of total thermal energy.

### Q2 d038 | Equilibrium actuator bias

[Draft](../../q2/items/d038.md) | [modeling.pendulum_bias](../../generators/modeling/pendulum_bias.py) | Family `pendulum-bias` | A1 / B5 / C2 / D3

> A pendulum with angle $\theta$ measured from downward vertical obeys $2\ddot\theta+3\dot\theta+10\sin\theta=u$ in SI units, with positive torque as written. Choose the constant actuator torque to hold it at rest at $\theta=\pi/6$. Give the exact torque in N m.

**Reference answer**  $5$

**Difficulty**  Set both derivatives to zero and evaluate the gravitational moment.

**Stated conventions**  `positive torque` — Torque sign uses the stated equation. `at rest` — Both angular derivatives vanish.

**Uniqueness**  At the specified angle the actuator appears linearly with a nonzero coefficient.

### Q2 d039 | Normalized-time viscous dynamics

[Draft](../../q2/items/d039.md) | [modeling.time_rescaling](../../generators/modeling/time_rescaling.py) | Family `time-rescaling` | A1 / B2 / C2 / D3

> A moving mass obeys $5\dot v+10v=u$ in SI units, where $v$ is velocity and $u$ is input force. Define normalized time $\tau=t/5$ and retain the same velocity and force units. Give $dv/d\tau$ as an exact expression in $u$ and $v$.

**Reference answer**  $u - 10 v$

**Difficulty**  Transform the derivative and retain the original input units.

**Stated conventions**  `normalized time` — Differentiate with respect to tau. `input force` — Physical force is not rescaled.

**Uniqueness**  The chain rule fixes both coefficients in the new time coordinate.

### Q2 d040 | Strict properness from relative degree

[Draft](../../q2/items/d040.md) | [transfer.high_frequency_order](../../generators/transfer/high_frequency_order.py) | Family `high-frequency-order` | A2 / B3 / C1 / D4

> A minimal causal continuous-time rational SISO transfer has 7 finite poles and 5 finite zeros, counting multiplicities, and a nonzero numerator. Can it have a nonzero instantaneous feedthrough from input to output? Answer true or false.

**Reference answer**  false

**Difficulty**  Read strict properness from the relative degree.

**Stated conventions**  `finite zeros` — The list counts multiplicities. `minimal` — No common factors remain.

**Uniqueness**  Every realization of this transfer has zero high-frequency gain.

### Q2 d041 | Residue of a real mode

[Draft](../../q2/items/d041.md) | [transfer.residue_extraction](../../generators/transfer/residue_extraction.py) | Family `residue-extraction` | A2 / B1 / C2 / D1

> At initial rest a continuous-time plant has $G(s)=(s+8)/[(s+5)(s+7)]$ in normalized units. For a unit impulse, what coefficient multiplies $e^{-5t}$ in the output for $t>0$? Give the exact signed coefficient.

**Reference answer**  $\frac{3}{2}$

**Difficulty**  Decompose the transfer into modes and identify one exponential.

**Stated conventions**  `initial rest` — Use the zero-state impulse response. `unit impulse` — Input impulse has unit area.

**Uniqueness**  The two simple poles are distinct, so their residues are unique.

### Q2 d042 | Transmission zero from a zero-output trajectory

[Draft](../../q2/items/d042.md) | [transfer.zero_from_null](../../generators/transfer/zero_from_null.py) | Family `zero-from-null` | A2 / B2 / C3 / D2

> In normalized time $\dot x_1=x_2$, $\dot x_2=-10x_1-7x_2+u$, and $y=6x_1+x_2$. Seek a nonzero exponential motion $(x_1,x_2,u)=(1,b,c)e^{zt}$ with identically zero output. Give the exact input waveform $u(t)$, allowing exponentials.

**Reference answer**  $4 e^{- 6 t}$

**Difficulty**  Combine a transmission-zero constraint with the internal forced trajectory.

**Stated conventions**  `nonzero` — Exclude the trivial state-input trajectory. `identically zero` — Output vanishes throughout the exponential motion.

**Uniqueness**  The normalization fixes the first coordinate, the sensor fixes the second, and both state equations fix rate and input.

### Q2 d043 | Mean lag of a cascade

[Draft](../../q2/items/d043.md) | [transfer.cascade_delay_moment](../../generators/transfer/cascade_delay_moment.py) | Family `cascade-delay-moment` | A2 / B6 / C3 / D4

**Supervisor tally**  likely B1.

> Two stable causal filters with nonnegative unit area impulse responses are cascaded at initial rest. Their first moments are 5 s and 7 s respectively. Justify the cascade mean lag using the convolution integral: what is the exact first moment of the combined impulse response in seconds? Give one line of convolution reasoning and end with the exact value.

**Reference answer**  $12$

**Difficulty**  Use convolution and unit-area normalization to justify how two moment contributions combine.

**Stated conventions**  `unit area` — Each impulse response integrates to one. `first moment` — Time-weighted impulse-response integral.

**Uniqueness**  The integral of u+v against the product kernels is the sum of their individual first moments.

### Q2 d044 | First peak time of a standard underdamped step

[Draft](../../q2/items/d044.md) | [response.first_peak_clock](../../generators/response/first_peak_clock.py) | Family `first-peak-clock` | A3 / B1 / C1 / D4

> A stable underdamped second-order low-pass servo has positive DC gain, no zeros, and damped angular frequency 5 rad/s. Starting from rest, apply a positive unit step. Give the first peak time in seconds in exact form; pi is allowed.

**Reference answer**  $\frac{\pi}{5}$

**Difficulty**  The first peak is one half-cycle of the damped oscillation.

**Stated conventions**  `no zeros` — Standard second-order low-pass step. `first peak` — Earliest positive local maximum.

**Uniqueness**  The derivative is a positive decaying factor times sin(nt); its first sign reversal is fixed.

### Q2 d045 | Output after a finite rectangular pulse

[Draft](../../q2/items/d045.md) | [response.pulse_tail](../../generators/response/pulse_tail.py) | Family `pulse-tail` | A3 / B2 / C2 / D1

> A continuous-time filter at initial rest has $G(s)=5/(s+5)$, with time in seconds. Its input is one from $t=0$ until the pulse ends at $t=2$ s, and zero thereafter. Give the exact output as a function of elapsed time $h=t-2>0$, allowing exponentials.

**Reference answer**  $\left(1 - e^{-10}\right) e^{- 5 h}$

**Difficulty**  Match the state across the falling edge, then propagate free decay.

**Stated conventions**  `initial rest` — Zero state before the pulse. `pulse ends` — Input returns permanently to zero.

**Uniqueness**  Continuity fixes the state at pulse termination; the stable first-order mode fixes the entire tail.

### Q2 d046 | Initial velocities for a monotone mechanical release

[Draft](../../q2/items/d046.md) | [response.monotone_release](../../generators/response/monotone_release.py) | Family `monotone-release` | A3 / B4 / C3 / D3

> An unforced mass obeys $\ddot x+10\dot x+25x=0$ in normalized units. Initially $x=1$ and the velocity $v$ is an integer between $-10$ and $10$, inclusive. Find all $v$ for which $x(t)$ is nonnegative and never increasing for every $t\geq0$. Give the complete integer set in increasing order, including any admissible endpoints.

**Reference answer**  $\{-5, -4, -3, -2, -1, 0\}$

**Difficulty**  Combine a repeated-pole solution, a sign constraint and a derivative constraint over an infinite horizon.

**Stated conventions**  `unforced` — Homogeneous motion after release. `never increasing` — Zero instantaneous slope is allowed.

**Uniqueness**  A negative linear prefactor slope eventually makes position negative; a positive initial velocity immediately violates monotonicity.

### Q2 d047 | Integrated absolute error with transport lag

[Draft](../../q2/items/d047.md) | [response.delayed_error_area](../../generators/response/delayed_error_area.py) | Family `delayed-error-area` | A3 / B1 / C2 / D4

> A servo initially at rest has a pure delay of 5 seconds followed by a stable first-order lag of time constant 2 s and unit DC gain. A unit step is commanded at time zero. For dimensionless tracking error (command minus output), give the exact integral of absolute error from zero to infinity in seconds.

**Reference answer**  $7$

**Difficulty**  Partition the error integral at the delayed step and integrate the lag tail.

**Stated conventions**  `pure delay` — No output response before the lag expires. `unit DC gain` — Final output equals the unit step.

**Uniqueness**  The response is monotone, so the absolute error area is the rectangular delay contribution plus the exponential tail.

### Q2 d048 | One-step quadratic contraction bound

[Draft](../../q2/items/d048.md) | [stability.metric_contraction](../../generators/stability/metric_contraction.py) | Family `metric-contraction` | A4 / B4 / C3 / D2

> A dimensionless autonomous sampled system updates $(x,y)$ to $(g y,x/5)$, with real $g\geq0$. For every nonzero state require the Euclidean energy $x^2+y^2$ to decrease strictly on each tick. The admissible gains are $0\leq g<U$. Give the exact excluded upper endpoint $U$.

**Reference answer**  $1$

**Difficulty**  Translate a strict energy inequality for every state into a bound on the largest singular value.

**Stated conventions**  `every nonzero state` — Strict contraction in every direction. `Euclidean` — Use the unweighted sum of squares.

**Uniqueness**  A pure second-coordinate state saturates the contraction bound; below it both squared coefficients are below one.

### Q2 d049 | Invariant set under viscous dissipation

[Draft](../../q2/items/d049.md) | [stability.invariant_rest](../../generators/stability/invariant_rest.py) | Family `invariant-rest` | A4 / B6 / C3 / D3

> An unforced unit mass obeys $\ddot x+5\dot x+7x=0$ in normalized units. Its mechanical energy satisfies $\dot E=-5\dot x^2$. Explain why examining instants with zero energy derivative alone is insufficient. For the derivative to remain zero for all future time, what must the initial displacement be? Justify using the equation of motion and end with its exact value.

**Reference answer**  $0$

**Difficulty**  Identify the zero-dissipation set and then its largest invariant subset.

**Stated conventions**  `unforced` — No applied force after release. `remain zero` — The condition must hold for the whole trajectory.

**Uniqueness**  Rest with nonzero displacement produces acceleration; only the origin can remain at zero velocity.

### Q2 d050 | Lyapunov stability of a simple oscillatory pair

[Draft](../../q2/items/d050.md) | [stability.neutral_simple_modes](../../generators/stability/neutral_simple_modes.py) | Family `neutral-simple-modes` | A4 / B3 / C1 / D4

> A real two-state unforced continuous-time linear system has simple eigenvalues plus and minus 5 times the imaginary unit, in inverse seconds. Is the origin Lyapunov stable, meaning sufficiently small initial states remain uniformly small for all future time? Answer true or false.

**Reference answer**  true

**Difficulty**  Apply the continuous-time spectral criterion for Lyapunov stability.

**Stated conventions**  `simple` — No repeated eigenvalues. `Lyapunov stable` — Small initial states remain uniformly small.

**Uniqueness**  The simple imaginary modes have bounded amplitudes for all time.

### Q2 d051 | Oscillation frequency from a Routh auxiliary polynomial

[Draft](../../q2/items/d051.md) | [stability.auxiliary_frequency](../../generators/stability/auxiliary_frequency.py) | Family `auxiliary-frequency` | A4 / B1 / C2 / D1

> For a continuous-time closed-loop transfer with constant nonzero numerator the denominator is $s^3+2s^2+25s+50$, with time in seconds. Its Routh array has a zero row. Use the preceding row to find the sustained sinusoidal mode. Give the positive frequency in rad/s exactly.

**Reference answer**  $5$

**Difficulty**  Construct the auxiliary row polynomial and solve its conjugate roots.

**Stated conventions**  `zero row` — Use its preceding row as the auxiliary polynomial. `rad/s` — Give the positive angular frequency.

**Uniqueness**  The polynomial factors into one strictly negative real root and exactly one simple imaginary pair.

### Q2 d052 | Root-locus asymptote centroid

[Draft](../../q2/items/d052.md) | [locus.asymptote_intersection](../../generators/locus/asymptote_intersection.py) | Family `asymptote-intersection` | A5 / B1 / C1 / D4

> A positive-gain root locus has three simple open-loop poles at minus 6, minus 7, and minus 8 and one finite zero at minus 5, all in inverse seconds. There are no other poles or zeros. Give the real-axis intersection of its infinite-branch asymptotes in inverse seconds.

**Reference answer**  $-8$

**Difficulty**  Use the centroid formula for two infinite branches.

**Stated conventions**  `positive-gain` — Continuous-time locus for 1+KL=0. `finite zero` — Single listed zero.

**Uniqueness**  The pole sum and finite-zero sum fix a single real centroid.

### Q2 d053 | Initial motion of an upper complex pole

[Draft](../../q2/items/d053.md) | [locus.departure_quadrant](../../generators/locus/departure_quadrant.py) | Family `departure-quadrant` | A5 / B3 / C2 / D1

> A normalized unity negative feedback loop has $L(s)=K/[(s+7)((s+5)^2+1)]$. As positive gain increases from zero, does the pole initially at $-5+j$ move toward larger real part? Answer true or false.

**Reference answer**  true

**Difficulty**  Differentiate the characteristic equation at a simple complex pole and inspect the real component.

**Stated conventions**  `unity negative feedback` — Use 1+L=0. `positive gain` — Right derivative at zero gain.

**Uniqueness**  The root near the upper pole is analytic in gain and its first derivative has strictly positive real part.

### Q2 d054 | Root-locus design of a finite zero (rejected)

[Draft](../../q2/items/d054.md) | [locus.compensator_zero](../../generators/locus/compensator_zero.py) | Family `compensator-zero` | A5 / B5 / C2 / D1

> For normalized unity negative feedback, $L(s)=10(s+z)/[s(s+10)]$. Select the positive zero parameter $z$ so that $s=-5$ is on the root locus at the displayed gain. Give the exact value of $z$.

**Reference answer**  $\frac{15}{2}$

**Difficulty**  Impose a root location while solving for a compensator zero.

**Stated conventions**  `unity negative feedback` — Closed-loop root satisfies the full characteristic equation. `positive zero parameter` — The controller zero is at minus z.

**Supervisor finding**  The intended fixed-gain calculation gives the recorded answer. Reading locus membership as allowing the gain to vary admits every $z>5$. Claude rejected this wording under criterion c.

### Q2 d055 | Direction of an imaginary-axis root crossing

[Draft](../../q2/items/d055.md) | [locus.crossing_orientation](../../generators/locus/crossing_orientation.py) | Family `crossing-orientation` | A5 / B6 / C3 / D1

> For normalized unity negative feedback let $L(s)=K/[s(s+5)(s+10)]$. At positive gain $K_0=750$ there is a simple conjugate pair on the imaginary axis. Explain which way it crosses as gain increases: does the pair enter the right half-plane just above $K_0$? Justify with a local derivative or a stability test and end with true or false.

**Reference answer**  true

**Difficulty**  Connect crossing geometry to stability on either side of a conjugate-pair boundary.

**Stated conventions**  `positive gain` — Gain grows through the given crossing. `right half-plane` — Positive real part denotes instability.

**Uniqueness**  The third Routh entry changes from positive to negative and the real pole stays strictly negative.

### Q2 d056 | Group delay from an unwrapped phase slope

[Draft](../../q2/items/d056.md) | [frequency.group_delay](../../generators/frequency/group_delay.py) | Family `group-delay` | A6 / B1 / C1 / D4

> A stable filter has nonzero magnitude near 4 rad/s. Its unwrapped phase decreases locally at 5 radians per rad/s. Give the group delay at that frequency, defined as minus the phase derivative with respect to angular frequency, exactly in seconds.

**Reference answer**  $5$

**Difficulty**  Apply the definition of local group delay.

**Stated conventions**  `unwrapped phase` — Radians on a continuous branch. `group delay` — Negative local phase derivative.

**Uniqueness**  The unwrapped slope fixes the delay independently of the absolute phase and magnitude.

### Q2 d057 | Sinusoidal output from quadrature data

[Draft](../../q2/items/d057.md) | [frequency.quadrature_output](../../generators/frequency/quadrature_output.py) | Family `quadrature-output` | A6 / B2 / C2 / D4

> At 2 rad/s a stable real LTI device has an in-phase gain of 5 and a quadrature gain of minus 2, i.e. the imaginary part of its frequency response is $-2$ using a cosine reference. In steady state with dimensionless input $u(t)=3\cos(2t)$, give the exact real output in sine and cosine terms for time in seconds.

**Reference answer**  $6 \sin{\left(2 t \right)} + 15 \cos{\left(2 t \right)}$

**Difficulty**  Convert the measured complex gain and input phasor into a real time waveform.

**Stated conventions**  `steady state` — The transient has died out. `cosine reference` — Real part of a positive-frequency complex sinusoid.

**Uniqueness**  The in-phase and quadrature coefficients determine the response on a linearly independent basis.

### Q2 d058 | Admissible corner frequency from stopband attenuation

[Draft](../../q2/items/d058.md) | [frequency.stopband_constraint](../../generators/frequency/stopband_constraint.py) | Family `stopband-constraint` | A6 / B4 / C2 / D1

> A unity-DC low-pass filter has $G(s)=p/(s+p)$ with positive corner frequency $p$ in rad/s. At angular frequency 15 rad/s the squared amplitude gain must be at most $1/10$, inclusive. Find the largest admissible $p$. Give the exact value in rad/s.

**Reference answer**  $5$

**Difficulty**  Evaluate the magnitude formula and solve the one-sided inequality.

**Stated conventions**  `positive` — The corner parameter is strictly positive. `inclusive` — Attenuation at equality is allowed.

**Uniqueness**  At a fixed positive frequency the squared gain increases strictly with the corner frequency.

### Q2 d059 | Phase ambiguity in magnitude-only identification

[Draft](../../q2/items/d059.md) | [frequency.magnitude_ambiguity](../../generators/frequency/magnitude_ambiguity.py) | Family `magnitude-ambiguity` | A6 / B6 / C3 / D4

> A real stable causal device has positive DC gain, one pole at $-7$ and one real zero of unknown sign with absolute value 5 in inverse seconds. Only its magnitude at every angular frequency and its positive DC gain are measured. Can those data determine the sign of the zero? Justify by comparing the two candidate numerator magnitudes and end with true or false.

**Reference answer**  false

**Difficulty**  Construct stable alternatives with identical amplitude data and different zero locations.

**Stated conventions**  `magnitude` — Only amplitude data are available. `positive DC gain` — Fixes the sign at zero frequency.

**Uniqueness**  Mirroring the zero preserves the squared numerator magnitude at every frequency even with DC normalization.

### Q2 d060 | Output map in transformed coordinates

[Draft](../../q2/items/d060.md) | [statespace.sensor_coordinates](../../generators/statespace/sensor_coordinates.py) | Family `sensor-coordinates` | A7 / B2 / C2 / D2

> A dimensionless state-space sensor has no feedthrough and reads $y=x_1+5x_2$. The new coordinates are $z_1=x_1+x_2$ and $z_2=x_1-x_2$. Give the exact expression for $y$ in terms of $z_1,z_2$.

**Reference answer**  $3 z_{1} - 2 z_{2}$

**Difficulty**  Invert the coordinate map, then substitute in the sensor equation.

**Stated conventions**  `new coordinates` — The transformation maps old states to new states. `no feedthrough` — The output depends only on state.

**Uniqueness**  The coordinate transformation is invertible, so a single sensor row reproduces every original output.

### Q2 d061 | Minimum-energy finite-horizon input

[Draft](../../q2/items/d061.md) | [statespace.minimum_energy_sequence](../../generators/statespace/minimum_energy_sequence.py) | Family `minimum-energy-sequence` | A7 / B5 / C3 / D2

> A dimensionless sampled system has zero initial state and updates $p[k+1]=p[k]+v[k]$, $v[k+1]=v[k]+u[k]$. Reach $p[3]=10$, $v[3]=0$ using three real commands. Minimize input energy $u[0]^2+u[1]^2+u[2]^2$. Give the exact optimal first command $u[0]$.

**Reference answer**  $5$

**Difficulty**  Combine three-step reachability with strictly convex input-energy minimization.

**Stated conventions**  `input energy` — Sum of the three squared scalar commands. `initial state` — Zero initial position and velocity.

**Uniqueness**  The endpoint is reachable and squared Euclidean energy has exactly one constrained minimizer.

### Q2 d062 | Detectability of an unseen stable mode

[Draft](../../q2/items/d062.md) | [statespace.hidden_decay](../../generators/statespace/hidden_decay.py) | Family `hidden-decay` | A7 / B3 / C1 / D4

> A continuous-time LTI plant has one unobservable mode, a simple pole at minus 5 per second. Every other mode is observable. With exact measurements and a known input, is the pair detectable, so an observer can asymptotically eliminate every initial estimation error? Answer true or false.

**Reference answer**  true

**Difficulty**  Apply the detectability criterion to the unobservable dynamics.

**Stated conventions**  `unobservable` — Only the specified mode is unseen. `asymptotically` — All estimation errors must tend to zero.

**Uniqueness**  The only unassignable error mode already decays; the observable part can be assigned stable dynamics.

### Q2 d063 | Invariant state direction

[Draft](../../q2/items/d063.md) | [statespace.invariant_line](../../generators/statespace/invariant_line.py) | Family `invariant-line` | A7 / B4 / C2 / D2

**Supervisor tally**  likely B1.

> An unforced normalized system obeys $\dot x_1=x_2$, $\dot x_2=14x_1+5x_2$. For which positive slope $m$ is $x_2=m x_1$ an invariant line for all initial states on that line? Give the exact $m$.

**Reference answer**  $7$

**Difficulty**  Impose tangency to the line and select the positive solution.

**Stated conventions**  `unforced` — Use only the autonomous vector field. `positive slope` — Only lines with positive slope are admissible.

**Uniqueness**  The two eigendirections have opposite signs of slope.

### Q2 d064 | Proportional stiffness against a constant load

[Draft](../../q2/items/d064.md) | [design.load_droop](../../generators/design/load_droop.py) | Family `load-droop` | A8 / B4 / C2 / D3

> A damped stage in SI units obeys $2\ddot x+3\dot x+5x=F+u$. A constant load $F=15$ N is applied from rest, and position feedback gives $u=-kx$ with $k\geq0$. Require final displacement at most 1 m, inclusive. Give the exact smallest admissible $k$ in N/m.

**Reference answer**  $10$

**Difficulty**  Solve the static forced balance and impose the displacement limit.

**Stated conventions**  `constant load` — Applied load persists to equilibrium. `inclusive` — Displacement limit allows equality.

**Uniqueness**  The damped closed loop is stable for all allowed gains, and equilibrium displacement decreases strictly with stiffness.

### Q2 d065 | Derivative kick on a reference change

[Draft](../../q2/items/d065.md) | [design.derivative_on_sensor](../../generators/design/derivative_on_sensor.py) | Family `derivative-on-sensor` | A8 / B3 / C1 / D4

> A PID loop uses a proportional path on error and an ideal differentiator of gain 5 on the negative measurement only. A reference step of amplitude 2 occurs while the measured position is continuous and has bounded derivative. Does the derivative path produce an impulse at the step instant? Answer true or false.

**Reference answer**  false

**Difficulty**  Identify the input to the derivative path.

**Stated conventions**  `measurement only` — Derivative path sees no reference signal. `ideal differentiator` — A jump would create an impulse.

**Uniqueness**  Continuity of the measured position forces the delta coefficient to zero.

### Q2 d066 | Internal model for parabolic tracking

[Draft](../../q2/items/d066.md) | [design.internal_model_degree](../../generators/design/internal_model_degree.py) | Family `internal-model-degree` | A8 / B5 / C3 / D4

> A normalized unity negative feedback servo has zero initial conditions. Near $s=0$ its loop gain is a finite positive constant times $s^{-m}$ to leading order, where $m$ is the nonnegative number of uncancelled integrators. Other dynamics may be designed to ensure strict closed-loop stability. To make tracking error tend to zero for $r(t)=5t^2$ applied from time zero, choose the smallest feasible $m$. Give one integer.

**Reference answer**  $3$

**Difficulty**  Combine the polynomial reference transform, sensitivity order and the final-value condition.

**Stated conventions**  `unity negative feedback` — Error sensitivity is 1/(1+L). `zero initial conditions` — Tracking is evaluated for a causal polynomial reference.

**Uniqueness**  The sensitivity zero must exceed order two; three is the first order that makes the error limit zero.

### Q2 d067 | Tuning a passive dynamic vibration absorber

[Draft](../../q2/items/d067.md) | [design.tuned_absorber](../../generators/design/tuned_absorber.py) | Family `tuned-absorber` | A8 / B5 / C3 / D3

> A 2 kg primary mass on a 3 N/m spring is driven by a harmonic force at 5 rad/s. Attach a 1 kg auxiliary mass to the primary by an undamped spring of stiffness $k>0$. For the harmonic particular solution require exactly zero primary displacement amplitude and a nonzero auxiliary motion. Give the exact $k$ in N/m.

**Reference answer**  $25$

**Difficulty**  Combine the auxiliary resonance condition and the forced primary balance.

**Stated conventions**  `undamped` — Both masses and springs are ideal. `harmonic` — Seek the steady forced particular solution.

**Uniqueness**  At the tuned stiffness the dynamic matrix has determinant minus the squared stiffness, giving one finite forced solution.

### Q2 d068 | Baseband alias

[Draft](../../q2/items/d068.md) | [sampling.baseband_alias](../../generators/sampling/baseband_alias.py) | Family `baseband-alias` | A9 / B1 / C1 / D4

> A cosine at 15 Hz is sampled at a uniform rate of 20 samples/s starting at time zero, with zero phase. Give the frequency in Hz of the identical sampled cosine in the closed baseband from zero to 10 Hz as one integer.

**Reference answer**  $5$

**Difficulty**  One sampling alias relation.

**Stated conventions**  `uniform` — Evenly spaced ideal samples.

**Uniqueness**  Reflection into the specified baseband gives one frequency.

### Q2 d069 | Exact hold input weight

[Draft](../../q2/items/d069.md) | [sampling.held_input_weight](../../generators/sampling/held_input_weight.py) | Family `held-input-weight` | A9 / B2 / C2 / D3

> A normalized tank level satisfies $\dot x=-5x+u$ with time in seconds. The command is held constant over each sampling interval of length $T>0$ seconds. For arbitrary initial level write the exact coefficient multiplying the current command in the one-step update as a function of $T$. Give a single expression; exponentials allowed.

**Reference answer**  $\frac{1}{5} - \frac{e^{- 5 T}}{5}$

**Difficulty**  Propagate a forced state over a hold interval.

**Stated conventions**  `held constant` — Rectangular zero-order hold.

**Uniqueness**  The scalar initial-value solution fixes the input coefficient.

### Q2 d070 | Bilateral transform causality (rejected)

**Disposition**  Claude rejected this bilateral-transform question under criterion a. Its replacement is d077.

[Draft](../../q2/items/d070.md) | [sampling.annular_causality](../../generators/sampling/annular_causality.py) | Family `annular-causality` | A9 / B3 / C2 / D1

> A discrete-time LTI system has bilateral impulse-response transform $H(z)=z/((z-5)(z-7))$ with region of convergence $5<|z|<7$. Does the impulse response vanish at every negative sample index? Answer true or false.

**Reference answer**  false

**Difficulty**  Use the pole positions and the specified convergence region.

**Stated conventions**  `bilateral` — Two-sided z transform.

**Uniqueness**  The annulus forces a left-sided component with nonzero residue.

### Q2 d071 | Moving-average notch design

[Draft](../../q2/items/d071.md) | [sampling.comb_window](../../generators/sampling/comb_window.py) | Family `comb-window` | A9 / B5 / C3 / D4

> A sampled servo uses a causal moving average of consecutive samples with equal weights summing to one. Reject two additive sinusoidal sensor disturbances, of periods 5 and 6 samples, exactly for every phase. Give the smallest positive integer window length in samples.

**Reference answer**  $30$

**Difficulty**  Combine FIR zeros and simultaneous divisibility.

**Stated conventions**  `equal weights` — Ordinary rectangular average.

**Uniqueness**  Consecutive periods are coprime and have a unique least common multiple.

### Q2 d072 | Sensitivity functions for parameter variation

[Draft](../../q2/items/d072.md) | [feedback.plant_elasticity](../../generators/feedback/plant_elasticity.py) | Family `plant-elasticity` | A10 / B2 / C2 / D1

> With unity negative feedback around $G(s,a)=a/(s+a)$, let $T$ be the reference-to-output transfer. The scalar $a>0$ varies in both occurrences. Evaluate the normalized parameter sensitivity $(a/T)\partial T/\partial a$ at $a=5$. Give an exact rational function of $s$.

**Reference answer**  $\frac{s}{s + 10}$

**Difficulty**  Close the loop and differentiate with respect to the shared parameter.

**Stated conventions**  `unity negative feedback` — Feedback is subtracted without sensor scaling.

**Uniqueness**  Normalization and evaluation at a specified operating value fix the transfer.

### Q2 d073 | PID implementation and anti-windup

[Draft](../../q2/items/d073.md) | [design.conditional_integration](../../generators/design/conditional_integration.py) | Family `conditional-integration` | A10 / B3 / C1 / D3

> A position servo commands a valve with upper limit 5 V. Its unsaturated command is 6 V and instantaneous error is negative. Under conditional integration the integrator freezes only when the proposed integral increment drives the command farther beyond the active limit. Integral gain is positive and the proposed increment has the sign of the error. Is the integrator enabled at this instant? Answer true or false.

**Reference answer**  true

**Difficulty**  Apply one conditional integration rule.

**Stated conventions**  `conditional integration` — Freeze only if error pushes the command farther into saturation.

**Uniqueness**  Only the upper limit is active and the proposed increment points inward.

### Q2 d074 | Describing functions of a physical relay

[Draft](../../q2/items/d074.md) | [modeling.relay_threshold](../../generators/modeling/relay_threshold.py) | Family `relay-threshold` | A10 / B4 / C3 / D3

> A normalized relay actuator has dead zone $d=5$ and describing function $N(A)=4\sqrt{1-(d/A)^2}/(\pi A)$ for sinusoid amplitude $A>d$. At the only eligible phase crossing the plant gain is $-k$, $k>0$. Under harmonic balance the amplitude equation is $kN(A)=1$. Give the exact least admissible $k$, allowing $\pi$ and including tangency.

**Reference answer**  $\frac{5 \pi}{2}$

**Difficulty**  Translate harmonic balance existence into a global amplitude extremum.

**Stated conventions**  `harmonic balance` — Use the stated single-harmonic approximation only.

**Uniqueness**  The squared gain is a concave quadratic in inverse squared amplitude with one interior maximum.

### Q2 d075 | Additive model uncertainty in the Nyquist plane

[Draft](../../q2/items/d075.md) | [frequency.uncertainty_disk](../../generators/frequency/uncertainty_disk.py) | Family `uncertainty-disk` | A10 / B6 / C3 / D4

**Supervisor tally**  likely B1.

> At one specified frequency the nominal open-loop Nyquist point is $-1+15j$. Additive uncertainty permits every complex perturbation in the closed disk of radius $r\geq0$ centered at zero. Justify whether every allowed perturbed point stays at least 5 units from the critical point $-1$ by finding the limiting perturbation direction. End with the largest admissible $r$ as one integer.

**Reference answer**  $10$

**Difficulty**  Relate a worst-case geometric perturbation to a performance clearance.

**Stated conventions**  `closed disk` — All boundary perturbations included.

**Uniqueness**  The nearest feasible point lies directly toward the critical point and distance decreases strictly up to contact.

### Q2 d076 | Zero placement at fixed loop gain

[Draft](../../q2/items/d076.md) | [locus.fixed_gain_pole_zero](../../generators/locus/fixed_gain_pole_zero.py) | Family `compensator-zero` | A5 / B5 / C2 / D1

> In normalized units a unity negative feedback system has open-loop transfer $L(s)=10(s+z)/[s(s+10)]$. The loop gain is fixed at exactly 10. Choose the positive zero parameter $z$ so that $s=-5$ is a pole of the closed-loop reference-to-output transfer $L(s)/(1+L(s))$. Give the exact value of $z$.

**Reference answer**  $\frac{15}{2}$

**Difficulty**  Form the closed-loop characteristic equation and impose the specified pole at the fixed gain.

**Stated conventions**  Normalized units, unity negative feedback, fixed gain of 10, and a positive zero parameter.

**Uniqueness**  At $s=-5$ the denominator of the closed-loop transfer evaluates to $10z-75$. Its only zero is $z=15/2$, where the numerator evaluates to 25, so the pole survives cancellation.

### Q2 d077 | Initial and limiting samples of a step response

[Draft](../../q2/items/d077.md) | [sampling.step_sample_overshoot](../../generators/sampling/step_sample_overshoot.py) | Family `step-sample-overshoot` | A9 / B3 / C2 / D1

> A causal sampled servo at initial rest has one-sided z-transform $Y(z)/U(z)=(2z-1)/(z-1/6)$ for dimensionless input and output. A unit step is applied at sample $k=0$ and held thereafter. Does the first output sample $y[0]$ strictly exceed the limiting output as $k$ tends to infinity? Answer true or false.

**Reference answer**  true

**Difficulty**  Compare the first step sample with the steady-state response of a stable sampled filter.

**Stated conventions**  Causal one-sided z-transform, initial rest, dimensionless signals, unit step starting at sample zero.

**Uniqueness**  The direct term gives 2 at sample zero. The pole at 1/6 lies inside the unit circle, giving a limiting output of 6/5. The strict comparison is true.

## Q3 candidates

### Q3 d017 | Linearization along a moving trim

[Draft](../../q3/items/d017.md) | [modeling.moving_trim](../../generators/modeling/moving_trim.py) | Family `moving-trim` | A1 / B2 / C3 / D3

> A normalized actuator obeys $\dot x=u x$. Its nominal command is $u_0=0$ until time zero and $u_0=1$ thereafter, with $x_0(0)=5$. Linearize for $t>0$ about the resulting nominal trajectory. In the first-order perturbation equation for $\delta\dot x$, give the exact coefficient of $\delta u$ as a function of $t$.

**Reference answer**  $5 e^{t}$

**Difficulty**  Combine trajectory propagation and first variation.

**Stated conventions**  `perturbation` — Subtract the entire nominal trajectory.

**Uniqueness**  The input Jacobian equals the instantaneous nominal state.

**Predicted baseline answer**  5, from freezing the state at its initial trim.

### Q3 d018 | Well-posedness of instantaneous interconnections

[Draft](../../q3/items/d018.md) | [modeling.feedthrough_consistency](../../generators/modeling/feedthrough_consistency.py) | Family `feedthrough-consistency` | A1 / B3 / C2 / D2

> A normalized continuous-time plant satisfies $\dot x=-x+u$, $y=x+5u$ and instantaneous positive feedback $u=r+y/5$. At time zero $x(0)=0$ and $r(0)=1$. Does this interconnection admit a finite real pair of simultaneous values for $u(0),y(0)$? Answer true or false.

**Reference answer**  false

**Difficulty**  Substitute the feedthrough relation into the feedback equation.

**Stated conventions**  `instantaneous` — No sample delay.

**Uniqueness**  The two equations reduce to an inconsistent affine system.

**Predicted baseline answer**  True, from treating feedback as a delayed update.

### Q3 d019 | Anticausal bilateral Laplace inversion (rejected)

**Disposition**  Claude rejected this bilateral-transform question under criterion a. Its replacement is d032.

[Draft](../../q3/items/d019.md) | [transfer.left_sided_kernel](../../generators/transfer/left_sided_kernel.py) | Family `left-sided-kernel` | A2 / B2 / C2 / D1

> A normalized LTI filter has bilateral Laplace impulse-response transform $H(s)=1/(s+5)$ with region of convergence $\mathrm{Re}(s)<-5$. For strictly negative $t$, give the exact expression for its impulse response $h(t)$.

**Reference answer**  $- e^{- 5 t}$

**Difficulty**  Use the convergence half-plane to select support and sign.

**Stated conventions**  `bilateral` — Transform integrates over the entire real line.

**Uniqueness**  Only the left exponential has the specified pole and convergence region.

**Predicted baseline answer**  0, from applying the unilateral causal transform pair.

### Q3 d020 | Existence of an ordinary final value

[Draft](../../q3/items/d020.md) | [response.spurious_final_value](../../generators/response/spurious_final_value.py) | Family `spurious-final-value` | A3 / B3 / C2 / D1

> The causal zero-state output has Laplace transform $Y(s)=1/s+5/(s^2+25)$. A prediction gives 1 for the ordinary limit of $y(t)$ as $t$ tends to infinity. Is that prediction valid? Answer true or false.

**Reference answer**  false

**Difficulty**  Test the final-value theorem pole condition.

**Stated conventions**  `ordinary limit` — Pointwise large-time limit.

**Uniqueness**  The inverse transform contains a nondecaying sinusoid.

**Predicted baseline answer**  True, from substituting zero into sY(s) without checking poles.

### Q3 d021 | Uniform exponential stability with periodic coefficients

[Draft](../../q3/items/d021.md) | [stability.periodic_envelope](../../generators/stability/periodic_envelope.py) | Family `periodic-envelope` | A4 / B3 / C3 / D3

> In normalized time an unforced scalar system satisfies $\dot x=(-1+5\cos t)x$. Call it uniformly exponentially stable if some finite $M$ and $\alpha>0$ give $|x(t)|\leq M e^{-\alpha(t-t_0)}|x(t_0)|$ for every $t\geq t_0$. Is the zero solution uniformly exponentially stable? Answer true or false.

**Reference answer**  true

**Difficulty**  Combine periodic transition bounds with a uniform-in-start-time stability definition.

**Stated conventions**  `uniform` — The same exponential bound applies for every initial time.

**Uniqueness**  A bounded periodic factor multiplies a strictly decaying exponential.

**Predicted baseline answer**  False, from intervals of positive instantaneous growth.

### Q3 d022 | Finite escape of nonlinear trajectories

[Draft](../../q3/items/d022.md) | [stability.finite_escape](../../generators/stability/finite_escape.py) | Family `finite-escape` | A4 / B4 / C2 / D3

> The normalized positive-feedback model $\dot x=x^2$ starts at integer $x(0)=m$ with $-2\leq m\leq 6$. For which $m$ does its forward trajectory stay finite throughout the closed interval $0\leq t\leq 1/5$, including its endpoint? Give the set of integers in increasing order.

**Reference answer**  $\{-2, -1, 0, 1, 2, 3, 4\}$

**Difficulty**  Locate the escape time and apply the closed endpoint.

**Stated conventions**  `finite` — Bounded real state throughout the closed interval.

**Uniqueness**  Separation gives one forward pole for positive data only.

**Predicted baseline answer**  {-2,-1,0,1,2,3,4,5}, from including the trajectory that blows up at the endpoint.

### Q3 d023 | Continuous phase accumulation

[Draft](../../q3/items/d023.md) | [frequency.unwrapped_lag](../../generators/frequency/unwrapped_lag.py) | Family `unwrapped-lag` | A6 / B1 / C2 / D1

> A stable low-pass cascade has $G(s)=(5/(s+5))^6$, with time in seconds. Continue its unwrapped phase continuously from zero degrees at zero frequency along positive angular frequencies. At 5 rad/s give the signed phase in degrees as one integer.

**Reference answer**  $-270$

**Difficulty**  Accumulate pole phases while retaining the continuous branch.

**Stated conventions**  `unwrapped` — Continue phase from zero frequency without principal-value resets.

**Uniqueness**  The starting phase and specified path fix a unique lift of the phase.

**Predicted baseline answer**  90 degrees, from reporting the principal argument.

### Q3 d024 | Frequency-domain dissipativity of an impedance

[Draft](../../q3/items/d024.md) | [frequency.dissipative_gains](../../generators/frequency/dissipative_gains.py) | Family `dissipative-gains` | A6 / B4 / C3 / D1

> A normalized linear mechanical impedance has force-to-velocity ratio $Z(s)=1+k/(s+5)$. For sinusoidal velocity of unit peak amplitude the mean absorbed power is $\mathrm{Re}(Z(j\omega))/2$. Which integer gains in $-7\leq k\leq0$ give nonnegative mean power at every $\omega\geq0$, including zero under the stated formula? Give the integer set in increasing order.

**Reference answer**  $\{-5, -4, -3, -2, -1, 0\}$

**Difficulty**  Find worst-case real impedance over frequency and apply the inclusive inequality.

**Stated conventions**  `nonnegative` — Zero dissipation is admissible.

**Uniqueness**  For nonpositive gain the minimum real part occurs at zero.

**Predicted baseline answer**  {-4,-3,-2,-1,0}, from imposing strict passivity at zero.

### Q3 d025 | Similarity of repeated-pole models

[Draft](../../q3/items/d025.md) | [statespace.jordan_equivalence](../../generators/statespace/jordan_equivalence.py) | Family `jordan-equivalence` | A7 / B3 / C2 / D2

> An unforced normalized two-state model obeys $\dot x_1=-5x_1+x_2$, $\dot x_2=-5x_2$. A second model obeys $\dot z_i=-5z_i$ for both states. Can an invertible constant linear change of state coordinates transform the first dynamics into the second? Answer true or false.

**Reference answer**  false

**Difficulty**  Compare invariant structure beyond the repeated eigenvalues.

**Stated conventions**  `invertible` — Time-independent nonsingular state coordinate transformation.

**Uniqueness**  The geometric multiplicities differ.

**Predicted baseline answer**  True, from matching the characteristic polynomials.

### Q3 d026 | Estimator synchronization from measurements with feedthrough

[Draft](../../q3/items/d026.md) | [statespace.estimator_preload](../../generators/statespace/estimator_preload.py) | Family `estimator-preload` | A7 / B5 / C3 / D2

**Supervisor tally**  likely B1.

> A normalized sampled plant obeys $p[k+1]=p[k]+v[k]+u[k]$, $v[k+1]=v[k]$, with same-index sensor $y[k]=p[k]+2u[k]$. Commands are $u[0]=5$, $u[1]=0$ and measurements are $y[0]=11$, $y[1]=11$. Initialize a plant-copy observer at $k=0$ to reproduce both measurements exactly under these commands. Give its required initial velocity as one signed integer.

**Reference answer**  $5$

**Difficulty**  Remove known feedthrough and enforce a second-time state propagation constraint.

**Stated conventions**  `same-index` — The measurement uses the command at that same sample.

**Uniqueness**  The two independent observation equations fix both initial coordinates.

**Predicted baseline answer**  -5, from interpreting equal measurements as equal positions.

### Q3 d027 | Bumpless switching with weighted proportional action

[Draft](../../q3/items/d027.md) | [design.bumpless_preload](../../generators/design/bumpless_preload.py) | Family `bumpless-preload` | A8 / B5 / C2 / D4

> A sampled PI servo transfers from manual output 15 V to automatic mode. In normalized signal units the first automatic command before integration is $u=2(r/2-y)+I$, in volts. The reference and measurement are both 5. Choose the stored integral contribution so that the switch produces no command jump. Give $I$ in volts as one integer.

**Reference answer**  $20$

**Difficulty**  Apply the no-jump constraint to the weighted proportional channel.

**Stated conventions**  `before integration` — Evaluate output using the preloaded accumulator first.

**Uniqueness**  The command depends affinely on the preload with unit slope.

**Predicted baseline answer**  15 V, from assuming zero error implies zero weighted proportional action.

### Q3 d028 | Filtered derivative high-frequency noise specification

[Draft](../../q3/items/d028.md) | [design.noise_plateau](../../generators/design/noise_plateau.py) | Family `noise-plateau` | A8 / B5 / C2 / D1

> A normalized controller applies $u=5(r-y_m)-K s y_m/(1+s/5)$ in the Laplace domain. During a sensor bench test both the true output and reference are held at zero and measurement noise is added to $y_m$. Choose $K>0$ so the limiting magnitude from noise to command at infinite frequency equals 15. Give $K$ as one integer.

**Reference answer**  $2$

**Difficulty**  Include both controller paths when taking the high-frequency limit.

**Stated conventions**  `measurement noise` — Added to the measured output only.

**Uniqueness**  The limiting magnitude increases strictly for positive K.

**Predicted baseline answer**  3, from assigning the entire allowable gain to the derivative branch.

### Q3 d029 | Bilinear image of zeros at infinity

[Draft](../../q3/items/d029.md) | [sampling.warped_numerator](../../generators/sampling/warped_numerator.py) | Family `warped-numerator` | A9 / B2 / C2 / D1

> Discretize $G(s)=25/(s+5)^2$ by the bilinear substitution $s=5(z-1)/(z+1)$, with no further gain scaling. Write the reduced result as a ratio of polynomials in $z$ with monic denominator. Give only the exact numerator as a polynomial in $z$.

**Reference answer**  $\frac{z^{2}}{4} + \frac{z}{2} + \frac{1}{4}$

**Difficulty**  Apply the change of variable and polynomial normalization.

**Stated conventions**  `monic denominator` — Normalize the leading denominator coefficient to one.

**Uniqueness**  Coprimality and the prescribed monic denominator remove the scale freedom.

**Predicted baseline answer**  A constant 1, from mapping finite poles but omitting the zeros at infinity.

### Q3 d030 | Intersample forced motion

[Draft](../../q3/items/d030.md) | [sampling.intersample_motion](../../generators/sampling/intersample_motion.py) | Family `intersample-motion` | A9 / B3 / C3 / D3

> An ideal undamped stage satisfies $\ddot x+25x=u$ in normalized time and starts from rest at zero position. A zero-order hold applies $u=1$ continuously, with sampling period $2\pi/5$. The sampled positions all equal zero. Is the continuous position identically zero throughout the first hold interval? Answer true or false.

**Reference answer**  false

**Difficulty**  Relate a resonant sampling period to motion inside the hold interval.

**Stated conventions**  `zero-order hold` — Keep each sampled command constant until the following tick.

**Uniqueness**  Nonzero initial acceleration forces motion before the first sample.

**Predicted baseline answer**  True, from treating the zero sampled response as a continuous trajectory.

### Q3 d031 | Mechanical backlash with memory

[Draft](../../q3/items/d031.md) | [modeling.backlash_reversal](../../generators/modeling/backlash_reversal.py) | Family `backlash-reversal` | A10 / B1 / C2 / D3

> A displacement sensor with backlash has half-gap 5 mm. Its output stays fixed while the input is within 5 mm of the current output, then follows the moving input at exactly that separation. Input and output start at zero. The input moves continuously and monotonically to 15 mm, then reverses and moves monotonically to 9 mm. Give the final sensor output in mm as one integer.

**Reference answer**  $10$

**Difficulty**  Track the engaged flank, then compare the reversal with full clearance.

**Stated conventions**  `backlash` — Frictionless play with the specified half-gap.

**Uniqueness**  The play law and monotone path determine a unique held output.

**Predicted baseline answer**  14 mm, from immediately engaging the opposite flank at reversal.

### Q3 d032 | Plant identification with calibrated sensor feedback

[Draft](../../q3/items/d032.md) | [transfer.plant_from_closed_loop](../../generators/transfer/plant_from_closed_loop.py) | Family `plant-from-closed-loop` | A2 / B2 / C2 / D1

> In normalized continuous time with zero initial conditions, a feedback test sets the plant input to $U(s)=R(s)-2Y(s)$, where $R$ is the reference and $Y$ is the physical output before the sensor gain. The exact measured reference-to-output transfer is $Y(s)/R(s)=8/(s+16)$. Give the plant transfer $Y(s)/U(s)$ as one reduced rational function of $s$.

**Reference answer**  $\frac{8}{s}$

**Difficulty**  Recover the plant input through the feedback law, then form the requested transfer.

**Stated conventions**  Normalized continuous time, zero initial conditions, physical output measured before the sensor gain of two.

**Uniqueness**  For a reference-to-output transfer T, the input is (1 - 2T) times the reference. Dividing T by that factor yields the unique reduced plant 8/s.

**Predicted baseline answer**  8/(s+8), from treating the sensor feedback gain as unity when inverting the measured closed-loop transfer.

## Original batch verification (before replacements and lint wrap)

### `python -m tools q2 validate --run-verify --bind-evidence`

```text
PASS verify/q2/d073.py
PASS verify/q2/d074.py
PASS verify/q2/d075.py
Checked 75 Q2 record(s): 0 error(s).
```

### `python -m tools q3 validate --run-verify --bind-evidence`

```text
PASS verify/q3/d029.py
PASS verify/q3/d030.py
PASS verify/q3/d031.py
Checked 31 Q3 record(s): 0 error(s).
```

### `python -m tools q2 diversity --include-pending`

```text
R1 PASS - 10 Axis A labels
R2 PASS - top A share 12%
R3 PASS - top B share 24%
R4 PASS - top C share 43%, C3 33%
R5 PASS - 4 Axis D labels
R6 PASS - 0/72 in near-duplicate clusters, largest 0
Wrote build/q2_diversity_input.md (official prompt + 72 questions).
```

### `python -m tools q3 diversity --include-pending`

```text
R1 PASS - 10 Axis A labels
R2 PASS - top A share 15%
R3 PASS - top B share 26%
R4 PASS - top C share 52%, C3 44%
R5 PASS - 4 Axis D labels
R6 PASS - 0/27 in near-duplicate clusters, largest 0
Wrote build/q3_diversity_input.md (official prompt + 27 questions).
```

### `ruff check .`

```text
E501 Line too long (108 > 100)
  --> generators\modeling\isolated_heat_balance.py:28:101
   |
26 |         f"of 3 W/K times their temperature difference. Justify the existence of a "
27 |         f"conserved mean by finding the linear invariant $aT_1+bT_2$ that equals the "
28 |         f"common temperature when $T_1=T_2$. Show the heat balance and end with the exact coefficient $b$.",
   |                                                                                                     ^^^^^^^^
29 |         n,
30 |     )
   |

Found 1 error.
```

### `pytest`

```text
-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
================= 201 passed, 36 warnings in 64.14s (0:01:04) =================
```

## Intermediate verification after the d054 replacement

The replacement passed its 20-seed replay and its evidence was bound individually. Both full section verifications then ran read-only. All 49 protected draft records match commit `21dcbaa`.

```text
python -m tools q2 validate --run-verify
PASS verify/q2/d076.py
Checked 76 Q2 record(s): 0 error(s).

python -m tools q3 validate --run-verify
PASS verify/q3/d031.py
Checked 31 Q3 record(s): 0 error(s).

python -m pytest -q
201 passed, 36 warnings in 70.68s (0:01:10)

ruff check generators/locus/fixed_gain_pole_zero.py generators/design/derivative_on_sensor.py
All checks passed!

ruff check .
E501 Line too long (108 > 100)
generators/modeling/isolated_heat_balance.py:28:101
Found 1 error.
```

Both diversity reruns reproduced the R1 through R6 results above, including zero clustered items among 72 Q2 and 27 Q3 candidates.

## Q2 d065 evidence rebind

On November 25 the emitted generator already used `def area(width)` for the derivative-area calculation. The file passed Ruff. Running `python -m tools q2 validate --run-verify --bind-evidence` verified all 76 Q2 records with zero errors and rebound d065's evidence. Its stored evidence matched a fresh hash calculation. A direct comparison of the raw Markdown section bodies, including surrounding blank lines, confirmed byte identity before and after the run for both the question (315 bytes) and the reference answer (8 bytes, `false`).

## Final verification after the course-scope replacements

The repeat verification confirmed that d037 still matches its saved pre-wrap question and reference answer byte for byte, as well as the separate snapshots taken immediately before this rebind. The Q2 rebind covered d037 and d065. Direct comparisons against the raw Markdown captured before the authorized line wrap and rebind confirmed byte-identical questions and reference answers for both. Their evidence and all three replacement evidence records matched fresh hashes. The 49 protected Q2 and Q3 records still match commit `21dcbaa`.

```text
python -m tools q2 validate --run-verify --bind-evidence
PASS verify/q2/d077.py
Checked 77 Q2 record(s): 0 error(s).
```

```text
python -m tools q3 validate --run-verify --bind-evidence
PASS verify/q3/d032.py
Checked 32 Q3 record(s): 0 error(s).
```

```text
python -m tools q2 diversity --include-pending
R1 PASS - 10 Axis A labels
R2 PASS - top A share 12%
R3 PASS - top B share 24%
R4 PASS - top C share 43%, C3 33%
R5 PASS - 4 Axis D labels
R6 PASS - 0/72 in near-duplicate clusters, largest 0
Wrote build/q2_diversity_input.md (official prompt + 72 questions).
```

```text
python -m tools q3 diversity --include-pending
R1 PASS - 10 Axis A labels
R2 PASS - top A share 15%
R3 PASS - top B share 26%
R4 PASS - top C share 52%, C3 44%
R5 PASS - 4 Axis D labels
R6 PASS - 0/27 in near-duplicate clusters, largest 0
Wrote build/q3_diversity_input.md (official prompt + 27 questions).
```

```text
pytest -q
201 passed, 36 warnings in 75.36s (0:01:15)
```

```text
ruff check .
All checks passed!
```
