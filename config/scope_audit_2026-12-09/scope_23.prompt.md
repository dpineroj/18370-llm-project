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

=== Q2-331 ===
For $\dot e=-ae+d(t)$ with $a>0$ and arbitrary piecewise continuous disturbances $|d(t)|\le D$, $D>0$, find all $R\ge0$ such that the interval $[-R,R]$ is forward invariant for every allowed disturbance. Include equality.

=== Q2-332 ===
A closed-loop equation is $(s+a)^2+K=0$ with $a>0$ and $K\ge0$. Explain whether either root branch has a finite one-sided derivative $ds/dK$ at $K=0$; justify using a difference quotient.

=== Q2-333 ===
A plant is a cascade of two blocks. The actuator block maps the plant input $u_p$ to an internal signal $v$ by
$$
V(s)=\dfrac{1}{s-0.25}U_p(s)
$$
and the output block maps $v$ to the measured output $y$ by
$$
Y(s)=\dfrac{2(s-0.25)}{(s+1)(s+5)}V(s)
$$
A proportional controller closes a unity negative feedback loop: $u=3(r-y)$, and an input disturbance $d$ enters at the plant input, so $u_p=u+d$. With $r(t)=0$ for all $t$, zero initial conditions in every block, and $d(t)$ a unit step applied at $t=0$, find the value of the internal signal $v(t)$ at $t=5$ s. Give $v(5)$ as a single number to 4 significant figures.

=== Q2-334 ===
A signal flow graph has a source node $R$, internal nodes $X_{1}$, $X_{2}$, $X_{3}$, $X_{4}$ and an output node $Y$. It is given only by the following list of directed edges; there are no other edges.

- $(X_{1}\rightarrow X_{4})$ with gain $0.5$
- $(X_{3}\rightarrow X_{4})$ with gain $\dfrac{2}{s+2}$
- $(X_{2}\rightarrow X_{3})$ with gain $2$
- $(Y\rightarrow X_{4})$ with gain $-0.5$
- $(X_{4}\rightarrow Y)$ with gain $1$
- $(X_{2}\rightarrow X_{1})$ with gain $-0.5$
- $(X_{3}\rightarrow X_{2})$ with gain $0.2$
- $(X_{1}\rightarrow X_{2})$ with gain $\dfrac{1}{s+1}$
- $(R\rightarrow X_{1})$ with gain $1$

Each node signal other than $R$ is the sum of the signals on its incoming edges, and an edge carries its gain times the signal at its tail node. Let $T(s)=Y(s)/R(s)$; the closed loop is stable. Find the DC gain $T(0)$. Give $T(0)$ as a single number to 4 significant figures.

=== Q2-335 ===
A signal flow graph has a source node $R$, internal nodes $X_{1}$, $X_{2}$, $X_{3}$ and an output node $Y$. It is given only by the following list of directed edges; there are no other edges.

- $(X_{3}\rightarrow Y)$ with gain $\dfrac{1}{s}$
- $(X_{2}\rightarrow X_{3})$ with gain $2$
- $(R\rightarrow X_{3})$ with gain $0.7$
- $(X_{1}\rightarrow X_{2})$ with gain $\dfrac{1}{s+0.5}$
- $(X_{2}\rightarrow X_{1})$ with gain $-1$
- $(Y\rightarrow X_{3})$ with gain $-0.5$
- $(R\rightarrow X_{1})$ with gain $1$
- $(X_{3}\rightarrow X_{2})$ with gain $-0.2$

Each node signal other than $R$ is the sum of the signals on its incoming edges, and an edge carries its gain times the signal at its tail node. Written in lowest terms, $T(s)=Y(s)/R(s)$ has exactly one finite zero. Find that zero. Give it as a single real number to 4 significant figures.

=== Q2-336 ===
A plant with transfer function $G(s)=\dfrac{12}{s(s+2)}$ is placed in a negative feedback loop. The controller acts on $r-y_m$, where the measured output $y_m$ comes from a sensor with transfer function $H(s)=\dfrac{1}{0.1s+1}$ driven by the true output $y$, so $Y(s)=G(s)\left(R(s)-H(s)Y(s)\right)$. Time is in seconds. For the unit ramp reference $r(t)=t$ (for $t\geq 0$) and zero initial conditions, find the steady-state value of the true tracking error $e(t)=r(t)-y(t)$. Give it as a single number to 4 significant figures.

=== Q2-337 ===
The plant $G(s)=\dfrac{1}{(s+0.5)(s+5)}$ (time in seconds) is driven through a zero-order hold, and its output is sampled by an ideal sampler synchronized with the hold, with sampling period $T=0.1$ s. The resulting pulse transfer function $G(z)$ from the hold input sequence to the sampled output has exactly one finite zero. Find that zero. Give it as a single real number to 4 significant figures.

=== Q2-338 ===
A first-order system with cubic damping has state $x$, input $u$ and output $y$:
$$
\dot x=-x^{3}-0.5x+1u,\qquad y=x^{2}
$$
It operates at the equilibrium produced by the constant input $u_0=4$. Linearize the system about this equilibrium and find the small-signal DC gain $\delta y/\delta u$ of the linearized model (the steady-state change in $y$ per unit small constant change in $u$). Give it as a single number to 4 significant figures.

