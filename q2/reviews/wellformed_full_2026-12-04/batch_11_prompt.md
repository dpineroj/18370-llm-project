You are auditing questions written for an undergraduate control-systems course project. Each question below is malformed in at least one way under these criteria; find the defect:
(a) it is control-systems content from such a course;
(b) it is completely self-contained, with every parameter, transfer function and convention given;
(c) it has exactly one mathematically correct answer up to stated rounding (no competing readings);
(d) it states clearly what is asked and in what form;
(e) it is answerable purely in text, with no figure, image, link or file.
Each question is followed by the answer that was graded correct. Also say if that answer is wrong.

Reply with exactly one line per question, in order, in this form:
<ID>: NONE
or
<ID>: <criterion letter(s) or WRONG-ANSWER> - <the concrete defect in one sentence>
If after checking you find no real defect, write NONE; do not invent one. No other text.

=== Q2-401 ===
QUESTION:
The system $G(s)=\dfrac{6(s+0.5)}{0.5(s+1)(s+6)}$ has unit DC gain. Starting from zero initial conditions it receives a unit step. Does its output ever exceed the final value 1? Answer true or false.

GRADED ANSWER:
**True.**

The step response is Y(s) = 12(s+0.5) / [s(s+1)(s+6)]. Partial fractions give

y(t) = 1 + 1.2e^(−t) − 2.2e^(−6t).

The output exceeds 1 whenever 1.2e^(−t) > 2.2e^(−6t). This is equivalent to e^(5t) > 1.833, or t > ≈0.12 s. For all later times y(t) > 1, so there is overshoot. The zero at −0.5 is slower than the pole at −6, so it causes this overshoot.

The peak is at t ≈ 0.6 s, where y ≈ 1.65 (the maximum is where 1.2e^(−t) = 13.2e^(−6t), i.e. e^(5t) = 11, so t ≈ 0.48 s and y ≈ 1.74 − 0.0 ... roughly 1.7). The exact peak value does not matter for the answer, because the output clearly goes above 1.

=== Q2-402 ===
QUESTION:
Claim: every real polynomial of degree 4 whose coefficients are all strictly positive has all of its roots with negative real part. Is the claim true or false? Answer true or false.

GRADED ANSWER:
**False.** Positive coefficients are necessary for stability but not sufficient once the degree is 4 or higher (for degree ≤ 2 they suffice, and for degree 3 you also need a₂a₁ > a₃a₀).

Counterexample: take (x² − εx + 1)(x² + 3x + 1)... let's check it concretely with ε = 0.1:

(x² − 0.1x + 1)(x² + 3x + 1) = x⁴ + 3x³ + x² − 0.1x³ − 0.3x² − 0.1x + x² + 3x + 1
= x⁴ + 2.9x³ + 1.7x² + 2.9x + 1.

All coefficients are strictly positive, but the factor x² − 0.1x + 1 has roots 0.05 ± i·√(0.9975), with real part +0.05 > 0.

So the claim is false.

=== Q2-403 ===
QUESTION:
For $L(s)=\dfrac{K(s+20)}{s(s+1)}$ with $K>0$, write the phase $\angle L(j\omega)$ in radians for $\omega>0$ as an exact expression in $\omega$ using arctangents, choosing the continuous branch whose value tends to $-\pi/2$ as $\omega\to 0^{+}$.

GRADED ANSWER:
Phase of L(jω) with K>0:

- Numerator jω+20 contributes arctan(ω/20).
- Pole at s=0 contributes −π/2.
- Pole at s=−1 contributes −arctan(ω).

**∠L(jω) = −π/2 + arctan(ω/20) − arctan(ω)**

This is continuous for ω>0 and tends to −π/2 as ω→0⁺ (and to −π as ω→∞). Since arctan(ω/20) < arctan(ω), the phase stays between −π and −π/2.

=== Q2-404 ===
QUESTION:
For $L(s)=\dfrac{13}{s+1}$, the set of frequencies $\omega>0$ with $|L(j\omega)|>1$ is an interval $(0,\omega_{c})$. Find $\omega_{c}$ in rad/s exactly.

GRADED ANSWER:
|L(jω)| = 13/√(ω²+1) > 1 ⇔ ω²+1 < 169 ⇔ ω² < 168.

