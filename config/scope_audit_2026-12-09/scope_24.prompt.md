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

=== Q2-346 ===
Two stable, strictly proper causal servo elements have unit DC gains and finite first impulse-response moments of 5 s and 7 s. Cascade them in the forward path of an internally stable unity negative feedback loop. Assuming the closed-loop impulse response $h$ has an absolutely integrable first moment, give the exact normalized mean lag $\int_0^\infty t h(t)\,dt / \int_0^\infty h(t)\,dt$.

=== Q2-347 ===
For unity negative feedback with $L(s)=K(s+z)/[s(s+10)]$, find the ordered pair $(K,z)$ of positive real design parameters for which the closed-loop characteristic polynomial has a repeated root at $s=-8$. Give exact values.

=== Q2-348 ===
For an internally stable unity negative feedback loop, $T=L/(1+L)$. At $\omega=4$ rad/s, $L(j\omega)=j$, $d\log |L(j\omega)|/d\omega=3$ s (natural logarithm), and the derivative of its continuously unwrapped phase is $-5$ s. Give the exact group delay $-d\arg T(j\omega)/d\omega$ at this frequency.

=== Q2-349 ===
Let $P(s)=p/(s+p)$ with $p>0$, $y=P u$, and $u=3(r-y-n)$ where $n$ is additive measurement noise. At $r=0$ require the squared magnitude of the noise-to-output transfer at 15 rad/s to be at most one tenth of its own squared DC magnitude. Give the full admissible range of $p$ in rad/s.

=== Q2-350 ===
A primary mass and an auxiliary mass obey $2\ddot x=-3x-k(x-z)-\dot x+f$ and $\ddot z=k(x-z)-2\dot x$. The velocity feedback terms use the primary velocity only. At initial rest choose $k>0$ to give the reduced transfer $X/F$ a zero at $s=5j$. Give all such $k$ exactly.

=== Q2-351 ===
A discrete-time observer error satisfies $e[k+1]=(A-LC)e[k]$ with $A=\operatorname{diag}(5,7)$, $C=(1,1)$ and $L=(\ell,-2\ell)^T$ for real $\ell$. Find all real $\ell$ for which the causal estimation error tends to zero for every initial error.

=== Q2-352 ===
In normalized units $\dot h=u^2-h$. At $h=36$ the nominal actuator alternates between $+6$ for the first half of each 2 s period and $-6$ for the other half. During both halves the perturbation law is $\delta u=-2\delta h$, with continuous level and fixed switching times. Give the exact one-period multiplier $\delta h(2)/\delta h(0)$ of the linearization for a nonzero initial perturbation.

=== Q2-353 ===
Two disks obey $\ddot\theta_1=-12(\theta_1-\theta_2)+u$ and $3\ddot\theta_2=12(\theta_1-\theta_2)-u$. An internal actuator applies $u=-3(\dot\theta_1-\dot\theta_2)$. With both angles measured relative to an inertial frame, is the origin of the full four-state autonomous system Lyapunov stable? Answer yes or no.

=== Q2-354 ===
A spring of stiffness 6 joins a wall to a massless junction at displacement $z$. A spring of stiffness 3 joins the junction to a mass of 0.5 at displacement $x$. An actuator exerts force $k x$ on the junction relative to ground, positive in the same direction as $x$ and $z$. A ground damper exerts $-\dot x$ on the mass. Give all real $k$ for which the zero equilibrium is asymptotically stable.

=== Q2-355 ===
For $P(s)=1/(s+2)$, define $y=P(d+u)$ and $u=-ky$. Let $d$ be a unit impulse from initial rest. Among real gains giving internal asymptotic stability, choose the unique $k$ minimizing $\int_0^\infty(y(t)^2+u(t)^2)\,dt$. Give the exact gain.

=== Q2-356 ===
In causal discrete time let $H(z)=(z+1)/(z^2-z/2)$ and close unity negative feedback with forward transfer $H$. From initial rest, does the ordinary series $\sum_{k=0}^\infty t[k]$ converge, where $t[k]$ is the closed-loop reference-to-output impulse response? Answer yes or no; ordinary convergence is meant even if an Abel limit exists.

=== Q2-357 ===
The straight-line (asymptotic) Bode magnitude plot of a loop transfer function, in dB versus $\log_{10}\omega$ with $\omega$ in rad/s, is flat at $40$ dB for $\omega\leq 1$; then has slope $-20$ dB/decade from $1$ to $5$ rad/s; then slope $-40$ dB/decade from $5$ to $50$ rad/s; then slope $-60$ dB/decade above $50$ rad/s. At what frequency does this straight-line plot cross $0$ dB? Give $\omega$ in rad/s to 4 significant figures.

=== Q2-358 ===
A three-state system with scalar input $u$ obeys
$$
\dot x_{1}=2x_{1}-3x_{2}-3x_{3}-2u,\quad \dot x_{2}=2x_{1}-x_{2}-2x_{3}+2u,\quad \dot x_{3}=-2x_{1}-2x_{2}+2x_{3}-2u
$$
Writing it as $\dot x=Ax+Bu$ with $x=(x_{1},x_{2},x_{3})$, is the pair $(A,B)$ controllable? Answer true or false.

=== Q2-359 ===
An autonomous two-state system obeys $\dot x_{1}=-3x_{1}-3x_{2}$ and $\dot x_{2}=-3x_{1}-4x_{2}$, and it is measured through the single output $y=x_{1}+c\,x_{2}$, where $c$ is a real constant. Find the positive value of $c$ for which the system is not observable from $y$. Give $c$ exactly.

=== Q2-360 ===
A closed loop with gain $K$ has characteristic polynomial
$$
s^{3}+2s^{2}+(5+K)s+(3K-4)
$$
It is called stable when every root has negative real part. The set of real $K$ giving a stable closed loop is an open interval $(K_{1},K_{2})$. Give the exact ordered pair $(K_{1},K_{2})$.
