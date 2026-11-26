### q2-d003

Labels: {'A': 'A2', 'B': 'B2', 'C': 'C2', 'D': 'D2'}

**Question:**

With zero initial states, a continuous-time system satisfies $\dot x_1=-2x_1+u$, $\dot x_2=x_1-8x_2$. Its measured output is $y=x_1+2x_2$. Using Laplace variable $s$, find the transfer from $u$ to $y$. Give $Y(s)/U(s)$ as one exact rational function.

**Reference answer:** $\frac{s + 10}{\left(s + 2\right) \left(s + 8\right)}$

### q2-d008

Labels: {'A': 'A7', 'B': 'B3', 'C': 'C3', 'D': 'D2'}

**Question:**

A continuous-time system with one real input $u$ obeys $\dot x_1=5x_1+u$, $\dot x_2=7x_1-2x_2+u$. Can static state feedback $u=-k_1x_1-k_2x_2$ with real gains make the state converge to zero from every initial state? Answer true or false.

**Reference answer:** true

### q2-d013

Labels: {'A': 'A8', 'B': 'B5', 'C': 'C2', 'D': 'D1'}

**Question:**

A continuous-time plant with zero initial state has $Y(s)/U(s)=1/(s+5)$. The sensor reports $2y$ and the controller uses $u=5(Nr-2y)$. For a unit step in reference $r$, choose the real prefilter gain $N$ so the physical output $y$ tends to one. Give the exact dimensionless gain.

**Reference answer:** $3$

### q2-d017

Labels: {'A': 'A5', 'B': 'B3', 'C': 'C1', 'D': 'D1'}

**Question:**

A continuous-time unity negative feedback loop has $L(s)=K/[(s+5)(s+7)(s+9)]$, with $s$ in inverse seconds. Does the real point $s=-6$ belong to the root locus for a strictly positive real gain $K$? Answer true or false.

**Reference answer:** true

### q2-d021

Labels: {'A': 'A9', 'B': 'B2', 'C': 'C1', 'D': 'D1'}

**Question:**

At initial rest a discrete-time filter has transfer $H(z)=z^{-5}$, using $z^{-1}$ for one sample of delay. The input is the unit sample at $k=0$, with integer sample index $k$. Give the exact impulse response $h[k]$ as a shifted Kronecker delta (the two indices must coincide).

**Reference answer:** $\delta_{5 k}$

### q2-d025

Labels: {'A': 'A5', 'B': 'B5', 'C': 'C2', 'D': 'D1'}

**Question:**

A continuous-time unity negative feedback system has $L(s)=K/[s(s+10)]$, in normalized units. Choose the positive gain at which both root-locus poles are complex with damping ratio $1/2$, defined as minus the real part divided by the pole magnitude. Give the exact gain $K$.

**Reference answer:** $100$

### q2-d029

Labels: {'A': 'A3', 'B': 'B6', 'C': 'C3', 'D': 'D2'}

**Question:**

From initial rest the normalized system $\dot x_1=-5x_1+u$, $\dot x_2=-5x_2+x_1$, $\dot x_3=-5x_3+x_2$ measures $y=-x_2+10x_3$. For a unit step, which argument correctly explains whether the output must take both signs? Use right derivatives at zero. A: the initial slope is negative and the final value positive. B: the slope is zero, the initial curvature negative and the final value positive. C: real negative poles force a nonnegative step response. Give only A, B, or C.

**Reference answer:** B

### q2-d033

Labels: {'A': 'A8', 'B': 'B5', 'C': 'C3', 'D': 'D1'}

**Question:**

In normalized units a unity negative feedback loop uses $P(s)=1/(s+5)$ and $C(s)=k_p+k_i/s$, with zero initial conditions. For a unit-slope ramp require steady tracking error $1/5$. Also require a closed-loop characteristic pole at $s=-10$. Select positive PI gains satisfying both requirements. Give only the exact proportional gain $k_p$.

**Reference answer:** $\frac{15}{2}$

### q3-d003

Labels: {'A': 'A7', 'B': 'B1', 'C': 'C3', 'D': 'D2'}

**Question:**

A continuous-time system with zero input and arbitrary real initial state satisfies $\dot x_1=x_2$, $\dot x_2=x_3$, $\dot x_3=x_4$, $\dot x_4=0$. Its only measurement is $y=x_2+2x_3$. At time zero you know $y(0)$ and its exact right derivatives through order $m$. What is the smallest nonnegative $m$ that uniquely determines $x_2(0)$ for every initial state? Give the integer, or give $-1$ if impossible.

**Reference answer:** $2$

### q3-d009

Labels: {'A': 'A10', 'B': 'B3', 'C': 'C2', 'D': 'D3'}

**Question:**

An unforced scalar system in normalized units obeys $\dot x=-5x^3$. At the equilibrium zero take $V=x^2$. Does there exist a single constant $c>0$ such that $\dot V\leq-cV$ for all sufficiently small nonzero real states? Answer true or false.

**Reference answer:** false

### q3-d014

Labels: {'A': 'A2', 'B': 'B2', 'C': 'C3', 'D': 'D1'}

**Question:**

In normalized continuous time, two blocks at initial rest obey $v=G_1 u$, $y=G_2(v+d)$, $u=-10y$, where $G_1=(s+5)/(s-5)$ and $G_2=1/(s+5)$ in Laplace notation. Derive the reduced transfer from the interstage disturbance $d$ to the output $y$. Give the exact ratio $Y(s)/D(s)$ as a single fraction in $s$.

**Reference answer:** $\frac{s - 5}{\left(s + 5\right)^{2}}$