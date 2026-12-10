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

=== Q2-466 ===
Claim: any two state-space realizations of the same proper rational transfer function have the same number of state variables. Is the claim true or false? Answer true or false.

=== Q2-467 ===
Claim: for the standard second-order system $\dfrac{\omega_{n}^{2}}{s^{2}+2\zeta\omega_{n}s+\omega_{n}^{2}}$ with fixed $0<\zeta<1$, doubling $\omega_{n}$ halves the percent overshoot of the unit step response. Is the claim true or false? Answer true or false.

=== Q2-468 ===
Claim: for a full-order Luenberger observer $\dot{\hat x}=A\hat x+Bu+L(y-C\hat x)$ of the exactly known plant $\dot x=Ax+Bu$, $y=Cx$, the estimation error $e=x-\hat x$ obeys $\dot e=(A-LC)e$ whatever the input $u(t)$ is. Is the claim true or false? Answer true or false.

=== Q2-469 ===
Claim: in a PID loop around a strictly proper plant, applying the derivative term to the measured output $y$ instead of to the error $e=r-y$ (with the same gains) removes the impulse-like spike (derivative kick) in the control signal at the moment of the step. Is the claim true or false? Answer true or false.

=== Q2-470 ===
Is the Nyquist plot of $G(j\omega)$, $-\infty<\omega<\infty$, for $G(s)=\dfrac{5}{(s+1)(s+4)}$ a circle in the complex plane (apart from possibly one missing point)? Answer true or false.

=== Q2-471 ===
For the double integrator $\dot x_{1}=x_{2}$, $\dot x_{2}=u$ with measurement $y=x_{1}$, the control $u=-k_{1}\hat x_{1}-k_{2}\hat x_{2}$ uses the estimate produced by the full-order observer $\dot{\hat x}=A\hat x+Bu+L(y-\hat x_{1})$ with gain $L=(\ell_{1},\ell_{2})^{T}$. Give the characteristic polynomial of the complete four-state closed-loop system (plant plus observer), expanded in $s$, as an expression in $s$, $k_{1}$, $k_{2}$, $\ell_{1}$ and $\ell_{2}$.

=== Q2-472 ===
The plant $\dot x=-ax+u$, $y=x$ is augmented with an integrator state $z$ obeying $\dot z=r-y$, and the control is $u=-kx+k_{i}z$. Give the closed-loop transfer function $Y(s)/R(s)$ as a simplified rational expression in $s$, $a$, $k$ and $k_{i}$.

=== Q2-473 ===
The plant $P(s)=\dfrac{1}{s+1}$ is driven by a proportional controller with gain $4$ whose output passes through an actuator that saturates at $\pm1$, so the plant input is the controller output clipped to $[-1,1]$. The loop has unity negative feedback and starts at rest. For the constant reference $r=2$, what is the steady-state output $y$? Give the exact value.

=== Q2-474 ===
The system $G(s)=\dfrac{1}{s+1}$ is driven by $u(t)=1+\sin t$ for $t\geq0$. Give its steady-state output $y_{ss}(t)$ (what remains after the transient decays) as an expression in $t$.

=== Q2-475 ===
A sampled system with sampling period $T=0.05$ s has a complex pole pair at $z=0.4\pm0.8j$. Mapping these poles back through $z=e^{sT}$ (principal branch, $|\operatorname{Im}s|<\pi/T$), what is the damping ratio $\zeta$ of the equivalent continuous-time pole pair? Give 4 significant figures.

=== Q2-476 ===
At what time $t>0$ does the unit step response of $G(s)=\dfrac{1-s}{(s+3)^{2}}$ reach its minimum (the bottom of its initial undershoot)? Give the exact value.

=== Q2-477 ===
For the unity-feedback loop $L(s)=\dfrac{K}{s(s+1)(s+10)}$, what is the infimum of the steady-state error to a unit ramp reference over all gains $K>0$ that keep the closed loop stable? Give the exact value.

=== Q2-478 ===
The stable discrete-time system $H(z)=\dfrac{0.5}{z-0.5}$ is driven by $u[k]=\cos(\pi k/4)$ for $k\geq0$. What is the amplitude of the steady-state output sinusoid? Give 4 significant figures.

=== Q2-479 ===
For the unity-feedback loop $L(s)=\dfrac{K}{(s+1)^{3}}$, the gain $K>0$ is chosen so that the gain margin is exactly $2$ (as a ratio, not in dB). What is the resulting steady-state error to a unit step reference? Give the exact value.

=== Q2-480 ===
For $L(s)=\dfrac{K}{s(s+8)}$ in unity negative feedback, $K$ is set so that the two closed-loop poles are critically damped. Using the 2% settling-time estimate $4/\sigma$, with $\sigma$ the distance of the closed-loop poles from the imaginary axis, what settling time does this give, in seconds? Give the exact value.
