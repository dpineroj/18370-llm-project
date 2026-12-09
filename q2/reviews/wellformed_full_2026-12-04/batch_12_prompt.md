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

=== Q2-441 ===
QUESTION:
For the unity-feedback loop $L(s)=\dfrac{K(s+c)}{s^{2}(s+8)}$, find the set of real zero locations $c$ for which the closed loop is stable for every gain $K>0$. This set is an open interval; give it as the exact ordered pair (lower end, upper end).

GRADED ANSWER:
Characteristic polynomial: s²(s+8) + K(s+c) = s³ + 8s² + Ks + Kc.

Routh conditions for s³ + a2 s² + a1 s + a0 with a2 = 8, a1 = K, a0 = Kc:
- All coefficients positive: K > 0, so c > 0.
- a2·a1 > a0: 8K > Kc, so c < 8.

So for every K > 0, stability requires 0 < c < 8.

Check the boundaries: c = 0 gives a0 = 0, so there is a root at s = 0 (marginal, not stable). c = 8 gives a2·a1 = a0, so the roots are on the imaginary axis at s = ±j√K (marginal). Both are excluded, so the interval is open.

**(0, 8)**

=== Q2-442 ===
QUESTION:
A system obeys $\dddot y+a\ddot y+b\dot y=c\dot u+du$, with all initial conditions zero. Give its transfer function $Y(s)/U(s)$ as a simplified rational expression in $s$, $a$, $b$, $c$ and $d$.

GRADED ANSWER:
Taking the Laplace transform with all initial conditions zero:

$$
s^3Y + a s^2 Y + b sY = c sU + dU
$$

$$
(s^3 + a s^2 + b s)\,Y(s) = (c s + d)\,U(s)
$$

$$
\boxed{\frac{Y(s)}{U(s)} = \frac{c s + d}{s^3 + a s^2 + b s} = \frac{cs+d}{s\,(s^2 + a s + b)}}
$$

=== Q2-443 ===
QUESTION:
Consider a controllable single-input single-output system $\dot x=Ax+Bu$, $y=Cx$. Claim: the state feedback $u=-Kx+r$ can move the closed-loop poles but leaves the zeros of the transfer function from $r$ to $y$ unchanged. Is the claim true or false? Answer true or false.

GRADED ANSWER:
**True.**

With u = -Kx + r, the closed-loop transfer function from r to y is C(sI − A + BK)⁻¹B. State feedback does not change the numerator polynomial, so the zeros stay the same, apart from possible pole-zero cancellations. Only the denominator, the characteristic polynomial, changes, and with a controllable system it can be set to any desired polynomial.

In controllable canonical form the numerator is b(s) and is independent of K. Feedback changes only the denominator coefficients.

If a closed-loop pole is placed at a zero, that zero is cancelled in the transfer function, but the zero itself is not moved.

=== Q2-444 ===
QUESTION:
For the plant $\dot x_{1}=x_{2}$, $\dot x_{2}=-ax_{1}+u$ (with constant $a$) and measurement $y=x_{1}$, a full-order observer $\dot{\hat x}=A\hat x+Bu+L(y-C\hat x)$ uses the gain $L=(\ell_{1},\ell_{2})^{T}$. Give the characteristic polynomial $\det(sI-A+LC)$ of the estimation-error dynamics, expanded as a polynomial in $s$ with coefficients in $a$, $\ell_{1}$ and $\ell_{2}$.

GRADED ANSWER:
A = [[0, 1], [-a, 0]], C = [1, 0].

LC = [[ℓ₁, 0], [ℓ₂, 0]]

A − LC = [[−ℓ₁, 1], [−a − ℓ₂, 0]]

sI − A + LC = [[s + ℓ₁, −1], [a + ℓ₂, s]]

Determinant = (s + ℓ₁)s + (a + ℓ₂)

**det(sI − A + LC) = s² + ℓ₁ s + (a + ℓ₂)**

=== Q2-445 ===
QUESTION:
Consider the lead compensator $C(s)=\dfrac{s+z}{s+p}$ with $0<z<p$. Claim: inserting it in a loop raises the loop's high-frequency gain relative to its low-frequency gain, which tends to amplify sensor noise. Is the claim true or false? Answer true or false.

GRADED ANSWER:
**True**

