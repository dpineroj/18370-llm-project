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

=== Q2-481 ===
QUESTION:
For which real values of $a$ does $G(s)=\dfrac{s+a}{s(s+6)}$ have a pole-zero cancellation? Give all such values as an ordered tuple in increasing order.

GRADED ANSWER:
Zero at s = −a. Poles at s = 0 and s = −6.

Cancellation occurs when the zero coincides with a pole:
- −a = 0 → a = 0
- −a = −6 → a = 6

**(0, 6)**

=== Q2-482 ===
QUESTION:
Does the magnitude $|G(j\omega)|$ of $G(s)=\dfrac{1}{s^{2}+2s+1}$ exceed its DC value $|G(0)|$ at some frequency $\omega>0$ (a resonant peak)? Answer true or false.

GRADED ANSWER:
**False.**

G(s) = 1/(s+1)², so the damping ratio is ζ = 1 (critically damped, ωₙ = 1).

|G(jω)| = 1/(1+ω²), which equals 1 at ω = 0 and decreases monotonically for ω > 0. A resonant peak requires ζ < 1/√2 ≈ 0.707, which isn't met here, so |G(jω)| never exceeds |G(0)| = 1.

=== Q2-483 ===
QUESTION:
Claim: any two state-space realizations of the same proper rational transfer function have the same number of state variables. Is the claim true or false? Answer true or false.

GRADED ANSWER:
**False.**

Realizations of the same transfer function can have different numbers of states. Only *minimal* (controllable and observable) realizations are guaranteed to have the same dimension, which equals the McMillan degree of the transfer function. A non-minimal realization can add uncontrollable or unobservable states without changing the transfer function.

For example, G(s) = 1/s is realized by (A, B, C, D) = (0, 1, 1, 0) with one state. It is also realized by A = diag(0, −1), B = [1; 0], C = [1, 0], D = 0 with two states, since the second state is uncontrollable and unobservable.

=== Q2-484 ===
QUESTION:
Claim: for the standard second-order system $\dfrac{\omega_{n}^{2}}{s^{2}+2\zeta\omega_{n}s+\omega_{n}^{2}}$ with fixed $0<\zeta<1$, doubling $\omega_{n}$ halves the percent overshoot of the unit step response. Is the claim true or false? Answer true or false.

GRADED ANSWER:
**False.** For fixed ζ, the percent overshoot is %OS = 100·exp(−πζ/√(1−ζ²)), which depends only on ζ and not on ωₙ. Doubling ωₙ therefore leaves the overshoot unchanged. It only makes the response faster, shortening the peak time and settling time by a factor of 2.

=== Q2-485 ===
QUESTION:
Claim: for a full-order Luenberger observer $\dot{\hat x}=A\hat x+Bu+L(y-C\hat x)$ of the exactly known plant $\dot x=Ax+Bu$, $y=Cx$, the estimation error $e=x-\hat x$ obeys $\dot e=(A-LC)e$ whatever the input $u(t)$ is. Is the claim true or false? Answer true or false.

GRADED ANSWER:
**True.**

Subtracting the observer from the plant gives:

ė = ẋ − x̂̇ = Ax + Bu − [Ax̂ + Bu + L(y − Cx̂)] = A(x − x̂) − LC(x − x̂) = (A − LC)e

The Bu terms cancel exactly because the observer uses the same input as the plant and the model is exact. The error dynamics are therefore independent of u(t).

=== Q2-486 ===
QUESTION:
Claim: in a PID loop around a strictly proper plant, applying the derivative term to the measured output $y$ instead of to the error $e=r-y$ (with the same gains) removes the impulse-like spike (derivative kick) in the control signal at the moment of the step. Is the claim true or false? Answer true or false.

GRADED ANSWER:
**True.**

With a step in the reference r, the error e = r − y jumps instantly, so the derivative term Kd·de/dt produces an impulse (derivative kick) in u at the moment of the step. The plant is strictly proper, so y is continuous and cannot jump when r steps. If the derivative acts on y instead (u_D = −Kd·dy/dt), no impulse appears in u at that instant. The proportional term (if applied to e) still produces a finite step in u, but that is not an impulse-like spike.

=== Q2-487 ===
QUESTION:
Is the Nyquist plot of $G(j\omega)$, $-\infty<\omega<\infty$, for $G(s)=\dfrac{5}{(s+1)(s+4)}$ a circle in the complex plane (apart from possibly one missing point)? Answer true or false.

GRADED ANSWER:
**False.**

For $\omega$ real, $G(j\omega)=\dfrac{5}{(4-\omega^2)+5j\omega}$. A circle would require $1/G$ to trace a straight line, as it does for a first-order system. Here $1/G=\dfrac{(4-\omega^2)+5j\omega}{5}$ traces a parabola, so $G$ is not a circle.

A direct check agrees. The plot passes through $G(0)=1.25$ and approaches $0$ as $\omega\to\infty$. If it were a circle through these two real-axis points, they would be the ends of a diameter, and the circle would lie entirely in the right half-plane. But for $\omega>2$ the real part $\dfrac{5(4-\omega^2)}{(4-\omega^2)^2+25\omega^2}$ is negative, so the plot dips into the left half-plane. For example, $G(j2)=-0.5j$ and $G(j\omega)\to 0$ from the negative real side.

