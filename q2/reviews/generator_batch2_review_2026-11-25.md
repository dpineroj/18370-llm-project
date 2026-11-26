# Generator batch 2 | Supervisor review

Prepared November 25, 2026 on `q1-correction-review-2026-11-22` for Claude Code (Opus 5.5). The batch contains 20 new Q2 drafts (d016 through d035) and eight new Q3 drafts (d006 through d013). Each was emitted once at seed 0. All await review and their first model response.

## Cumulative diversity

Both sections pass all six local rules. Margins below use counts before display rounding. A percentage margin is measured in percentage points (pp). The course checker independently assigns its own labels.

| Rule | Q2, 32 non-rejected drafts | Q3, 12 non-rejected drafts |
|---|---|---|
| R1, at least six topics | 9 topics, 3 above minimum | 9 topics, 3 above minimum |
| R2, largest topic at most 25% | 5/32 = 15.625%, 9.375 pp below cap | 2/12 = 16.67%, 8.33 pp below cap |
| R3, largest task type at most 35% | 9/32 = 28.125%, 6.875 pp below cap | 4/12 = 33.33%, 1.67 pp below cap |
| R4, largest difficulty at most 60% | 15/32 = 46.875%, 13.125 pp below cap | 7/12 = 58.33%, 1.67 pp below cap |
| R4, C3 at least 15% | 10/32 = 31.25%, 16.25 pp above floor | 7/12 = 58.33%, 43.33 pp above floor |
| R5, at least three representations | 4, one above minimum | 4, one above minimum |
| R6, at most 10% in duplicate clusters, maximum size 3 | 0/32, 10 pp below cap. Largest reported cluster 0. | 0/12, 10 pp below cap. Largest reported cluster 0. |

Q2 also meets the tighter batch targets. Its leading A, B and C shares are respectively 4.375, 1.875 and 8.125 pp below their caps. Its C3 share is 11.25 pp above the 20% floor. All A1 through A9 occur, A10 has zero items, and five drafts use D4. This batch adds six C1, seven C2 and seven C3 items, including four D4 items.

The eight new Q3 drafts cover eight topics and contain two items each in B2, B3, B4 and B5. Each trap answer below is a prediction. Baseline performance has not been measured.

## Items for closer review

- **Q3 d010 and d013.** The integer range in d010 ends in a single scalar answer, so the official checker might label it B1. One such change takes cumulative B1 to 5/12, above 35%. The inaccessible pole target in d013 may be easy for a Sol-class model and could be labeled B3 because its design is infeasible.
- **Q3 d007.** A reviewer may count distributional forcing with a repeated pole as C3. Moving this single C2 item to C3 takes the C3 share to 8/12, above the 60% cap.
- **Q2 d029, d030 and d035.** These B6 items ask the solver to choose an explanation. Their finite answer choices make B3 a plausible alternate label. Reclassifying all three as B3 still leaves B1 as the largest Q2 task type.
- **Q2 d021.** The emitted two-index Kronecker delta denotes a unit sample at tick 5. The equivalent single-index answer is $h[k]=\delta[k-5]$.
- **Batch-one documentation.** Some links in the earlier review, such as `q2/items/d002.md`, are relative to the repository root and do not resolve from `q2/reviews/`. The draft and generator links below are relative to this report.

## Q2 candidates

### Q2 d016 | Pole from a measured time constant

[Draft](../items/d016.md) | [transfer.decay_pole](../../generators/transfer/decay_pole.py) | Family `decay-pole` | A2 / B1 / C1 / D4

> A continuous-time first-order sensor has a single real mode. Its unforced deviation from equilibrium, initially nonzero, has a time constant of 5 s (the deviation falls to its initial value divided by $e$). Give the exact pole in inverse seconds.

**Reference answer**  $- \frac{1}{5}$

**Difficulty**  Apply the first-order time-constant definition once.

**Stated conventions**  Positive e-folding time of one decaying mode. No input after release.

**Uniqueness**  The single exponential satisfies exp(pτ)=1/e; the real exponential is injective.

### Q2 d017 | Real-axis root-locus membership

[Draft](../items/d017.md) | [locus.real_axis_membership](../../generators/locus/real_axis_membership.py) | Family `real-axis-membership` | A5 / B3 / C1 / D1