**ω_c = √168 = 2√42 ≈ 12.96 rad/s**

=== Q2-405 ===
QUESTION:
The signal $x(t)=e^{-1t}$ for $t\geq 0$ is sampled every $T$ seconds, giving $x[k]=x(kT)$. Using the one-sided transform $X(z)=\sum_{k=0}^{\infty}x[k]z^{-k}$, find $X(z)$ as a closed-form expression in $z$ and $T$.

GRADED ANSWER:
Sampling gives x[k] = e^{-kT} = (e^{-T})^k for k ≥ 0.

The one-sided transform is a geometric series:

X(z) = Σ_{k=0}^{∞} (e^{-T} z^{-1})^k

This converges when |e^{-T} z^{-1}| < 1, i.e. |z| > e^{-T}, and then

**X(z) = 1 / (1 − e^{-T} z^{-1}) = z / (z − e^{-T}),  for |z| > e^{-T}**

=== Q2-406 ===
QUESTION:
A sensor signal contains a pure sinusoid of 15 Hz. It is sampled ideally at 2000 samples per second. Will the sampled sequence show the sinusoid at its true frequency, rather than at a different (aliased) apparent frequency? Answer true or false.

GRADED ANSWER:
**True.**

The sampling rate is 2000 Hz, so the Nyquist frequency is 1000 Hz. The 15 Hz sinusoid is far below that, which satisfies the sampling theorem (fs > 2·f = 30 Hz). The sampled sequence therefore shows the sinusoid at its true frequency (digital frequency 15/2000 = 0.0075 cycles/sample), with no aliasing.

=== Q2-407 ===
QUESTION:
For the loop $L(s)=\dfrac{K(s+4)}{s(s+5)(s+8)}$ with $K>0$, claim: exactly 2 branches go to infinity along straight-line asymptotes as $K\to\infty$. Is the claim true or false? Answer true or false.

GRADED ANSWER:
**True.**

The loop has 3 poles (0, −5, −8) and 1 zero (−4), so n − m = 2 branches go to infinity. Two branches end at infinity along asymptotes, and one branch ends at the finite zero at s = −4.

The asymptotes are straight lines at angles ±90°, centered at σ = (0 − 5 − 8 − (−4))/2 = −4.5.

=== Q2-408 ===
QUESTION:
Classify $C(s)=\dfrac{1(s+0.1)}{s+10}$ as a lead compensator or a lag compensator, meaning whether its phase $\angle C(j\omega)$ is positive or negative for every $\omega>0$. Answer with exactly one of: lead, lag.

GRADED ANSWER:
Phase = arctan(ω/0.1) − arctan(ω/10). The zero is at 0.1 and the pole at 10, so the zero comes first and the phase is positive for every ω > 0.

**lead**

=== Q2-409 ===
QUESTION:
The continuous controller $C(s)=\dfrac{2}{s+1}$ is discretized with the backward-Euler substitution $s=\dfrac{z-1}{Tz}$, where $T>0$ is the sampling period. Give the resulting $C(z)$ as a single simplified rational expression in $z$ and $T$.

GRADED ANSWER:
Substitute s = (z−1)/(Tz) into C(s) = 2/(s+1):

C(z) = 2 / ((z−1)/(Tz) + 1)

Put the denominator over the common factor Tz:

(z−1)/(Tz) + 1 = (z − 1 + Tz)/(Tz)

So

C(z) = 2Tz / (z − 1 + Tz) = 2Tz / ((1+T)z − 1)

**C(z) = 2Tz / ((1+T)z − 1)**

=== Q2-410 ===
QUESTION:
Claim: discretizing any stable continuous-time rational transfer function (all poles with negative real part) with the forward-Euler substitution $s=\dfrac{z-1}{T}$ gives a stable discrete-time transfer function (all poles strictly inside the unit circle) for every sampling period $T>0$. Is the claim true or false? Answer true or false.

GRADED ANSWER:
**False.**

Forward Euler maps s = (z−1)/T, so z = 1 + sT. A continuous pole p maps to the discrete pole z = 1 + pT. Stability requires |1 + pT| < 1, meaning p must lie inside the disk of radius 1/T centered at −1/T. A stable pole with Re(p) < 0 can still fall outside this disk, especially when T is large.