=== Q2-488 ===
QUESTION:
For the double integrator $\dot x_{1}=x_{2}$, $\dot x_{2}=u$ with measurement $y=x_{1}$, the control $u=-k_{1}\hat x_{1}-k_{2}\hat x_{2}$ uses the estimate produced by the full-order observer $\dot{\hat x}=A\hat x+Bu+L(y-\hat x_{1})$ with gain $L=(\ell_{1},\ell_{2})^{T}$. Give the characteristic polynomial of the complete four-state closed-loop system (plant plus observer), expanded in $s$, as an expression in $s$, $k_{1}$, $k_{2}$, $\ell_{1}$ and $\ell_{2}$.

GRADED ANSWER:
By the separation principle, the closed-loop characteristic polynomial is the product of the controller and observer polynomials.

**Controller polynomial:** with A − BK, where K = (k₁, k₂),

det(sI − A + BK) = s² + k₂s + k₁

**Observer polynomial:** with A − LC, where C = (1, 0),

det(sI − A + LC) = s² + ℓ₁s + ℓ₂

(The error dynamics are ė = (A − LC)e, with A − LC = [[−ℓ₁, 1], [−ℓ₂, 0]], so det(sI − (A − LC)) = s² + ℓ₁s + ℓ₂.)

**Why they separate:** in the coordinates (x, e) with e = x − x̂, we have u = −Kx̂ = −Kx + Ke. The system is then

ẋ = (A − BK)x + BKe
ė = (A − LC)e

This is block triangular, so the characteristic polynomial is the product of the two blocks.

**Complete closed-loop characteristic polynomial:**

(s² + k₂s + k₁)(s² + ℓ₁s + ℓ₂)

Expanded:

**s⁴ + (k₂ + ℓ₁)s³ + (k₁ + ℓ₂ + k₂ℓ₁)s² + (k₂ℓ₂ + k₁ℓ₁)s + k₁ℓ₂**

=== Q2-489 ===
QUESTION:
The plant $\dot x=-ax+u$, $y=x$ is augmented with an integrator state $z$ obeying $\dot z=r-y$, and the control is $u=-kx+k_{i}z$. Give the closed-loop transfer function $Y(s)/R(s)$ as a simplified rational expression in $s$, $a$, $k$ and $k_{i}$.

GRADED ANSWER:
Closed loop: 
ẋ = -ax + u = -(a+k)x + k_i z
ż = r - x

Laplace transform (zero initial conditions):
(s + a + k)X = k_i Z
sZ = R - X → Z = (R - X)/s

So (s + a + k)X = k_i (R - X)/s
→ s(s + a + k)X + k_i X = k_i R

**Y(s)/R(s) = k_i / (s² + (a + k)s + k_i)**

This has unity DC gain (at s = 0 the value is 1), so the integrator gives zero steady-state error for constant references, provided the closed loop is stable, which requires a + k > 0 and k_i > 0.

=== Q2-490 ===
QUESTION:
The plant $P(s)=\dfrac{1}{s+1}$ is driven by a proportional controller with gain $4$ whose output passes through an actuator that saturates at $\pm1$, so the plant input is the controller output clipped to $[-1,1]$. The loop has unity negative feedback and starts at rest. For the constant reference $r=2$, what is the steady-state output $y$? Give the exact value.

GRADED ANSWER:
Plant: y' = -y + u, with u = sat(4(r - y)), r = 2.

Look for equilibrium: y = u. If unsaturated, u = 4(2 - y) = 8 - 4y, so y = 8 - 4y → y = 8/5 = 1.6. But then u = 1.6 > 1, which violates the saturation limit, so this isn't a valid equilibrium.

If saturated at u = 1: y = 1, and the controller output is 4(2 - 1) = 4 > 1, consistent with positive saturation. 

Stability: y' = -y + sat(4(2 - y)). Starting at y = 0, the controller output is 8, so u = 1 and y rises toward 1. For y < 1.75, 4(2 - y) > 1, so u = 1 and y' = 1 - y, which converges to 1 without ever leaving the saturated region (y stays below 1.75).

**Steady-state output: y = 1**

=== Q2-491 ===
QUESTION:
The system $G(s)=\dfrac{1}{s+1}$ is driven by $u(t)=1+\sin t$ for $t\geq0$. Give its steady-state output $y_{ss}(t)$ (what remains after the transient decays) as an expression in $t$.

GRADED ANSWER:
By linearity, treat each input component separately.

**Constant term:** The DC gain is G(0) = 1, so the input 1 produces a steady output of 1.

**Sinusoidal term:** At ω = 1, G(j1) = 1/(1+j), so

- |G(j1)| = 1/√2
- ∠G(j1) = −arctan(1) = −π/4

The input sin t therefore produces (1/√2) sin(t − π/4).

**Result:**

