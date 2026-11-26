### q2-d079

Labels: {'A': 'A1', 'B': 'B2', 'C': 'C2', 'D': 'D3'}

**Question:**

A normalized motor speed servo has negligible inductance. With speed $v$, current $i$ and command $r$, the balances are $2i+6v=r-v$ and $\dot v=i-2v$. Give the exact expression for $\dot v$ in terms of $r$ and $v$ only.

**Reference answer:** $\frac{r}{2} - \frac{11 v}{2}$

### q2-d083

Labels: {'A': 'A2', 'B': 'B1', 'C': 'C1', 'D': 'D4'}

**Question:**

A unity negative feedback servo has a strictly proper coprime open-loop transfer with 6 finite zeros counting multiplicity. The reference enters only at the error summing junction. Give the number of finite zeros of the reference-to-output transfer, counting multiplicity, as one integer.

**Reference answer:** $6$

### q2-d087

Labels: {'A': 'A2', 'B': 'B6', 'C': 'C1', 'D': 'D4'}

**Question:**

A positioning loop includes a pure transport delay of 6 seconds on its command link. True or false: a finite-dimensional continuous-time LTI state-space block can realize that link exactly for all inputs because a sufficiently long finite chain of first-order lags is itself an exact delay. Answer true or false.

**Reference answer:** false

### q2-d091

Labels: {'A': 'A3', 'B': 'B3', 'C': 'C3', 'D': 'D3'}

**Question:**

A normalized flywheel speed servo follows $\dot v=u$. A controller applies $u=6(1-v)$ from rest until $t=1$, after which its commanded torque is zero forever. True or false: the speed still converges to the original unit reference as $t$ tends to infinity. Answer true or false.

**Reference answer:** false

### q2-d095

Labels: {'A': 'A4', 'B': 'B3', 'C': 'C2', 'D': 'D3'}

**Question:**

A normalized positioning actuator obeys $\dot x=u$ and nonlinear feedback applies $u=-6x^3$. True or false: the Jacobian at the origin satisfies the sufficient test for local exponential stability that every eigenvalue have strictly negative real part. Answer true or false.

**Reference answer:** false

### q2-d099

Labels: {'A': 'A5', 'B': 'B2', 'C': 'C3', 'D': 'D1'}

**Question:**

A normalized unity negative feedback loop has $L(s)=K(s+6)/s^2$, with positive real gain. Write a nonreal locus point as $s=x+jy$. Eliminate $K$ using the root-locus angle condition. Give $y^2$ as an exact polynomial in $x$ on the nonreal branches.

**Reference answer:** $- x^{2} - 12 x$

### q2-d103

Labels: {'A': 'A6', 'B': 'B1', 'C': 'C1', 'D': 'D4'}

**Question:**

A stable unity negative feedback loop has peak sensitivity magnitude 6 over all frequencies. Define the modulus margin as the minimum distance of its Nyquist curve from minus one. Give the exact dimensionless modulus margin as a ratio.

**Reference answer:** $\frac{1}{6}$

### q2-d107

Labels: {'A': 'A6', 'B': 'B6', 'C': 'C3', 'D': 'D1'}

**Question:**

A stable unity negative feedback servo has $L(s)=6/(s+1)$. True or false: increasing frequency toward infinity moves the Nyquist point closer to the critical point than it is at the unity-magnitude crossover, even though the high-frequency loop magnitude is smaller. Answer true or false.

**Reference answer:** true

### q2-d111

Labels: {'A': 'A7', 'B': 'B4', 'C': 'C2', 'D': 'D2'}

**Question:**

A normalized two-state plant has $\dot x_1=-x_1$, $\dot x_2=-2x_2+u$. The feedback hardware permits $u=-k x_2$ for integer $k$ from zero through 6, inclusive. For which settings is the sum of the real parts of the two closed-loop poles strictly below $-5$? Give the integer set in increasing order.

**Reference answer:** $\{3, 4, 5, 6\}$

### q2-d115

Labels: {'A': 'A8', 'B': 'B5', 'C': 'C3', 'D': 'D1'}

**Question:**

