You are checking questions submitted for an undergraduate course project in 18-370 Fundamentals of Control (an introductory feedback-control course). The project rules say each question must "be a control theory question, drawing on material from this course". The course's own topic list is:
  A1  Modeling and system representation (ODEs, block diagrams, linearization)
  A2  Transfer functions, poles and zeros
  A3  Time-domain response (transient specs, steady-state error, final value)
  A4  Stability tests (Routh-Hurwitz, pole location, BIBO)
  A5  Root locus
  A6  Frequency response (Bode, Nyquist, gain and phase margin)
  A7  State-space (controllability, observability, eigenvalues, canonical forms)
  A8  Controller design (P, PI, PD, PID, lead/lag, pole placement)
  A9  Discrete-time and sampling
  A10 Other (name it)

For each question, give its single best topic label, then a scope verdict:
  IN          clearly control theory at the level of an introductory feedback-control course
  BORDERLINE  control-related but plausibly beyond or beside such a course (name what is beyond it)
  OUT         not really a control question (e.g. pure signals-and-systems, pure math, circuits, mechanics with no control content)

Reply with exactly one line per question, in order, in this form:
<ID> | <A-label> | <IN, BORDERLINE or OUT> | <for A10, BORDERLINE or OUT: the topic and the reason in one sentence; otherwise ->
Judge only scope, not correctness or clarity. No other text.

=== Q3-049 ===
A unity negative-feedback loop has loop transfer function $L(s) = K\,G(s)$, where

$$
G(s) = \frac{s^2 + 10s + 34}{(s+1)(s+9)(s^2 + 10s + 30)},
$$

and the gain $K$ is a real parameter with $K > 0$. The closed-loop poles are the roots of $1 + K\,G(s) = 0$. As $K$ increases from $0$ to $+\infty$, these roots trace the root locus.

Use these definitions:
- A **breakaway point** is a point $s_0$ on the real axis where two closed-loop poles that were travelling along the real axis meet. For a slightly larger $K$, they leave the real axis as a complex-conjugate pair.
- A **break-in point** is a point $s_0$ on the real axis where a complex-conjugate pair of closed-loop poles arrives on the real axis. For a slightly larger $K$, it splits into two real poles.

Find **all** breakaway points and **all** break-in points of this root locus on the real axis, for $K > 0$ only. For each point, give:
1. its location $s_0$,
2. its type (breakaway or break-in), and
3. the gain $K > 0$ at which the closed-loop poles meet there.

Give all locations and gains as exact numbers (integers or fractions). Include every point.

=== Q3-050 ===
A plant has the transfer function

$$
P(s) = \frac{(2-s)(s+3)(s^2-2s+10)}{(s-1)(s+1)(s+4)(s+5)(s+6)(s^2+2s+5)}.
$$

It is controlled by a proportional controller $C(s)=K$ with $K>0$ in a standard negative-feedback loop. The closed-loop poles are therefore the roots of $1 + K P(s) = 0$, which is equivalent to

$$
(s-1)(s+1)(s+4)(s+5)(s+6)(s^2+2s+5) + K\,(2-s)(s+3)(s^2-2s+10) = 0.
$$

The loop transfer function $KP(s)$ is non-minimum-phase and has relative degree 3.

Define $N_{\infty}$ as the number of closed-loop poles in the open right half-plane, $\mathrm{Re}\,s>0$, counted with multiplicity, for all sufficiently large $K$. This number is constant for large $K$.

Find $N_{\infty}$. Give it as an integer. Justify it by accounting separately for:
- the closed-loop poles that tend to finite open-loop zeros, and
- the closed-loop poles that tend to infinity.

In the second part, state the asymptote angles and the asymptote centroid you use.

=== Q3-051 ===
Consider the unity negative-feedback loop with loop transfer function

$$
L(s) = \frac{K e^{-sT}}{(s+1)(s+2)}, \qquad K = 2,\quad T = 0.5\ \text{s}.
$$