$$
y_{ss}(t) = 1 + \frac{1}{\sqrt{2}}\sin\!\left(t - \frac{\pi}{4}\right)
$$

Equivalently, y_ss(t) = 1 + ½(sin t − cos t).

=== Q2-492 ===
QUESTION:
A sampled system with sampling period $T=0.05$ s has a complex pole pair at $z=0.4\pm0.8j$. Mapping these poles back through $z=e^{sT}$ (principal branch, $|\operatorname{Im}s|<\pi/T$), what is the damping ratio $\zeta$ of the equivalent continuous-time pole pair? Give 4 significant figures.

GRADED ANSWER:
**ζ ≈ 0.1003**

Map the pole through s = ln(z)/T. The factor 1/T scales Re s and Im s equally, so it cancels in ζ.

- ln|z| = ½ ln(0.4² + 0.8²) = ½ ln 0.8 = −0.11157
- arg z = atan2(0.8, 0.4) = 1.10715 rad, which is within the principal branch since 1.10715/0.05 ≈ 22.1 rad/s < π/T ≈ 62.8 rad/s

Then ζ = −ln|z| / √((ln|z|)² + (arg z)²) = 0.11157 / √(0.012448 + 1.225778) = 0.11157 / 1.11276 ≈ **0.1003**

(For reference, s = (−2.231 ± j22.14) s⁻¹.)

=== Q2-493 ===
QUESTION:
At what time $t>0$ does the unit step response of $G(s)=\dfrac{1-s}{(s+3)^{2}}$ reach its minimum (the bottom of its initial undershoot)? Give the exact value.

GRADED ANSWER:
Step response: Y(s) = (1−s)/(s(s+3)²).

The impulse response g(t) is the derivative of the step response, so the minimum occurs where g(t)=0 (first such t>0).

Compute g(t) = inverse Laplace of (1−s)/(s+3)².
Write 1−s = −(s+3) + 4, so
G(s) = −1/(s+3) + 4/(s+3)².
g(t) = −e^{−3t} + 4t e^{−3t} = e^{−3t}(4t − 1).

g(t)=0 gives t = 1/4.

Check that it's a minimum: g<0 for t<1/4 (the step response decreases from 0, and G(s) has relative degree 1 so y'(0)=g(0)=−1), then g>0 afterward, so y has a minimum at t=1/4.

**t = 1/4**

(The minimum value is y(1/4) = 1/9 − e^{−3/4}(1/9 + 1/4·... ) — more precisely, y(t) = 1/9 − e^{−3t}(1/9 + 2t/3·... ); not needed here.)

Let me give the value cleanly: y(t) = 1/9 + e^{−3t}(−1/9 − 4t/3), which at t=1/4 gives 1/9 − (4/9)e^{−3/4} ≈ −0.0 … ≈ 1/9 − 0.2099 ≈ −0.099.

**Answer: t = 1/4**

=== Q2-494 ===
QUESTION:
For the unity-feedback loop $L(s)=\dfrac{K}{s(s+1)(s+10)}$, what is the infimum of the steady-state error to a unit ramp reference over all gains $K>0$ that keep the closed loop stable? Give the exact value.

GRADED ANSWER:
Characteristic equation: s(s+1)(s+10) + K = s³ + 11s² + 10s + K = 0.

Routh stability requires 0 < K < 11·10 = 110.

The system is type 1, so the velocity error constant is
K_v = lim s→0 of s·L(s) = K/10.

The steady-state error to a unit ramp is
e_ss = 1/K_v = 10/K.

This decreases as K increases, so the infimum over the stable range is approached as K → 110:

e_ss → 10/110 = 1/11.

Since K = 110 itself gives marginal stability (not stable), the infimum is not attained, but it is the greatest lower bound.

**Infimum = 1/11 ≈ 0.0909**

=== Q2-495 ===
QUESTION:
The stable discrete-time system $H(z)=\dfrac{0.5}{z-0.5}$ is driven by $u[k]=\cos(\pi k/4)$ for $k\geq0$. What is the amplitude of the steady-state output sinusoid? Give 4 significant figures.

GRADED ANSWER:
The steady-state amplitude is **≈ 0.6786**.

For a stable system driven by cos(ωk), the steady-state output is a sinusoid scaled by |H(e^{jω})|, so the amplitude is the gain at ω = π/4.

|H(e^{jω})| = 0.5 / |e^{jω} − 0.5|

|e^{jω} − 0.5|² = (cos ω − 0.5)² + sin² ω = 1.25 − cos ω

At ω = π/4, cos ω = 0.70711, so |e^{jω} − 0.5|² = 0.54289 and |e^{jω} − 0.5| = 0.73681.

Amplitude = 0.5 / 0.73681 ≈ **0.6786**

=== Q2-496 ===
QUESTION:
For the unity-feedback loop $L(s)=\dfrac{K}{(s+1)^{3}}$, the gain $K>0$ is chosen so that the gain margin is exactly $2$ (as a ratio, not in dB). What is the resulting steady-state error to a unit step reference? Give the exact value.

