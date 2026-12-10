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

=== Q2-211 ===
A PI controller is written $C(s)=K_p\left(1+\dfrac{1}{T_i s}\right)$ with gain $K_p=2$ and reset time $T_i=0.5$ s. Give the location of its zero in the $s$-plane exactly.

=== Q2-212 ===
A plant $P(s)=\dfrac{1}{s+1}$ is controlled by $C(s)=2+\dfrac{3}{s}$ in unity negative feedback with zero reference. A unit step disturbance enters at the plant input at $t=0$. The output returns to zero. Give the exact value of $\int_0^\infty y(t)\,dt$.

=== Q2-213 ===
A servo has closed-loop transfer function $T(s)=\dfrac{5}{s^2+2s+5}$ with time in seconds and zero initial conditions. For a unit step, give the exact time at which the output first reaches its final value.

=== Q2-214 ===
A plant $P(s)=\dfrac{10}{s+1}$ is driven by a unit gain controller acting on $r-2y$, because the sensor in the negative feedback path has gain $2$. For a unit step reference, give the exact steady-state value of $r-y$, the error measured against the true output.

=== Q2-215 ===
A continuous closed-loop pole at $s=-2$ is sampled with period $T$, so it maps to $z=e^{sT}$. Choose the sampling period so the discrete pole is $e^{-0.2}$. Give $T$ in seconds exactly.

=== Q2-216 ===
A sampled loop with period $T=0.1$ s has $L(z)=\dfrac{0.5}{z-1}$ in unity negative feedback. The reference is the sampled unit ramp $r[k]=kT$ (one unit per second). Give the steady-state error exactly.

=== Q2-217 ===
A discrete closed loop has characteristic polynomial $z^2+az+0.5$ with real $a$. Both roots lie strictly inside the unit circle exactly when $|a|$ is below a bound. Give that bound exactly.

=== Q2-218 ===
A cart obeys $\ddot x=u$ with state $(x,\dot x)$. It is discretized with a zero-order hold and period $T=0.2$ s, giving $x[k+1]=A_dx[k]+B_du[k]$. Give the first entry of $B_d$ exactly.

=== Q2-219 ===
For $G(s)=\dfrac{5(s+2)}{(s+1)(s+4)}$, give the DC gain $G(0)$ exactly.

=== Q2-220 ===
A zero-order hold with period $T=0.02$ s is approximated as a pure half-sample delay $e^{-sT/2}$. Give the phase lag it adds at $10$ rad/s, in degrees, to 4 significant figures.

=== Q2-221 ===
A realization of the root-locus plant $1/[s(s+1)(s+5)]$ has state $(x,\dot x,\ddot x)$ and dynamics $\dddot x+6\ddot x+5\dot x=u$. An observer uses the known input $u$ and only the velocity output $y=\dot x$. Can a constant output injection make every state estimation error decay exponentially? Justify by identifying an indistinguishable error trajectory.

=== Q2-222 ===
Write $G(s)=\dfrac{8}{2s+4}$ in the form $\dfrac{K}{\tau s+1}$. Report the ordered pair $(K,\tau)$ with $\tau$ in seconds. Give exact values.

=== Q2-223 ===
A control loop contains a pure time delay $e^{-0.1s}$ (time in seconds). Give the phase lag the delay adds at $5$ rad/s, in degrees, to 4 significant figures.

=== Q2-224 ===
A plant $P(s)=\dfrac{1}{s+2}$ is controlled by $C(s)=\dfrac{4}{s}$ in unity negative feedback, and a disturbance $d$ adds at the plant input. With the reference at zero, give $Y(s)/D(s)$ as a single reduced fraction in $s$.

=== Q2-225 ===
Call a stable rational transfer function minimum phase when all its poles and zeros lie in the open left half-plane. True or false: $G(s)=\dfrac{s-2}{(s+1)(s+3)}$ is minimum phase because both of its poles are in the open left half-plane. Answer true or false.
