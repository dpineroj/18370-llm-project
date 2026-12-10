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

=== Q2-031 ===
A pendulum with angle $\theta$ measured from downward vertical obeys $2\ddot\theta+3\dot\theta+10\sin\theta=u$ in SI units, with positive torque as written. Choose the constant actuator torque to hold it at rest at $\theta=\pi/6$. Give the exact torque in N m.

=== Q2-032 ===
A moving mass obeys $5\dot v+10v=u$ in SI units, where $v$ is velocity and $u$ is input force. Define normalized time $\tau=t/5$ and retain the same velocity and force units. Give $dv/d\tau$ as an exact expression in $u$ and $v$.

=== Q2-033 ===
A minimal causal continuous-time rational SISO transfer has 7 finite poles and 5 finite zeros, counting multiplicities, and a nonzero numerator. Can it have a nonzero instantaneous feedthrough from input to output? Answer true or false.

=== Q2-034 ===
At initial rest a continuous-time plant has $G(s)=(s+8)/[(s+5)(s+7)]$ in normalized units. For a unit impulse, what coefficient multiplies $e^{-5t}$ in the output for $t>0$? Give the exact signed coefficient.

=== Q2-035 ===
In normalized time $\dot x_1=x_2$, $\dot x_2=-10x_1-7x_2+u$, and $y=6x_1+x_2$. Seek a nonzero exponential motion $(x_1,x_2,u)=(1,b,c)e^{zt}$ with identically zero output. Give the exact input waveform $u(t)$, allowing exponentials.

=== Q2-036 ===
A stable underdamped second-order low-pass servo has positive DC gain, no zeros, and damped angular frequency 5 rad/s. Starting from rest, apply a positive unit step. Give the first peak time in seconds in exact form; pi is allowed.

=== Q2-037 ===
A continuous-time filter at initial rest has $G(s)=5/(s+5)$, with time in seconds. Its input is one from $t=0$ until the pulse ends at $t=2$ s, and zero thereafter. Give the exact output as a function of elapsed time $h=t-2>0$, allowing exponentials.

=== Q2-038 ===
An unforced mass obeys $\ddot x+10\dot x+25x=0$ in normalized units. Initially $x=1$ and the velocity $v$ is an integer between $-10$ and $10$, inclusive. Find all $v$ for which $x(t)$ is nonnegative and never increasing for every $t\geq0$. Give the complete integer set in increasing order, including any admissible endpoints.

=== Q2-039 ===
A servo initially at rest has a pure delay of 5 seconds followed by a stable first-order lag of time constant 2 s and unit DC gain. A unit step is commanded at time zero. For dimensionless tracking error (command minus output), give the exact integral of absolute error from zero to infinity in seconds.

=== Q2-040 ===
A dimensionless autonomous sampled system updates $(x,y)$ to $(g y,x/5)$, with real $g\geq0$. For every nonzero state require the Euclidean energy $x^2+y^2$ to decrease strictly on each tick. The admissible gains are $0\leq g<U$. Give the exact excluded upper endpoint $U$.

=== Q2-041 ===
An unforced unit mass obeys $\ddot x+5\dot x+7x=0$ in normalized units. Its mechanical energy satisfies $\dot E=-5\dot x^2$. Explain why examining instants with zero energy derivative alone is insufficient. For the derivative to remain zero for all future time, what must the initial displacement be? Justify using the equation of motion and end with its exact value.

=== Q2-042 ===
A real two-state unforced continuous-time linear system has simple eigenvalues plus and minus 5 times the imaginary unit, in inverse seconds. Is the origin Lyapunov stable, meaning sufficiently small initial states remain uniformly small for all future time? Answer true or false.

=== Q2-043 ===
For a continuous-time closed-loop transfer with constant nonzero numerator the denominator is $s^3+2s^2+25s+50$, with time in seconds. Its Routh array has a zero row. Use the preceding row to find the sustained sinusoidal mode. Give the positive frequency in rad/s exactly.

=== Q2-044 ===
A normalized unity negative feedback loop has $L(s)=K/[(s+7)((s+5)^2+1)]$. As positive gain increases from zero, does the pole initially at $-5+j$ move toward larger real part? Answer true or false.

=== Q2-045 ===
For normalized unity negative feedback let $L(s)=K/[s(s+5)(s+10)]$. At positive gain $K_0=750$ there is a simple conjugate pair on the imaginary axis. Explain which way it crosses as gain increases: does the pair enter the right half-plane just above $K_0$? Justify with a local derivative or a stability test and end with true or false.