Counterexample: H(s) = 1/(s+10), with pole p = −10. For T = 0.3, z = 1 − 3 = −2, and |−2| > 1, so the discrete system is unstable. (Even for the simple pole p = −1, T = 3 gives z = −2.)

So stability is preserved only if T is small enough, specifically for real poles T < 2/|p|, and in general T < −2Re(p)/|p|².

=== Q2-411 ===
QUESTION:
Is the equilibrium $x=0$ of the scalar system $\dot x=-x^{3}$ asymptotically stable? Answer true or false.

GRADED ANSWER:
**True.** Take V(x) = x²/2, which is positive definite. Then V̇ = x·ẋ = −x⁴, which is negative definite for x ≠ 0. By Lyapunov's theorem, x = 0 is asymptotically stable (indeed globally). The linearization is degenerate, since the derivative of −x³ at 0 is zero, but the cubic term still drives the state to the origin. The convergence is only algebraic, not exponential: x(t) = x₀/√(1 + 2x₀²t).

=== Q2-412 ===
QUESTION:
Claim: if $G_{1}(s)$ and $G_{2}(s)$ are proper rational transfer functions that are both BIBO stable, then the series connection $G_{1}(s)G_{2}(s)$ is also BIBO stable. Is the claim true or false? Answer true or false.

GRADED ANSWER:
**True**

For a proper rational transfer function, BIBO stability is equivalent to all poles lying in the open left half-plane, which is equivalent to the impulse response being absolutely integrable. The product G₁(s)G₂(s) corresponds to the convolution of the impulse responses, and ‖g₁ * g₂‖₁ ≤ ‖g₁‖₁‖g₂‖₁ < ∞. In the pole picture, the poles of the product are a subset of the union of the poles of G₁ and G₂ (cancellations can only remove poles), so all remain in the open left half-plane. The product is also proper, so it is BIBO stable.

=== Q2-413 ===
QUESTION:
The plant $P(s)=\dfrac{2}{(s+1)(s+3)}$ is controlled by a proportional gain $K$ in unity negative feedback. Find the gain $K>0$ for which the steady-state error $r-y$ to a unit step reference is exactly 0.04. Give $K$ exactly.

GRADED ANSWER:
DC gain of the plant: P(0) = 2/(1·3) = 2/3.

Loop gain at DC: K·P(0) = 2K/3.

Steady-state error to a unit step: e_ss = 1/(1 + 2K/3) = 3/(3 + 2K).

Setting this equal to 0.04 = 1/25:

3/(3 + 2K) = 1/25 → 3 + 2K = 75 → 2K = 72 → K = 36.

Stability check: the closed-loop characteristic polynomial is s² + 4s + 3 + 2K = s² + 4s + 75, which has all positive coefficients, so it is stable and the steady-state error is valid.

**K = 36**

=== Q2-414 ===
QUESTION:
A rotor with moment of inertia $J$ is connected to ground by a torsional spring of stiffness $k$ and a rotary viscous damper $b$, and is driven by an applied torque $\tau$. With zero initial conditions, find $\Theta(s)/T(s)$, where $\theta$ is the rotor angle and $T(s)$ the transform of $\tau$, as a simplified expression in $s$, $J$, $b$, $k$.

GRADED ANSWER:
Applying Newton's second law for rotation to the rotor:

$$
J\ddot\theta + b\dot\theta + k\theta = \tau
$$

Taking the Laplace transform with zero initial conditions:

$$
(Js^2 + bs + k)\,\Theta(s) = T(s)
$$

$$
\boxed{\frac{\Theta(s)}{T(s)} = \frac{1}{Js^2 + bs + k}}
$$

Equivalently, $\dfrac{1/J}{s^2 + (b/J)s + k/J}$, with natural frequency $\omega_n=\sqrt{k/J}$ and damping ratio $\zeta = \dfrac{b}{2\sqrt{kJ}}$.

