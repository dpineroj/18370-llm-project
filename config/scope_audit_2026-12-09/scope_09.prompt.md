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

=== Q2-121 ===
In normalized continuous time, two blocks at initial rest obey $v=G_1 u$, $y=G_2(v+d)$, $u=-10y$, where $G_1=(s+5)/(s-5)$ and $G_2=1/(s+5)$ in Laplace notation. Derive the reduced transfer from the interstage disturbance $d$ to the output $y$. Give the exact ratio $Y(s)/D(s)$ as a single fraction in $s$.

=== Q2-122 ===
In normalized continuous time a causal system at initial rest for $t<0$ obeys $y''+10y'+25y=\delta'(t)$, where the right side is the derivative of the unit Dirac impulse. Derive the response at strictly positive time. Give the exact expression for $y(t)$ for $t>0$.

=== Q2-123 ===
A unit-gain discrete delay reproduces its input exactly $d$ ticks later, where the integer delay lies in $0\leq d\leq 59$, inclusive. In separate steady runs apply unit cosines of phase zero at tick zero, at frequencies $2\pi/3$ and $\pi/2$ radians per tick. In each run only the output sample at tick zero is recorded: respectively $-1/2$ and zero. Which residues modulo 12 give all admissible delays? Give the complete set of least nonnegative residues as comma-separated integers in increasing order, enclosed in braces.

=== Q2-124 ===
A normalized actuator obeys $\dot x=u x$. Its nominal command is $u_0=0$ until time zero and $u_0=1$ thereafter, with $x_0(0)=5$. Linearize for $t>0$ about the resulting nominal trajectory. In the first-order perturbation equation for $\delta\dot x$, give the exact coefficient of $\delta u$ as a function of $t$.

=== Q2-125 ===
A normalized continuous-time plant satisfies $\dot x=-x+u$, $y=x+5u$ and instantaneous positive feedback $u=r+y/5$. At time zero $x(0)=0$ and $r(0)=1$. Does this interconnection admit a finite real pair of simultaneous values for $u(0),y(0)$? Answer true or false.

=== Q2-126 ===
The causal zero-state output has Laplace transform $Y(s)=1/s+5/(s^2+25)$. A prediction gives 1 for the ordinary limit of $y(t)$ as $t$ tends to infinity. Is that prediction valid? Answer true or false.

=== Q2-127 ===
In normalized time an unforced scalar system satisfies $\dot x=(-1+5\cos t)x$. Call it uniformly exponentially stable if some finite $M$ and $\alpha>0$ give $|x(t)|\leq M e^{-\alpha(t-t_0)}|x(t_0)|$ for every $t\geq t_0$. Is the zero solution uniformly exponentially stable? Answer true or false.

=== Q2-128 ===
The normalized positive-feedback model $\dot x=x^2$ starts at integer $x(0)=m$ with $-2\leq m\leq 6$. For which $m$ does its forward trajectory stay finite throughout the closed interval $0\leq t\leq 1/5$, including its endpoint? Give the set of integers in increasing order.

=== Q2-129 ===
A stable low-pass cascade has $G(s)=(5/(s+5))^6$, with time in seconds. Continue its unwrapped phase continuously from zero degrees at zero frequency along positive angular frequencies. At 5 rad/s give the signed phase in degrees as one integer.

=== Q2-130 ===
A normalized linear mechanical impedance has force-to-velocity ratio $Z(s)=1+k/(s+5)$. For sinusoidal velocity of unit peak amplitude the mean absorbed power is $\mathrm{Re}(Z(j\omega))/2$. Which integer gains in $-7\leq k\leq0$ give nonnegative mean power at every $\omega\geq0$, including zero under the stated formula? Give the integer set in increasing order.

=== Q2-131 ===
An unforced normalized two-state model obeys $\dot x_1=-5x_1+x_2$, $\dot x_2=-5x_2$. A second model obeys $\dot z_i=-5z_i$ for both states. Can an invertible constant linear change of state coordinates transform the first dynamics into the second? Answer true or false.

=== Q2-132 ===
A normalized sampled plant obeys $p[k+1]=p[k]+v[k]+u[k]$, $v[k+1]=v[k]$, with same-index sensor $y[k]=p[k]+2u[k]$. Commands are $u[0]=5$, $u[1]=0$ and measurements are $y[0]=11$, $y[1]=11$. Initialize a plant-copy observer at $k=0$ to reproduce both measurements exactly under these commands. Give its required initial velocity as one signed integer.

=== Q2-133 ===
A sampled PI servo transfers from manual output 15 V to automatic mode. In normalized signal units the first automatic command before integration is $u=2(r/2-y)+I$, in volts. The reference and measurement are both 5. Choose the stored integral contribution so that the switch produces no command jump. Give $I$ in volts as one integer.

=== Q2-134 ===
A normalized controller applies $u=5(r-y_m)-K s y_m/(1+s/5)$ in the Laplace domain. During a sensor bench test both the true output and reference are held at zero and measurement noise is added to $y_m$. Choose $K>0$ so the limiting magnitude from noise to command at infinite frequency equals 15. Give $K$ as one integer.

=== Q2-135 ===
Discretize $G(s)=25/(s+5)^2$ by the bilinear substitution $s=5(z-1)/(z+1)$, with no further gain scaling. Write the reduced result as a ratio of polynomials in $z$ with monic denominator. Give only the exact numerator as a polynomial in $z$.