Define the phase-crossover frequency $\omega_{pc} > 0$ as the frequency where $\arg L(j\omega) = -\pi$ rad, with the phase taken as the continuous function $\arg L(j\omega) = -\omega T - \arctan\omega - \arctan(\omega/2)$. (This phase is strictly decreasing in $\omega$, so exactly one such frequency exists.) Define the gain margin as $GM_{dB} = -20\log_{10}|L(j\omega_{pc})|$.

Find $GM_{dB}$ in decibels, to 4 significant figures.

=== Q3-052 ===
A unity negative-feedback loop has the plant

$$
P(s) = \frac{30}{(s+1)(s+3)(s+5)}
$$

and a proportional controller $C(s) = K$ with $K > 0$. The loop transfer function is $L(s) = K\,P(s)$.

Use these definitions:

- The gain crossover frequency $\omega_{gc} > 0$ is the frequency where $|L(j\omega_{gc})| = 1$.
- The phase margin is $\varphi_m = 180^\circ + \arg L(j\omega_{gc})$. The phase of $L(j\omega)$ is taken as the continuous function that starts at $0^\circ$ at $\omega = 0$.
- The phase crossover frequency $\omega_{pc} > 0$ is the frequency where $\arg L(j\omega_{pc}) = -180^\circ$.
- The gain margin is the ratio $g_m = 1/|L(j\omega_{pc})|$. It is a plain number, not in dB.

Answer three stages in order:

(a) Find the frequency $\omega_{gc}$ (in rad/s) at which the phase margin is exactly $45^\circ$, i.e. where $\arg L(j\omega) = -135^\circ$.

(b) Find the gain $K > 0$ that places the gain crossover at that frequency, so that $\varphi_m = 45^\circ$ exactly.

(c) With that $K$, find the gain margin $g_m$.

Give each of $\omega_{gc}$, $K$ and $g_m$ as a decimal to 4 significant figures.

(For $K > 0$ the phase of $L(j\omega)$ decreases monotonically from $0^\circ$ to $-270^\circ$. Each of the three quantities is therefore unique.)

=== Q3-053 ===
A unity negative-feedback loop has loop transfer function

$$
L(s) = \frac{12}{s(s+1)(s+4)},
$$

so the closed-loop transfer function from reference $r$ to output $y$ is $T(s) = \dfrac{L(s)}{1+L(s)}$.

Define the resonant peak $M_r = \max_{\omega \geq 0} |T(j\omega)|$ and the resonant frequency $\omega_r$ (in rad/s) as the frequency $\omega \geq 0$ at which this maximum is attained. For this system the maximum is attained at exactly one frequency.

(a) Confirm that the closed loop is stable.
(b) Find $\omega_r$ and $M_r$ (as an absolute gain, not in dB). Give each as a decimal to 4 significant figures.

=== Q3-054 ===
Consider the single-input, single-output linear system $\dot x = Ax + Bu$, $y = Cx$ with state $x \in \mathbb{R}^4$, written in block upper-triangular form

$A = \begin{bmatrix} A_{11} & A_{12} \\ 0 & A_{22} \end{bmatrix}$, with $A_{11} = \begin{bmatrix} -1 & 1 \\ 0 & -2 \end{bmatrix}$, $A_{12} = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}$, $A_{22} = \begin{bmatrix} -3 & 0 \\ 1 & 2 \end{bmatrix}$,

so that

$A = \begin{bmatrix} -1 & 1 & 1 & 0 \\ 0 & -2 & 0 & 1 \\ 0 & 0 & -3 & 0 \\ 0 & 0 & 1 & 2 \end{bmatrix}$, $B = \begin{bmatrix} 1 \\ 0 \\ 0 \\ 3 \end{bmatrix}$, $C = \begin{bmatrix} 3 & -1 & 2 & 0 \end{bmatrix}$.

Definitions: an eigenvalue $\lambda$ of $A$ is called *controllable* if $\operatorname{rank}\,[\lambda I - A \;\; B] = 4$, and *uncontrollable* otherwise. It is called *observable* if $\operatorname{rank}\begin{bmatrix} \lambda I - A \\ C \end{bmatrix} = 4$, and *unobservable* otherwise.