For C(s) = (s+z)/(s+p) with 0 < z < p, the DC gain is z/p < 1 and the high-frequency gain approaches 1. The ratio of high-frequency to low-frequency gain is p/z > 1, and the compensator adds positive phase between z and p. Since the loop gain is boosted at high frequencies relative to low frequencies, sensor noise, which sits at high frequencies, is amplified more than it would be without the lead. This is the usual tradeoff of lead compensation.

=== Q2-446 ===
QUESTION:
Claim: the zero-order-hold discretization $G(z)$ of every minimum-phase continuous-time plant $G(s)$ is minimum phase (all zeros of $G(z)$ strictly inside the unit circle) for every sampling period $T>0$. Is the claim true or false? Answer true or false.

GRADED ANSWER:
**False.**

Sampling can introduce zeros that have no counterpart in the continuous-time plant, and these can lie outside the unit circle even when G(s) is minimum phase.

A standard counterexample is G(s) = 1/s³, which has no finite zeros and so is trivially minimum phase. Its ZOH discretization is

G(z) = T³ (z² + 4z + 1) / (6 (z−1)³).

The numerator z² + 4z + 1 has roots z = −2 ± √3, which are about −0.268 and −3.73. The root at −3.73 lies outside the unit circle, so G(z) is non-minimum phase for every T > 0.

More generally, when the relative degree of G(s) is 3 or more, sufficiently fast sampling produces unstable sampling zeros. Relative degree 2 and 1 give zeros that tend to −1 and to the unit-circle interior respectively for small T. Zeros can also leave the unit circle for particular values of T in other plants, for example for lightly damped plants at certain sampling periods.

=== Q2-447 ===
QUESTION:
For the root locus of $L(s)=\dfrac{K(s+5)}{s(s+4)}$ with $K>0$, how many distinct breakaway or break-in points lie on the real axis? Answer with exactly one of: 0, 1, 2.

GRADED ANSWER:
Poles at 0 and −4, zero at −5. The real-axis locus (K>0) lies where an odd number of poles and zeros are to the right: between −4 and 0, and to the left of −5.

Breakaway condition: d/ds [s(s+4)/(s+5)] = 0, which gives
(2s+4)(s+5) − (s²+4s) = 0
s² + 10s + 20 = 0
s = −5 ± √5, so s ≈ −2.76 and s ≈ −7.24.

Both lie on the locus: −2.76 is between −4 and 0 (breakaway), and −7.24 is left of −5 (break-in).

**2**

=== Q2-448 ===
QUESTION:
Claim: the transfer function $G(s)=Y(s)/U(s)$ of a linear time-invariant system determines its output for any input and any nonzero initial state. Is the claim true or false? Answer true or false.

GRADED ANSWER:
**False.** The transfer function describes only the zero-state response (the response with all initial conditions equal to zero). With a nonzero initial state, the output also includes a zero-input response that depends on the initial state. The transfer function does not capture this, and it can also hide unobservable or uncontrollable modes (pole-zero cancellations). So G(s) alone does not determine the output for an arbitrary nonzero initial state.

=== Q2-449 ===
QUESTION:
Does $G(s)=\dfrac{(s-1)(s-5)}{(s+1)(s+5)}$ satisfy $|G(j\omega)|=1$ for every real $\omega$ (that is, is it an all-pass transfer function)? Answer true or false.

GRADED ANSWER:
**True.**

At s = jω, the numerator is (jω − 1)(jω − 5) and the denominator is (jω + 1)(jω + 5).

Each factor pair has equal magnitude: |jω − a| = √(ω² + a²) = |jω + a| for a = 1 and a = 5.

So |G(jω)| = [√(ω²+1)·√(ω²+25)] / [√(ω²+1)·√(ω²+25)] = 1 for every real ω.

This is an all-pass function because its zeros (1 and 5) are the mirror images, across the imaginary axis, of its poles (−1 and −5). The phase varies with frequency, but the magnitude stays constant at 1.

=== Q2-450 ===
QUESTION:
For $Y(s)=\dfrac{2}{s(s^{2}-s+6)}$, does the final value theorem give the correct value of $\lim_{t\to\infty}y(t)$ (that is, does that limit exist and equal $\lim_{s\to0}sY(s)$)? Answer true or false.

GRADED ANSWER:
**False.**

The poles of Y(s) are at s = 0 and at the roots of s² − s + 6 = 0, which are s = (1 ± j√23)/2. These have positive real part (+1/2), so they lie in the right half-plane. The term they contribute to y(t) is an exponentially growing oscillation, e^{t/2}·cos(…), so y(t) does not converge and the limit does not exist.