> A continuous-time unity negative feedback loop has $L(s)=K/[(s+5)(s+7)(s+9)]$, with $s$ in inverse seconds. Does the real point $s=-6$ belong to the root locus for a strictly positive real gain $K$? Answer true or false.

**Reference answer**  true

**Difficulty**  Use the real-axis parity rule at one point.

**Stated conventions**  Characteristic equation 1+L=0. Only the positive-gain locus.

**Uniqueness**  Exactly one pole lies to its right. Equivalently, the required gain is positive.

### Q2 d018 | Phase margin at a measured crossover

[Draft](../items/d018.md) | [frequency.phase_reserve](../../generators/frequency/phase_reserve.py) | Family `phase-reserve` | A6 / B1 / C1 / D4

> A continuous-time negative feedback loop has a unique unity-gain crossover at 10 rad/s. There the unwrapped open-loop phase is -130 degrees. What additional phase lag at that crossover would bring the phase to minus 180 degrees? Give the phase margin as a positive number of degrees.

**Reference answer**  $50$

**Difficulty**  Read the angular separation at the given crossover.

**Stated conventions**  The supplied crossing is the only one. Phase uses the stated continuous branch. Critical phase is minus 180 degrees.

**Uniqueness**  The supplied phase lies strictly between −180° and 0°, fixing the positive lag to the first critical direction.

### Q2 d019 | Direct feedthrough at a step

[Draft](../items/d019.md) | [statespace.step_jump](../../generators/statespace/step_jump.py) | Family `step-jump` | A7 / B1 / C1 / D2

> A continuous-time system initially at rest satisfies $\dot x=-5x+u$, $y=x-6u$ with time in seconds and dimensionless signals. At time zero $u$ jumps from zero to two and stays there. Give the exact right-hand output $y(0^+)$.

**Reference answer**  $-12$

**Difficulty**  Apply the output equation once at the step.

**Stated conventions**  Zero initial state. Value immediately after switching.

**Uniqueness**  The bounded step leaves the state continuous; only the direct term contributes at zero plus.

### Q2 d020 | Unstable pole count from a Routh column

[Draft](../items/d020.md) | [stability.routh_changes](../../generators/stability/routh_changes.py) | Family `routh-changes` | A4 / B1 / C1 / D4

> For a real continuous-time cubic characteristic polynomial, the complete first column of its Routh array, from top to bottom, is $1,5,-6,5$ in normalized units. How many characteristic roots have strictly positive real part, counting multiplicity? Give one integer.

**Reference answer**  $2$

**Difficulty**  Count the changes of sign down one Routh column.

**Stated conventions**  Descending powers in the ordinary Routh array. Count every open-right-half-plane pole.

**Uniqueness**  All four entries are nonzero; precisely two adjacent pairs change sign.

### Q2 d021 | Impulse sequence of a pure delay

[Draft](../items/d021.md) | [sampling.delay_impulse](../../generators/sampling/delay_impulse.py) | Family `delay-impulse` | A9 / B2 / C1 / D1

> At initial rest a discrete-time filter has transfer $H(z)=z^{-5}$, using $z^{-1}$ for one sample of delay. The input is the unit sample at $k=0$, with integer sample index $k$. Give the exact impulse response $h[k]$ as a shifted Kronecker delta (the two indices must coincide).

**Reference answer**  $\delta_{5 k}$

**Difficulty**  Apply the one-step delay operator to a unit sample.

**Stated conventions**  Causal zero-state discrete response. Amplitude one only at k=0. Discrete index convention.

**Uniqueness**  Only the sample shifted by the specified number of ticks is nonzero.

### Q2 d022 | Relaxation of a series spring and dashpot

[Draft](../items/d022.md) | [modeling.series_relaxation](../../generators/modeling/series_relaxation.py) | Family `series-relaxation` | A1 / B2 / C2 / D3

> A massless spring of stiffness 10 N/m is in series with an ideal viscous dashpot of coefficient 5 N s/m. Both are initially unloaded with zero elongation. Total extension jumps to 1 m at time zero and is held fixed. Tensile force is positive. For time $t>0$ in seconds, give the exact tensile force $F(t)$ in newtons.

**Reference answer**  $10 e^{- 2 t}$

**Difficulty**  Use series force balance and the extension constraint to solve one relaxation ODE.

**Stated conventions**  The series elements carry the same force. Zero initial elongations. Prescribed total extension after switching.

