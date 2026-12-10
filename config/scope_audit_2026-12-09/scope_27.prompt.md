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

=== Q2-391 ===
Claim: every real polynomial of degree 4 whose coefficients are all strictly positive has all of its roots with negative real part. Is the claim true or false? Answer true or false.

=== Q2-392 ===
For $L(s)=\dfrac{13}{s+1}$, the set of frequencies $\omega>0$ with $|L(j\omega)|>1$ is an interval $(0,\omega_{c})$. Find $\omega_{c}$ in rad/s exactly.

=== Q2-393 ===
The signal $x(t)=e^{-1t}$ for $t\geq 0$ is sampled every $T$ seconds, giving $x[k]=x(kT)$. Using the one-sided transform $X(z)=\sum_{k=0}^{\infty}x[k]z^{-k}$, find $X(z)$ as a closed-form expression in $z$ and $T$.

=== Q2-394 ===
A sensor signal contains a pure sinusoid of 15 Hz. It is sampled ideally at 2000 samples per second. Will the sampled sequence show the sinusoid at its true frequency, rather than at a different (aliased) apparent frequency? Answer true or false.

=== Q2-395 ===
For the loop $L(s)=\dfrac{K(s+4)}{s(s+5)(s+8)}$ with $K>0$, claim: exactly 2 branches go to infinity along straight-line asymptotes as $K\to\infty$. Is the claim true or false? Answer true or false.

=== Q2-396 ===
Classify $C(s)=\dfrac{1(s+0.1)}{s+10}$ as a lead compensator or a lag compensator, meaning whether its phase $\angle C(j\omega)$ is positive or negative for every $\omega>0$. Answer with exactly one of: lead, lag.

=== Q2-397 ===
The continuous controller $C(s)=\dfrac{2}{s+1}$ is discretized with the backward-Euler substitution $s=\dfrac{z-1}{Tz}$, where $T>0$ is the sampling period. Give the resulting $C(z)$ as a single simplified rational expression in $z$ and $T$.

=== Q2-398 ===
Claim: discretizing any stable continuous-time rational transfer function (all poles with negative real part) with the forward-Euler substitution $s=\dfrac{z-1}{T}$ gives a stable discrete-time transfer function (all poles strictly inside the unit circle) for every sampling period $T>0$. Is the claim true or false? Answer true or false.

=== Q2-399 ===
Is the equilibrium $x=0$ of the scalar system $\dot x=-x^{3}$ asymptotically stable? Answer true or false.

=== Q2-400 ===
Claim: if $G_{1}(s)$ and $G_{2}(s)$ are proper rational transfer functions that are both BIBO stable, then the series connection $G_{1}(s)G_{2}(s)$ is also BIBO stable. Is the claim true or false? Answer true or false.

=== Q2-401 ===
The plant $P(s)=\dfrac{2}{(s+1)(s+3)}$ is controlled by a proportional gain $K$ in unity negative feedback. Find the gain $K>0$ for which the steady-state error $r-y$ to a unit step reference is exactly 0.04. Give $K$ exactly.

=== Q2-402 ===
A rotor with moment of inertia $J$ is connected to ground by a torsional spring of stiffness $k$ and a rotary viscous damper $b$, and is driven by an applied torque $\tau$. With zero initial conditions, find $\Theta(s)/T(s)$, where $\theta$ is the rotor angle and $T(s)$ the transform of $\tau$, as a simplified expression in $s$, $J$, $b$, $k$.

=== Q2-403 ===
Consider $\dot x=f(x)$ with $f$ continuously differentiable and an equilibrium $x^{*}$ with $f(x^{*})=0$. Claim: if every eigenvalue of the Jacobian at the equilibrium has negative real part, the equilibrium is locally asymptotically stable. Is the claim true or false? Answer true or false.

=== Q2-404 ===
For $G(s)=\dfrac{100(s+1)(s+20)}{s(s+8)(s^{2}+0.2s+1)}$, how many corner (break) frequencies appear in its asymptotic Bode magnitude plot, counting each distinct break frequency once? Give a single integer.

=== Q2-405 ===
Classify the system $\ddot y+4\dot y+1y=1u$ (input $u$, output $y$) as linear time-invariant, linear time-varying, or nonlinear. Answer with exactly one of: linear time-invariant, linear time-varying, nonlinear.
