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

=== Q2-061 ===
At one specified frequency the nominal open-loop Nyquist point is $-1+15j$. Additive uncertainty permits every complex perturbation in the closed disk of radius $r\geq0$ centered at zero. Justify whether every allowed perturbed point stays at least 5 units from the critical point $-1$ by finding the limiting perturbation direction. End with the largest admissible $r$ as one integer.

=== Q2-062 ===
In normalized units a unity negative feedback system has open-loop transfer $L(s)=10(s+z)/[s(s+10)]$. The loop gain is fixed at exactly 10. Choose the positive zero parameter $z$ so that $s=-5$ is a pole of the closed-loop reference-to-output transfer $L(s)/(1+L(s))$. Give the exact value of $z$.

=== Q2-063 ===
A causal sampled servo at initial rest has one-sided z-transform $Y(z)/U(z)=(2z-1)/(z-1/6)$ for dimensionless input and output. A unit step is applied at sample $k=0$ and held thereafter. Does the first output sample $y[0]$ strictly exceed the limiting output as $k$ tends to infinity? Answer true or false.

=== Q2-064 ===
A normalized motor speed servo has negligible inductance. With speed $v$, current $i$ and command $r$, the balances are $2i+6v=r-v$ and $\dot v=i-2v$. Give the exact expression for $\dot v$ in terms of $r$ and $v$ only.

=== Q2-065 ===
A normalized angle servo obeys $\ddot q+2\dot q+6\sin q=u$ with torque limits $-2\leq u\leq2$, inclusive. At a constant commanded angle, zero tracking error requires a static equilibrium. Which integers $m=6\sin q$ permit such an equilibrium? Give the complete integer set in increasing order.

=== Q2-066 ===
A reverse-acting valve lowers pressure when its command increases. At fixed reference, its controller increases the valve command when measured pressure rises. The positive pressure sensor gain is 6. True or false: this controller action opposes a small upward pressure perturbation because the valve drives pressure downward. Answer true or false.

=== Q2-067 ===
A normalized cart obeys $6\ddot x=u+d$, where $d$ is an arbitrary smooth disturbance. An ideal acceleration feedback path sets $u=(6-2)\ddot x-x$. True or false: with this path connected, arbitrary initial position and velocity still define a unique second-order trajectory for every such disturbance. Answer true or false.

=== Q2-068 ===
A unity negative feedback servo has a strictly proper coprime open-loop transfer with 6 finite zeros counting multiplicity. The reference enters only at the error summing junction. Give the number of finite zeros of the reference-to-output transfer, counting multiplicity, as one integer.

=== Q2-069 ===
At initial rest a normalized servo has $P(s)=1/(s+6)$, $C(s)=2/s$, $U=C(R-Y)$ and $Y=PU$. Give the exact reference-to-actuator transfer $U(s)/R(s)$ as a single rational function.

=== Q2-070 ===
The normalized reference-to-output transfer of a servo with a parallel reference path is $T(s)=1/(s+2)+k/(s+6)$. For which integer $k$ between $-2$ and $2$ inclusive is the mode $e^{-6t}$ absent from the zero-state unit-step output? Give the complete integer set.

=== Q2-071 ===
At initial rest a stable inner servo has command-to-position transfer $T(s)=6/(s+6)$. Design a stable proper series command compensator $F(s)$ so that $T(s)F(s)=1/(s+1)$ identically. Give the reduced rational function $F(s)$.

=== Q2-072 ===
A positioning loop includes a pure transport delay of 6 seconds on its command link. True or false: a finite-dimensional continuous-time LTI state-space block can realize that link exactly for all inputs because a sufficiently long finite chain of first-order lags is itself an exact delay. Answer true or false.

=== Q2-073 ===
A stable unity-gain first-order position servo starts at rest and has closed-loop time constant 6 seconds. Its rise time for a positive reference step is measured from 10 to 90 percent of the final displacement. Give the exact rise time in seconds, allowing natural logarithms.

=== Q2-074 ===
A normalized closed-loop tracking error starts with zero initial error and obeys $\dot e+6e=e^{-6t}$ for $t\geq0$, where the right side is an injected load waveform. Give the exact expression for $e(t)$ in normalized time.

=== Q2-075 ===
A normalized position servo commands velocity directly, $\dot x=u$, with $|u|\leq2$. It starts at $x(0)=0$. For which integer deadlines $T$ from zero through 8, inclusive, can it reach $x=12$ by time $T$ using a piecewise constant command? Give the complete integer set in increasing order.