=== Q2-339 ===
A discrete-time loop with unity negative feedback has the loop transfer function
$$
L(z)=\dfrac{0.3z}{(z-1.2)(z^{2}-1.2z+0.64)}
$$
The table lists $L(e^{j\omega})$ for selected $\omega$ in $[0,\pi]$, including $\omega=0$, $\omega=\pi$ and every $\omega$ in $(0,\pi)$ at which the locus crosses the negative real axis; entries are rounded to 4 decimal places, and $L(e^{-j\omega})$ is the complex conjugate of $L(e^{j\omega})$.

| $\omega$ (rad/sample) | Re $L(e^{j\omega})$ | Im $L(e^{j\omega})$ |
|---|---|---|
| 0.0000 | -3.4091 | 0.0000 |
| 0.0500 | -3.2333 | -0.6634 |
| 0.3100 | -1.6731 | -1.1304 |
| 0.5400 | -1.6951 | -0.4382 |
| 0.6163 | -1.7303 | 0.0000 |
| 0.8700 | -0.4594 | 0.9161 |
| 1.1300 | 0.0550 | 0.4188 |
| 1.3600 | 0.0911 | 0.2141 |
| 1.6100 | 0.0827 | 0.1171 |
| 1.8700 | 0.0706 | 0.0685 |
| 2.1000 | 0.0622 | 0.0445 |
| 2.3600 | 0.0555 | 0.0275 |
| 2.6100 | 0.0513 | 0.0165 |
| 2.8400 | 0.0491 | 0.0087 |
| 3.1000 | 0.0480 | 0.0012 |
| 3.1416 | 0.0480 | 0.0000 |

Use the discrete-time Nyquist criterion $Z=N+P$, where $P$ is the number of poles of $L(z)$ with $|z|>1$ and $N$ is the net number of clockwise encirclements of $-1$ by $L(e^{j\omega})$ as $\omega$ increases from $-\pi$ to $\pi$. Find $Z$, the number of closed-loop poles (roots of $1+L(z)=0$) with $|z|>1$. Give $Z$ as a single integer.

=== Q2-340 ===
A feedback system is built from the following blocks and summing junctions, with signs exactly as written. The outer error is $e=r-1\,y$. An inner loop forms $v=e+0.2\,y_{1}$ (positive feedback) and $Y_{1}(s)=\dfrac{5}{s+4}V(s)$. A disturbance is subtracted after the inner loop, $w=y_{1}-d$, and the plant gives $Y(s)=\dfrac{3}{s+1}W(s)$. Time is in seconds. With zero initial conditions, the inputs are steps applied at $t=0$: $r(t)=4$ and $d(t)=1.5$ for $t\geq 0$. The closed loop is stable. Find the steady-state value of $y(t)$ as $t\to\infty$. Give it as a single number to 4 significant figures.

=== Q2-341 ===
A discrete-time system obeys the difference equation
$$
y[k]=-0.5\,y[k-1]+0.4\,y[k-2]+2\,u[k-1]-2\,u[k-2],\qquad k\geq 0
$$
with initial values $y[-1]=2$ and $y[-2]=-2$. The input is $u[k]=(-1)^{k}$ for $k\geq 0$, and $u[k]=0$ for $k<0$. Find $y[5]$. Give it as a single number to 4 significant figures.

=== Q2-342 ===
A two-state plant with state $x=(x_{1},x_{2})$ and input $u$ obeys
$$
\dot x_{1}=0.5x_{1}-3x_{2},\qquad \dot x_{2}=2x_{1}-3x_{2}+u
$$
so $\dot x=Ax+Bu$ with $B=(0,1)^{T}$. It is controlled by state feedback $u=-Kx$ with $K=(1,\alpha)$, that is $u=-x_{1}-\alpha x_{2}$, where $\alpha$ is real. The closed loop is stable when both eigenvalues of $A-BK$ have negative real part. The set of $\alpha$ giving a stable closed loop is an open interval $(\alpha_{1},\alpha_{2})$. Give the exact ordered pair $(\alpha_{1},\alpha_{2})$.

=== Q2-343 ===
A servo has $\dot x=-x+26u$, $\dot w=w+u$, $y=x$, and $u=r-y$. At zero initial state a unit step reference gives finite DC tracking gain. For the same unit step and zero initial state, does the unmeasured state $w(t)$ remain bounded? Answer yes or no.

=== Q2-344 ===
Between updates a scalar tracking error decays exponentially, halving every 5 s. At $t=5k$ let $e_k$ denote the error just before the update. The update instantaneously subtracts $g e_{k-1}$ from that error, after which exponential decay resumes. Choose $g>0$ for a repeated real discrete-time closed-loop pole. Give $g$ exactly.

=== Q2-345 ===
A mass obeys $5\ddot x+\dot x+125x=u$, with no force other than the spring, passive damper, and actuator represented here. The actuator obeys $\dot u+u=-k\dot x$. Give all real $k$ for which every internal pole has strictly negative real part.
