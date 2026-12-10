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

=== Q2-301 ===
In $x[k+1]=Ax[k]+Bu[k]$, a slow controller issues $v[m]$ and the actuator applies $u[2m]=v[m]$, $u[2m+1]=-v[m]$. With $X[m]=x[2m]$, derive the lifted model in terms of $A,B$.

=== Q2-302 ===
For $\dot x=-ax+u$, $a>0$, the actuator applies $u(kT+t)=v_k e^{-at}$, $0\le t<T$. Derive the exact coefficient of $v_k$ in the sampled state update, as a function of $a,T$.

=== Q2-303 ===
Let $A$ generate an undamped planar rotation at frequency $\omega>0$ and let $B$ be a fixed nonzero input column. Under zero-order hold at $T=2\pi/\omega$, explain why the sampled input cannot change the state at sample times, despite the continuous system being controllable.

=== Q2-304 ===
Under the bilinear map $s=(2/T)(z-1)/(z+1)$, $T>0$, let $z=x+jy\ne-1$. For prescribed $\sigma>0$, give a real inequality in $x,y,T,\sigma$ equivalent to $\Re(s)<-\sigma$; leave it as a polynomial inequality.

=== Q2-305 ===
A sampled scalar plant satisfies $x[k+1]=a x[k]+b u[k-1]$ with $b\ne0$. At sample $k$, $x[k]$, $u[k-1]$, and the desired value $r[k+2]$ are known. Derive the unique command $u[k]$ that enforces $x[k+2]=r[k+2]$ in the nominal model.

=== Q2-306 ===
A scalar digital servo has errors $e[k+1]=(1-g)e[k]$ at constant reference, with real $g$. Find the full set of gains for which every positive initial error converges monotonically to zero without ever becoming negative. Permit reaching zero in a finite number of steps.

=== Q2-307 ===
An ideal unsaturated integrator in a position loop obeys $\dot z=r-y$. At constant $r$, a mechanical stop holds $y$ constant with $y\ne r$. Can this condition be an equilibrium of the full controller-plus-plant state? Give yes or no and explain using $z$.

=== Q2-308 ===
A relay-controlled planar plant has modes $(\dot x,\dot y)=(a,b)$ for $x<0$ and $(-c,d)$ for $x>0$, $a,c>0$. At $x=0$ use the convex combination of the two mode velocities whose normal component is zero. Derive the tangential sliding velocity $\dot y$.

=== Q2-309 ===
A reset compensator obeys $\dot z=e_0$ between events $T>0$ apart, where $e_0$ is a fixed real constant. At each event $z^+=q z^-$ with $|q|<1$. Derive the asymptotic post-reset state as a function of $e_0,T,q$.

=== Q2-310 ===
An integrator uses back-calculation $\dot z=k_i e+k_b(u-v)$, $v=k_p e+z$ with $k_i,k_b,k_p>0$. Suppose $e=e_0>0$ remains fixed and the actuator is held at its upper limit $u=M$. Derive the stationary integrator state in this regime.

=== Q2-311 ===
An actuator has ideal backlash of half-width $b>0$. At reversal it is in contact on the positive flank with motor position $m=y+b$ and fixed load position $y$. Ignoring elasticity and inertia during take-up, for what reverse motor travel distances $d\ge0$ has contact with the negative flank not yet occurred? Exclude the instant of first contact.

=== Q2-312 ===
A plant obeys $\dot y=-a y+u$, $a>0$, and the actuator limits $|\dot u|\le S$, $S>0$, with no amplitude bound. With consistent initial conditions and sinusoidal target $y=A\sin(\omega t)$, $\omega>0$, give all amplitudes $A\ge0$ admitting exact tracking for all time.

=== Q2-313 ===
For $\dot x=Ax+Bu$, $y=Cx$ with no direct feedthrough, use $u=v-Kx$. Show by an invertible block column operation why the values of $s$ at which the Rosenbrock matrix $[sI-A,-B;C,0]$ loses normal rank are unchanged by this feedback. Give the right multiplier.

=== Q2-314 ===
A square rational two-input two-output plant $G(s)$ has full normal rank. Swapping the two sensor channels gives $G_m=JG$ with $J=[0,1;1,0]$. At any finite $s_0$ where $G$ has no pole, explain whether this rewiring can create or remove a transmission zero defined by rank loss.

=== Q2-315 ===
A digital tracking compensator uses an internal model with a monic polynomial in the forward shift $E$, where $(Er)[k]=r[k+1]$. Design the lowest-degree monic polynomial $p(E)$ that annihilates every quadratic reference sequence $r[k]=a+bk+ck^2$ identically.