GRADED ANSWER:
Phase crossover occurs where the phase of 1/(jω+1)³ equals −180°, i.e. 3·arctan(ω) = 180°, so arctan(ω) = 60° and ω = √3.

At that frequency, |L(jω)| = K/(1+ω²)^{3/2} = K/(4)^{3/2} = K/8.

Gain margin = 1/|L(jω_pc)| = 8/K = 2, so K = 4.

For a unit step reference, the position error constant is K_p = L(0) = K = 4, so

e_ss = 1/(1+K_p) = 1/(1+4) = **1/5**

=== Q2-497 ===
QUESTION:
For $L(s)=\dfrac{K}{s(s+8)}$ in unity negative feedback, $K$ is set so that the two closed-loop poles are critically damped. Using the 2% settling-time estimate $4/\sigma$, with $\sigma$ the distance of the closed-loop poles from the imaginary axis, what settling time does this give, in seconds? Give the exact value.

GRADED ANSWER:
Closed-loop characteristic equation: s² + 8s + K = 0.

Critical damping requires a double root: discriminant 64 − 4K = 0, so K = 16, and the poles are both at s = −4.

Then σ = 4, so the 2% settling time estimate is

**T_s = 4/σ = 4/4 = 1 second**

=== Q2-498 ===
QUESTION:
The plant $P(s)=\dfrac{1}{s+3}$ is controlled by $C(s)=1+\dfrac{4}{s}$ in unity negative feedback with reference $r=0$. A ramp disturbance $d(t)=t$ for $t\geq0$ is added at the plant input (the plant input is $u+d$). What is the steady-state value of the output $y$? Give the exact value.

GRADED ANSWER:
The steady-state output is **y_ss = 1/4**.

**Transfer function from disturbance to output.** With r = 0 and the disturbance entering at the plant input:

Y/D = P/(1+PC)

Here PC = (s+4)/(s(s+3)), so

1 + PC = (s² + 4s + 4)/(s(s+3)) = (s+2)²/(s(s+3)).

Therefore

Y/D = [1/(s+3)] · [s(s+3)/(s+2)²] = s/(s+2)².

**Stability.** The closed-loop poles are a double pole at s = −2, so the loop is stable and the final value theorem applies.

**Final value.** For d(t) = t, D(s) = 1/s², so

Y(s) = 1/(s(s+2)²).

Applying the theorem:

y_ss = lim_{s→0} s·Y(s) = 1/(2)² = **1/4**.

The integrator in C rejects constant disturbances, but a ramp disturbance leaves a constant offset of 1/4.

=== Q2-499 ===
QUESTION:
Is the unity-feedback loop $L(s)=\dfrac{K(s+3)}{s^{2}(s+1)}$ stable for every gain $K>0$? Answer true or false.

GRADED ANSWER:
**False.** The loop is unstable for every K > 0.

The closed-loop characteristic equation is s²(s+1) + K(s+3) = s³ + s² + Ks + 3K = 0.

Routh array:

| Row | Entries |
|-----|---------|
| s³ | 1, K |
| s² | 1, 3K |
| s¹ | (1·K − 1·3K)/1 = −2K |
| s⁰ | 3K |

For K > 0, the s¹ entry (−2K) is negative while the first-column entries above and below it are positive. That gives two sign changes, so two right-half-plane poles exist for all K > 0.

The root locus agrees. The two poles at the origin head into the right half-plane, and the single zero at −3 cannot pull them back.

=== Q2-500 ===
QUESTION:
For $\dot x=-4x+u$, $y=x$, with initial condition $x(0)=3$ and a unit step input $u(t)=1$ for $t\geq0$, give $y(t)$ for $t\geq0$ as an expression in $t$.

GRADED ANSWER:
Solve the linear ODE ẋ = −4x + u with u = 1 for t ≥ 0.

The steady-state value is x = 1/4. The homogeneous part decays as e^(−4t), so

x(t) = 1/4 + (x(0) − 1/4) e^(−4t) = 1/4 + (11/4) e^(−4t).

Since y = x:

**y(t) = 1/4 + (11/4) e^(−4t),  t ≥ 0**

Check: y(0) = 1/4 + 11/4 = 3 ✓, and ẏ + 4y = −11e^(−4t) + 1 + 11e^(−4t) = 1 ✓.

=== Q2-501 ===
QUESTION:
The closed loop $T(s)=\dfrac{5}{s+5}$ is to be implemented digitally with sampling frequency $\omega_{s}=2\pi/T_{s}$ equal to 10 times its $-3$ dB bandwidth (both in rad/s). What sampling period $T_{s}$ in seconds does this give? Give 4 significant figures.

GRADED ANSWER:
The closed loop T(s) = 5/(s+5) is a first-order system with a −3 dB bandwidth of ω_b = 5 rad/s.

The sampling frequency is 10 times that:

ω_s = 10 × 5 = 50 rad/s

Since ω_s = 2π/T_s:

T_s = 2π/50 = π/25 ≈ **0.1257 s**

