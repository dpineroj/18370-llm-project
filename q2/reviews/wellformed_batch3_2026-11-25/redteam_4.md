### q2-d039

Labels: {'A': 'A1', 'B': 'B2', 'C': 'C2', 'D': 'D3'}

**Question:**

A moving mass obeys $5\dot v+10v=u$ in SI units, where $v$ is velocity and $u$ is input force. Define normalized time $\tau=t/5$ and retain the same velocity and force units. Give $dv/d\tau$ as an exact expression in $u$ and $v$.

**Reference answer:** $u - 10 v$

### q2-d043

Labels: {'A': 'A2', 'B': 'B6', 'C': 'C3', 'D': 'D4'}

**Question:**

Two stable causal filters with nonnegative unit area impulse responses are cascaded at initial rest. Their first moments are 5 s and 7 s respectively. Justify the cascade mean lag using the convolution integral: what is the exact first moment of the combined impulse response in seconds? Give one line of convolution reasoning and end with the exact value.

**Reference answer:** $12$

### q2-d047

Labels: {'A': 'A3', 'B': 'B1', 'C': 'C2', 'D': 'D4'}

**Question:**

A servo initially at rest has a pure delay of 5 seconds followed by a stable first-order lag of time constant 2 s and unit DC gain. A unit step is commanded at time zero. For dimensionless tracking error (command minus output), give the exact integral of absolute error from zero to infinity in seconds.

**Reference answer:** $7$

### q2-d051

Labels: {'A': 'A4', 'B': 'B1', 'C': 'C2', 'D': 'D1'}

**Question:**

For a continuous-time closed-loop transfer with constant nonzero numerator the denominator is $s^3+2s^2+25s+50$, with time in seconds. Its Routh array has a zero row. Use the preceding row to find the sustained sinusoidal mode. Give the positive frequency in rad/s exactly.

**Reference answer:** $5$

### q2-d056

Labels: {'A': 'A6', 'B': 'B1', 'C': 'C1', 'D': 'D4'}

**Question:**

A stable filter has nonzero magnitude near 4 rad/s. Its unwrapped phase decreases locally at 5 radians per rad/s. Give the group delay at that frequency, defined as minus the phase derivative with respect to angular frequency, exactly in seconds.

**Reference answer:** $5$

### q2-d060

Labels: {'A': 'A7', 'B': 'B2', 'C': 'C2', 'D': 'D2'}

**Question:**

A dimensionless state-space sensor has no feedthrough and reads $y=x_1+5x_2$. The new coordinates are $z_1=x_1+x_2$ and $z_2=x_1-x_2$. Give the exact expression for $y$ in terms of $z_1,z_2$.

**Reference answer:** $3 z_{1} - 2 z_{2}$

### q2-d064

Labels: {'A': 'A8', 'B': 'B4', 'C': 'C2', 'D': 'D3'}

**Question:**

A damped stage in SI units obeys $2\ddot x+3\dot x+5x=F+u$. A constant load $F=15$ N is applied from rest, and position feedback gives $u=-kx$ with $k\geq0$. Require final displacement at most 1 m, inclusive. Give the exact smallest admissible $k$ in N/m.

**Reference answer:** $10$

### q2-d068

Labels: {'A': 'A9', 'B': 'B1', 'C': 'C1', 'D': 'D4'}

**Question:**

A cosine at 15 Hz is sampled at a uniform rate of 20 samples/s starting at time zero, with zero phase. Give the frequency in Hz of the identical sampled cosine in the closed baseband from zero to 10 Hz as one integer.

**Reference answer:** $5$

### q2-d073

Labels: {'A': 'A10', 'B': 'B3', 'C': 'C1', 'D': 'D3'}

**Question:**

A position servo commands a valve with upper limit 5 V. Its unsaturated command is 6 V and instantaneous error is negative. Under conditional integration the integrator freezes only when the proposed integral increment drives the command farther beyond the active limit. Integral gain is positive and the proposed increment has the sign of the error. Is the integrator enabled at this instant? Answer true or false.

**Reference answer:** true

### q2-d077

Labels: {'A': 'A9', 'B': 'B3', 'C': 'C2', 'D': 'D1'}

**Question:**

A causal sampled servo at initial rest has one-sided z-transform $Y(z)/U(z)=(2z-1)/(z-1/6)$ for dimensionless input and output. A unit step is applied at sample $k=0$ and held thereafter. Does the first output sample $y[0]$ strictly exceed the limiting output as $k$ tends to infinity? Answer true or false.

**Reference answer:** true

### q3-d021

Labels: {'A': 'A4', 'B': 'B3', 'C': 'C3', 'D': 'D3'}

**Question:**

In normalized time an unforced scalar system satisfies $\dot x=(-1+5\cos t)x$. Call it uniformly exponentially stable if some finite $M$ and $\alpha>0$ give $|x(t)|\leq M e^{-\alpha(t-t_0)}|x(t_0)|$ for every $t\geq t_0$. Is the zero solution uniformly exponentially stable? Answer true or false.

**Reference answer:** true

### q3-d025

Labels: {'A': 'A7', 'B': 'B3', 'C': 'C2', 'D': 'D2'}

**Question:**

An unforced normalized two-state model obeys $\dot x_1=-5x_1+x_2$, $\dot x_2=-5x_2$. A second model obeys $\dot z_i=-5z_i$ for both states. Can an invertible constant linear change of state coordinates transform the first dynamics into the second? Answer true or false.

**Reference answer:** false

### q3-d029

Labels: {'A': 'A9', 'B': 'B2', 'C': 'C2', 'D': 'D1'}

**Question:**

Discretize $G(s)=25/(s+5)^2$ by the bilinear substitution $s=5(z-1)/(z+1)$, with no further gain scaling. Write the reduced result as a ratio of polynomials in $z$ with monic denominator. Give only the exact numerator as a polynomial in $z$.

**Reference answer:** $\frac{z^{2}}{4} + \frac{z}{2} + \frac{1}{4}$