The final value theorem requires that all poles of sY(s) lie in the open left half-plane (a single pole at the origin is permitted for Y(s)). That condition fails here. Evaluating the formula anyway gives lim_{s→0} sY(s) = 2/6 = 1/3, but this value is meaningless because y(t) diverges.

=== Q2-451 ===
QUESTION:
Classify the equilibrium $x=0$ of $\dot x_{1}=0$, $\dot x_{2}=0$ in the Lyapunov sense. Answer with exactly one of: asymptotically stable, stable but not asymptotically stable, unstable.

GRADED ANSWER:
stable but not asymptotically stable

=== Q2-452 ===
QUESTION:
The plant $P(s)=\dfrac{5}{s(s+1)}$ is in a unity negative-feedback loop. Which of the following is the simplest controller that gives zero steady-state error to a unit step reference, assuming its gains are chosen so that the loop is stable? Answer with exactly one of: P, PD, PI.

GRADED ANSWER:
**P**

The plant already has an integrator (type 1), so a unit step reference gives zero steady-state error with just proportional control, as long as the gain keeps the loop stable.

=== Q2-453 ===
QUESTION:
Find the sequence $x[k]$, $k\geq0$, whose z-transform is $X(z)=\dfrac{z}{(z-1)(z-0.5)}$. Give $x[k]$ as a closed-form expression in $k$.

GRADED ANSWER:
Partial fractions on X(z)/z:

X(z)/z = 1/((z−1)(z−0.5)) = A/(z−1) + B/(z−0.5)

- A = 1/(1−0.5) = 2
- B = 1/(0.5−1) = −2

So X(z) = 2z/(z−1) − 2z/(z−0.5).

Inverting each term (causal sequences):

**x[k] = 2 − 2(0.5)^k = 2[1 − (0.5)^k], k ≥ 0**

Check: x[0] = 0, x[1] = 1, x[2] = 1.5. Expanding X(z) = z⁻¹/((1−z⁻¹)(1−0.5z⁻¹)) = z⁻¹(1 + 1.5z⁻¹ + …) gives coefficients 0, 1, 1.5, which match.

=== Q2-454 ===
QUESTION:
Two identical RC sections (each a series resistor $R$ followed by a capacitor $C$ to ground) are cascaded with no buffer between them, so each section loads the one before it. The output is the voltage across the second capacitor, with no external load. Give $V_{o}(s)/V_{i}(s)$ as a simplified rational expression in $s$, $R$ and $C$.

GRADED ANSWER:
Let the node between the sections have voltage V₁, and let Z = 1/(sC).

**Second section (no load):**
V_o = V₁ · 1/(1 + sRC)

**Node equation at V₁:**
(V_i − V₁)/R = V₁·sC + (V₁ − V_o)/R

Since V₁ = V_o(1 + sRC), the node equation becomes

V_i/R = V₁(2/R + sC) − V_o/R

Multiplying by R:

V_i = V₁(2 + sRC) − V_o

Substituting V₁ = V_o(1 + sRC):

V_i = V_o[(1 + sRC)(2 + sRC) − 1]
  = V_o[2 + 3sRC + (sRC)² − 1]
  = V_o[1 + 3sRC + s²R²C²]

**Result:**

$$
\frac{V_o(s)}{V_i(s)}=\frac{1}{s^{2}R^{2}C^{2}+3sRC+1}
$$

This differs from the product of two separate first-order sections, 1/(1 + sRC)², because the second section loads the first. The loading adds the extra −sRC term in the middle coefficient (3 instead of 2).

=== Q2-455 ===
QUESTION:
The stable system $G(s)=\dfrac{s^{2}+1}{(s+1)(s+2)(s+3)}$ is driven by $u(t)=\sin 1t$. Is its steady-state output identically zero? Answer true or false.

GRADED ANSWER:
**True.**

G(s) has zeros at s = ±j, so G(j1) = ((j)² + 1)/((j+1)(j+2)(j+3)) = (−1 + 1)/(…) = 0. The denominator is nonzero at s = j, so the gain at ω = 1 rad/s is exactly zero.

Because the system is stable, the transient dies out, and the steady-state response to sin(t) is |G(j1)| sin(t + ∠G(j1)) = 0. The steady-state output is identically zero.