=== Q2-415 ===
QUESTION:
Consider $\dot x=f(x)$ with $f$ continuously differentiable and an equilibrium $x^{*}$ with $f(x^{*})=0$. Claim: if every eigenvalue of the Jacobian at the equilibrium has negative real part, the equilibrium is locally asymptotically stable. Is the claim true or false? Answer true or false.

GRADED ANSWER:
**True.** This is Lyapunov's indirect (linearization) method. If f is continuously differentiable and every eigenvalue of the Jacobian at x* has negative real part, then the linearization is exponentially stable. A quadratic Lyapunov function V = xᵀPx, with P solving the Lyapunov equation AᵀP + PA = −Q, then shows that x* is locally (indeed exponentially) asymptotically stable for the nonlinear system.

=== Q2-416 ===
QUESTION:
For $G(s)=\dfrac{100(s+1)(s+20)}{s(s+8)(s^{2}+0.2s+1)}$, how many corner (break) frequencies appear in its asymptotic Bode magnitude plot, counting each distinct break frequency once? Give a single integer.

GRADED ANSWER:
Break frequencies: the zero at s = -1 gives ω = 1 rad/s, the zero at s = -20 gives ω = 20 rad/s, the pole at s = -8 gives ω = 8 rad/s, and the complex pole pair (ωn² = 1) gives ω = 1 rad/s. The pole at the origin is not a break frequency.

The zero at ω = 1 and the complex pole pair at ω = 1 coincide, so they count once. The distinct break frequencies are 1, 8, and 20 rad/s.

**3**

=== Q2-417 ===
QUESTION:
Classify the system $\ddot y+4\dot y+1y=1u$ (input $u$, output $y$) as linear time-invariant, linear time-varying, or nonlinear. Answer with exactly one of: linear time-invariant, linear time-varying, nonlinear.

GRADED ANSWER:
linear time-invariant

=== Q2-418 ===
QUESTION:
Classify the system $G(s)=\dfrac{2}{s(s^{2}+4)}$ as asymptotically stable, marginally stable, or unstable, judged by its poles and their multiplicities. Answer with exactly one of: asymptotically stable, marginally stable, unstable.

GRADED ANSWER:
**marginally stable**

The poles are at s = 0 and s = ±2j. All three lie on the imaginary axis and each is simple (multiplicity 1), and there are no poles in the right half-plane. The system is therefore marginally stable.

=== Q2-419 ===
QUESTION:
Is the unit step response of $G(s)=\dfrac{4}{s^{2}+2s+4}$ underdamped, critically damped, or overdamped? Answer with exactly one of: underdamped, critically damped, overdamped.

GRADED ANSWER:
**underdamped**

For G(s) = 4/(s² + 2s + 4), ωₙ² = 4, so ωₙ = 2, and 2ζωₙ = 2, so ζ = 0.5. Since 0 < ζ < 1, the poles are complex conjugates (s = −1 ± j√3), and the step response is underdamped.

=== Q2-420 ===
QUESTION:
Claim: for every real $2\times2$ matrix $A$ with $\operatorname{tr}A<0$ and $\det A>0$, both eigenvalues of $A$ have negative real part. Is the claim true or false? Answer true or false.

GRADED ANSWER:
**True.**

The eigenvalues λ₁, λ₂ are roots of λ² − (tr A)λ + det A = 0, so λ₁ + λ₂ = tr A < 0 and λ₁λ₂ = det A > 0.

- **Complex eigenvalues:** they are a conjugate pair a ± bi with b ≠ 0, so the sum is 2a < 0, which gives a < 0. Both have negative real part.
- **Real eigenvalues:** the product is positive, so they have the same sign and are nonzero. Their sum is negative, so both are negative.

In either case, both eigenvalues have negative real part.

**True**

=== Q2-421 ===
QUESTION:
Is the state matrix of the system $\dot x_{1}=-3x_{1}+x_{2}$, $\dot x_{2}=-3x_{2}$ diagonalizable by a similarity transformation (that is, does it have two linearly independent eigenvectors)? Answer true or false.

GRADED ANSWER:
**False**

The state matrix is A = [[-3, 1], [0, -3]]. It has a repeated eigenvalue λ = -3 (algebraic multiplicity 2). Then A − λI = [[0, 1], [0, 0]], which has rank 1, so its null space is one-dimensional. That gives only one linearly independent eigenvector, (1, 0)ᵀ. A is a single Jordan block and is not diagonalizable.