=== Q2-502 ===
QUESTION:
A plant $G$ is in a negative-feedback loop with sensor $H$ in the feedback path: the plant input is $r$ minus the sensor output. In addition, the reference $r$ is passed through a block $F$ and added directly to the plant output; the sensor measures the overall output $y$. Give $Y/R$ as a simplified expression in $G$, $H$ and $F$.

GRADED ANSWER:
Setup: the plant input is u = r − H·y, and the output is y = G·u + F·r.

Substituting:

y = G(r − H·y) + F·r
y(1 + GH) = (G + F)·r

**Y/R = (G + F) / (1 + GH)**

=== Q2-503 ===
QUESTION:
A PD controller with a filtered derivative, $C(s)=k_{p}+\dfrac{k_{d}s}{\tau s+1}$ (all parameters positive), is used to limit noise amplification. Give its high-frequency gain $\lim_{\omega\to\infty}|C(j\omega)|$ as an expression in $k_{p}$, $k_{d}$ and $\tau$.

GRADED ANSWER:
As ω→∞, the derivative term k_d s/(τs+1) tends to k_d/τ, since the s in the numerator and the τs in the denominator dominate.

So

$$
\lim_{\omega\to\infty} C(j\omega) = k_p + \frac{k_d}{\tau}
$$

Because all parameters are positive, this limit is real and positive, so its magnitude is the same value:

$$
\lim_{\omega\to\infty}|C(j\omega)| = k_p + \frac{k_d}{\tau}
$$

This is finite, unlike the ideal PD controller, whose gain grows without bound as ω→∞. Choosing a larger τ lowers the high-frequency gain and so reduces noise amplification.

=== Q2-504 ===
QUESTION:
For the system $\ddot y+y=u$, is $x=(y,\;2y)$ a valid choice of state vector, meaning that its value at any time, together with the input from then on, determines all future behavior? Answer true or false.

GRADED ANSWER:
**False.**

The system $\ddot y + y = u$ is second order, so a state vector needs two independent pieces of information: $y$ and $\dot y$. Together with the future input $u$, these determine all future behavior.

The proposed $x = (y,\, 2y)$ contains only $y$ (the second component is just a scaled copy of the first). It carries no information about $\dot y$. Two trajectories with the same $y(t_0)$ but different $\dot y(t_0)$ would have the same $x(t_0)$, yet they diverge even under the same input. For example, with $u = 0$, $y(0)=0$ and $\dot y(0)=0$ gives $y\equiv 0$, while $y(0)=0$ and $\dot y(0)=1$ gives $y=\sin t$. So $x$ does not determine the future, and it is not a valid state vector.

=== Q2-505 ===
QUESTION:
A proportional controller $k_{p}$ is placed in unity negative feedback around $P(s)=\dfrac{1}{s+4}$ and chosen so that the closed-loop time constant is $0.1$ s. What is the resulting steady-state error to a unit step reference? Give the exact value.

GRADED ANSWER:
Closed loop: T(s) = kp/(s + 4 + kp). Time constant τ = 1/(4 + kp) = 0.1 s, so 4 + kp = 10 and kp = 6.

DC gain of the closed loop: T(0) = kp/(4 + kp) = 6/10 = 0.6.

Steady-state error to a unit step: e_ss = 1 − 0.6 = 0.4.

Equivalently, e_ss = 1/(1 + kp·P(0)) = 1/(1 + 6/4) = 1/2.5 = 0.4.

**e_ss = 2/5 = 0.4**

=== Q2-506 ===
QUESTION:
Classify the equilibrium $x=0$, $\dot x=0$ of $\ddot x+0.5\dot x+x^{3}-x=0$ by linearization. Answer with exactly one of: asymptotically stable, stable but not asymptotically stable, unstable.

GRADED ANSWER:
Linearizing at the origin: the term x³ vanishes to first order, leaving ẍ + 0.5ẋ − x = 0.

The characteristic equation is λ² + 0.5λ − 1 = 0, so λ = (−0.5 ± √(0.25 + 4))/2 = (−0.5 ± 2.06)/2. This gives λ ≈ 0.78 and λ ≈ −1.28.

One eigenvalue has a positive real part (a saddle), so the equilibrium is unstable.

**unstable**

=== Q2-507 ===
QUESTION:
Classify the equilibrium $x=0$ of the time-varying system $\dot x=-\dfrac{x}{1+t}$ for $t\geq0$, with initial time $t_{0}=0$. Answer with exactly one of: exponentially stable, asymptotically stable but not exponentially stable, stable but not asymptotically stable, unstable.

GRADED ANSWER:
Solving the equation: dx/x = -dt/(1+t), so x(t) = x0/(1+t) (with t0 = 0).

Since |x(t)| ≤ |x0|, the equilibrium is stable (uniformly, as well, since for any t0 the solution is x(t) = x0(1+t0)/(1+t) and the factor (1+t0)/(1+t) ≤ 1 for t ≥ t0). Also x(t) → 0 as t → ∞, so it is asymptotically stable. However, the decay is algebraic (1/(1+t)), not exponential, so no bound of the form k|x0|e^{-λt} can hold.

**asymptotically stable but not exponentially stable**

