### q2-d038

Labels: {'A': 'A1', 'B': 'B5', 'C': 'C2', 'D': 'D3'}

**Question:**

A pendulum with angle $\theta$ measured from downward vertical obeys $2\ddot\theta+3\dot\theta+10\sin\theta=u$ in SI units, with positive torque as written. Choose the constant actuator torque to hold it at rest at $\theta=\pi/6$. Give the exact torque in N m.

**Reference answer:** $5$

### q2-d042

Labels: {'A': 'A2', 'B': 'B2', 'C': 'C3', 'D': 'D2'}

**Question:**

In normalized time $\dot x_1=x_2$, $\dot x_2=-10x_1-7x_2+u$, and $y=6x_1+x_2$. Seek a nonzero exponential motion $(x_1,x_2,u)=(1,b,c)e^{zt}$ with identically zero output. Give the exact input waveform $u(t)$, allowing exponentials.

**Reference answer:** $4 e^{- 6 t}$

### q2-d046

Labels: {'A': 'A3', 'B': 'B4', 'C': 'C3', 'D': 'D3'}

**Question:**

An unforced mass obeys $\ddot x+10\dot x+25x=0$ in normalized units. Initially $x=1$ and the velocity $v$ is an integer between $-10$ and $10$, inclusive. Find all $v$ for which $x(t)$ is nonnegative and never increasing for every $t\geq0$. Give the complete integer set in increasing order, including any admissible endpoints.

**Reference answer:** $\{-5, -4, -3, -2, -1, 0\}$

### q2-d050

Labels: {'A': 'A4', 'B': 'B3', 'C': 'C1', 'D': 'D4'}

**Question:**

A real two-state unforced continuous-time linear system has simple eigenvalues plus and minus 5 times the imaginary unit, in inverse seconds. Is the origin Lyapunov stable, meaning sufficiently small initial states remain uniformly small for all future time? Answer true or false.

**Reference answer:** true

### q2-d055

Labels: {'A': 'A5', 'B': 'B6', 'C': 'C3', 'D': 'D1'}

**Question:**

For normalized unity negative feedback let $L(s)=K/[s(s+5)(s+10)]$. At positive gain $K_0=750$ there is a simple conjugate pair on the imaginary axis. Explain which way it crosses as gain increases: does the pair enter the right half-plane just above $K_0$? Justify with a local derivative or a stability test and end with true or false.

**Reference answer:** true

### q2-d059

Labels: {'A': 'A6', 'B': 'B6', 'C': 'C3', 'D': 'D4'}

**Question:**

A real stable causal device has positive DC gain, one pole at $-7$ and one real zero of unknown sign with absolute value 5 in inverse seconds. Only its magnitude at every angular frequency and its positive DC gain are measured. Can those data determine the sign of the zero? Justify by comparing the two candidate numerator magnitudes and end with true or false.

**Reference answer:** false

### q2-d063

Labels: {'A': 'A7', 'B': 'B4', 'C': 'C2', 'D': 'D2'}

**Question:**

An unforced normalized system obeys $\dot x_1=x_2$, $\dot x_2=14x_1+5x_2$. For which positive slope $m$ is $x_2=m x_1$ an invariant line for all initial states on that line? Give the exact $m$.

**Reference answer:** $7$

### q2-d067

Labels: {'A': 'A8', 'B': 'B5', 'C': 'C3', 'D': 'D3'}

**Question:**

A 2 kg primary mass on a 3 N/m spring is driven by a harmonic force at 5 rad/s. Attach a 1 kg auxiliary mass to the primary by an undamped spring of stiffness $k>0$. For the harmonic particular solution require exactly zero primary displacement amplitude and a nonzero auxiliary motion. Give the exact $k$ in N/m.

**Reference answer:** $25$

### q2-d072

Labels: {'A': 'A10', 'B': 'B2', 'C': 'C2', 'D': 'D1'}

**Question:**

With unity negative feedback around $G(s,a)=a/(s+a)$, let $T$ be the reference-to-output transfer. The scalar $a>0$ varies in both occurrences. Evaluate the normalized parameter sensitivity $(a/T)\partial T/\partial a$ at $a=5$. Give an exact rational function of $s$.

**Reference answer:** $\frac{s}{s + 10}$

### q2-d076

Labels: {'A': 'A5', 'B': 'B5', 'C': 'C2', 'D': 'D1'}

**Question:**

In normalized units a unity negative feedback system has open-loop transfer $L(s)=10(s+z)/[s(s+10)]$. The loop gain is fixed at exactly 10. Choose the positive zero parameter $z$ so that $s=-5$ is a pole of the closed-loop reference-to-output transfer $L(s)/(1+L(s))$. Give the exact value of $z$.

**Reference answer:** $\frac{15}{2}$

### q3-d020

Labels: {'A': 'A3', 'B': 'B3', 'C': 'C2', 'D': 'D1'}

**Question:**

The causal zero-state output has Laplace transform $Y(s)=1/s+5/(s^2+25)$. A prediction gives 1 for the ordinary limit of $y(t)$ as $t$ tends to infinity. Is that prediction valid? Answer true or false.

**Reference answer:** false

### q3-d024

Labels: {'A': 'A6', 'B': 'B4', 'C': 'C3', 'D': 'D1'}

**Question:**

A normalized linear mechanical impedance has force-to-velocity ratio $Z(s)=1+k/(s+5)$. For sinusoidal velocity of unit peak amplitude the mean absorbed power is $\mathrm{Re}(Z(j\omega))/2$. Which integer gains in $-7\leq k\leq0$ give nonnegative mean power at every $\omega\geq0$, including zero under the stated formula? Give the integer set in increasing order.

**Reference answer:** $\{-5, -4, -3, -2, -1, 0\}$

### q3-d028

Labels: {'A': 'A8', 'B': 'B5', 'C': 'C2', 'D': 'D1'}

**Question:**

A normalized controller applies $u=5(r-y_m)-K s y_m/(1+s/5)$ in the Laplace domain. During a sensor bench test both the true output and reference are held at zero and measurement noise is added to $y_m$. Choose $K>0$ so the limiting magnitude from noise to command at infinite frequency equals 15. Give $K$ as one integer.

**Reference answer:** $2$

### q3-d032

Labels: {'A': 'A2', 'B': 'B2', 'C': 'C2', 'D': 'D1'}

**Question:**

In normalized continuous time with zero initial conditions, a feedback test sets the plant input to $U(s)=R(s)-2Y(s)$, where $R$ is the reference and $Y$ is the physical output before the sensor gain. The exact measured reference-to-output transfer is $Y(s)/R(s)=8/(s+16)$. Give the plant transfer $Y(s)/U(s)$ as one reduced rational function of $s$.

**Reference answer:** $\frac{8}{s}$