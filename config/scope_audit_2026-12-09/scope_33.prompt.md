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

=== Q2-481 ===
The plant $P(s)=\dfrac{1}{s+3}$ is controlled by $C(s)=1+\dfrac{4}{s}$ in unity negative feedback with reference $r=0$. A ramp disturbance $d(t)=t$ for $t\geq0$ is added at the plant input (the plant input is $u+d$). What is the steady-state value of the output $y$? Give the exact value.

=== Q2-482 ===
Is the unity-feedback loop $L(s)=\dfrac{K(s+3)}{s^{2}(s+1)}$ stable for every gain $K>0$? Answer true or false.

=== Q2-483 ===
For $\dot x=-4x+u$, $y=x$, with initial condition $x(0)=3$ and a unit step input $u(t)=1$ for $t\geq0$, give $y(t)$ for $t\geq0$ as an expression in $t$.

=== Q2-484 ===
The closed loop $T(s)=\dfrac{5}{s+5}$ is to be implemented digitally with sampling frequency $\omega_{s}=2\pi/T_{s}$ equal to 10 times its $-3$ dB bandwidth (both in rad/s). What sampling period $T_{s}$ in seconds does this give? Give 4 significant figures.

=== Q2-485 ===
A PD controller with a filtered derivative, $C(s)=k_{p}+\dfrac{k_{d}s}{\tau s+1}$ (all parameters positive), is used to limit noise amplification. Give its high-frequency gain $\lim_{\omega\to\infty}|C(j\omega)|$ as an expression in $k_{p}$, $k_{d}$ and $\tau$.

=== Q2-486 ===
For the system $\ddot y+y=u$, is $x=(y,\;2y)$ a valid choice of state vector, meaning that its value at any time, together with the input from then on, determines all future behavior? Answer true or false.

=== Q2-487 ===
A proportional controller $k_{p}$ is placed in unity negative feedback around $P(s)=\dfrac{1}{s+4}$ and chosen so that the closed-loop time constant is $0.1$ s. What is the resulting steady-state error to a unit step reference? Give the exact value.

=== Q2-488 ===
Classify the equilibrium $x=0$, $\dot x=0$ of $\ddot x+0.5\dot x+x^{3}-x=0$ by linearization. Answer with exactly one of: asymptotically stable, stable but not asymptotically stable, unstable.

=== Q2-489 ===
Classify the equilibrium $x=0$ of the time-varying system $\dot x=-\dfrac{x}{1+t}$ for $t\geq0$, with initial time $t_{0}=0$. Answer with exactly one of: exponentially stable, asymptotically stable but not exponentially stable, stable but not asymptotically stable, unstable.

=== Q2-490 ===
The system $\ddot y+3\dot y+2y=0$ starts from $y(0)=1$, $\dot y(0)=-2$. Give its Laplace transform $Y(s)$ as a simplified rational expression in $s$.

=== Q2-491 ===
The plant $P(s)=\dfrac{3}{(s+4)(s+1)}$ has no zeros. What is the smallest number of integrators (poles at $s=0$) that a controller $C(s)$ must contain so that the unity-feedback loop, if stable, tracks a unit step with zero steady-state error? Answer with exactly one of: 0, 1, 2, 3.

=== Q2-492 ===
Claim: inserting a pure time delay $e^{-sT}$ ($T>0$) in the sensor path of a stable negative-feedback loop whose forward path contains one free integrator (and the reference is compared with the sensor output) changes the steady-state error $r-y$ for a unit step reference, provided the loop stays stable. Is the claim true or false? Answer true or false.

=== Q2-493 ===
A sampled closed loop with sampling period $T=0.1$ s has a dominant real pole at $z=0.8$. Mapping it to the s-plane with $z=e^{sT}$ and using the 2% settling-time estimate $4/\sigma$, what settling time in seconds does this give? Give 4 significant figures.

=== Q2-494 ===
A mass $m$ moves on a line with viscous damping $b$ (friction force $-b\dot x$) and no spring. Initially at rest at $x=0$, it receives a force impulse of strength $I$ (units N$\cdot$s) at $t=0$. Give its final position $\lim_{t\to\infty}x(t)$ as an expression in $m$, $b$ and $I$.

=== Q2-495 ===
A stable first-order plant, initially at rest, has unit step response $y(t)=3(1-e^{-t})$ for $t\geq0$. The plant is then placed in a unity negative-feedback loop with no controller (controller gain 1). What is the time constant of the closed loop, in seconds? Give the exact value.