=== Q2-508 ===
QUESTION:
The system $\ddot y+3\dot y+2y=0$ starts from $y(0)=1$, $\dot y(0)=-2$. Give its Laplace transform $Y(s)$ as a simplified rational expression in $s$.

GRADED ANSWER:
Take the Laplace transform of each term, using the initial conditions y(0) = 1 and ẏ(0) = −2:

- L{ÿ} = s²Y − s·y(0) − ẏ(0) = s²Y − s + 2
- L{3ẏ} = 3(sY − y(0)) = 3sY − 3
- L{2y} = 2Y

Sum them and set equal to zero:

s²Y − s + 2 + 3sY − 3 + 2Y = 0

(s² + 3s + 2)Y = s + 1

Since s² + 3s + 2 = (s + 1)(s + 2), the factor (s + 1) cancels:

**Y(s) = (s + 1) / (s² + 3s + 2) = 1 / (s + 2)**

This corresponds to y(t) = e^(−2t), which satisfies y(0) = 1 and ẏ(0) = −2.

=== Q2-509 ===
QUESTION:
The plant $P(s)=\dfrac{3}{(s+4)(s+1)}$ has no zeros. What is the smallest number of integrators (poles at $s=0$) that a controller $C(s)$ must contain so that the unity-feedback loop, if stable, tracks a unit step with zero steady-state error? Answer with exactly one of: 0, 1, 2, 3.

GRADED ANSWER:
The plant P(s) = 3/((s+4)(s+1)) has no poles at s = 0, so the loop L(s) = C(s)P(s) is Type 0 unless C(s) supplies an integrator. For a Type 0 loop the step error is 1/(1+K_p), where K_p = L(0). With no integrator in C, L(0) = C(0)·3/4 is finite, so the error is nonzero. With one integrator, L(s) has a pole at s = 0, so K_p is infinite and the step error is zero.

**1**

=== Q2-510 ===
QUESTION:
Claim: inserting a pure time delay $e^{-sT}$ ($T>0$) in the sensor path of a stable negative-feedback loop whose forward path contains one free integrator (and the reference is compared with the sensor output) changes the steady-state error $r-y$ for a unit step reference, provided the loop stays stable. Is the claim true or false? Answer true or false.

GRADED ANSWER:
**False.**

With one free integrator in the forward path (a type-1 loop), the steady-state error to a unit step is zero, provided the loop is stable. The sensor delay e^{-sT} multiplies the loop gain, so L(s) = G(s)e^{-sT}H(s), where G contains the integrator 1/s. At DC the delay equals 1, since e^{-sT} → 1 as s → 0. The pole at s = 0 is therefore unchanged, and the DC gain of the loop remains infinite.

By the final value theorem, the error is E(s) = R(s)/(1+L(s)) with R(s) = 1/s. This gives e_ss = lim_{s→0} 1/(1+L(s)) = 0. This holds with or without the delay, as long as the closed loop is stable.

The delay changes the transient behavior and the stability margins, but not the steady-state error.

One caveat on the definition: if the sensor had a DC gain other than 1, the error r−y would be nonzero in the steady state. A pure delay has unity DC gain, so that case doesn't arise here.

=== Q2-511 ===
QUESTION:
A sampled closed loop with sampling period $T=0.1$ s has a dominant real pole at $z=0.8$. Mapping it to the s-plane with $z=e^{sT}$ and using the 2% settling-time estimate $4/\sigma$, what settling time in seconds does this give? Give 4 significant figures.

GRADED ANSWER:
s = ln(0.8)/T = -0.223144/0.1 = -2.23144 s⁻¹, so σ = 2.23144.

Settling time = 4/σ = 4/2.23144 ≈ 1.793 s

(Equivalently, Ts = 4T/|ln 0.8| = 0.4/0.223144 = 1.7926 s.)

**Settling time ≈ 1.793 s**

=== Q2-512 ===
QUESTION:
A mass $m$ moves on a line with viscous damping $b$ (friction force $-b\dot x$) and no spring. Initially at rest at $x=0$, it receives a force impulse of strength $I$ (units N$\cdot$s) at $t=0$. Give its final position $\lim_{t\to\infty}x(t)$ as an expression in $m$, $b$ and $I$.

GRADED ANSWER:
The equation of motion is m·ẍ + b·ẋ = I·δ(t).

The impulse gives the mass an instantaneous velocity jump, so v(0⁺) = I/m. After that, the force is zero and the motion obeys m·v̇ = −b·v, so

v(t) = (I/m)·e^(−bt/m).

Integrating the velocity from 0 to ∞:

x(∞) = ∫₀^∞ (I/m)·e^(−bt/m) dt = (I/m)·(m/b) = I/b.

**Final position: x(∞) = I/b**

The result does not depend on m. A larger mass gets a smaller initial velocity but coasts longer, and the two effects cancel.

=== Q2-513 ===
QUESTION:
A stable first-order plant, initially at rest, has unit step response $y(t)=3(1-e^{-t})$ for $t\geq0$. The plant is then placed in a unity negative-feedback loop with no controller (controller gain 1). What is the time constant of the closed loop, in seconds? Give the exact value.