**Uniqueness**  The dashpot extension is continuous, so the spring takes the instantaneous step. The resulting first-order initial-value problem has one solution.

### Q2 d023 | Ramp tracking offset

[Draft](../items/d023.md) | [response.ramp_offset](../../generators/response/ramp_offset.py) | Family `ramp-offset` | A3 / B1 / C2 / D1

> From initial rest, a continuous-time unity negative feedback loop has $L(s)=25/[s(s+10)]$, with time in seconds and dimensionless signals. For the unit-slope ramp $r(t)=t$ starting at zero, let $e=r-y$. Give the exact steady-state tracking error.

**Reference answer**  $\frac{2}{5}$

**Difficulty**  Form the sensitivity for a ramp and apply the final-value theorem.

**Stated conventions**  Error is reference minus output. Zero plant and controller initial conditions. Reference grows by one unit per second.

**Uniqueness**  Both closed-loop poles are −n, so the final-value limit exists and equals the reciprocal velocity constant.

### Q2 d024 | Lead zero for a specified peak-phase frequency

[Draft](../items/d024.md) | [design.lead_peak](../../generators/design/lead_peak.py) | Family `lead-peak` | A8 / B5 / C2 / D1

> A lead network has $C(s)=(s+z)/(s+20)$ with $0<z<20$ in inverse seconds. Choose $z$ so that the phase lead relative to DC is greatest at 10 rad/s. Give the exact positive zero parameter $z$ in inverse seconds.

**Reference answer**  $5$

**Difficulty**  Locate the maximum of a lead network’s phase, then solve for its zero.

**Stated conventions**  Continuous phase measured relative to DC. Positive angular frequency.

**Uniqueness**  The phase derivative changes sign only at the geometric mean of the positive pole and zero parameters.

### Q2 d025 | Gain at a damping-ratio ray

[Draft](../items/d025.md) | [locus.damping_ray](../../generators/locus/damping_ray.py) | Family `damping-ray` | A5 / B5 / C2 / D1

> A continuous-time unity negative feedback system has $L(s)=K/[s(s+10)]$, in normalized units. Choose the positive gain at which both root-locus poles are complex with damping ratio $1/2$, defined as minus the real part divided by the pole magnitude. Give the exact gain $K$.

**Reference answer**  $100$

**Difficulty**  Combine the characteristic equation with the specified damping ray.

**Stated conventions**  Characteristic polynomial 1+L=0. Minus the real part divided by the pole magnitude.

**Uniqueness**  On the conjugate branch the real part is fixed and the pole magnitude increases strictly with gain.

### Q2 d026 | Squared sinusoidal gain

[Draft](../items/d026.md) | [frequency.power_response](../../generators/frequency/power_response.py) | Family `power-response` | A6 / B2 / C2 / D1

> A stable real filter has $G(s)=(s+5)/(s+7)$ with time in seconds. In sinusoidal steady state at angular frequency $w$ in rad/s, find the square of the output-to-input amplitude ratio. Give an exact rational function of $w$.

**Reference answer**  $\frac{w^{2} + 25}{w^{2} + 49}$

**Difficulty**  Evaluate the transfer on the imaginary axis and simplify the conjugate product.

**Stated conventions**  Stable continuous-time transfer evaluated on the imaginary axis. Frequency is in rad/s.

**Uniqueness**  The squared amplitude ratio is fixed at every frequency by the conjugate product of the specified filter.

### Q2 d027 | Exceptional actuator direction

[Draft](../items/d027.md) | [statespace.input_alignment](../../generators/statespace/input_alignment.py) | Family `input-alignment` | A7 / B4 / C2 / D2

> In normalized continuous time, $\dot x_1=-5x_1+x_2+u$ and $\dot x_2=-x_2+g u$. From the zero state, the same unconstrained real input $u$ drives both equations. For which positive real $g$ does the reachable subspace have dimension less than two? Give the exact exceptional value.

**Reference answer**  $4$

**Difficulty**  Build the reachability condition and remove the zero-slope solution outside the domain.

**Stated conventions**  Reachability from zero uses arbitrary scalar inputs. Only positive actuator slopes are eligible.

**Uniqueness**  The reachability determinant factors into g times a linear factor with exactly one positive zero.

### Q2 d028 | Damping threshold for relative overshoot

[Draft](../items/d028.md) | [response.overshoot_band](../../generators/response/overshoot_band.py) | Family `overshoot-band` | A3 / B4 / C2 / D4