=== Q2-456 ===
QUESTION:
A PI controller is written in parallel form $C(s)=k_{p}+\dfrac{k_{i}}{s}$ and, equivalently, in ideal form $C(s)=K\left(1+\dfrac{1}{T_{i}s}\right)$, with all gains positive. Give $T_{i}$ as an expression in $k_{p}$ and $k_{i}$.

GRADED ANSWER:
Matching the two forms:

$$
k_p + \frac{k_i}{s} = K + \frac{K}{T_i s}
$$

So $K = k_p$ and $k_i = \dfrac{K}{T_i}$, which gives

$$
T_i = \frac{k_p}{k_i}
$$

=== Q2-457 ===
QUESTION:
Can the discrete-time transfer function $H(z)=\dfrac{z^{2}-z}{z-0.3}$ be implemented by a causal system, one whose output at step $k$ depends only on inputs up to step $k$? Answer true or false.

GRADED ANSWER:
**False.**

H(z) = (z² − z)/(z − 0.3) has a numerator of degree 2 and a denominator of degree 1, so it is improper: the numerator degree exceeds the denominator degree by one.

Dividing out gives H(z) = z + 0.7 + 0.21/(z − 0.3). The term z is a unit advance, which means y[k] = x[k+1] + …, so the output at step k depends on the input at step k+1. That is non-causal.

For a causal system, the ROC must extend outward from the outermost pole, and H(z) must stay finite as z → ∞. Here H(z) grows like z as z → ∞, so no causal implementation exists.

=== Q2-458 ===
QUESTION:
A unity negative-feedback loop with $L(s)=\dfrac{10(s+2)}{s^{2}(s+5)}$ is driven by the unit step $r(t)=1$, for $t\geq0$. Is the steady-state tracking error zero, finite and nonzero, or unbounded? Answer with exactly one of: zero, finite nonzero, unbounded.

GRADED ANSWER:
**zero**

The loop is type 2 because $L(s)$ has a double pole at the origin, so the position error constant is infinite and the step error would be zero if the closed loop is stable.

The characteristic equation is $s^2(s+5)+10(s+2)=s^3+5s^2+10s+20=0$. The Routh array is:

| Row | Entries |
|---|---|
| $s^3$ | 1, 10 |
| $s^2$ | 5, 20 |
| $s^1$ | $(5\cdot10-20)/5=6$ |
| $s^0$ | 20 |

The first column (1, 5, 6, 20) has no sign changes, so the closed loop is stable. The final value theorem therefore applies, and $e_{ss}=\lim_{s\to0}\dfrac{1}{1+L(s)}=0$.

**zero**

=== Q2-459 ===
QUESTION:
The system $\dot x_{1}=-3x_{1}+x_{2}+2u$, $\dot x_{2}=x_{2}$, $y=x_{1}$ starts at rest. Is the map from the input $u$ to the output $y$ BIBO stable? Answer true or false.

GRADED ANSWER:
**True.**

The state x₂ obeys ẋ₂ = x₂ and is not driven by u, so with the system starting at rest, x₂(0) = 0 and x₂(t) = 0 for all t. The unstable mode is therefore never excited.

With x₂ = 0, the first state reduces to ẋ₁ = −3x₁ + 2u, so the input-output map is y = x₁ with transfer function G(s) = 2/(s+3). Its pole at s = −3 is in the left half-plane, so the impulse response 2e^(−3t) is absolutely integrable and the map is BIBO stable.

The unstable mode at s = 1 is uncontrollable. It cancels out of the transfer function, so the system is BIBO stable even though it is not internally (asymptotically) stable.

**True**

=== Q2-460 ===
QUESTION:
A transfer function $G(s)$ has poles at $s=-p_{1}$ and $s=-p_{2}$ and no finite zeros (with $p_{1}$, $p_{2}$ positive), and its DC gain is $G(0)=1$. Give $G(s)$ as an expression in $s$, $p_{1}$ and $p_{2}$.

GRADED ANSWER:
With no finite zeros and two poles, the transfer function has the form

$$
G(s)=\frac{K}{(s+p_1)(s+p_2)}.
$$

The DC gain condition is $G(0)=\dfrac{K}{p_1p_2}=1$, so $K=p_1p_2$.

$$
\boxed{G(s)=\frac{p_1p_2}{(s+p_1)(s+p_2)}}
$$