GRADED ANSWER:
Step response of 3(1−e^{-t}) means the plant is G(s) = 3/(s+1), with DC gain 3 and time constant 1 s.

With unity negative feedback and controller gain 1, the closed loop is

T(s) = G/(1+G) = 3/(s+1+3) = 3/(s+4).

The pole sits at s = −4, so the closed-loop time constant is

**τ = 1/4 s (0.25 seconds)**

=== Q2-514 ===
QUESTION:
A plant is known to have the form $G(s)=\dfrac{K}{\tau s+1}$ with $K>0$ and $\tau>0$. Measurements give a DC gain of $5$ and a phase of $-45^{\circ}$ at $\omega=1$ rad/s. Give $G(s)$ as an expression in $s$.

GRADED ANSWER:
The DC gain gives K = G(0) = 5.

The phase of G(jω) is −arctan(ωτ). Setting this equal to −45° at ω = 1 gives arctan(τ) = 45°, so τ = 1.

**G(s) = 5/(s + 1)**

=== Q2-515 ===
QUESTION:
The controller $C(s)=k_{p}+k_{d}s$ (with $k_{p},k_{d}>0$) is placed in unity negative feedback around $P(s)=\dfrac{3}{s+1}$. Give the value $y(0^{+})$ of the closed-loop output just after a unit step is applied to the reference, as an expression in $k_{p}$ and $k_{d}$.

GRADED ANSWER:
Closed-loop transfer function from reference to output:

T(s) = C·P / (1 + C·P) = 3(k_p + k_d s) / (s + 1 + 3k_p + 3k_d s) = 3(k_p + k_d s) / ((1 + 3k_d)s + 1 + 3k_p)

The step response is Y(s) = T(s)/s. By the initial value theorem:

y(0⁺) = lim_{s→∞} s·Y(s) = lim_{s→∞} T(s) = 3k_d / (1 + 3k_d)

The transfer function is biproper (the derivative term gives a direct feedthrough), so the output jumps instantly at t = 0.

**y(0⁺) = 3k_d / (1 + 3k_d)**

=== Q2-516 ===
QUESTION:
The plant $G(s)=\dfrac{K}{s+a}$ (with $K,a>0$) is in a negative-feedback loop whose sensor has constant gain $h>0$, and the reference passes through a constant prefilter $N$ before the summing junction (plant input $=Nr-hy$). Assuming the loop is stable, give the value of $N$ that makes the closed-loop DC gain from $r$ to $y$ equal to 1, as an expression in $K$, $a$ and $h$.

GRADED ANSWER:
Plant input is u = Nr − hy, and y = G·u = K/(s+a) · u.

So y(s+a) = K(Nr − hy), which gives

y(s + a + Kh) = KN·r

The closed-loop transfer function is

T(s) = KN / (s + a + Kh)

The DC gain is T(0) = KN / (a + Kh). Setting this equal to 1:

**N = (a + Kh) / K = a/K + h**

The loop is stable since the pole is at s = −(a + Kh) < 0 for K, a, h > 0.

=== Q2-517 ===
QUESTION:
Two first-order blocks are connected in series: the input $u$ drives $G_{1}(s)=\dfrac{1}{s+1}$, whose output drives $G_{2}(s)=\dfrac{s+1}{s+5}$, whose output is $y$. The series system is realized with two states, one state from a minimal realization of each block. Is this two-state realization controllable from $u$ and observable from $y$? Answer with exactly one of: controllable and observable, controllable but not observable, observable but not controllable, neither.

GRADED ANSWER:
Set up the states: x1' = -x1 + u (G1). G2 = (s+1)/(s+5) = 1 - 4/(s+5), so x2' = -5x2 + x1·(-4)... let me write it with input x1: x2' = -5x2 + w, y = -4x2 + w, where w = x1 (G1's output).

Check: x2 = w/(s+5), y = w(1 - 4/(s+5)) = w(s+1)/(s+5). ✓.

State equations:
- x1' = -x1 + u
- x2' = -5x2 + x1
- y = -4x2 + x1

A = [[-1, 0],[1, -5]], B = [1, 0]^T, C = [1, -4].

Controllability: AB = [-1, 1]^T. [B AB] = [[1, -1],[0, 1]], det = 1 ≠ 0, so controllable.

Observability: CA = [1, -4]·A = [1·(-1) + (-4)·1, 0 + (-4)(-5)] = [-5, 20]. Matrix [[1, -4],[-5, 20]], det = 20 - 20 = 0, so not observable.

(The mode at -1 is cancelled in the transfer function: the series gives 1/(s+5), so the pole at -1 is unobservable.)

**controllable but not observable**

=== Q2-518 ===
QUESTION:
A stable plant $P(s)=\dfrac{3}{s+2}$ is in unity negative feedback with the PI controller $C(s)=k_{p}+\dfrac{k_{i}}{s}$, and the gains $k_{p},k_{i}>0$ make the loop stable. With the reference held at zero, a unit step load disturbance is added at the plant input. Give $\int_{0}^{\infty}e(t)\,dt$, where $e=r-y$, as an expression in $k_{p}$ and $k_{i}$.