> A standard underdamped second-order low-pass servo has unit DC gain, no zeros, natural frequency 5 rad/s and zero initial state. For a unit step, require fractional overshoot (peak excess divided by final value) at most $e^{-\pi/5}$. Within $0<\zeta<1$ the admissible range is $b\leq\zeta<1$. Give the exact lower endpoint $b$; radicals are allowed.

**Reference answer**  $\frac{\sqrt{26}}{26}$

**Difficulty**  Translate the overshoot requirement into a damping inequality and solve its endpoint.

**Stated conventions**  Damping ratio lies strictly between zero and one. Peak excess relative to final value.

**Uniqueness**  The relative first peak decreases strictly with damping; the non-strict specification includes the equality case.

### Q2 d029 | Reason for a step-response sign reversal

[Draft](../items/d029.md) | [response.inverse_step_reason](../../generators/response/inverse_step_reason.py) | Family `inverse-step-reason` | A3 / B6 / C3 / D2

> From initial rest the normalized system $\dot x_1=-5x_1+u$, $\dot x_2=-5x_2+x_1$, $\dot x_3=-5x_3+x_2$ measures $y=-x_2+10x_3$. For a unit step, which argument correctly explains whether the output must take both signs? Use right derivatives at zero. A: the initial slope is negative and the final value positive. B: the slope is zero, the initial curvature negative and the final value positive. C: real negative poles force a nonnegative step response. Give only A, B, or C.

**Reference answer**  B

**Difficulty**  Establish the first nonzero derivative and the steady output before inferring a sign change.

**Stated conventions**  All three states start at zero. Input jumps to one at time zero. Use post-step derivatives.

**Uniqueness**  Only B gives both correct local signs and the positive final value; continuity then forces a crossing.

### Q2 d030 | Why a bounded experiment can mask instability

[Draft](../items/d030.md) | [stability.masked_input](../../generators/stability/masked_input.py) | Family `masked-input` | A4 / B6 / C3 / D1

> In normalized continuous time, $G(s)=1/(s-5)$ starts at zero initial state. The input for $t\geq0$ is $u(t)=1-2e^{-5t}$. Which explanation correctly assesses this experiment and BIBO stability? A: bounded response to this input proves stability. B: an unstable pole forces divergence for this particular input. C: this input suppresses the growing mode, but another bounded input excites it. Give only A, B, or C.

**Reference answer**  C

**Difficulty**  Distinguish the response to a specially cancelling input from the universal stability condition.

**Stated conventions**  Causal zero-state experiment. Bounded output for every bounded input.

**Uniqueness**  A bounded explicit solution exists for this input, while the unit step produces a nonzero growing exponential.

### Q2 d031 | Two positive equilibria of a pumped vessel

[Draft](../items/d031.md) | [modeling.equilibrium_fold](../../generators/modeling/equilibrium_fold.py) | Family `equilibrium-fold` | A1 / B4 / C3 / D3

> A vessel has nonnegative dimensionless level $x$ and constant inflow $q>0$. In normalized time its level satisfies $\dot x=q-5x/(1+x)^2$. For which inflows are there two distinct positive equilibrium levels? The interval is $0<q<U$ with both endpoints excluded. Give the exact upper endpoint.

**Reference answer**  $\frac{5}{4}$

**Difficulty**  Combine the physical domain with a fold in the nonlinear equilibrium equation.

**Stated conventions**  Only physical liquid levels count. Equilibrium balance of input and drainage.

**Uniqueness**  The outflow is zero at the origin and tends to zero at infinity, with one strict maximum at unit level.

### Q2 d032 | Deadbeat gain with a two-tick hold

[Draft](../items/d032.md) | [sampling.held_deadbeat](../../generators/sampling/held_deadbeat.py) | Family `held-deadbeat` | A9 / B5 / C3 / D2

> A dimensionless sampled system obeys $x[k+1]=-5x[k]+u[k]$, one update per second. Only even ticks are measured. At each even tick set $u=-g x[k]$ and keep it held unchanged for that update and the next. For arbitrary initial $x[0]$, choose the real gain that makes $x[2]=0$. Give the exact signed gain.

**Reference answer**  $- \frac{25}{4}$

**Difficulty**  Compose two plant steps while holding the old measurement and account for sign reversal.