At initial rest a normalized plant is $P(s)=1/s$. The controller is $U=(6+1)(bR-Y)+6(R-Y)/s$, with scalar setpoint weight $b$. Design the reference path so the mode at $s=-6$ is absent from the reference response and the DC gain stays one. Give the resulting reduced reference controller $U/R$ with $Y$ held at zero, as a rational function of $s$.

**Reference answer:** $\frac{s + 6}{s}$

### q2-d119

Labels: {'A': 'A9', 'B': 'B2', 'C': 'C2', 'D': 'D1'}

**Question:**

A sampled servo uses a controller with one-sided transfer $U(z)/E(z)=2+6/(1-z^{-1})$, with zero prehistory. Let $a=e[k]$ and $b=e[k-1]$. Give the exact command increment $u[k]-u[k-1]$ as an expression in $a,b$.

**Reference answer:** $8 a - 2 b$

### q2-d123

Labels: {'A': 'A10', 'B': 'B1', 'C': 'C1', 'D': 'D4'}

**Question:**

In a PI anti-windup loop the ordinary error integral input is zero. The actual actuator output is 6 V below the unsaturated controller command. The anti-windup correction to the integral contribution obeys the tracking time constant rule: actual minus commanded output divided by two seconds. Give the signed instantaneous rate of the integral contribution in V/s as an exact number.

**Reference answer:** $-3$

### q2-d127

Labels: {'A': 'A10', 'B': 'B6', 'C': 'C2', 'D': 'D4'}

**Question:**

A stable continuous-time feedback design satisfies the Bode sensitivity integral: the integral of the natural logarithm of sensitivity magnitude over all positive angular frequencies is zero. Below 6 rad/s this logarithm has strictly negative integrated area. True or false: sensitivity magnitude must exceed one somewhere above 6 rad/s to satisfy the stated integral. Answer true or false.

**Reference answer:** true

### q3-d036

Labels: {'A': 'A2', 'B': 'B2', 'C': 'C2', 'D': 'D1'}

**Question:**

A normalized servo has $P(s)=1/s$, $C(s)=s/(s+6)$, $Y=PU$ and $U=C E-2Y$. Normally $E=R-3Y$. In a loop test the outer junction is opened, an independent $E$ is injected, and the inner loop stays closed. The analyzer reports the signed signal that would be subtracted, defined here as $-3Y/E$. Give that exact signed rational function of $s$.

**Reference answer:** $- \frac{3 s}{\left(s + 2\right) \left(s + 6\right)}$

### q3-d040

Labels: {'A': 'A5', 'B': 'B4', 'C': 'C2', 'D': 'D1'}

**Question:**

A normalized unity negative feedback servo has $L(s)=(s+2)/(s+6)$. An external multiplier $K$ scales this entire loop. The finite dial $d$ sets $K=1/d$; integer settings $-4\leq d\leq4$ are allowed except zero. Exclude settings at which the characteristic polynomial loses degree. For which settings is the finite pole on the root locus strictly to the left of $s=-6$? Give the integer set in increasing order.

**Reference answer:** $\{-4, -3, -2\}$

### q3-d044

Labels: {'A': 'A7', 'B': 'B1', 'C': 'C1', 'D': 'D2'}

**Question:**

A closed-loop regulator in normalized state coordinates has a simple mode with right eigenvector $(2,0)^T$ and left eigenvector $(3,-36)$; the other mode is distinct. A reset changes the state from $(1,2)^T$ to $(5,1)^T$. Give the signed change in the modal coefficient multiplying the displayed right eigenvector, after minus before, as one integer for this instance.

**Reference answer:** $8$

### q3-d048

Labels: {'A': 'A8', 'B': 'B2', 'C': 'C2', 'D': 'D1'}

**Question:**

At initial rest the normalized disturbance and command channels to a regulated output are $Y=e^{-3s}U/(s+1)+D/(s+1)$. A preview sensor gives $M=e^{6s}D$, where preview time is measured in seconds. Retain the stabilizing feedback path $U=-Y/2+F(s)M$. Derive the unique compensator that makes $Y/D$ identically zero. Give $F(s)$ as one exact expression.

**Reference answer:** $- e^{- 3 s}$