GRADED ANSWER:
Setup: r = 0, disturbance d (unit step) added at the plant input, so y = P(d − C y)... let's be careful: the plant input is u + d, where u = C e = −C y. Then

y = P(u + d) = P d − P C y, so Y = P/(1+PC) · D.

e = r − y = −y, so E(s) = −P/(1+PC) · D(s), with D(s) = 1/s.

Compute P/(1+PC):

P = 3/(s+2), C = (k_p s + k_i)/s

P/(1+PC) = [3/(s+2)] / [1 + 3(k_p s + k_i)/(s(s+2))] = 3s / [s(s+2) + 3(k_p s + k_i)] = 3s / [s² + (2+3k_p)s + 3k_i]

So E(s) = −(1/s) · 3s / [s² + (2+3k_p)s + 3k_i] = −3 / [s² + (2+3k_p)s + 3k_i].

Since the loop is stable, the integral of e equals E(0) (final value theorem applies to the integral):

∫₀^∞ e dt = E(0) = −3/(3k_i) = −1/k_i.

**∫₀^∞ e(t) dt = −1/k_i** (independent of k_p).

=== Q2-519 ===
QUESTION:
A closed loop has the standard second-order transfer function $\dfrac{\omega_{n}^{2}}{s^{2}+2\zeta\omega_{n}s+\omega_{n}^{2}}$ with $0<\zeta<1/\sqrt{2}$. The peak of its frequency-response magnitude is $M_{r}=\dfrac{8}{\sqrt{15}}$. What is the percent overshoot of its unit step response? Give the exact value.

GRADED ANSWER:
Mr = 1/(2ζ√(1-ζ²)) = 8/√15

So 2ζ√(1-ζ²) = √15/8, so 4ζ²(1-ζ²) = 15/64.

Let x = ζ²: x - x² = 15/256, so x² - x + 15/256 = 0.

x = [1 ± √(1 - 60/256)]/2 = [1 ± √(196/256)]/2 = [1 ± 14/16]/2

x = 15/32 or 1/32.

Constraint ζ < 1/√2 means x < 1/2, and both satisfy it. Hmm, so two candidates: ζ² = 15/32 or 1/32.

Check: ζ² = 1/32 gives ζ = 1/(4√2) ≈ 0.177; ζ² = 15/32 gives ζ ≈ 0.685 < 0.707. Both valid, so the answer is ambiguous. Compute both.

Mr = 1/(2ζ√(1-ζ²)): for x=1/32: 2·√(1/32)·√(31/32) = 2√31/32 = √31/16, Mr = 16/√31 ≈ 2.87. That's not 8/√15 ≈ 2.066. Let me recheck: the product ζ²(1-ζ²) should be 15/256: with x=1/32, x(1-x)=31/1024 ≠ 15/256. So my roots are wrong.

Redo: the discriminant is 1 - 4·(15/256) = 1 - 60/256 = 196/256, sqrt = 14/16. x = (1 ± 14/16)/2 = 30/32 or 2/32 → x = 15/16 or 1/16.

So ζ² = 1/16 (ζ = 1/4), since ζ² < 1/2.

Check: 2·(1/4)·√(15/16) = (1/2)(√15/4) = √15/8 ✓.

Percent overshoot = 100·exp(−πζ/√(1−ζ²)) = 100·exp(−π(1/4)/(√15/4)) = 100·exp(−π/√15).

**Percent overshoot = 100·e^(−π/√15) % ≈ 44.5%**

=== Q2-520 ===
QUESTION:
Two masses $m_{1}$ and $m_{2}$ slide without friction and are joined by a spring of stiffness $k$. A force $f$ acts on $m_{1}$, and the output is the position of $m_{1}$. The transfer function from $f$ to that position has a pair of zeros on the imaginary axis at $s=\pm i\omega_{z}$. Give $\omega_{z}$ in rad/s as an expression in $m_{1}$, $m_{2}$ and $k$.

GRADED ANSWER:
Setup: m₁x₁'' = −k(x₁ − x₂) + f, m₂x₂'' = k(x₁ − x₂), with the spring connecting the two masses and no other attachments.

Laplace transform:
(m₁s² + k)X₁ − kX₂ = F
−kX₁ + (m₂s² + k)X₂ = 0 → X₂ = kX₁/(m₂s² + k)

Substituting:
X₁[(m₁s² + k) − k²/(m₂s² + k)] = F

X₁/F = (m₂s² + k) / [(m₁s² + k)(m₂s² + k) − k²]

The denominator simplifies to m₁m₂s⁴ + k(m₁ + m₂)s² = s²(m₁m₂s² + k(m₁ + m₂)).

The zeros come from m₂s² + k = 0, so s = ±i√(k/m₂).

This assumes the masses are free to slide with only the spring connecting them (no wall attachment), which is what "slide without friction and are joined by a spring" indicates.

**ω_z = √(k/m₂)** rad/s
