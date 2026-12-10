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

=== Q2-526 ===
A sampled drive alternates two update laws indefinitely. At even ticks it uses $x_{k+1}=x_k/2+r$; at odd ticks it uses $x_{k+1}=-x_k/4+2r$, for fixed real command $r$. Find the unique initial state at tick zero that puts the drive immediately on its period-two steady response. Give $x_0$ as a function of $r$.

=== Q2-527 ===
Two stable experiments use the same unknown positive plant DC gain $p$ and sensor DC gain $h$. The measured physical output is $y$, and at equilibrium the actuator drives the plant with $g(r-hy)$. The measured ratios $y/r$ are $m$ at $g=1$ and $n$ at $g=2$. Both measurements are exact and compatible with finite positive gains. Eliminate $p$ and give $h$ as a function of $m,n$.

=== Q2-528 ===
Two signed motor commands produce total force $f=u+v$. A shared power converter permits precisely the commands satisfying $(u-v)^2+(u+2v)^2\leq b^2$, with $b>0$. The reachable forces form the closed interval $[-F,F]$. Derive its positive endpoint $F$ in terms of $b$.

=== Q2-529 ===
At a manual-to-automatic handoff the PI controller uses $u=2(r-q)+I$, $\dot I=3(r-q)$ and $\dot q=4(y-q)$. At the switching instant $r=2$, $\dot r=-1$ and $y=1$. The manual actuator command is $-1$ and its slope is zero. Both internal states can be initialized independently. Choose the ordered pair $(q(0),I(0))$ giving continuity of both command and first derivative. Give exact values.

=== Q2-530 ===
Three free modes have mutually distinct decay rates. Sensors report $y_1=x_1+2x_2$, $y_2=x_2+3x_3$ and $y_3=2x_1+x_3$. Design a static readout $w_1y_1+w_2y_2+w_3y_3$ that reproduces $x_2$ for every initial state and every time. Give the unique ordered triple of weights.

=== Q2-531 ===
A cart moving toward a target has $\dot x=v$ and, under full braking while $v>0$, $\dot v=-a-bv$ with $a,b>0$. The brake is released at the first instant of zero speed. At speed $v_0>0$, how much distance must remain to the target to stop exactly there under full braking? Give the exact distance in terms of $a,b,v_0$.

=== Q2-532 ===
At one frequency the loop value is $L=2\exp(j(\pi/2+\theta))$ with unknown phase error $-\delta\leq\theta\leq\delta$ and $0\leq\delta\leq\pi/2$. The sensitivity is $S=1/(1+L)$. Find the largest half-width $\delta$ for which $|S|\leq1/2$ for every permitted error. Give an exact value in radians.

=== Q2-533 ===
A unity negative feedback loop has $L(s)=K(s+b)/(s+a)^2$, with $b>a>0$. At small $K>0$, let $s_+(K)$ be the closed-loop pole with positive imaginary part. Derive the limit of $(\operatorname{Im}s_+(K))^2/K$ as $K$ decreases to zero. Express it in terms of $a,b$.

=== Q2-534 ===
For a unit mass $\ddot x=u$ on $0\leq t\leq T$, choose a real square-integrable acceleration minimizing $\int_0^T u(t)^2\,dt$. The initial position and velocity are zero; the final position is $d>0$ and the final velocity is zero. Give the unique minimizing waveform $u(t)$ up to equality almost everywhere, in terms of $d,T,t$.

=== Q2-535 ===
A PI actuator has raw command $v=P+I$, applied command $u=\min(v,U)$, and integrator law $\dot I=-a+b(u-v)$ with constants $a,b>0$. The proportional term $P$ and upper limit $U$ are constant throughout the experiment. Initially $v(0)=U+e$ with $e>0$. Derive the first time at which the raw command reaches $U$, in terms of $a,b,e$.

=== Q2-536 ===
A digital sensor samples real zero-mean noise $w_k$ with $\mathbb{E}[w_iw_j]=0$ for $i\ne j$ and $\mathbb{E}[w_k^2]=v>0$ for all integer indices. It reports $m_k=(w_k+w_{k-1})/2$. The controller differentiates those reports using $d_k=(m_k-m_{k-1})/T$ with $T>0$. Derive $\mathbb{E}[d_k d_{k-2}]$ as a function of $v,T$.

=== Q2-537 ===
A linear actuator obeys $\dot x_1=-2x_1+f$, $\dot x_2=-3x_2+f$ and $y=x_1+x_2$. The fault $f$ is an unknown real constant and the initial state is unknown. At one instant the exact output, slope and curvature are $p=y$, $q=\dot y$, and $r=\ddot y$. Eliminate the state and express $f$ solely in terms of $p,q,r$.

