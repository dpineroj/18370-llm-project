# First Q2 and Q3 generator batch

Prepared for Claude Code (Opus 5.5) supervisor review on branch `q1-correction-review-2026-11-22`. All 16 records are unsent drafts at seed 0. The two original d001 samples are rejected with the note `tooling sample; never sent`.

Each verifier compared the symbolic and numerical solutions for the emitted question and 20 reproducible trial seeds. The recorded hashes bind the generator, prompt, reference answer, labels, and verifier. Independent model review and grading are pending.

## Q2 candidates

| Draft | Generator | A/B/C/D | Family | Rendered question | Reference answer | Stated conventions | Why the answer is unique |
|---|---|---|---|---|---|---|---|
| [d002](q2/items/d002.md) | [modeling.tangent_stiffness](generators/modeling/tangent_stiffness.py) | A1/B1/C2/D3 | incremental-spring-stiffness | A spring has restoring force magnitude $F(x)=5x+5x^3$ N for extension $x\geq0$ in metres. A constant load of 50 N holds it at static equilibrium. Find the incremental stiffness, defined as the derivative of force magnitude with respect to extension at this load. Give the exact value in N/m. | $65$ | Static nonnegative extension in metres, restoring force in N, constant load of 50 N. | At 2 m the force is 50 N. Its derivative is positive everywhere on the stated branch and equals 65 N/m there. |
| [d003](q2/items/d003.md) | [transfer.sensor_bypass](generators/transfer/sensor_bypass.py) | A2/B2/C2/D2 | parallel-sensor-transfer | With zero initial states, a continuous-time system satisfies $\dot x_1=-2x_1+u$, $\dot x_2=x_1-8x_2$. Its measured output is $y=x_1+2x_2$. Using Laplace variable $s$, find the transfer from $u$ to $y$. Give $Y(s)/U(s)$ as one exact rational function. | $\frac{s + 10}{\left(s + 2\right) \left(s + 8\right)}$ | Continuous time, zero initial states, scalar input u, measured output x₁ + 2x₂. | Both sensor paths have the common denominator (s+2)(s+8). Adding their numerators gives s+10. |
| [d004](q2/items/d004.md) | [response.half_life](generators/response/half_life.py) | A3/B1/C1/D4 | residual-fraction-after-half-lives | After a command step the remaining error of a first-order servo is initially positive and halves exactly every 5 seconds. At 30 seconds after the step, what fraction of the initial error remains? Give the exact fraction. | $\frac{1}{64}$ | Positive initial error, exact halving every 5 s, elapsed time measured from the step. | Thirty seconds contains six half-lives, giving 2⁻⁶ times the initial error. |
| [d005](q2/items/d005.md) | [stability.robust_gain](generators/stability/robust_gain.py) | A4/B4/C3/D1 | robust-cubic-gain-bound | A continuous-time unity negative feedback loop has $L(s)=K/[s(s+5)(s+p)]$, where $p$ is constant but unknown in $[5,7]$. Find the range of real gains for which every characteristic root has strictly negative real part for every allowed $p$. The range has the form $0<K<U$, excluding both endpoints. Give the exact upper endpoint $U$. | $250$ | Unity negative feedback, one constant real gain for all p in [5,7], strict left-half-plane stability. | Routh gives 0 < K < 5p(5+p). The upper bound increases with p, so p=5 sets the first loss of strict stability at K=250. |
| [d006](q2/items/d006.md) | [locus.real_departure](generators/locus/real_departure.py) | A5/B1/C3/D1 | locus-breakaway-abscissa | In a continuous-time unity negative feedback loop, $L(s)=K(s+11)/[(s+7)(s+10)]$. Starting at $K=0$, increase the real gain. Where do the closed-loop poles first meet between the two open-loop poles and leave the real axis? Give the exact pole location in inverse seconds. | $-9$ | Unity negative feedback, increasing real gain from zero, meeting between the two poles. | The stationary points are −13 and −9. Only −9 is between −10 and −7. The quadratic has a repeated root there at K=1. |
| [d007](q2/items/d007.md) | [frequency.margin_ratio](generators/frequency/margin_ratio.py) | A6/B1/C2/D1 | negative-real-crossing-margin | A continuous-time unity negative feedback loop has $L(s)=5/[s(s+4)(s+16)]$. At positive angular frequency $\omega$ in rad/s, find the gain margin as a ratio, defined as $1/\|L(j\omega)\|$ where the loop response is negative real. Give the exact dimensionless ratio. | $256$ | Positive frequency in rad/s, unity negative feedback, reciprocal magnitude as a ratio. | The imaginary denominator vanishes only at 8 rad/s for positive frequency. The loop value there is −1/256. |
| [d008](q2/items/d008.md) | [statespace.common_actuator](generators/statespace/common_actuator.py) | A7/B3/C3/D2 | common-actuator-stabilizability | A continuous-time system with one real input $u$ obeys $\dot x_1=5x_1+u$, $\dot x_2=7x_1-2x_2+u$. Can static state feedback $u=-k_1x_1-k_2x_2$ with real gains make the state converge to zero from every initial state? Answer true or false. | true | One shared real actuator, both coordinates available for real static feedback, convergence from every initial state. | The difference x₂−x₁ decays at rate 2 independently of u. Choosing u=−6x₁ makes x₁ decay as well. |
| [d009](q2/items/d009.md) | [design.velocity_damper](generators/design/velocity_damper.py) | A8/B5/C2/D3 | critical-active-damping | A mass on a spring with zero external force obeys $5\ddot x+1\dot x+125x=u$, with displacement $x$ in metres and force $u$ in newtons. An actuator opposes velocity with $u=-k\dot x$. Choose the nonnegative gain yielding a repeated negative pole. Give the exact $k$ in N s/m. | $49$ | Displacement in m, applied force in N, negative velocity feedback, nonnegative gain, repeated negative pole. | The total damping must equal 2√(5·125)=50 N s/m. Subtracting the passive damping of 1 leaves 49. |
| [d010](q2/items/d010.md) | [sampling.rest_to_rest](generators/sampling/rest_to_rest.py) | A9/B5/C3/D3 | two-hold-acceleration-amplitude | A carriage initially at rest at the origin obeys $\ddot x=u$ with $x$ in metres. A zero-order hold of period 3 seconds applies acceleration $+h$ for one interval, then $-h$ for one interval of equal duration. Choose $h$ so the carriage stops at $x=15$ m at the second interval's end. Give the exact acceleration amplitude in metres per second squared. | $\frac{5}{3}$ | Starts at zero position and velocity, 3 s zero-order hold, equal opposite accelerations. | The second hold cancels the final velocity. The area under the triangular velocity curve is 9h metres, so 9h=15. |
| [d011](q2/items/d011.md) | [transfer.inverse_stability](generators/transfer/inverse_stability.py) | A2/B3/C1/D4 | stable-causal-inverse | A minimal continuous-time SISO transfer function is biproper, with one simple pole at -8 and one simple zero at 2 in inverse seconds. Its high-frequency gain is one. Is its exact causal inverse BIBO stable (all inverse poles strictly in the left half-plane)? Answer true or false. | false | Minimal biproper continuous-time SISO transfer, unit high-frequency gain, strict BIBO stability. | The inverse is proper and has its only pole at +2. Its impulse response has an exponentially growing component. |
| [d012](q2/items/d012.md) | [sampling.euler_limit](generators/sampling/euler_limit.py) | A9/B4/C3/D2 | euler-stable-step-interval | A continuous-time autonomous system has $\dot x_1=-4x_1-5x_2$, $\dot x_2=5x_1-4x_2$. Use forward Euler: at each step add $T$ times the current derivative to the state. For which positive step sizes does every initial state converge to zero? Write the range as $0<T<U$, excluding both boundaries. Give only the exact $U$ in seconds. | $\frac{8}{41}$ | Autonomous system, explicit forward Euler with step T in seconds, convergence from every initial state, strict endpoints. | The squared modulus is (1−4T)²+25T². It is below one precisely for 0<T<8/41. |
| [d013](q2/items/d013.md) | [design.reference_scaling](generators/design/reference_scaling.py) | A8/B5/C2/D1 | reference-prefilter-gain | A continuous-time plant with zero initial state has $Y(s)/U(s)=1/(s+5)$. The sensor reports $2y$ and the controller uses $u=5(Nr-2y)$. For a unit step in reference $r$, choose the real prefilter gain $N$ so the physical output $y$ tends to one. Give the exact dimensionless gain. | $3$ | Zero initial state, unit step in r, sensor measures 2y, prefilter acts on r, target applies to physical y. | At y=r=1, equilibrium requires u=5. The controller gives u=5(N−2), which fixes N=3. The closed-loop pole is −15. |