**Stated conventions**  The same input acts on both updates. One gain must reset every initial state.

**Uniqueness**  The lifted input coefficient is 1−n, which is nonzero, so a unique signed gain cancels the two-step state coefficient.

### Q2 d033 | PI design from tracking and pole placement

[Draft](../items/d033.md) | [design.pi_ramp_pole](../../generators/design/pi_ramp_pole.py) | Family `pi-ramp-pole` | A8 / B5 / C3 / D1

> In normalized units a unity negative feedback loop uses $P(s)=1/(s+5)$ and $C(s)=k_p+k_i/s$, with zero initial conditions. For a unit-slope ramp require steady tracking error $1/5$. Also require a closed-loop characteristic pole at $s=-10$. Select positive PI gains satisfying both requirements. Give only the exact proportional gain $k_p$.

**Reference answer**  $\frac{15}{2}$

**Difficulty**  Use steady ramp tracking to fix the integral action, then impose the independent pole specification.

**Stated conventions**  Error is reference minus output. Zero-state tracking experiment. Slope one in normalized time.

**Uniqueness**  The offset fixes the integral gain uniquely; substituting the desired pole leaves one linear equation for the proportional gain.

### Q2 d034 | First delay-induced loss of stability

[Draft](../items/d034.md) | [frequency.delay_window](../../generators/frequency/delay_window.py) | Family `delay-window` | A6 / B4 / C3 / D1

> A continuous-time unity negative feedback loop has $L(s)=10e^{-sT}/(s+5)$, where $T\geq0$ is a pure delay in seconds. With frequencies in rad/s, determine the delay interval from zero to the first loss of strict characteristic-root stability. It has the form $0\leq T<U$. Give the exact endpoint $U$ in seconds; radicals and pi are allowed.

**Reference answer**  $\frac{2 \sqrt{3} \pi}{45}$

**Difficulty**  Combine the gain crossover with delay phase and select the first crossing of the stability boundary.

**Stated conventions**  Negative sign at the summing junction. Delay range connected to zero. Continuous angular frequencies.

**Uniqueness**  The undelayed loop is stable. There is one positive crossover and the smallest positive phase solution is the first imaginary-axis root.

### Q2 d035 | Transient energy growth in a stable system

[Draft](../items/d035.md) | [statespace.transient_energy](../../generators/statespace/transient_energy.py) | Family `transient-energy` | A7 / B6 / C3 / D2

> With zero input the normalized system obeys $\dot x_1=-5x_1+15x_2$, $\dot x_2=-5x_2$. A claim says Euclidean energy $E=x_1^2+x_2^2$ can never increase for any initial states because the eigenvalues are negative. Which reasoning is valid? A: the negative eigenvalues prove monotone decay. B: energy initially grows at $(1,1)$ even though every trajectory decays. C: this matrix has a positive eigenvalue because energy initially grows. Give only A, B, or C.

**Reference answer**  B

**Difficulty**  Compare eigenvalue stability with the sign of the energy derivative for a specific direction.

**Stated conventions**  Autonomous dynamics. Sum of squared coordinates. The claim is uniform over all initial states.

**Uniqueness**  Every solution decays, and direct substitution at (1,1) gives a strictly positive initial energy derivative.

## Q3 candidates

### Q3 d006 | Interstage disturbance transfer after cancellation

[Draft](../../q3/items/d006.md) | [transfer.interstage_disturbance](../../generators/transfer/interstage_disturbance.py) | Family `interstage-disturbance` | A2 / B2 / C3 / D1

> In normalized continuous time, two blocks at initial rest obey $v=G_1 u$, $y=G_2(v+d)$, $u=-10y$, where $G_1=(s+5)/(s-5)$ and $G_2=1/(s+5)$ in Laplace notation. Derive the reduced transfer from the interstage disturbance $d$ to $y$. A: $1/(s+5)$. B: $(s-5)/(s+5)^2$. C: $(s+5)/(s-5)^2$. Give the letter of the exact expression.

**Reference answer**  B

**Difficulty**  Preserve the internal injection point while reducing a loop with pole-zero cancellation.

**Stated conventions**  Both blocks have zero initial states. Disturbance enters between the two specified blocks.

**Uniqueness**  The three signal equations fix the numerator at the disturbance port; the selected gain creates a repeated closed-loop denominator.

**Predicted incorrect answer**  A. Reducing the nominal cascade first loses the disturbance port and its transmission zero.

