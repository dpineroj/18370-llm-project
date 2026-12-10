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

=== Q2-361 ===
For the loop transfer function
$$
L(s)=\dfrac{K(s+a)}{s^{2}(s+2a)(s+7a)}
$$
with $K>0$ and a positive constant $a$, find the real-axis point where the root-locus asymptotes intersect (the asymptote centroid). Give it as a simplified expression in $a$.

=== Q2-362 ===
A designer wants a closed loop that behaves as a standard second-order system (two complex poles, no zeros, unit DC gain) and whose unit step response overshoots its final value by exactly 3 percent. What damping ratio $\zeta$ must the closed-loop poles have? Give $\zeta$ to 4 significant figures.

=== Q2-363 ===
Consider the loop transfer function $L(s)=\dfrac{K}{s(s+8)}$ used in unity negative feedback, with gain $K>0$. Claim: for every $K>0$ the phase margin of this loop is positive. Is the claim true or false? Answer true or false.

=== Q2-364 ===
A sampled-data closed loop has characteristic polynomial $z^{2}-0.2z-0.5$. The discrete closed loop is stable when both roots lie strictly inside the unit circle. Is this closed loop stable? Answer true or false.

=== Q2-365 ===
A unity-feedback servo has a type-1 loop with velocity error constant $K_{v}=2$ per second. A lag compensator $C(s)=\dfrac{s+z_{c}}{s+p_{c}}$ with its zero at $z_{c}=0.4$ rad/s is inserted in series, and nothing else changes. Choose the pole $p_{c}>0$ so that the new velocity error constant is exactly 3 times the old one. Give $p_{c}$ in rad/s as an exact number.

=== Q2-366 ===
A voltage source $v_{s}(t)$ drives a single series loop containing a resistor $R$, an inductor $L$ and a capacitor $C$ (all positive constants). With zero initial conditions, find the transfer function $V_{o}(s)/V_{s}(s)$, where $v_{o}$ is the voltage across the capacitor. Give it as a single simplified rational expression in $s$, $R$, $L$ and $C$.

=== Q2-367 ===
A plant $G(s)=\dfrac{K}{s+6}$, with $K$ a positive constant, is placed in a negative feedback loop whose sensor has transfer function $H(s)=\dfrac{1}{s+1}$, so the controller input is $r-y_{m}$ with $Y_{m}(s)=H(s)Y(s)$ and $Y(s)=G(s)(R(s)-Y_{m}(s))$. Find the closed-loop transfer function $Y(s)/R(s)$ as a single rational expression in $s$ and $K$, with the denominator expanded as a polynomial in $s$.

=== Q2-368 ===
A scalar system with constant input obeys $\dot x=-7x+x^{2}+1$. It has two real equilibria. Consider the smaller of the two. Is it asymptotically stable or unstable? Answer with exactly one of: asymptotically stable, unstable.

=== Q2-369 ===
A system has transfer function $G(s)=\dfrac{0.25s+1}{0.5s+1}$ with time in seconds. From zero initial conditions it receives a unit step input at $t=0$. Find its output $y(t)$ for $t>0$ as an exact expression in $t$.

=== Q2-370 ===
The loop transfer function $L(s)=\dfrac{K}{s(s+1)(s+5)}$, with $K>0$, is used in unity negative feedback. Two requirements must both hold: the closed loop must be stable (every closed-loop pole with negative real part), and the steady-state error to a unit ramp reference must be at most 0.5. The gains meeting both requirements are exactly those with $K_{1}\leq K<K_{2}$. Give the exact ordered pair $(K_{1},K_{2})$.

=== Q2-371 ===
Does every root of $s^{4}+4s^{3}+9s^{2}+10s+1$ have negative real part? Answer true or false.

=== Q2-372 ===
For $L(s)=\dfrac{K(s+10)}{s(s+1)}$ with a real constant $K$, find $|L(j\omega)|^{2}$ for $\omega>0$ as a single rational expression in $\omega$ and $K$.

=== Q2-373 ===
The plant $P(s)=\dfrac{3}{s}$ (time in seconds) is driven through a zero-order hold and its output is sampled every $T$ seconds by a sampler synchronized with the hold. A discrete proportional controller $u[k]=1.5\,e[k]$ with $e[k]=r[k]-y[k]$ closes the loop. Find the supremum of the sampling periods $T>0$ for which the sampled closed loop is stable. Give it in seconds as an exact number.

=== Q2-374 ===
A body with heat capacity $C$ receives heating power $P$ and loses heat by convection and radiation: $C\dot T=P-h(T-T_{a})-k(T^{4}-T_{a}^{4})$, where $T$ is its absolute temperature, $T_{a}$ the constant ambient temperature, and $C,h,k>0$. Linearize the model for small deviations about an equilibrium temperature $T_{0}$ and give the time constant of the linearized model, as an expression in $C$, $h$, $k$ and $T_{0}$.

=== Q2-375 ===
For the system $\dot x_{1}=-x_{1}+3x_{2}$, $\dot x_{2}=-3x_{1}-x_{2}^{3}$, consider $V(x)=x_{1}^{2}+x_{2}^{2}$. Claim: the time derivative $\dot V$ along trajectories is negative definite on a neighborhood of the origin (negative at every nonzero point of that neighborhood). Is the claim true or false? Answer true or false.
