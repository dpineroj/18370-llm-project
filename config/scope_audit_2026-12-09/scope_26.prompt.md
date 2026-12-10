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

=== Q2-376 ===
A system with transfer function $G(s)=\dfrac{1(s+1)}{(s+3)(s+6)}$ (time in seconds) starts from zero initial conditions and receives a unit impulse at $t=0$. Find its output $g(t)$ for $t>0$ as an exact expression in $t$.

=== Q2-377 ===
A closed loop is to behave as a standard second-order system $T(s)=\dfrac{\omega_{n}^{2}}{s^{2}+2\zeta\omega_{n}s+\omega_{n}^{2}}$ with damping ratio $\zeta=0.3$, and its $-3$ dB bandwidth (the frequency where $|T(j\omega)|$ first falls to $1/\sqrt{2}$) must be 20 rad/s. Find the required natural frequency $\omega_{n}$ in rad/s. Give it to 4 significant figures.

=== Q2-378 ===
A permanent-magnet DC motor has rotor inertia $J$, viscous friction $b$, armature resistance $R$, inductance $L$ and torque constant equal to back-emf constant $K$, all positive. Its equations are $J\dot\omega+b\omega=Ki$ and $L\dot i+Ri=v-K\omega$, with armature voltage $v$, current $i$ and speed $\omega$. With zero initial conditions, find $\Omega(s)/V(s)$ as a single simplified rational expression.

=== Q2-379 ===
A motor with rotor inertia $0.002\,\mathrm{kg\,m^{2}}$ drives a pure inertia load of $0.08\,\mathrm{kg\,m^{2}}$ through an ideal, lossless gear with ratio $n$ (the motor turns $n$ times per load turn). Friction and gear inertia are negligible. For a fixed motor torque, which ratio $n>0$ gives the largest load angular acceleration? Give $n$ exactly.

=== Q2-380 ===
A causal continuous-time LTI system has impulse response $h(t)=\dfrac{\sin(1t)}{t+1}$ for $t\geq 0$ and $h(t)=0$ for $t<0$. Is the system bounded-input bounded-output (BIBO) stable? Answer true or false.

=== Q2-381 ===
The loop $L(s)=\dfrac{K}{s(s+8)}$ is closed with unity negative feedback. The unit step response must overshoot its final value by at most 5 percent. The admissible gains form an interval $0<K\leq K_{\max}$. Find $K_{\max}$ to 4 significant figures.

=== Q2-382 ===
Consider the linear system
$$
\dot x_{1}=-4x_{1}-4x_{2}-3x_{3},\quad \dot x_{2}=-x_{1}-x_{2}-4x_{3},\quad \dot x_{3}=-x_{1}+2x_{2}-x_{3}
$$
Is the equilibrium at the origin asymptotically stable? Answer true or false.

=== Q2-383 ===
The loop $L(s)=\dfrac{K(s+4)}{s(s+3)}$ with $K>0$ is closed with unity negative feedback. The closed-loop poles are a complex-conjugate (non-real) pair exactly when $K_{1}<K<K_{2}$. Give the exact ordered pair $(K_{1},K_{2})$.

=== Q2-384 ===
The loop $L(s)=\dfrac{4}{s+3}$ (time in seconds) has a single gain crossover frequency. A pure time delay $e^{-\tau s}$ with $\tau=0.05$ s is inserted in series in the loop. Claim: compared with the loop without delay, $|L(j\omega)|$ decreases at every frequency $\omega>0$. Is the claim true or false? Answer true or false.

=== Q2-385 ===
The plant $P(s)=\dfrac{1}{(s+1)(s+5)}$ is controlled by $C(s)=10+\dfrac{k_{i}}{s}$ in unity negative feedback. The closed loop is stable exactly for $k_{i}$ in an open interval $(k_{1},k_{2})$. Give the exact ordered pair $(k_{1},k_{2})$.

=== Q2-386 ===
Two tanks are connected in series without interaction: inflow $q_{in}$ enters tank 1, tank 1 drains through a linear outlet into tank 2, and tank 2 drains through its own linear outlet. Tank $i$ has cross-sectional area $A_{i}$ and outlet flow $q_{i}=h_{i}/R_{i}$, with level $h_{i}$, so $A_{1}\dot h_{1}=q_{in}-q_{1}$ and $A_{2}\dot h_{2}=q_{1}-q_{2}$. With zero initial conditions, find the transfer function from $q_{in}$ to the level $h_{2}$ as a simplified expression in $s$, $A_{1}$, $A_{2}$, $R_{1}$, $R_{2}$.

=== Q2-387 ===
A mass of 0.2 kg rests on a frictionless surface and is attached to a wall by a linear spring. Choose the spring stiffness $k$ (in N/m) so that the free, undamped oscillation has frequency 0.5 hertz (cycles per second). Give $k$ exactly, in terms of $\pi$ if needed.

=== Q2-388 ===
Classify $G(s)=\dfrac{s + 6}{s^{2} + 12 s + 36}$ as strictly proper, proper but not strictly proper, or improper (after cancelling any common factors). Answer with exactly one of: strictly proper, proper but not strictly proper, improper.

=== Q2-389 ===
The plant $G(s)=\dfrac{10(s+3)}{(s+4)(s+7)}$ is placed in negative feedback with a unity sensor $H(s)=1$, so $Y(s)/R(s)=G/(1+GH)$. Claim: the zeros of $Y(s)/R(s)$ are exactly the zeros of $G(s)$. Is the claim true or false? Answer true or false.

=== Q2-390 ===
The system $G(s)=\dfrac{6(s+0.5)}{0.5(s+1)(s+6)}$ has unit DC gain. Starting from zero initial conditions it receives a unit step. Does its output ever exceed the final value 1? Answer true or false.