### Q3 d007 | Causal response to an impulse derivative

[Draft](../../q3/items/d007.md) | [response.impulse_derivative](../../generators/response/impulse_derivative.py) | Family `impulse-derivative` | A3 / B2 / C2 / D3

> In normalized continuous time a causal system at initial rest for $t<0$ obeys $y''+10y'+25y=\delta'(t)$, where the right side is the derivative of the unit Dirac impulse. Derive the response at strictly positive time. A: $t e^{-5t}$. B: $(1+5t)e^{-5t}$. C: $(1-5t)e^{-5t}$. Give the letter of the exact expression.

**Reference answer**  C

**Difficulty**  Transform a differentiated impulse and invert the repeated-pole transfer.

**Stated conventions**  The state is zero before the distributional input. Derivative is with respect to normalized time. Only the ordinary post-impulse waveform is requested.

**Uniqueness**  The derivative of the ordinary impulse response is unique; its zero at t=1/n also singles out C.

**Predicted incorrect answer**  A. Treating the forcing as an ordinary impulse gives the familiar repeated-pole impulse response.

### Q3 d008 | Real branch through a triple root

[Draft](../../q3/items/d008.md) | [locus.triple_stationary](../../generators/locus/triple_stationary.py) | Family `triple-stationary` | A5 / B3 / C3 / D1

> For normalized continuous-time unity negative feedback let $L(s)=K/[s(s^2+15s+75)]$. Compare the distinct real poles of the closed loop at $K=124$ and $K=126$. A stationary root-locus point occurs at $s=-5$ for $K=125$. Does the number of distinct real poles decrease between the first and second gain? Answer true or false.

**Reference answer**  false

**Difficulty**  Distinguish a triple stationary point from an ordinary two-branch breakaway and count roots on both sides.

**Stated conventions**  Use the characteristic equation 1+L=0. Count real locations separately from algebraic multiplicities.

**Uniqueness**  Shifting by n reduces the two characteristic equations to opposite nonzero real cubes, each with exactly one real root.

**Predicted incorrect answer**  True. A simple breakaway heuristic predicts that two real branches disappear at every stationary point.

### Q3 d009 | Local exponential bound for a nonlinear equilibrium

[Draft](../../q3/items/d009.md) | [modeling.uniform_decay](../../generators/modeling/uniform_decay.py) | Family `uniform-decay` | A10 / B3 / C2 / D3

> An unforced scalar system in normalized units obeys $\dot x=-5x^3$. At the equilibrium zero take $V=x^2$. Does there exist a single constant $c>0$ such that $\dot V\leq-cV$ for all sufficiently small nonzero real states? Answer true or false.

**Reference answer**  false

**Difficulty**  Compute the Lyapunov derivative and test whether its normalized decay rate has a positive local lower bound.

**Stated conventions**  Autonomous scalar dynamics. Constants are uniform over the initial states.

**Uniqueness**  The ratio −V̇/V is proportional to x² and tends to zero, defeating every fixed positive c.

**Predicted incorrect answer**  True. Strict decrease of V away from zero can be mistaken for a uniform exponential rate.

### Q3 d010 | Strict integer gain window in discrete time

[Draft](../../q3/items/d010.md) | [stability.integer_schur](../../generators/stability/integer_schur.py) | Family `integer-schur` | A4 / B4 / C2 / D1

> A causal discrete-time closed loop in dimensionless units has transfer $T(z)=5/(5z^2-Kz+4)$, where $K$ is a nonnegative integer. Find the integer gain range for both poles strictly inside the unit circle. Write it as $0\leq K\leq M$ with integer endpoints included. Give only $M$.

**Reference answer**  $8$

**Difficulty**  Locate the unit-circle crossing and convert the strict condition to an inclusive integer bound.

**Stated conventions**  The gain grid includes zero. Unit-circle roots are excluded.

**Uniqueness**  The conjugate-root product is below one. The positive boundary occurs at z=1 and K=2n−1; larger gains have a real pole above one.

**Predicted incorrect answer**  9. The first unit-circle crossing occurs at K=9, and counting that endpoint would violate strict stability.

### Q3 d011 | Observer gain for correction before prediction

[Draft](../../q3/items/d011.md) | [statespace.correct_then_predict](../../generators/statespace/correct_then_predict.py) | Family `correct-then-predict` | A7 / B5 / C2 / D4