Give (a) the set of **all** controllable eigenvalues of $A$, and (b) the set of **all** observable eigenvalues of $A$. Each set may contain any number of eigenvalues, from zero to four. Give your answers as sets of exact integers.

=== Q3-055 ===
A plant has the transfer function

$$
P(s) = \frac{4}{s+3}.
$$

It is controlled in a unity negative-feedback loop. The error is $e = r - y$, and the control signal is $U(s) = C(s)E(s)$. The controller is a PID controller whose derivative term has a first-order filter:

$$
C(s) = k_p + \frac{k_i}{s} + \frac{k_d\, s}{1 + T_f s}, \qquad T_f = \frac{1}{20}.
$$

Here $T_f$ is fixed. The three gains $k_p$, $k_i$, $k_d$ are free real parameters.

The closed-loop characteristic polynomial is defined as the numerator of $1 + P(s)C(s)$ after it is written as a single fraction with denominator $s(s+3)(1+T_f s)$, with no cancellation. This polynomial has degree 3.

Find all triples $(k_p, k_i, k_d)$ for which the closed-loop poles (the roots of this polynomial) are exactly at $s = -2$ (double) and $s = -30$. That is, the monic characteristic polynomial must equal $(s+2)^2(s+30)$.

Give each gain as an exact rational number, and state how many such triples exist.

=== Q3-056 ===
A first-order plant has the scalar state equation

$$
\dot{x}(t) = x(t) + 2\,\big(u(t) + d(t)\big), \qquad y(t) = x(t),
$$

where $u$ is the control input and $d$ is a load disturbance that enters at the plant input. The reference is $r(t) = 0$ for all $t$. The tracking error is $e(t) = r(t) - y(t)$.

Integral action is added through the integrator state $z$, defined by $\dot{z}(t) = y(t) - r(t)$. The controller is the state feedback

$$
u(t) = -k_1\,x(t) - k_2\,z(t),
$$

with real constant gains $k_1, k_2$.

(a) Find the gains $k_1$ and $k_2$ that place both closed-loop eigenvalues of the augmented system (state $(x, z)$) at $-3 \pm 2j$.

(b) Use the gains from (a). Find the closed-loop transfer function $G_{ed}(s) = E(s)/D(s)$ from the load disturbance $d$ to the error $e$.

(c) The system starts at rest with $x(0) = 0$ and $z(0) = 0$. A unit step load disturbance $d(t) = 1$ for $t \geq 0$ is applied. Find the peak error magnitude $\max_{t \geq 0} |e(t)|$. Give an exact expression, and also give its value as a decimal to 4 significant figures.

=== Q3-057 ===
A continuous-time plant has transfer function $G(s) = \dfrac{4}{s(s+1)}$. It is controlled by a computer with sampling period $T = 0.5$ s. A zero-order hold (ZOH) applies the control and an ideal sampler measures the output. The discrete-time proportional controller is $u[k] = K\,(r[k] - y[k])$ with $K > 0$. Negative unity feedback is used, and there are no other delays.

Work through the three stages in order.

(a) Find the ZOH-equivalent pulse transfer function $G_d(z) = (1 - z^{-1})\,\mathcal{Z}\{G(s)/s\}$. Write it as $G_d(z) = \dfrac{\beta_1 z + \beta_0}{(z-1)(z-e^{-T})}$ and give $\beta_1$ and $\beta_0$ numerically.

(b) Using your result from (a), write the closed-loop characteristic polynomial $z^2 + c_1(K)\,z + c_0(K)$.

(c) Define the equivalent continuous damping as follows. Take a closed-loop pole pair $z = \rho e^{\pm j\theta}$ with $0 < \theta < \pi$ and $0 < \rho < 1$. Map it with the principal logarithm, $s = \tfrac{1}{T}\ln z$. The damping is then $\zeta = -\operatorname{Re}(s)/|s|$. Find all gains $K > 0$ for which the closed loop has a complex-conjugate pole pair with equivalent continuous damping $\zeta = 0.5$. Give each such $K$ as a decimal to 4 significant figures.

