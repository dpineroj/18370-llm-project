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

=== Q2-256 ===
A negative gain root locus ($K<0$) has three open-loop poles and no finite zeros. Give the smallest positive angle, in degrees measured from the positive real axis, of its asymptotes.

=== Q2-257 ===
For the positive gain root locus of $1+\dfrac{K}{s(s^2+2s+2)}=0$, define the departure angle at the pole $p_0=-1+j$ as the angle of $s-p_0$, measured counterclockwise from the positive real axis in degrees in $(-180,180]$, for locus points $s$ leaving $p_0$ as $K$ increases from zero. Give the exact departure angle.

=== Q2-258 ===
Consider $s(s+3)+K(s+1)=0$ with $K<0$. Prove that the two closed-loop poles are real and of opposite signs for every such $K$, without solving for the poles explicitly. Explain what this implies for asymptotic stability.

=== Q2-259 ===
A unity negative feedback loop has $L(s)=\dfrac{K(s-1)}{(s+2)(s+3)}$ with positive gain $K$. Choose $K$ so that a closed-loop pole lies exactly at $s=0$. Give the exact $K$.

=== Q2-260 ===
A unity negative feedback loop has $L(s)=\dfrac{K}{s(s+2)(s+5)}$. With $K=10$, give the exact sum of the three closed-loop poles.

=== Q2-261 ===
Let $D(s),N(s)$ be real polynomials with $\deg D=5$, $\deg N=1$. The unique zero $z$ of $N$ satisfies $D(z)\ne0$. A root $s(K)$ of $D(s)+KN(s)=0$ tends to $z$ as $K\to+\infty$. Derive $\lim_{K\to\infty} K[s(K)-z]$ in terms of the polynomial data. Give the signed expression.

=== Q2-262 ===
A unity negative feedback loop has $L(s)=\dfrac{K(s+1)}{s(s+2)}$. True or false: the closed loop is asymptotically stable for every positive gain $K>0$. Answer true or false.

=== Q2-263 ===
An undamped closed loop has characteristic polynomial $s^4+5s^2+4$. True or false: the closed loop is asymptotically stable. Answer true or false.

=== Q2-264 ===
A closed-loop state matrix $A$ has rows $(-1,10)$ and $(0,-2)$. True or false: every eigenvalue of $A$ lies in the open left half-plane, so $\dot x=Ax$ is asymptotically stable. Answer true or false.

=== Q2-265 ===
A loop $P(s)=\dfrac{4}{s(s+2)}$ is augmented with the lag compensator $C(s)=\dfrac{s+0.1}{s+0.01}$, so $L=CP$. Give the velocity error constant $K_v=\lim_{s\to 0} sL(s)$ exactly.

=== Q2-266 ===
A stable unity negative feedback loop has $L(s)=\dfrac{10(s+1)}{s^2(s+5)}$. The reference is the parabolic input $r(t)=t^2/2$. Give the exact steady-state value of the error $e=r-y$.

=== Q2-267 ===
An integrator controller $K/s$ with $K>0$ must have magnitude $0$ dB at $10$ rad/s. Give the exact gain $K$.

=== Q2-268 ===
A signal-flow graph has nodes n1 to n6. The input R is applied at node n1 (n1 = R) and the output is Y = n6. Its directed branches, written from -> to: gain, are n1 -> n2: 1; n2 -> n3: $1/(s+1)$; n3 -> n4: $2/s$; n4 -> n5: $1/(s+2)$; n5 -> n6: 4; n6 -> n2: $-1$; n5 -> n3: $-2$; n2 -> n4: 1. Every node other than n1 takes the sum of the signals on its incoming branches. Give $Y(s)/R(s)$ as a single reduced fraction in $s$.

=== Q2-269 ===
A plant is known to have the form $G(s)=\dfrac{K}{s(s+a)}$ with positive constants $K$ and $a$. Two points read exactly off its Bode magnitude plot are $|G(j1)|=2\sqrt{5}$ and $|G(j2)|=5\sqrt{2}/4$, with frequencies in rad/s. Report the ordered pair $(K,a)$. Give exact values.

=== Q2-270 ===
Two parallel feedback paths have transfer functions $G_1=s/(s+a)$ and $G_2=a/(s+a)$, $a>0$. Each individual straight-line Bode magnitude has a corner at $a$. Explain, by adding complex transfer functions, whether the parallel sum must retain a corner there and why adding the two magnitudes in dB would give a different operation.