=== Q2-461 ===
QUESTION:
Give the unit-ramp response $y(t)$, $t\geq0$, of $G(s)=\dfrac{a}{s+a}$ (initially at rest, input $u(t)=t$ for $t\geq0$) as an expression in $t$ and $a$.

GRADED ANSWER:
**Setup:** U(s) = 1/s², so

Y(s) = a / [s²(s+a)]

**Partial fractions:**

a / [s²(s+a)] = 1/s² − 1/(a·s) + 1/(a(s+a))

Check: combining over s²(s+a) gives [a(s+a) − s(s+a)... ] — verified by the residues: the coefficient of 1/s² is a/a = 1, the coefficient of 1/(s+a) is a/(−a)² = 1/a, and the coefficient of 1/s is −1/a (so the 1/s and 1/(s+a) terms cancel as s→∞ at order 1/s).

**Inverse Laplace transform:**

$$
y(t) = t - \frac{1}{a} + \frac{1}{a}e^{-at}, \qquad t\ge 0
$$

Equivalently, y(t) = t − (1 − e^{−at})/a.

**Checks:** y(0) = 0 and y′(0) = 1 − e^{0} = 0, consistent with a system initially at rest. For large t, y ≈ t − 1/a, so the output tracks the ramp with a steady-state lag of 1/a (the time constant).

=== Q2-462 ===
QUESTION:
Claim: for every real-coefficient rational open-loop transfer function $L(s)$, the root locus of $1+KL(s)=0$ for $K>0$ is symmetric about the real axis. Is the claim true or false? Answer true or false.

GRADED ANSWER:
**True.** If L(s) has real coefficients, the characteristic equation 1 + K·L(s) = 0 becomes the polynomial equation D(s) + K·N(s) = 0, where N and D are the numerator and denominator of L. For real K, this polynomial has real coefficients, so its roots come in complex-conjugate pairs. Each point on the locus therefore has its conjugate on the locus too, which makes the locus symmetric about the real axis.

=== Q2-463 ===
QUESTION:
Claim: for a stable minimum-phase transfer function whose Bode magnitude falls at a constant $-40$ dB/decade over several decades on both sides of a frequency $\omega_{0}$, the phase at $\omega_{0}$ is close to $-180^{\circ}$. Is the claim true or false? Answer true or false.

GRADED ANSWER:
**True.** By Bode's gain-phase relationship, the phase of a stable minimum-phase system at a frequency is determined mainly by the slope of the magnitude curve near that frequency, weighted most heavily over the nearby decades. A constant slope of −40 dB/decade (−2 on a log-log scale) corresponds to a phase of about −2 × 90° = −180°. Because the slope stays constant over several decades on both sides of ω₀, the contribution from the distant regions is small, so the phase at ω₀ is close to −180°.

=== Q2-464 ===
QUESTION:
Claim: every single-input single-output state-space model written in controllable canonical form (companion-form $A$, input matrix $B=(0,\dots,0,1)^{T}$) is observable. Is the claim true or false? Answer true or false.

GRADED ANSWER:
**False.**

Controllable canonical form guarantees controllability, not observability. Observability depends on the output matrix C.

Counterexample: take A = [[0,1],[-2,-3]], B = (0,1)ᵀ, and C = [2, 1].

- The transfer function is C(sI−A)⁻¹B = (s+2)/(s²+3s+2) = (s+2)/((s+1)(s+2)). The pole at −2 cancels with the zero, so the system is not minimal.
- The observability matrix is [C; CA] = [[2, 1], [−2, −1]], which has determinant −2 + 2 = 0, so it has rank 1 and the system is unobservable.

Controllable canonical form is therefore observable only when the numerator and denominator of the transfer function have no common factors.

=== Q2-465 ===
QUESTION:
Claim: under the mapping $z=e^{sT}$ with sampling period $T>0$, a ray of constant damping ratio $\zeta$ (with $0<\zeta<1$) in the s-plane maps to a circle centered at the origin of the z-plane. Is the claim true or false? Answer true or false.

GRADED ANSWER:
**False.**

A ray of constant damping ratio in the s-plane is s = −ζω_n t + jω_n√(1−ζ²) t, which under z = e^{sT} maps to a logarithmic spiral, not a circle. The magnitude is |z| = e^{−ζω_n T}, which decreases as ω_n increases, while the angle ∠z = ω_n T√(1−ζ²) increases. Since the radius changes with the angle, the curve is a spiral that winds into the origin.

