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

=== Q2-076 ===
A normalized flywheel speed servo follows $\dot v=u$. A controller applies $u=6(1-v)$ from rest until $t=1$, after which its commanded torque is zero forever. True or false: the speed still converges to the original unit reference as $t$ tends to infinity. Answer true or false.

=== Q2-077 ===
A stable linear position servo starts from rest and has nonzero positive final gain. Its step response has a finite peak above its final value. True or false: multiplying a positive reference step by 6 preserves percent overshoot because both peak excess and final change scale by the same factor. Answer true or false.

=== Q2-078 ===
The poles of a continuous-time closed-loop system are a real pole at minus 8 and a conjugate pair with real part minus 6 and imaginary parts plus and minus two, all in inverse seconds. Define the decay margin as minus the spectral abscissa. Give the decay margin in inverse seconds as one integer.

=== Q2-079 ===
An unforced normalized mass obeys $\ddot x=u$ and the servo applies $u=-6x-2\dot x$. Write $v=\dot x$ and use $V=(v^2+6x^2)/2$. Give the exact expression for $\dot V$ in terms of $x,v$.

=== Q2-080 ===
A normalized positioning actuator obeys $\dot x=u$ and nonlinear feedback applies $u=-6x^3$. True or false: the Jacobian at the origin satisfies the sufficient test for local exponential stability that every eigenvalue have strictly negative real part. Answer true or false.

=== Q2-081 ===
A normalized autonomous closed loop has state equations $\dot x=-x+2y$, $\dot y=-y$. Test the candidate $V=x^2+k y^2$. For which positive integers $k$ through 6, inclusive, is $\dot V$ negative definite? Give the integer set in increasing order.

=== Q2-082 ===
A normalized servo alternates between two closed-loop matrices, each for one second, forever. Mode 1 has rows $(-1,6)$ and $(0,-1)$; mode 2 has rows $(-1,0)$ and $(6,-1)$. Start with mode 1. True or false: this periodic system is asymptotically stable because each mode has both poles at minus one. Answer true or false.

=== Q2-083 ===
A unity negative feedback loop has 8 finite open-loop poles and 6 finite open-loop zeros counting multiplicities, with no cancellations. Along the positive gain root locus, give the number of branches that escape to infinity as one integer.

=== Q2-084 ===
A normalized unity negative feedback loop has $L(s)=K(s+6)/s^2$, with positive real gain. Write a nonreal locus point as $s=x+jy$. Eliminate $K$ using the root-locus angle condition. Give $y^2$ as an exact polynomial in $x$ on the nonreal branches.

=== Q2-085 ===
A normalized unity negative feedback servo has $L(s)=K/[s(s+12)]$. Follow both positive-gain locus branches. At which integer gains $K$ from $32$ to $40$ inclusive do both roots lie in the strict vertical strip $-7<\mathrm{Re}(s)<-5$? Give the integer set in increasing order.

=== Q2-086 ===
A normalized unity negative feedback loop has $L(s)=K/[(s+6)^2(s+8)]$. True or false: at the double pole $s=-6$, both positive gain root-locus branches have vertical tangents as they leave at $K=0$. Answer true or false.

=== Q2-087 ===
A strictly proper rational unity negative feedback loop has three more poles than zeros and all its finite poles and zeros lie strictly to the left of minus 6 in normalized units. Its leading numerator and denominator coefficients are positive. True or false: all sufficiently large positive gain settings must stabilize the loop because every finite branch endpoint is stable. Answer true or false.

=== Q2-088 ===
A stable unity negative feedback loop has peak sensitivity magnitude 6 over all frequencies. Define the modulus margin as the minimum distance of its Nyquist curve from minus one. Give the exact dimensionless modulus margin as a ratio.

=== Q2-089 ===
A servo has normalized open-loop transfer $L(s)=6g/s^2$, with scalar gain multiplier $g>0$ and angular frequency in rad/s. Give the unique positive unity-magnitude crossover frequency as an exact expression in $g$, allowing square roots.

=== Q2-090 ===
A continuous-time servo has 6 right-half-plane open-loop poles, counting multiplicities, and none on the imaginary axis. The full Nyquist curve for unity negative feedback avoids minus one and winds around it 6 times counterclockwise. Using the convention that the signed clockwise count equals closed-loop minus open-loop right-half-plane pole count, True or false: the closed loop has no right-half-plane poles. Answer true or false.
