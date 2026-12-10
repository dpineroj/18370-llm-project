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

=== Q2-091 ===
A feedback loop has exactly one phase crossing at minus 180 degrees, where its magnitude is minus 12 dB. A gain adjustment adds an integer number $m$ of dB uniformly at every frequency. Require at least 6 dB of gain margin after the change. Give the set of admissible integers from zero through 12 inclusive in increasing order.

=== Q2-092 ===
A stable unity negative feedback servo has $L(s)=6/(s+1)$. True or false: increasing frequency toward infinity moves the Nyquist point closer to the critical point than it is at the unity-magnitude crossover, even though the high-frequency loop magnitude is smaller. Answer true or false.

=== Q2-093 ===
A fully observable plant has 8 independent state coordinates. Two independent coordinates are measured directly with no noise. A reduced-order observer uses one observer state per unmeasured coordinate and copies the two measurements directly. Give the order of this observer as one integer.

=== Q2-094 ===
A normalized three-state control model starts at the zero state and obeys $\dot x_1=u$, $\dot x_2=x_1$, $\dot x_3=6x_1+2u$. For every reachable endpoint give $x_3$ as an exact expression in $x_1,x_2$.

=== Q2-095 ===
A normalized plant has $\dot x=-6x+u$ with known input $u$. The only measurement is $y=x+b$ with unknown constant bias $b$. True or false: the augmented state $(x,b)$ is observable from ideal output history even when both initial values are unknown. Answer true or false.

=== Q2-096 ===
A normalized two-state plant has $\dot x_1=-x_1$, $\dot x_2=-2x_2+u$. The feedback hardware permits $u=-k x_2$ for integer $k$ from zero through 6, inclusive. For which settings is the sum of the real parts of the two closed-loop poles strictly below $-5$? Give the integer set in increasing order.

=== Q2-097 ===
An exact-model observer-based continuous-time regulator has a single plant state. Both state feedback and observer error feedback place their individual poles at minus 6 per second. In plant-state and estimate error coordinates the joint system is triangular. True or false: the repeated joint pole guarantees two independent eigenvectors for every such regulator. Answer true or false.

=== Q2-098 ===
A speed servo uses a parallel PI controller. Its proportional gain is two in normalized units. Choose the positive integral gain so the proportional and integral contributions have equal magnitudes for sinusoidal error at 6 rad/s. Give the integral gain as one integer in normalized units.

=== Q2-099 ===
A normalized position plant has $\dot x=v$, $\dot v=-6v+u$. Design negative state feedback $u=-a x-b v$ so the closed-loop poles are $-p$ and $-2p$ for any specified $p>0$. Give the single controller law $u(x,v)$ as an exact expression in $x,v,p$.

=== Q2-100 ===
At initial rest a normalized plant is $P(s)=1/s$. The controller is $U=(6+1)(bR-Y)+6(R-Y)/s$, with scalar setpoint weight $b$. Design the reference path so the mode at $s=-6$ is absent from the reference response and the DC gain stays one. Give the resulting reduced reference controller $U/R$ with $Y$ held at zero, as a rational function of $s$.

=== Q2-101 ===
A normalized stage obeys $2\ddot x+6\dot x+x=u$. Its stabilizing feedback contributes zero command at zero tracking error and zero velocity error. Design a feedforward command for exact tracking of $x_d(t)=t^2$ with matching initial state. Give the exact feedforward input as a polynomial in $t$.

=== Q2-102 ===
A normalized loop-shaping design requires a first-order compensator $C(s)=k(s+2)/(s+p)$, $k,p>0$. Impose high-frequency gain one and DC gain 6. Give the designed compensator $C(s)$ as one reduced rational function.

=== Q2-103 ===
A continuous-time servo has an unforced closed-loop mode at minus 6 per second. With exact sampling at intervals of one second, give the corresponding discrete pole as an exact real number, allowing exponentials.

=== Q2-104 ===
A sampled servo uses a controller with one-sided transfer $U(z)/E(z)=2+6/(1-z^{-1})$, with zero prehistory. Let $a=e[k]$ and $b=e[k-1]$. Give the exact command increment $u[k]-u[k-1]$ as an expression in $a,b$.

=== Q2-105 ===
A sampled servo stores its commands in a shift register. At every tick it can output one delayed command, with the delay fixed at a nonnegative integer number of whole samples. True or false: this device alone implements an exact delay of 13 half-sample periods for arbitrary continuous command waveforms. Answer true or false.