A circle centered at the origin would correspond to constant |z|, which means constant real part σ (constant decay rate), not constant damping ratio.

=== Q2-466 ===
QUESTION:
A mass $m$ is supported by a spring $k$ and a damper $c$ in parallel, whose lower ends are attached to a base that moves vertically with displacement $y(t)$. Let $x(t)$ be the displacement of the mass, both measured from the static equilibrium (gravity balanced). Taking $x(t)$ as the output, give $X(s)/Y(s)$ as a simplified expression in $s$, $m$, $c$ and $k$.

GRADED ANSWER:
Setting up the equation of motion for the mass, with the spring and damper acting on the relative motion between the mass and the base:

m·x'' = −k(x − y) − c(x' − y')

so

m·x'' + c·x' + k·x = c·y' + k·y

Taking the Laplace transform with zero initial conditions:

(ms² + cs + k) X(s) = (cs + k) Y(s)

**X(s)/Y(s) = (cs + k) / (ms² + cs + k)**

=== Q2-467 ===
QUESTION:
In the force-voltage analogy between mechanical and electrical systems (force corresponds to voltage and velocity corresponds to current), which electrical element corresponds to a spring $k$? Answer with exactly one of: inductor, capacitor, resistor.

GRADED ANSWER:
**Capacitor**

A spring obeys F = k∫v dt, and a capacitor obeys V = (1/C)∫i dt. With force as voltage and velocity as current, the two match, with k corresponding to 1/C.

=== Q2-468 ===
QUESTION:
Claim: adding a left-half-plane zero at $s=-z$ ($z>0$) to the underdamped system $G(s)=\dfrac{\omega_{n}^{2}}{s^{2}+2\zeta\omega_{n}s+\omega_{n}^{2}}$ ($0<\zeta<1$), and rescaling so the DC gain stays 1, always reduces the percent overshoot of the unit step response. Is the claim true or false? Answer true or false.

GRADED ANSWER:
**False.**

Adding an LHP zero makes the transfer function G_z(s) = (s/z + 1)·ω_n²/(s² + 2ζω_n s + ω_n²). The step response is y(t) = y₀(t) + (1/z)·y₀'(t), where y₀ is the original step response. The derivative term y₀'(t) is the impulse response of G, which is positive for the first half-cycle, so the response is boosted, and the overshoot increases (the peak rises and occurs earlier).

For instance, with ζ = 0.5, ω_n = 1, and a zero at z = 1, the overshoot rises from about 16.3% to well over 20%. As z → ∞ the overshoot approaches the original value from above, and as z → 0 it grows without bound. It never decreases below the original value.

So adding an LHP zero increases overshoot, and the claim is false.

=== Q2-469 ===
QUESTION:
The plant $G(s)=\dfrac{K}{s+a}$ is placed in a positive-feedback loop with constant feedback gain $h$: the plant input is the reference $r$ plus $h\,y$. Give $Y(s)/R(s)$ as a simplified rational expression in $s$, $K$, $a$ and $h$.

GRADED ANSWER:
Plant input is u = r + h·y, and y = G·u = K/(s+a) · (r + h·y).

So y(s+a) = K r + K h y, which gives y(s + a − Kh) = K r.

**Y(s)/R(s) = K / (s + a − hK)**

This has its pole at s = hK − a, so the positive feedback moves the pole to the right and the loop is stable only if hK < a.

=== Q2-470 ===
QUESTION:
For the underdamped system $G(s)=\dfrac{\omega_{n}^{2}}{s^{2}+2\zeta\omega_{n}s+\omega_{n}^{2}}$ with $0<\zeta<1$ and $\omega_{n}>0$, give the time $t_{p}$ of the first peak of the unit step response, as an expression in $\zeta$ and $\omega_{n}$.

GRADED ANSWER:
The unit step response of the underdamped system is

$$
y(t) = 1 - \frac{e^{-\zeta\omega_n t}}{\sqrt{1-\zeta^2}}\sin(\omega_d t + \phi), \quad \omega_d = \omega_n\sqrt{1-\zeta^2},\ \phi = \cos^{-1}\zeta.
$$

Setting the derivative to zero gives

$$
\dot y(t) = \frac{\omega_n}{\sqrt{1-\zeta^2}}\,e^{-\zeta\omega_n t}\sin(\omega_d t) = 0,
$$