=== Q2-422 ===
QUESTION:
A PID controller is $C(s)=k_{p}+k_{i}/s+k_{d}s$ with nonnegative gains. Claim: with $k_{i}>0$, the integral term makes $|C(j\omega)|$ grow without bound as $\omega\to\infty$. Is the claim true or false? Answer true or false.

GRADED ANSWER:
**False.**

At high frequency, C(jω) = k_p + j(k_d ω − k_i/ω). The integral term contributes −j·k_i/ω, whose magnitude goes to 0 as ω → ∞. It dominates at low frequency, not high frequency.

|C(jω)| grows without bound as ω → ∞ only if k_d > 0, because of the derivative term. With k_d = 0, |C(jω)| tends to k_p. So the integral term is not the cause of the growth, and the claim is false.

=== Q2-423 ===
QUESTION:
The plant $P(s)=\dfrac{K}{s}$ is driven through a zero-order hold, and its output is sampled every $T$ seconds by a sampler synchronized with the hold. Give the pulse transfer function $P(z)$ from the hold input sequence to the sampled output as a simplified expression in $z$, $K$ and $T$.

GRADED ANSWER:
$$
P(z)=(1-z^{-1})\,\mathcal{Z}\left\{\frac{K}{s^2}\right\}=\frac{z-1}{z}\cdot\frac{KTz}{(z-1)^2}
$$

$$
\boxed{P(z)=\frac{KT}{z-1}}
$$

The ZOH followed by the integrator gives a discrete integrator (a delay-and-accumulate): the output satisfies $y[k+1]=y[k]+KT\,u[k]$.

=== Q2-424 ===
QUESTION:
Classify the equilibrium at the origin of $\dot x_{1}=x_{1}+2x_{2}$, $\dot x_{2}=3x_{1}+2x_{2}$ as a stable node, unstable node, saddle, stable focus, unstable focus, or center. Answer with exactly one of: stable node, unstable node, saddle, stable focus, unstable focus, center.

GRADED ANSWER:
Matrix A = [[1,2],[3,2]]. Its determinant is 1·2 − 2·3 = −4, which is negative, so the eigenvalues are real with opposite signs. (Trace 3: λ² − 3λ − 4 = 0 → λ = 4, −1.)

**saddle**

=== Q2-425 ===
QUESTION:
The plant $P(s)=\dfrac{2}{(s-3)(s+2)}$ is controlled by $C(s)=\dfrac{2(s-3)}{s+3}$ in unity negative feedback; the controller zero exactly cancels the plant pole at $s=3$, and $PC/(1+PC)$ has all its poles in the open left half-plane. Claim: this feedback loop is internally stable. Is the claim true or false? Answer true or false.

GRADED ANSWER:
**False.**

The unstable pole at s = 3 is cancelled by the controller zero, so the complementary sensitivity PC/(1+PC) looks stable, but internal stability requires all four closed-loop transfer functions to be stable.

PC = 4/((s+2)(s+3)) after cancellation, so the characteristic polynomial from the reduced loop is (s+2)(s+3)+4 = s²+5s+10, which is stable. However, the cancelled mode at s = 3 remains in the loop.

Check the transfer function from a disturbance at the plant input to the output: P/(1+PC). With P = 2/((s−3)(s+2)) and C = 2(s−3)/(s+3):

1+PC = 1 + 4/((s+2)(s+3)) = (s²+5s+10)/((s+2)(s+3))

P/(1+PC) = 2(s+3) / ((s−3)(s²+5s+10))

This has a pole at s = 3 in the right half-plane, so the loop is not internally stable.

**False**

=== Q2-426 ===
QUESTION:
A state-space model $\dot x=Ax+Bu$, $y=Cx+Du$ is rewritten in new coordinates $z=Tx$ with an invertible matrix $T$. Claim: under this change of coordinates, the eigenvalues of the state matrix change. Is the claim true or false? Answer true or false.

GRADED ANSWER:
**False.**