=== Q3-058 ===
A continuous-time plant has transfer function

$$
G(s) = \frac{4(s+2)}{(s+1)(s+4)}.
$$

It is discretized with sampling period $T = 0.5$ s using the matched pole-zero method, defined here as follows:

1. Every finite pole $s = p$ of $G(s)$ is mapped to a discrete pole $z = e^{pT}$.
2. Every finite zero $s = q$ of $G(s)$ is mapped to a discrete zero $z = e^{qT}$.
3. $G(s)$ has exactly one zero at $s = \infty$, because its relative degree is 1. This zero is mapped to a discrete zero at $z = -1$.
4. A constant gain $K_d$ is chosen so that the DC gains match: $G_d(1) = G(0)$.

Write the result in the form

$$
G_d(z) = K_d \,\frac{(z - z_1)(z - z_2)}{(z - \pi_1)(z - \pi_2)},
$$

where every factor is monic in $z$. Thus $K_d = \lim_{z\to\infty} G_d(z)$, which is the first sample $h[0]$ of the discrete impulse response. Note that $K_d$ is **not** the DC gain of $G_d$ and is **not** the leading coefficient of $G(s)$.

(a) Give $G_d(z)$ exactly, with all poles, zeros and $K_d$ written in terms of exponentials.

(b) Give the numerical value of $K_d$ to 4 significant figures.

=== Q3-059 ===
Consider a unity negative-feedback loop with nominal plant and static controller

$$
P(s)=\frac{1}{(s+1)^2},\qquad C(s)=2 .
$$

The true plant has additive uncertainty, $P_\Delta(s)=P(s)+\Delta(s)$, where $\Delta(s)$ is any proper, real-rational, asymptotically stable transfer function. The loop is $y=P_\Delta u$, $u=C(r-y)$. "Closed-loop stable" means internally asymptotically stable: every closed-loop pole lies in the open left half-plane, so poles on the imaginary axis count as unstable. $\|\Delta\|_\infty=\sup_{\omega\in\mathbb{R}}|\Delta(j\omega)|$.

For a number $\gamma>0$, say the loop is *$\gamma$-robust* if it is closed-loop stable for **every** admissible $\Delta$ with $\|\Delta\|_\infty<\gamma$. The inequality is strict.

Determine the set of **all** $\gamma>0$ for which the loop is $\gamma$-robust. Give it as an interval with exact endpoints, and state explicitly whether each endpoint is included. Justify both directions: why every $\gamma$ in your set works, and why every $\gamma$ outside it fails.

=== Q3-060 ===
A plant has transfer function

$$
G(s) = \frac{8s}{(s+1)^4}
$$

with input $u$ and output $y$. It is connected to an ideal relay of output level $d = 2$ in a loop with reference $r = 0$.

**Sign convention (read carefully).** The sensor and relay introduce no sign inversion anywhere in the loop. The relay acts directly on the plant output:

$$
u(t) = +d\,\operatorname{sgn}\big(y(t)\big),
$$

where $\operatorname{sgn}(y) = +1$ for $y > 0$ and $-1$ for $y < 0$. There is no summing junction with a minus sign. In other words, this is positive feedback through the relay.

Use the describing-function method:

- The ideal relay is replaced by its describing function $N(a) = \dfrac{4d}{\pi a}$, where $a > 0$ is the amplitude of the sinusoid $y(t) \approx a\sin(\omega t)$ at the relay input.
- A predicted limit cycle $(\omega_0, a_0)$ with $\omega_0 > 0$ must satisfy harmonic balance *for the loop exactly as stated above*.
- A predicted limit cycle is called **stable** if two conditions hold when the relay is replaced by the constant gain $N(a)$:
  - for $a$ slightly larger than $a_0$, the resulting linear closed loop is asymptotically stable;
  - for $a$ slightly smaller than $a_0$, the resulting linear closed loop is unstable.