so $\sin(\omega_d t) = 0$, which means $\omega_d t = 0, \pi, 2\pi, \dots$. The first peak after $t=0$ occurs at $\omega_d t = \pi$:

$$
\boxed{t_p = \frac{\pi}{\omega_n\sqrt{1-\zeta^2}}}
$$

=== Q2-471 ===
QUESTION:
Claim: in a unity-feedback loop around the type-0 plant $P(s)=\dfrac{5}{(s+1)(s+4)}$, a sufficiently large finite proportional gain $k_{p}$ (keeping the loop stable) makes the steady-state error to a unit step exactly zero. Is the claim true or false? Answer true or false.

GRADED ANSWER:
**False.**

The plant is type 0 with DC gain P(0) = 5/4. With proportional gain k_p, the steady-state error to a unit step is

e_ss = 1 / (1 + k_p·P(0)) = 1 / (1 + 5k_p/4).

This is nonzero for every finite k_p. It shrinks toward zero as k_p grows, but it only reaches zero in the limit k_p → ∞. Exactly zero error would need integral action, which makes the loop type 1.

=== Q2-472 ===
QUESTION:
Classify, in the Lyapunov sense, the equilibrium $\theta=\pi$ (pendulum pointing up) with $\dot\theta=0$ of the pendulum $\ddot\theta+4\sin\theta=0$. Answer with exactly one of: asymptotically stable, stable but not asymptotically stable, unstable.

GRADED ANSWER:
**Unstable**

Let x = θ − π. Since sin(π + x) = −sin x, the dynamics become ẍ − 4 sin x = 0, which linearizes to ẍ − 4x = 0. The linearization has eigenvalues λ = ±2, so one is positive. The linearization has a positive real eigenvalue, so the equilibrium is unstable by Lyapunov's indirect method.

=== Q2-473 ===
QUESTION:
A body with thermal capacitance $C$ is heated with power $q(t)$ and loses heat to ambient through a thermal resistance $R$; let $\theta(t)$ be its temperature above ambient, initially zero. Taking $\theta(t)$ as output, give $\Theta(s)/Q(s)$ as an expression in $s$, $R$ and $C$.

GRADED ANSWER:
Energy balance:

C dθ/dt = q(t) − θ(t)/R

With θ(0) = 0, taking the Laplace transform gives:

C s Θ(s) = Q(s) − Θ(s)/R

Θ(s)(Cs + 1/R) = Q(s)

**Θ(s)/Q(s) = R / (RCs + 1)**

This is a first-order lag with DC gain R and time constant τ = RC.

=== Q2-474 ===
QUESTION:
Claim: if a continuous-time unity-feedback loop with a proportional controller $k$ around a first-order plant $P(s)=\dfrac{1}{s+1}$ is stable for some $k>0$, then implementing the same gain digitally (sampler, gain $k$, zero-order hold) keeps the loop stable for every sampling period $T>0$. Is the claim true or false? Answer true or false.

GRADED ANSWER:
**False.**

The continuous-time loop with P(s) = 1/(s+1) and gain k has closed-loop pole at s = −(1+k), so it is stable for every k > 0.

For the sampled version, the ZOH discretization of the plant is

P(z) = (1 − e^(−T)) / (z − e^(−T)).

With gain k, the closed-loop characteristic equation is

z − e^(−T) + k(1 − e^(−T)) = 0,

so the pole is at z = e^(−T) − k(1 − e^(−T)).

Stability requires |z| < 1. The condition z > −1 gives

e^(−T) − k(1 − e^(−T)) > −1, which means k < (1 + e^(−T))/(1 − e^(−T)) = coth(T/2).

For large T, coth(T/2) → 1, so any k ≥ 1 gives instability at sufficiently large T. Even for small T, coth(T/2) → ∞, but for any fixed k there is a T large enough to destabilize the loop. For example, k = 2 becomes unstable once coth(T/2) ≤ 2, which happens at T ≥ ln 3 ≈ 1.10.

So the claim fails: stability for some k > 0 in continuous time does not imply stability for every sampling period T.

**False**

=== Q2-475 ===
QUESTION:
In a passive network, a resistor $R_{1}$ in parallel with a capacitor $C$ connects the input node to the output node, and a resistor $R_{2}$ connects the output node to ground. With no load on the output, give $V_{o}(s)/V_{i}(s)$ as a simplified rational expression in $s$, $R_{1}$, $R_{2}$ and $C$.