=== Q3-001 ===
A loop with unity negative feedback has the loop transfer function
$$
L(s)=\dfrac{5(s+3)(s+6)(s+8)}{(s-3)(s^{2}+0.3s+9)(s+0.5)}
$$
The table lists $L(j\omega)$ at selected frequencies, including every frequency $\omega>0$ at which the locus crosses the negative real axis; entries are rounded to 4 decimal places, and $L(-j\omega)$ is the complex conjugate of $L(j\omega)$.

| $\omega$ (rad/s) | Re $L(j\omega)$ | Im $L(j\omega)$ |
|---|---|---|
| 0.0000 | -53.3333 | 0.0000 |
| 0.6700 | -32.1804 | 10.6276 |
| 0.9000 | -28.0266 | 7.2406 |
| 1.4217 | -23.7741 | 0.0000 |
| 1.5000 | -23.5103 | -0.9882 |
| 2.1000 | -24.7686 | -8.8000 |
| 2.8000 | -66.6669 | -17.3307 |
| 2.8901 | -89.2543 | 0.0000 |
| 4.0000 | -0.6617 | 11.2448 |
| 5.6000 | -1.6399 | 2.7230 |
| 7.6000 | -1.2265 | 0.7487 |
| 10.0000 | -0.8106 | 0.1178 |
| 11.1255 | -0.6773 | 0.0000 |
| 17.0000 | -0.3137 | -0.1673 |
| 25.0000 | -0.1496 | -0.1600 |
| 33.0000 | -0.0868 | -0.1341 |

Use the Nyquist criterion $Z=N+P$, where $P$ is the number of poles of $L(s)$ in the open right half-plane and $N$ is the net number of clockwise encirclements of $-1$ by $L(j\omega)$ as $\omega$ increases from $-\infty$ to $+\infty$. Find $Z$, the number of closed-loop poles (roots of $1+L(s)=0$) in the open right half-plane. Give $Z$ as a single integer.

=== Q3-002 ===
A loop with unity negative feedback has the loop transfer function
$$
L(s)=\dfrac{100(s+1)}{(s^{2}+4)(s-1)(s^{2}+0.3s+2.25)(s^{2}+0.6s+9)(s+0.5)}
$$
The table lists $L(j\omega)$ at selected frequencies $\omega>0$, including every frequency $\omega>0$ at which the locus crosses the negative real axis; entries are rounded to 4 decimal places, and $L(-j\omega)$ is the complex conjugate of $L(j\omega)$.

| $\omega$ (rad/s) | Re $L(j\omega)$ | Im $L(j\omega)$ |
|---|---|---|
| 0.0980 | -2.4412 | 0.0435 |
| 0.1500 | -2.4071 | 0.0575 |
| 0.2200 | -2.3485 | 0.0614 |
| 0.3100 | -2.2674 | 0.0404 |
| 0.3933 | -2.2014 | 0.0000 |
| 0.4500 | -2.1672 | -0.0355 |
| 0.6400 | -2.1480 | -0.1774 |
| 0.9000 | -2.5033 | -0.3802 |
| 1.2513 | -5.2283 | 0.0000 |
| 1.4000 | -8.3501 | 3.6483 |
| 2.1000 | -6.2937 | -8.4671 |
| 2.8913 | -0.6851 | 0.0000 |
| 3.1000 | -0.3099 | 0.2382 |
| 4.4000 | 0.0001 | 0.0080 |
| 6.2000 | 0.0000 | 0.0004 |
| 8.7000 | 0.0000 | 0.0000 |

Use the Nyquist criterion $Z=N+P$ on the standard Nyquist contour: up the imaginary axis, closed by a large semicircle in the right half-plane, and indented by small semicircles of vanishing radius that pass to the right of each pole on the imaginary axis. Here $P$ is the number of poles of $L(s)$ in the open right half-plane and $N$ is the net number of clockwise encirclements of $-1$ by the image of that contour under $L$. Find $Z$, the number of closed-loop poles (roots of $1+L(s)=0$) in the open right half-plane. Give $Z$ as a single integer.

=== Q3-003 ===
A unity negative-feedback loop has $L(s)=(210-2s)/[(s-9)(s+21)]$. Set $S(s)=1/(1+L(s))$. Using the natural logarithm and angular frequency, evaluate $(2/\pi)\int_0^\infty \ln|S(j\omega)|\,d\omega$. Give one integer.
