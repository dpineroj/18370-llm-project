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

=== Q2-226 ===
A unity negative feedback loop has DC loop gain $L(0)=4$. Give the DC value of the complementary sensitivity $T=L/(1+L)$ exactly.

=== Q2-227 ===
A measured disturbance $d$ affects the output through $P_d(s)=\dfrac{1}{s+3}$ and the control input acts through $P(s)=\dfrac{2}{s+1}$, so $Y=Pu+P_dd$. The ideal feedforward $u=F(s)d$ with $F=-P_d/P$ cancels $d$. Give $F(0)$ exactly.

=== Q2-228 ===
Blocks $G_1=\dfrac{1}{s+1}$ and $G_2=\dfrac{2}{s+3}$ are connected in parallel (their outputs add), and the sum drives $G_3=\dfrac{1}{s}$ in series. Give the overall transfer function as a single reduced fraction in $s$.

=== Q2-229 ===
The scalar system $\dot x=-x+x^3$ has the equilibrium $x=0$. Find the largest $r>0$ such that every initial condition with $|x(0)|<r$ gives a solution that tends to zero. Give $r$ exactly.

=== Q2-230 ===
A forward path $G(s)=\dfrac{10}{s(s+2)}$ is closed by negative feedback through a sensor $H(s)=\dfrac{1}{s+5}$. Give the closed-loop characteristic polynomial as a monic polynomial in $s$.

=== Q2-231 ===
A system with zero initial conditions has transfer function $G(s)=\dfrac{1}{(s+1)^2}$. Every bounded input with $|u(t)|\leq 1$ for all $t$ produces an output with $|y(t)|\leq M$ for all $t$. Give the smallest such constant $M$ exactly.

=== Q2-232 ===
A stable system has $\dot x=Ax+Bu$, $y=Cx$ with $A$ having rows $(-1,0)$ and $(1,-2)$, $B=(1,0)^T$ and $C=(0,1)$. Give its DC gain exactly.

=== Q2-233 ===
A loop $L(s)=K/s$ with $K>0$ must satisfy the sensitivity specification $|S(j1)|\leq 0.1$ at $1$ rad/s, where $S=1/(1+L)$. Give the smallest admissible $K$ exactly.

=== Q2-234 ===
A scalar sampled system obeys $x[k+1]=\frac{1}{2}x[k]$. Its quadratic Lyapunov function $V=Px^2$ satisfies the discrete Lyapunov equation $aPa-P=-1$ with $a=\frac{1}{2}$. Give the exact value of $P$.

=== Q2-235 ===
Block $G_1=\dfrac{1}{s+1}$ has its own negative feedback loop with gain $H_1=2$, and block $G_2=\dfrac{1}{s}$ has its own negative feedback loop with gain $H_2=3$. The two closed inner loops are connected in cascade with no outer loop. Give the overall transfer function as a single reduced fraction in $s$.

=== Q2-236 ===
A closed loop has characteristic polynomial $s^3+a s^2+4s+2$ with real parameter $a>0$. Find the infimum of the values of $a$ for which the closed loop is asymptotically stable. Give the exact value.

=== Q2-237 ===
A pure integrator has transfer function $G(s)=1/s$ and impulse response $h(t)=1$ for $t\geq 0$. True or false: the integrator is BIBO stable because its impulse response is bounded. Answer true or false.

=== Q2-238 ===
For $\dot x=Ax$ with $A$ having rows $(0,1)$ and $(-2,-3)$, let $P$ be the symmetric solution of the Lyapunov equation $A^TP+PA=-I$. Give the exact value of the entry $P_{11}$ (first row, first column).

=== Q2-239 ===
A DC motor has armature resistance $2\ \Omega$, armature inductance $0.5$ H and torque constant $0.1$ N m/A, and is driven by a constant $12$ V supply. Its armature equation is $L\,di/dt=V-Ri-K\omega$ and its torque is $\tau=Ki$. With the shaft held at stall ($\omega=0$), give the steady torque in N m exactly.

=== Q2-240 ===
A first-order system starting at rest receives a step input. Its output settles at $8$ and passes through $4$ at $t=2$ s. Assuming the first-order form $y(t)=y_\infty(1-e^{-t/\tau})$, give the exact time constant $\tau$ in seconds.
