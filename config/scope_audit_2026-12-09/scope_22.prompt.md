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

=== Q2-316 ===
A periodic switched linear system spends $t_1>0$ in mode $A_1$, then $t_2>0$ in mode $A_2$, without resets. Assume the matrices commute. Give a necessary and sufficient eigenvalue condition on $t_1A_1+t_2A_2$ for exponential stability, and justify using the one-period transition matrix.

=== Q2-317 ===
A nonlinear servo equilibrates where $x^3+b x=u$ with $b>0$. Let $x_*$ be its equilibrium at a fixed command $u$. Derive the local sensitivity $\partial x_*/\partial b$ at fixed $u$, expressed using $x_*,b$.

=== Q2-318 ===
A complex-conjugate closed-loop pole pair has negative real part. All pole coordinates are multiplied by the same positive scalar $c$ through a change of time scale. Explain algebraically whether the damping ratio of the pair changes.

=== Q2-319 ===
A nonlinear process obeys $\dot x=f(x)+g(x)u$, $y=h(x)$ on an interval where $h'(x)g(x)\ne0$. Design the unique static state feedback $u(x,v)$ that yields $\dot y=v$ for every virtual input $v$.

=== Q2-320 ===
Let $\dot x=Ax$ with a finite constant real matrix $A$ and nonzero initial state. Can the full state become exactly zero at a finite positive time? Justify using the state transition matrix, even when $A$ is Hurwitz.

=== Q2-321 ===
A discrete plant with a constant actuator bias has $x[k+1]=a x[k]+u[k]+b$, $b[k+1]=b[k]$, and only $y[k]=x[k]$ is measured without noise. The scalar $a$ and applied commands are known. Prove that any two consecutive outputs determine the unknown bias uniquely and give the reconstruction formula.

=== Q2-322 ===
For an asymptotically stable unforced continuous-time plant $\dot x=Ax$, $y=Cx$, suppose $A^TW+WA=-C^TC$. Prove the identity between $\int_0^\infty y^Ty\,dt$ and a quadratic form in $x(0)$, by differentiating the stored quadratic form.

=== Q2-323 ===
In $u=k(br-y)$, $y=P(s)(u+d)$, $k>0$, $b$ is a scalar command weight and $d$ a plant-input disturbance. At initial rest, explain algebraically whether changing only $b$ can alter the transfer from $d$ to $y$. Assume the closed loop is well posed.

=== Q2-324 ===
A stable plant has $P(s)=1/(s+a)^m$, $a>0$, where $m$ is a positive integer. The desired reference map is $M(s)=1/(s+b)^n$, $b>0$, with positive integer $n$. For which $n$, in terms of $m$, can a causal proper rational feedforward $F$ achieve $PF=M$ identically from rest? Permit direct feedthrough.

=== Q2-325 ===
A unit mass obeys $\ddot y=u$ with locally bounded actuator force. At a switching instant a continuous reference position has a nonzero jump in its first derivative. Can the output track that reference exactly on open intervals immediately before and after the switch as well as at the switch itself? Give yes or no and justify using the integral of force.

=== Q2-326 ===
In a digital controller the optimization variable is $v[k]=u[k]-u[k-1]$. Given $x[k+1]=Ax[k]+Bu[k]$, derive both block matrices of the augmented update for $z[k]=(x[k]^T,u[k-1]^T)^T$ with input $v[k]$.

=== Q2-327 ===
Two parallel controller states obey $\dot z_1=e$, $\dot z_2=e$ and influence the plant only through $u=z_1+z_2$. At constant reference the closed loop has an equilibrium. Explain why no individual equilibrium of the full state can be asymptotically stable, by constructing neighboring equilibria.

=== Q2-328 ===
A scalar plant obeys $\dot x=u$. At sample times a controller applies held input $u=-kx$ until the next sample. The interval can vary independently in $[h_-,h_+]$ with $0<h_-<h_+$. Find all real gains $k$ guaranteeing a single constant $q<1$ with $|x_{j+1}|\le q|x_j|$ for every interval and state.

=== Q2-329 ===
A pressure tank at a single measured steady point follows $0=u-a\sqrt h-bh$, with measured $h>0,u>0$ and unknown positive $a,b$. Can both leak coefficients be identified uniquely from that single operating point? Answer yes or no with a symbolic family of indistinguishable positive coefficients.

=== Q2-330 ===
For a real-rational loop transfer $L$, suppose $L(j\omega)$ is finite and nonzero throughout $[-\Omega,\Omega]$, with $L(0)>0$. Explain why the continuous unwrapped phase anchored to zero at DC is odd on that interval, including the role of the anchor.
