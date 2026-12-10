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

=== Q2-151 ===
A sampled observer has normalized estimation error $e[k+1]=F e[k]$ and reported residual $r[k]=c e[k]$. The rows of $F$ are $(0,1,0),(0,0,6),(0,0,0)$ and $c=(0,1,-6)$. A logger stamps $r[k]$ with integer time $j=k+1$. For which stamps $1\leq j\leq5$ is the logged residual guaranteed zero for every initial error? Give the integer set in increasing order.

=== Q2-152 ===
A normalized plant follows $\dot x=-x+u$, $y=x+6u$, with known command $u=1$. Its observer obeys $\dot h=-h+u+2(y-h)$ and starts with $h(0)=x(0)$. True or false: because the autonomous error pole is minus three and the command is known, $h(t)-x(t)$ tends to zero. Answer true or false.

=== Q2-153 ===
A normalized flywheel obeys $\dot v=u$ and starts at $v(0)=2$. Design a velocity regulator $u=-k v$ with integer $0\leq k\leq 6$. It must bring speed asymptotically to zero and satisfy the inclusive energy limit $\int_0^\infty u(t)^2\,dt\leq 10$. Give all admissible integer gains in increasing order.

=== Q2-154 ===
At initial rest the normalized disturbance and command channels to a regulated output are $Y=e^{-3s}U/(s+1)+D/(s+1)$. A preview sensor gives $M=e^{6s}D$, where preview time is measured in seconds. Retain the stabilizing feedback path $U=-Y/2+F(s)M$. Derive the unique compensator that makes $Y/D$ identically zero. Give $F(s)$ as one exact expression.

=== Q2-155 ===
A plant with a pure transport delay is controlled with a proportional gain $K>0$ in unity negative feedback, so the loop transfer function is $L(s)=\dfrac{K e^{-0.5 s}}{s(s+1)}$ with time in seconds. The closed loop is stable for all sufficiently small $K>0$. Find the supremum of the gains $K$ for which the closed loop is stable. Give $K$ to 4 significant figures.

=== Q2-156 ===
A continuous plant $P(s)=\dfrac{1}{s(s+1)}$ (time in seconds) is driven through a zero-order hold and its output is sampled every $T=0.5$ s. A discrete proportional controller $u[k]=K\,e[k]$ closes a unity negative feedback loop at the sampling instants. The sampled closed loop is stable for all sufficiently small $K>0$. Find the supremum of the gains $K>0$ for which it is stable. Give $K$ to 4 significant figures.

=== Q2-157 ===
A plant $P(s)=\dfrac{s+2}{s(s-1)(s+6)}$ is controlled by a proportional gain $K>0$ in unity negative feedback (error $e=r-y$). Let $K^*$ be the gain such that the closed loop is asymptotically stable exactly when $K>K^*$. Report the ordered triple $(a,b,c)$ where $a=K^*$, $b>0$ is the frequency in rad/s of the closed-loop poles on the imaginary axis when $K=K^*$, and $c$ is the signed steady-state value of $e(t)$ for a unit ramp reference when $K=20$. Give exact values.

=== Q2-158 ===
A sampled plant has state update $x[k+1]=Ax[k]+Bu[k]$ with $A$ having rows $(1,2)$ and $(0,1/2)$ and $B=(0,1)^T$. Design state feedback $u[k]=-k_1x_1[k]-k_2x_2[k]$ that is deadbeat (both closed-loop eigenvalues at $z=0$). Report the ordered triple $(k_1,k_2,N)$, where $N$ is the smallest number of steps after which $x[N]=0$ for every initial state. Give exact values as an ordered triple.

=== Q2-159 ===
A plant $P(s)=\dfrac{1}{s(s+2)}$ is controlled by $C(s)=\dfrac{K(s+1)}{s+p}$ in unity negative feedback. Choose real $K$ and $p$ so that two of the three closed-loop poles are exactly $-2\pm 2j$. Report the ordered triple $(K,p,s_3)$ where $s_3$ is the remaining closed-loop pole. Give exact values.

=== Q2-160 ===
A closed-loop system has characteristic polynomial $p(s)=s^6+4s^4+5s^3-6s^2+20s-24$. Counting multiplicity, report the ordered triple $(a,b,c)$ where $a$ is the number of roots with positive real part, $b$ the number on the imaginary axis, and $c$ the number with negative real part. Give three integers.

=== Q2-161 ===
With zero initial conditions, the output of a feedback system has Laplace transform $Y(s)=\dfrac{s+3}{(s+1)^2(s^2+2s+5)}$, with time in seconds. Find $y(2)$, the output at $t=2$ s. Give it to 4 significant figures.

=== Q2-162 ===
A servo has closed-loop transfer function $T(s)=\dfrac{26}{(s+2)(s^2+2s+13)}$ with time in seconds, zero initial conditions and a unit step reference. Define the 2% settling time as the smallest $t_s$ such that $|y(t)-y_\infty|\leq 0.02\,|y_\infty|$ for all $t\geq t_s$, where $y_\infty$ is the final value. Compute this exact definition (not an envelope approximation). Give $t_s$ in seconds to 3 significant figures.

=== Q2-163 ===
A small satellite carries a reaction wheel of inertia $2\times10^{-3}$ kg m$^2$ and a star tracker accurate to $5$ arcseconds that updates at $10$ Hz; the attitude controller itself was designed separately and is not part of this question. In normalized units one attitude axis is modeled as $\dot x=Ax+Bu$, $y=Cx$ with $A$ having rows $(0,1)$ and $(0,0)$, $B=(0,1)^T$ and $C=(1,0)$. A full-order observer $\dot{\hat x}=A\hat x+Bu+L(y-C\hat x)$ with $L=(l_1,l_2)^T$ must place both estimation-error eigenvalues at $-4$ and $-5$. Report the ordered pair $(l_1,l_2)$. Give exact values.

=== Q2-164 ===
A quadcopter weighs $1.2$ kg, has four rotors, and runs on a $14.8$ V battery; its design brief asked for an overshoot below $10\%$, and an extra filter pole at $s=-20$ was considered during design but was not installed. After tuning, the altitude loop from commanded to actual altitude has closed-loop transfer function exactly $T(s)=\dfrac{13}{s^2+4s+13}$, with time in seconds and zero initial conditions. For a unit step command, compute the percent overshoot, defined as $100\,(y_{\max}-y_\infty)/y_\infty$. Give it to 4 significant figures.

=== Q2-165 ===
A packaging conveyor uses a belt of mass $40$ kg on rollers of radius $5$ cm; an earlier PI tuning gave $12\%$ overshoot and was replaced, and the position sensor has a bandwidth of $200$ Hz, far above the loop bandwidth. In normalized units the belt position obeys $Y(s)=\dfrac{4}{s(s+5)}\,(U(s)+D(s))$, where $D$ is a load at the plant input, and the current controller is the pure gain $U=10\,E$ with unity negative feedback, $E=R-Y$. Starting at time zero the reference is the ramp $r(t)=3t$ and a constant load $d(t)=0.5$ acts from the same instant. Find the steady-state value of $e(t)$, signed, to 3 significant figures.