## Q3 candidates

| Draft | Generator | A/B/C/D | Family | Rendered question | Reference answer | Stated conventions | Why the answer is unique |
|---|---|---|---|---|---|---|---|
| [d002](q3/items/d002.md) | [sampling.alternating_cycle](generators/sampling/alternating_cycle.py) | A9/B1/C3/D2 | limiting-cycle-least-period | A zero-input system starts at $(x_0,y_0)=(1,0)$. At even ticks $k$ update $(x,y)$ to $(x/2+(5/4)y,y/2)$; at odd ticks update to $(x/2,-(5/4)x+y/2)$. Both coordinates on the right are pre-update values. Let $v_k=(x_k,y_k)$. Find the least positive integer $m$ for which $\Vert v_{k+m}-v_k\Vert$ tends to zero as $k$ tends to infinity, using the Euclidean norm. Give the integer, or give zero if no such integer exists. | $4$ | Zero input, start (1,0), even update first, simultaneous coordinate updates, full-state Euclidean norm. | The two-tick eigenvalues are −1 and −1/16. The initial state excites the −1 mode. The nonzero limiting sequence flips sign every two ticks and repeats every four. |
| [d003](q3/items/d003.md) | [statespace.functional_recovery](generators/statespace/functional_recovery.py) | A7/B1/C3/D2 | minimum-derivative-functional-recovery | A continuous-time system with zero input and arbitrary real initial state satisfies $\dot x_1=x_2$, $\dot x_2=x_3$, $\dot x_3=x_4$, $\dot x_4=0$. Its only measurement is $y=x_2+2x_3$. At time zero you know $y(0)$ and its exact right derivatives through order $m$. What is the smallest nonnegative $m$ that uniquely determines $x_2(0)$ for every initial state? Give the integer, or give $-1$ if impossible. | $2$ | Autonomous equations, arbitrary real initial state, only y measured, exact right derivatives at t=0. | For this sensor x₂=y−2y′+4y″. With only y and y′, states differing by (0,4,−2,1) have identical data and different x₂. |
| [d004](q3/items/d004.md) | [frequency.sensitivity_winding](generators/frequency/sensitivity_winding.py) | A6/B1/C3/D1 | sensitivity-winding-around-one | A discrete-time unity negative feedback loop has $L(z)=4(z-1/2)/(z-2)^2$ and sensitivity $S(z)=1/(1+L(z))$. Traverse $z=e^{j\theta}$ once counterclockwise as $\theta$ increases from zero to $2\pi$. What is the signed winding number of the curve $S(z)$ about the point $+1$ in the complex plane? Count counterclockwise turns positively. Give one integer. | $1$ | Discrete-time unity negative feedback, S=1/(1+L), one counterclockwise traversal, count about +1. | The shifted curve S−1=−4(z−1/2)/(z²+2) encloses the target with signed count 1: one zero and no poles inside the unit circle. |
| [d005](q3/items/d005.md) | [stability.bounded_subspace](generators/stability/bounded_subspace.py) | A4/B1/C3/D3 | bounded-initial-data-dimension | Let $D=d/dt$. A scalar continuous-time system with zero input obeys $(D^{7} + 3 D^{6} + 2 D^{5} + 2 D^{4} + D^{3} - 5 D^{2} - 4)y=0$. At $t=0$, the real initial data consist of $y$ and its first six derivatives. What is the dimension of the linear subspace of these data for which $y(t)$ stays bounded on $t\geq0$? Bounded oscillations count even if they never decay. Give one integer. | $4$ | Zero input, D=d/dt, seven independent real initial data, boundedness for all t≥0 including persistent oscillations. | The characteristic polynomial factors as (s+2)²(s²+1)²(s−1). Both stable modes and the ordinary sine/cosine pair are bounded. The two growing oscillatory modes and the positive exponential are excluded. |