GRADED ANSWER:
The series branch is Z1 = R1 ∥ C, and the shunt branch to ground is R2.

Z1 = R1 / (1 + sR1C)

Voltage divider:

Vo/Vi = R2 / (R2 + Z1)

= R2 (1 + sR1C) / [R2 (1 + sR1C) + R1]

**Vo(s)/Vi(s) = R2(1 + sR1C) / (R1 + R2 + sR1R2C)**

Equivalently, dividing by R1 + R2:

Vo/Vi = [R2/(R1+R2)] · (1 + sR1C) / (1 + s·(R1R2/(R1+R2))·C)

This has a DC gain of R2/(R1+R2), a zero at s = −1/(R1C), and a pole at s = −(R1+R2)/(R1R2C). At high frequency the capacitor shorts R1, so the gain goes to 1.

=== Q2-476 ===
QUESTION:
Does any branch of the root locus of $L(s)=\dfrac{K}{s^{2}+2s+5}$ enter the open right half-plane for some gain $K>0$? Answer true or false.

GRADED ANSWER:
**False.**

The closed-loop characteristic equation is s² + 2s + 5 + K = 0. Its roots are s = −1 ± j√(4+K−... ), more precisely s = −1 ± √(1 − 5 − K) = −1 ± √(−4 − K).

For K > 0, the term under the root is negative, so the roots are s = −1 ± j√(4+K). The real part is always −1, so both branches stay on the vertical line Re(s) = −1 in the left half-plane and never enter the open right half-plane.

(Check via Routh–Hurwitz: s² + 2s + (5+K) has all positive coefficients for K > 0, so it is stable for every K > 0.)

=== Q2-477 ===
QUESTION:
Claim: for the loop $L(s)=\dfrac{K}{s(s+1)}$, increasing $K>0$ strictly increases the phase margin. Is the claim true or false? Answer true or false.

GRADED ANSWER:
**False.**

For L(s) = K/(s(s+1)), the gain crossover frequency ω_c satisfies K = ω_c·√(1+ω_c²). The phase margin is PM = 180° − 90° − arctan(ω_c) = 90° − arctan(ω_c) = arctan(1/ω_c).

As K increases, ω_c increases, so arctan(1/ω_c) decreases. Therefore the phase margin strictly *decreases* as K increases, the opposite of the claim.

For example, K = 1 gives PM ≈ 51.8°, while K = 10 gives PM ≈ 17.8°.

=== Q2-478 ===
QUESTION:
For the double integrator $\dot x_{1}=x_{2}$, $\dot x_{2}=u$ with the single measured output $y=x_{2}$ (velocity), is the system observable? Answer true or false.

GRADED ANSWER:
**False.**

With A = [[0, 1], [0, 0]] and C = [0, 1], the observability matrix is

O = [C; CA] = [[0, 1], [0, 0]],

which has rank 1 < 2. The system is not observable.

Intuitively, the velocity x₂ is measured, and its derivative gives u, which is already known. So x₁ never influences the output, and the position can't be reconstructed from velocity measurements alone.

=== Q2-479 ===
QUESTION:
Claim: a causal discrete-time LTI system whose rational transfer function $H(z)$ has all of its poles at $z=0$ has an impulse response that is exactly zero after finitely many samples. Is the claim true or false? Answer true or false.

GRADED ANSWER:
**True.**

A causal rational H(z) with all poles at z = 0 has the form H(z) = N(z)/z^k. For causality, deg N ≤ k. So H(z) is a polynomial in z^{-1}, i.e. H(z) = Σ_{n=0}^{k} b_n z^{-n}. The impulse response is h[n] = b_n for 0 ≤ n ≤ k and zero afterward, which makes it a finite impulse response (FIR).

=== Q2-480 ===
QUESTION:
The scalar system $\dot x=-x^{2}+u$ is held at the equilibrium produced by the constant input $u_{0}>0$, with $x_{0}>0$. Give the coefficient $a$ of the linearized model $\delta\dot x=a\,\delta x+\delta u$ as an expression in $u_{0}$.

GRADED ANSWER:
At equilibrium, 0 = −x₀² + u₀, so x₀ = √u₀ (taking x₀ > 0).

Linearizing, a = ∂f/∂x evaluated at x₀ = −2x₀, so

**a = −2√u₀**

The input coefficient is ∂f/∂u = 1, which matches the given model δẋ = a δx + δu. Since a < 0, the equilibrium is stable.