Under z = Tx, the new state matrix is Ã = TAT⁻¹, which is similar to A. Similar matrices have the same characteristic polynomial, det(λI − TAT⁻¹) = det(T(λI − A)T⁻¹) = det(λI − A), so the eigenvalues are unchanged. Only the eigenvectors change, transforming as v → Tv.

=== Q2-427 ===
QUESTION:
For $\dot x=-3x+u$ with initial condition $x(0)=1$, let $x_{1}(t)$ be the response to an input $u_{1}(t)$ and $x_{2}(t)$ the response to $u_{2}(t)$, both from this same initial condition. Claim: for every pair of inputs, the response to $u_{1}+u_{2}$ (again from the same initial condition) is $x_{1}(t)+x_{2}(t)$. Is the claim true or false? Answer true or false.

GRADED ANSWER:
**False.**

The solution is x(t) = e^{-3t}·x(0) + ∫₀ᵗ e^{-3(t-s)} u(s) ds. With x(0) = 1, the free response e^{-3t} is nonzero.

- x₁(t) = e^{-3t} + ∫₀ᵗ e^{-3(t-s)} u₁(s) ds
- x₂(t) = e^{-3t} + ∫₀ᵗ e^{-3(t-s)} u₂(s) ds
- Response to u₁+u₂: e^{-3t} + ∫₀ᵗ e^{-3(t-s)} (u₁+u₂)(s) ds

The sum x₁ + x₂ contains the free response twice (2e^{-3t}), while the response to u₁+u₂ contains it once. They differ by e^{-3t}, which is never zero. Superposition fails because the initial condition is nonzero. The claim would hold only for x(0) = 0.

=== Q2-428 ===
QUESTION:
Does the Nyquist plot of $L(j\omega)$ for $L(s)=\dfrac{10}{s(s+1)}$ cross the negative real axis at some finite frequency $\omega>0$? Answer true or false.

GRADED ANSWER:
**False.**

L(jω) = 10 / (jω(1 + jω)) = 10 / (−ω² + jω).

Multiplying by the conjugate of the denominator:

L(jω) = 10(−ω² − jω) / (ω⁴ + ω²) = −10/(ω²+1) − j·10/(ω(ω²+1)).

The imaginary part is −10/(ω(ω²+1)), which is nonzero for every finite ω > 0. So the plot never meets the real axis at a finite frequency.

This matches the phase: it is −90° − arctan(ω), which approaches −180° only as ω → ∞ and never reaches it. The magnitude goes to 0 at that point, so the curve approaches the origin tangent to the negative imaginary axis direction at low frequency (with real part → −10 asymptotically) and approaches the origin from the direction of the negative real axis at high frequency, without crossing it.

=== Q2-429 ===
QUESTION:
Two stable systems have dominant closed-loop poles at (A) $s=-4$ and (B) $s=-0.5\pm 5j$. Using the standard 2% settling-time estimate $4/\sigma$, where $\sigma$ is the distance of the dominant poles from the imaginary axis, which system settles faster? Answer with exactly one of: A, B.

GRADED ANSWER:
**A**

System A has σ = 4, so Ts ≈ 4/4 = 1 s. System B has σ = 0.5, so Ts ≈ 4/0.5 = 8 s. A settles faster.

=== Q2-430 ===
QUESTION:
An ideal relay outputs $+h$ when its input is positive and $-h$ when its input is negative. Give its describing function $N(E)$ for the sinusoidal input $E\sin\omega t$ as an expression in $h$ and $E$.

GRADED ANSWER:
**Describing function of an ideal relay**

For input e(t) = E sin ωt, the output is a square wave of amplitude h:

- y(t) = +h for 0 < ωt < π
- y(t) = −h for π < ωt < 2π

The output is odd and has half-wave symmetry, so there is no DC term and no a₁ component. Only b₁ matters:

b₁ = (1/π) ∫₀^{2π} y(t) sin ωt d(ωt) = (2/π) ∫₀^π h sin θ dθ = (2/π)(h)(2) = 4h/π

The fundamental component is therefore (4h/π) sin ωt, and a₁ = 0, so the phase shift is zero.

The describing function is the ratio of the fundamental output amplitude to the input amplitude:

**N(E) = 4h / (πE)**

It is real, with no phase shift, and decreases as 1/E as the input amplitude grows.

