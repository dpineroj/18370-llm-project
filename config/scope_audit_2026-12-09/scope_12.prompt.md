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

=== Q2-166 ===
A municipal water tank is monitored by a level sensor with $1$ mm resolution that reports every $2$ s, its inlet valve has a $2$ s stroke time, and the site logs show the pump was replaced last year. In dimensionless units (level and time both normalized, with all tank constants absorbed so the equation already includes them) the level obeys $\dot h=-2\sqrt{h}+u$ with $h>0$. The tank is to be held at the equilibrium level $h=4$. Report the ordered pair $(a,b)$ where $a$ is the constant inflow $u$ that holds this equilibrium and $b$ is the pole of the linearized model $\delta\dot h=b\,\delta h+\delta u$ about it. Give exact values.

=== Q2-167 ===
A pump-speed loop was first designed with a lead compensator that gave $45^\circ$ phase margin at $3$ rad/s; that compensator was removed, and the plant's actuator also has a speed rate limit of $50$ rpm per second that is never reached in small-signal operation. With only a positive gain $K$ in unity negative feedback, the root locus is that of $1+K\,L(s)=0$ with $L(s)=\dfrac{1}{s(s+3)(s+6)}$. As $K$ increases from zero, two branches cross into the right half-plane. Report the ordered pair $(a,b)$ with $a$ the gain at which they cross the imaginary axis and $b>0$ the crossing frequency in rad/s. Give exact values.

=== Q2-168 ===
A unity negative feedback loop has loop transfer function $L(s)=\dfrac{4}{s(s+2)}$. The sensitivity function is $S(s)=1/(1+L(s))$. Find the peak sensitivity $M_s=\max_{\omega\geq 0}|S(j\omega)|$. Give $M_s$ to 4 significant figures.

=== Q2-169 ===
A servo has closed-loop transfer function $T(s)=\dfrac{16}{s^2+4\sqrt{2}\,s+16}$, time in seconds. Define the bandwidth as the lowest frequency $\omega_B>0$ at which $|T(j\omega_B)|=|T(0)|/\sqrt{2}$. Give the exact bandwidth in rad/s.

=== Q2-170 ===
A unity negative feedback loop has $L(s)=\dfrac{10}{s+1}$, time in seconds. An output disturbance at $1$ rad/s is attenuated by the factor $|S(j1)|$, where $S=1/(1+L)$. Give $|S(j1)|$ exactly.

=== Q2-171 ===
A stable plant $G(s)=\dfrac{2}{s+1}$ is connected in feedback with an unknown stable linear block $\Delta$. By the small-gain theorem, the loop is stable for every such $\Delta$ whose H-infinity norm (peak gain over frequency) is strictly less than a bound $\gamma$. Give the largest bound $\gamma$ that this small-gain argument guarantees, exactly.

=== Q2-172 ===
A DC motor obeys $J\dot\omega=K i-b\omega$ and $L\dot i=V-Ri-K\omega$ with $J=0.01$, $b=0.1$, $K=0.01$, $R=1$ and $L=0.5$ in SI units. For a constant voltage $V$, the speed settles to $\omega_\infty=G_0 V$. Give the exact steady-state gain $G_0$ in rad/s per volt.

=== Q2-173 ===
An input voltage $u$ drives a resistor $R$ into node 1, which has capacitor $C$ to ground; node 1 connects through a second resistor $R$ to node 2, which has a second capacitor $C$ to ground, and the output is the node 2 voltage with no load. In normalized units $R=C=1$. Give the exact slower (closer to zero) pole of the transfer function from $u$ to the output.

=== Q2-174 ===
A $2$ kg cart moving on a level track is pushed by a constant force of $3$ N and resisted by viscous friction $0.5\,v$ N, where $v$ is its velocity in m/s. Starting from rest, report the ordered pair $(a,b)$ where $a$ is the terminal velocity in m/s and $b$ is the time constant of the velocity response in seconds. Give exact values.

=== Q2-175 ===
A system with zero initial conditions has $G(s)=\dfrac{2-s}{(s+1)(s+3)}$. For a unit step input, give the exact initial slope $\dot y(0^+)$ of the output.

=== Q2-176 ===
A system with zero initial conditions has impulse response $h(t)=3e^{-2t}-e^{-5t}$ for $t\geq 0$. Its transfer function has exactly one finite zero. Give that zero exactly.

=== Q2-177 ===
For the positive gain root locus of $1+K\,\dfrac{s+3}{s(s+1)(s+5)}=0$, consider the parts of the real axis that belong to the locus between finite poles and zeros (exclude any segment extending to minus infinity). Give their total length exactly.

=== Q2-178 ===
The plant $G(s)=\dfrac{3}{s+2}$ is discretized with a zero-order hold and sampling period $T=0.1$ s to obtain $G_d(z)$. Give the exact DC gain $G_d(1)$.

=== Q2-179 ===
A discrete-time plant $G(z)=\dfrac{1}{z-0.9}$ is controlled by the gain $K=0.25$ in unity negative feedback. For a unit step reference, give the exact final value of the output.

=== Q2-180 ===
A discrete-time closed loop has a complex pole pair $0.8\,e^{\pm j\pi/4}$. Its free response is a decaying sinusoid. Give the oscillation period measured in samples, exactly.
