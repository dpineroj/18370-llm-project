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

=== Q2-136 ===
An ideal undamped stage satisfies $\ddot x+25x=u$ in normalized time and starts from rest at zero position. A zero-order hold applies $u=1$ continuously, with sampling period $2\pi/5$. The sampled positions all equal zero. Is the continuous position identically zero throughout the first hold interval? Answer true or false.

=== Q2-137 ===
A displacement sensor with backlash has half-gap 5 mm. Its output stays fixed while the input is within 5 mm of the current output, then follows the moving input at exactly that separation. Input and output start at zero. The input moves continuously and monotonically to 15 mm, then reverses and moves monotonically to 9 mm. Give the final sensor output in mm as one integer.

=== Q2-138 ===
In normalized continuous time with zero initial conditions, a feedback test sets the plant input to $U(s)=R(s)-2Y(s)$, where $R$ is the reference and $Y$ is the physical output before the sensor gain. The exact measured reference-to-output transfer is $Y(s)/R(s)=8/(s+16)$. Give the plant transfer $Y(s)/U(s)$ as one reduced rational function of $s$.

=== Q2-139 ===
A normalized feedback test displaces the plant state and setpoint together: the local measurement is $y=x^2+xr$, and the test injects a signed perturbation $h$ along $(x,r)=(6+h,-6-2h)$. Give the exact coefficient of the term linear in $h$ in the actuator law $u=-g y$ as an expression in $g$.

=== Q2-140 ===
In normalized units a flywheel has prescribed inertia $J(t)=6+t$ and angular momentum $J(t)v(t)$. Net torque equals its time derivative. A servo commands torque $u=-2(v-1)+1$, with no other torques. For two trajectories subjected to this same control law, their initial speed difference at $t=0$ is one. Give their exact signed speed difference at $t\geq0$ as a function of $t$, using the same trajectory order as initially.

=== Q2-141 ===
At initial rest a normalized feedback experiment obeys $Y=(U+D)/(s+6)$ and $U=-2(Y+N)$. Here $D$ adds at the physical input and $N$ is an arbitrary unknown sensor disturbance. The logger provides $U$ and $M=Y+U/(s+1)$, not the controller's sensor reading. To recover $D$ exactly as $D=A(s)M+B(s)U$, give only the reduced rational coefficient $B(s)$.

=== Q2-142 ===
A normalized servo has $P(s)=1/s$, $C(s)=s/(s+6)$, $Y=PU$ and $U=C E-2Y$. Normally $E=R-3Y$. In a loop test the outer junction is opened, an independent $E$ is injected, and the inner loop stays closed. The analyzer reports the signed signal that would be subtracted, defined here as $-3Y/E$. Give that exact signed rational function of $s$.

=== Q2-143 ===
A position regulator has signed final value $-60$ mm. Its specified band is the closed interval whose endpoints are 90 and 105 percent of that signed final value, sorted after multiplication. At indices 0 through 5 respectively the recorded positions in mm are $-64,-63,-60,-54,-53,-61$. Give the integer set of indices whose samples lie inside the band; both endpoints count.

=== Q2-144 ===
A normalized servo actuator reports $u=2(r-y)+6\,d(r/2-y)/dt$. At a switch the reference jumps from $-2$ to $2$. The plant position is continuous, but the measured $y$ also includes a sensor reset and jumps from $1$ to $4$. All ordinary signals are bounded on each side. Give the signed area of the impulse in $u$ at that switch as one integer.

=== Q2-145 ===
A normalized position actuator has $\dot x=u$ and feedback $u=-(x+1)(x-2)(x-8)$. Before feedback starts a fixture sets the initialization $x(0^+)=2-x(0^-)$. Which integer pre-reset positions from $-2$ through 6, inclusive, lead to convergence to $-1$ under the post-reset dynamics? Give the integer set in increasing order.

=== Q2-146 ===
A normalized unity negative feedback servo has $L(s)=(s+2)/(s+6)$. An external multiplier $K$ scales this entire loop. The finite dial $d$ sets $K=1/d$; integer settings $-4\leq d\leq4$ are allowed except zero. Exclude settings at which the characteristic polynomial loses degree. For which settings is the finite pole on the root locus strictly to the left of $s=-6$? Give the integer set in increasing order.

=== Q2-147 ===
A normalized servo has $1+K L(s)=0$ with strictly negative real $K$ and $L(s)=(s+6)/[s(s+12)]$. At the candidate pole $s=-6+6j$ an adjustable series network supplies phase. Its magnitude can be chosen freely. Give the required added phase in degrees, with clockwise rotation positive and the representative in $(-180,180]$. Give one signed integer.

=== Q2-148 ===
At a test frequency a feedback analyzer reports the reciprocal loop value as two minus 6 times the imaginary unit. Its phasors use the opposite time convention to the controller, so the controller's reciprocal loop value is the complex conjugate of the report. Unity negative feedback reaches its critical point when the actual loop equals minus one. A complex gain error multiplies the nominal loop by one plus that error. Give the signed imaginary part of the critical gain error in the controller convention as one integer.

=== Q2-149 ===
In normalized time a unity negative feedback delay loop has $L(s)=(-6+2e^{-s}+2e^{-2s})/m$. For integers $1\leq m\leq 10$, identify all settings for which the Nyquist curve passes exactly through $-1$ at some angular frequency $0<\omega\leq\pi$. Use only those positive frequencies. Give the integer set in increasing order.

=== Q2-150 ===
A closed-loop regulator in normalized state coordinates has a simple mode with right eigenvector $(2,0)^T$ and left eigenvector $(3,-36)$; the other mode is distinct. A reset changes the state from $(1,2)^T$ to $(5,1)^T$. Give the signed change in the modal coefficient multiplying the displayed right eigenvector, after minus before, as one integer for this instance.