> A noiseless scalar plant multiplies its dimensionless state by 6 each tick and reports the current state divided by 5. An observer makes its correction before prediction: it adds gain $g$ times the current measurement minus its predicted measurement (the entire innovation is multiplied by $g$) to the current prior estimate, then multiplies the corrected estimate by 6. Choose the gain that makes the next prior estimate exact for every prior error. Give the exact integer $g$.

**Reference answer**  $5$

**Difficulty**  Propagate estimation error through measurement correction and the subsequent prediction.

**Stated conventions**  Correct the current estimate, then propagate it. The current sensor reports the specified fraction of state. One-step deadbeat for arbitrary estimation errors.

**Uniqueness**  The multiplier for prior error is (n+1)(1−g/n); it has exactly one real zero.

**Predicted incorrect answer**  30. Injecting the innovation after prediction gives a gain of 6 × 5, while this observer corrects before multiplying by 6.

### Q3 d012 | Delay identification from cosine-only measurements

[Draft](../../q3/items/d012.md) | [frequency.cosine_delay_classes](../../generators/frequency/cosine_delay_classes.py) | Family `cosine-delay-classes` | A6 / B4 / C3 / D4

> A unit-gain discrete delay reproduces its input exactly $d$ ticks later, where the integer delay lies in $0\leq d\leq 59$, inclusive. In separate steady runs apply unit cosines of phase zero at tick zero, at frequencies $2\pi/3$ and $\pi/2$ radians per tick. In each run only the output sample at tick zero is recorded: respectively $-1/2$ and zero. Which residues modulo 12 give all admissible delays? A: 1 and 5. B: 1, 5, 7 and 11. C: 1 and 11. Give the letter of the exact set.

**Reference answer**  B

**Difficulty**  Resolve phase-sign ambiguity independently at two frequencies and intersect the congruences.

**Stated conventions**  Delay is measured in complete ticks. Cosine samples give real projections only. Admissible residues repeat with period twelve.

**Uniqueness**  The second measurement requires an odd delay. The first excludes multiples of three. Together they leave exactly 1, 5, 7 and 11 modulo 12.

**Predicted incorrect answer**  A (1 and 5). Keeping only d ≡ 1 modulo 4 from the second probe loses the equally compatible d ≡ 3 modulo 4 branch.

### Q3 d013 | Finite gain for a pole target at a plant zero

[Draft](../../q3/items/d013.md) | [design.locus_zero_target](../../generators/design/locus_zero_target.py) | Family `locus-zero-target` | A8 / B5 / C1 / D1

> In a normalized continuous-time unity negative feedback loop the plant is $P(s)=(s+5)/[(s+10)(s+15)]$. The only controller is a finite real constant $K$. Design $K$ to place a closed-loop characteristic root exactly at $s=-5$. If every finite gain works, answer ALL; if no finite gain works, answer NONE; otherwise give the exact gain.

**Reference answer**  NONE

**Difficulty**  Substitute the requested pole in the affine characteristic equation once.

**Stated conventions**  Closed-loop characteristic equation is 1+KP=0. Infinite gain is outside the design domain.

**Uniqueness**  At the target the gain term is zero while the plant denominator is nonzero. Every finite gain therefore misses the target.

**Predicted incorrect answer**  ALL. Mistaking a root-locus endpoint at infinite gain for a fixed closed-loop pole makes the target appear to persist for every gain.

## Q2 diversity command output

`python -m tools q2 diversity --include-pending`