## Supervisor review flags

All four Q3 candidates have discrete integer answers. Their computed answers are verified, but their ability to elicit a wrong Sol-class answer is unmeasured. Q3 d003 may be the easiest for the baseline because two differentiations reconstruct the target directly. All four currently classify as B1, so later Q3 batches need other task types for diversity.

Q2 d006 is labeled C3 because it requires identifying the applicable root-locus branch after finding stationary points. A reviewer could reasonably classify it as C2. That change would leave four C3 questions and keep all six local rules passing.

## Q2 diversity output

Local labels, including pending drafts. Run the official course check separately after supervisor review.

```text
Axis A: A2=2, A8=2, A9=2, A1=1, A3=1, A4=1, A5=1, A6=1, A7=1
Axis B: B1=4, B5=3, B3=2, B4=2, B2=1
Axis C: C2=5, C3=5, C1=2
Axis D: D1=4, D2=3, D3=3, D4=2
A1 x B1 x C2 x D3: 1
A2 x B2 x C2 x D2: 1
A3 x B1 x C1 x D4: 1
A4 x B4 x C3 x D1: 1
A5 x B1 x C3 x D1: 1
A6 x B1 x C2 x D1: 1
A7 x B3 x C3 x D2: 1
A8 x B5 x C2 x D3: 1
A9 x B5 x C3 x D3: 1
A2 x B3 x C1 x D4: 1
A9 x B4 x C3 x D2: 1
A8 x B5 x C2 x D1: 1
R1 PASS - 9 Axis A labels
R2 PASS - top A share 17%
R3 PASS - top B share 33%
R4 PASS - top C share 42%, C3 42%
R5 PASS - 4 Axis D labels
R6 PASS - 0/12 in near-duplicate clusters, largest 0
Wrote build/q2_diversity_input.md (official prompt + 12 questions).
```

## Validation

Both section validators passed all 18 scripts, including the two rejected samples. Q1 validation checked 147 problem files and 147 answer files with zero errors and zero warnings. Pytest passed 196 tests with 36 dependency deprecation warnings. Ruff passed.