=== Q2-431 ===
QUESTION:
The discrete-time system $y[k]=-y[k-1]+u[k]-u[k-2]$ is at rest before $k=0$ (all past inputs and outputs are zero). Is the map from the input sequence $u$ to the output sequence $y$ BIBO stable? Answer true or false.

GRADED ANSWER:
Transfer function: H(z) = (1 − z⁻²)/(1 + z⁻¹) = (1 − z⁻¹)(1 + z⁻¹)/(1 + z⁻¹) = 1 − z⁻¹.

The pole at z = −1 cancels with the zero at z = −1, so the system is equivalent to y[k] = u[k] − u[k−1], an FIR filter.

Since the system starts at rest, the output is given by the convolution of u with the impulse response h = {1, −1}. To verify, take the recursion with the zero initial conditions: y[k] + y[k−1] = u[k] − u[k−2]. Define w[k] = u[k] − u[k−1]. Then w[k] + w[k−1] = u[k] − u[k−2], so w satisfies the same recursion with the same zero initial conditions, and by uniqueness y = w.

The impulse response is absolutely summable (sum = 2), so the map is BIBO stable.

**True**

=== Q2-432 ===
QUESTION:
The two-state model $\dot x_{1}=-3x_{1}+u$, $\dot x_{2}=-x_{2}-u$, $y=x_{1}+x_{2}$ has scalar input $u$ and scalar output $y$. Is this realization minimal (both controllable and observable)? Answer true or false.

GRADED ANSWER:
A = diag(-3, -1), B = [1, -1]^T, C = [1, 1].

**Controllability:** [B, AB] = [[1, -3], [-1, 1]]. Its determinant is 1·1 − (−3)(−1) = 1 − 3 = −2 ≠ 0, so the pair is controllable.

**Observability:** [C; CA] = [[1, 1], [−3, −1]]. Its determinant is 1·(−1) − 1·(−3) = −1 + 3 = 2 ≠ 0, so the pair is observable.

Both tests pass, so the realization is minimal.

**True**

=== Q2-433 ===
QUESTION:
Is the origin of the discrete-time system $x_{1}[k+1]=-x_{2}[k]$, $x_{2}[k+1]=1.5x_{1}[k]-0.25x_{2}[k]$ asymptotically stable? Answer true or false.

GRADED ANSWER:
Matrix A = [[0, -1], [1.5, -0.25]].

Characteristic polynomial: λ² − trace·λ + det = λ² + 0.25λ + 1.5.

Det = 0·(−0.25) − (−1)(1.5) = 1.5, so the product of the eigenvalues has magnitude 1.5 > 1. Since |λ₁λ₂| = 1.5, at least one eigenvalue has magnitude > 1 (in fact the eigenvalues are complex with |λ|² = 1.5, so |λ| ≈ 1.22).

The system is not asymptotically stable.

**False**

=== Q2-434 ===
QUESTION:
Does the unit step response of the stable system $G(s)=\dfrac{1-s}{(s+1)(s+2)(s+3)}$ initially move in the direction opposite to its final value? Answer true or false.

GRADED ANSWER:
**True.**

G(s) has relative degree 2, so the step response satisfies y(0) = 0 and y′(0) = 0. For large s, G(s) ≈ −s/s³ = −1/s². The step response transform is then Y(s) = G(s)/s ≈ −1/s³, which gives y(t) ≈ −t²/2 for small t. The response therefore starts out negative.

The final value is G(0) = 1/6 > 0. The right-half-plane zero at s = 1 produces this undershoot, so the response initially moves opposite to its final value.

=== Q2-435 ===
QUESTION:
What is the system type of the unity-feedback loop with $L(s)=\dfrac{2s(s+1)}{s^{3}(s+3)}$? Answer with exactly one of: 0, 1, 2, 3.

GRADED ANSWER:
L(s) = 2s(s+1) / (s³(s+3)). Cancel the common factor s: 2(s+1) / (s²(s+3)), which leaves 2 poles at the origin.

The system type is the number of free integrators (poles at s=0) in the loop transfer function, so the type is 2.

**2**