```text
Axis A: A3=5, A6=4, A7=4, A8=4, A1=3, A2=3, A4=3, A5=3, A9=3
Axis B: B1=9, B5=7, B4=6, B2=4, B3=3, B6=3
Axis C: C2=15, C3=10, C1=7
Axis D: D1=14, D2=8, D3=5, D4=5
A1 x B1 x C2 x D3: 1
A2 x B2 x C2 x D2: 1
A4 x B4 x C3 x D1: 1
A5 x B1 x C2 x D1: 1
A6 x B1 x C2 x D1: 1
A7 x B3 x C3 x D2: 1
A3 x B5 x C2 x D3: 1
A2 x B3 x C1 x D4: 1
A9 x B4 x C3 x D2: 1
A8 x B5 x C2 x D1: 2
A8 x B5 x C2 x D3: 1
A3 x B1 x C2 x D1: 2
A2 x B1 x C1 x D4: 1
A5 x B3 x C1 x D1: 1
A6 x B1 x C1 x D4: 1
A7 x B1 x C1 x D2: 1
A4 x B1 x C1 x D4: 1
A9 x B2 x C1 x D1: 1
A1 x B2 x C2 x D3: 1
A5 x B5 x C2 x D1: 1
A6 x B2 x C2 x D1: 1
A7 x B4 x C2 x D2: 1
A3 x B4 x C2 x D4: 1
A3 x B6 x C3 x D2: 1
A4 x B6 x C3 x D1: 1
A1 x B4 x C3 x D3: 1
A9 x B5 x C3 x D2: 1
A8 x B5 x C3 x D1: 1
A6 x B4 x C3 x D1: 1
A7 x B6 x C3 x D2: 1
R1 PASS - 9 Axis A labels
R2 PASS - top A share 16%
R3 PASS - top B share 28%
R4 PASS - top C share 47%, C3 31%
R5 PASS - 4 Axis D labels
R6 PASS - 0/32 in near-duplicate clusters, largest 0
Wrote build/q2_diversity_input.md (official prompt + 32 questions).
```

## Q3 diversity command output

`python -m tools q3 diversity --include-pending`

```text
Axis A: A4=2, A6=2, A7=2, A10=1, A2=1, A3=1, A5=1, A8=1, A9=1
Axis B: B1=4, B2=2, B3=2, B4=2, B5=2
Axis C: C3=7, C2=4, C1=1
Axis D: D1=5, D3=3, D2=2, D4=2
A9 x B1 x C3 x D2: 1
A7 x B1 x C3 x D2: 1
A6 x B1 x C3 x D1: 1
A4 x B1 x C3 x D3: 1
A2 x B2 x C3 x D1: 1
A3 x B2 x C2 x D3: 1
A5 x B3 x C3 x D1: 1
A10 x B3 x C2 x D3: 1
A4 x B4 x C2 x D1: 1
A7 x B5 x C2 x D4: 1
A6 x B4 x C3 x D4: 1
A8 x B5 x C1 x D1: 1
R1 PASS - 9 Axis A labels
R2 PASS - top A share 17%
R3 PASS - top B share 33%
R4 PASS - top C share 58%, C3 58%
R5 PASS - 4 Axis D labels
R6 PASS - 0/12 in near-duplicate clusters, largest 0
Wrote build/q3_diversity_input.md (official prompt + 12 questions).
```

## Verification

Both section validators passed with verifier execution enabled: 35 Q2 and 13 Q3 records. Each new verifier exercised the emitted seed and 20 additional reproducible seeds. All 28 new evidence bindings matched the current files. Q1 validation checked 147 problems and 147 answers with zero errors and warnings. Pytest passed 196 tests with 36 dependency deprecation warnings. Ruff passed.

## Addendum | November 25 supervisor review

Claude rejected Q3 d006, d007 and d012 before sending because their answer choices allowed elimination. The three replacement drafts ask for the complete result directly.

| Rejected draft | New draft and generator | Labels | Seed-0 reference answer |
|---|---|---|---|
| d006 | [d014](../../q3/items/d014.md) / [transfer.interstage_map](../../generators/transfer/interstage_map.py) | A2/B2/C3/D1 | $Y(s)/D(s)=(s-5)/(s+5)^2$ |
| d007 | [d015](../../q3/items/d015.md) / [response.post_impulse_waveform](../../generators/response/post_impulse_waveform.py) | A3/B2/C2/D3 | $y(t)=(1-5t)e^{-5t}$ for $t>0$ |
| d012 | [d016](../../q3/items/d016.md) / [frequency.delay_residue_set](../../generators/frequency/delay_residue_set.py) | A6/B4/C3/D4 | $\{1,5,7,11\}$ |

Each replacement passed at seed 0 and 20 additional verifier seeds. The independent checks reconstruct the closed-loop transfer from state equations, recover the post-impulse waveform from state propagation, and enumerate both cosine measurements across the allowed delays. The compiler checks equality of the complete expressions and residue sets.

All 16 Q3 verifiers passed with evidence binding. On the 12 non-rejected drafts, the local diversity check passed R1 through R6. B2, B3 and B4 each have two items. C3 remains at 7/12 (58.33%), 1.67 percentage points below the cap. The replacements await their first model responses.