(a) Find all frequencies $\omega_0 > 0$ in rad/s and the corresponding amplitudes $a_0$ at which the describing-function method predicts an oscillation. Give each as an exact closed-form expression.

(b) For each predicted oscillation, state whether it is a stable limit cycle according to the definition above.

=== Q3-061 ===
A unity negative-feedback loop has open-loop transfer function

$$
L(s) = \frac{K\,(s+3)}{s\,(s+1)\,(s^2+4s+13)},
$$

with gain $K \geq 0$. The closed-loop poles are the roots of $1 + L(s) = 0$. As $K$ increases from $0$, a root-locus branch leaves the open-loop pole at $s = -2 + 3j$.

The angle of departure is the angle of the direction in which this branch leaves the pole. Measure it counterclockwise from the positive real axis, in degrees, and express it in the interval $(-180^\circ, 180^\circ]$.

Give:
(a) the angle of departure as an exact expression of the form $\pm \arctan(q)$ in degrees, where $q$ is a positive rational number in lowest terms;
(b) its decimal value in degrees to 4 significant figures.

=== Q3-062 ===
A plant is controlled by a computer with sampling period $h = 0.1$ s. The control signal is applied through a zero-order hold, so $u(t) = u(k)$ for $kh \leq t < (k+1)h$, and the output is sampled as $y(k) = y(kh)$.

Without its transport delay, the ZOH-sampled plant has the pulse transfer function

$$
G_0(z) = \frac{0.2z^2 + 0.5z - 0.1}{z^3 - 1.2z^2 + 0.47z - 0.06} = \frac{0.2z^2 + 0.5z - 0.1}{(z-0.5)(z-0.4)(z-0.3)}.
$$

The plant also has a pure transport delay of exactly $0.2$ s on its input. Because this delay is an integer multiple of $h$, the complete sampled plant is $G(z) = z^{-2}G_0(z)$.

The loop uses unity negative feedback: $e(k) = r(k) - y(k)$ and $U(z) = C(z)E(z)$, where $C(z)$ is a causal linear time-invariant controller. The controller is designed to meet all of the following requirements:

1. The closed loop is internally stable.
2. The transfer functions from $r$ to $y$ and from $r$ to $u$ are both polynomials in $z^{-1}$. This means the loop is deadbeat and ripple-free: after a step in $r$, both $y$ and $u$ become constant after finitely many samples.
3. For a step in $r$, the steady-state error is zero.
4. Among all designs satisfying 1–3, the polynomial from $r$ to $y$ has the least possible degree in $z^{-1}$.

All signals and states are zero for $k < 0$. A unit step is applied at $k = 0$, so $r(k) = 1$ for $k \geq 0$.

(a) Give the smallest integer $k^\ast$ such that $e(k) = 0$ for all $k \geq k^\ast$.

(b) Give the exact values, as fractions, of $u(0)$, $u(1)$, $u(2)$ and $u(3)$.

=== Q3-063 ===
A unity-gain negative-feedback loop has loop transfer function

$$
L(s) = P(s)C(s) = \frac{6\,(s+3)}{(s-2)(s+4)}.
$$

The loop forms the closed-loop transfer functions in the usual way, and the sensitivity function is defined as $S(s) = \dfrac{1}{1+L(s)}$. The open-loop system has one pole in the open right half-plane, at $s=2$.

(a) Verify that the closed-loop system is asymptotically stable.

(b) Compute the following quantity exactly:

$$
J = \int_{0}^{\infty} \ln\lvert S(j\omega)\rvert \, d\omega .
$$

Here $\ln$ is the natural logarithm, the integrand is not in decibels, and $\omega$ is angular frequency in rad/s. The integration runs over nonnegative frequencies only.

Note that $L(s)$ has relative degree one. Do not assume that $J$ equals $\pi$ times the sum of the unstable open-loop poles. Justify any formula you use.

Give $J$ as an exact closed-form expression, for example a rational multiple of $\pi$.