=== Q2-436 ===
QUESTION:
Two blocks $G_{1}(s)=\dfrac{1}{s+a}$ and $G_{2}(s)=\dfrac{1}{s+b}$, with $a>0$, $b>0$ and $a\neq b$, are driven by the same input, and the overall output is the output of $G_{1}$ minus the output of $G_{2}$. Give the transfer function from the input to the overall output as a single simplified rational expression in $s$, $a$ and $b$.

GRADED ANSWER:
The overall transfer function is the difference of the two block transfer functions:

$$
G(s)=G_1(s)-G_2(s)=\frac{1}{s+a}-\frac{1}{s+b}=\frac{(s+b)-(s+a)}{(s+a)(s+b)}
$$

$$
\boxed{G(s)=\frac{b-a}{(s+a)(s+b)}}
$$

The numerator is a nonzero constant because $a\neq b$, so there is no pole-zero cancellation and the expression is fully simplified.

=== Q2-437 ===
QUESTION:
Claim: every continuous-time LTI system whose impulse response satisfies $h(t)\to0$ as $t\to\infty$ is BIBO stable. Is the claim true or false? Answer true or false.

GRADED ANSWER:
**False.**

BIBO stability of an LTI system requires that the impulse response be absolutely integrable: ∫|h(t)| dt < ∞. Having h(t) → 0 as t → ∞ is necessary for this but not sufficient, because h(t) can decay too slowly.

**Counterexample:** h(t) = 1/(1+t) for t ≥ 0.

- h(t) → 0 as t → ∞.
- ∫₀^∞ 1/(1+t) dt = lim ln(1+T) = ∞, so h is not absolutely integrable.

The bounded input x(t) = 1 (for t ≥ 0) gives output y(t) = ∫₀^t 1/(1+τ) dτ = ln(1+t), which grows without bound. So the system is not BIBO stable.

=== Q2-438 ===
QUESTION:
For the root locus of $L(s)=\dfrac{K}{(s+a)(s+b)}$ with $b>a>0$ and $K>0$, give the gain $K$ at the breakaway point on the real axis as an expression in $a$ and $b$.

GRADED ANSWER:
The closed-loop characteristic equation is 1 + L(s) = 0, so

K = −(s+a)(s+b).

The breakaway point is where dK/ds = 0:

dK/ds = −(2s + a + b) = 0, so s = −(a+b)/2.

This point lies between the poles at −b and −a, so it is on the root locus.

Substituting back:

K = −(s+a)(s+b) evaluated at s = −(a+b)/2

(s+a) = (a−b)/2 and (s+b) = (b−a)/2, so

K = −[(a−b)/2]·[(b−a)/2] = (b−a)²/4.

**K = (b − a)²/4**, at the breakaway point s = −(a+b)/2.

=== Q2-439 ===
QUESTION:
Claim: a linear system $\dot x=Ax$ can have at most one isolated equilibrium point, whereas a nonlinear system $\dot x=f(x)$ can have several (an isolated equilibrium is one with a neighborhood containing no other equilibrium). Is the claim true or false? Answer true or false.

GRADED ANSWER:
**True**

For a linear system, the equilibria are the solutions of Ax = 0, which is the null space of A. This is a subspace, so there are two cases:

- If A is nonsingular, the only equilibrium is x = 0, and it is isolated.
- If A is singular, the null space has dimension at least 1, so the equilibria form a continuum (a line, plane, etc.). Every equilibrium then has other equilibria arbitrarily close to it, so none is isolated.

So a linear system can never have more than one isolated equilibrium. A nonlinear system can have several. For example, ẋ = −x + x² has isolated equilibria at x = 0 and x = 1.

=== Q2-440 ===
QUESTION:
The system $G(s)=\dfrac{b}{(s+a)^{2}}$, with $a>0$ and $b>0$, has impulse response $g(t)$. Give the area $\int_{0}^{\infty}g(t)\,dt$ as an expression in $a$ and $b$.

GRADED ANSWER:
The impulse response is g(t) = b·t·e^(−at) for t ≥ 0, since G(s) = b/(s+a)².

The area under it is

∫₀^∞ b·t·e^(−at) dt = b/a².

This is also G(0), by the final value / DC gain property. Since a > 0 the system is stable, so the integral converges and G(0) = b/a² gives the same result.

**Area = b/a²**
