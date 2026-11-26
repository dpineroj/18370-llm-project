### q2-d006

Labels: {'A': 'A5', 'B': 'B1', 'C': 'C2', 'D': 'D1'}

**Question:**

In a continuous-time unity negative feedback loop, $L(s)=K(s+11)/[(s+7)(s+10)]$. Starting at $K=0$, increase the real gain. Where do the closed-loop poles first meet between the two open-loop poles and leave the real axis? Give the exact pole location in inverse seconds.

**Reference answer:** $-9$

### q2-d011

Labels: {'A': 'A2', 'B': 'B3', 'C': 'C1', 'D': 'D4'}

**Question:**

A minimal continuous-time SISO transfer function is biproper, with one simple pole at -8 and one simple zero at 2 in inverse seconds. Its high-frequency gain is one. Is its exact causal inverse BIBO stable (all inverse poles strictly in the left half-plane)? Answer true or false.

**Reference answer:** false

### q2-d015

Labels: {'A': 'A3', 'B': 'B1', 'C': 'C2', 'D': 'D1'}

**Question:**

A continuous-time plant $P(s)=3/(s+4)$ with zero initial state is placed in a unity negative feedback loop with proportional controller $C(s)=2$. The reference is a unit step. Define the 2% settling time as the smallest $t_s$ such that $|y(t)-y_\infty|\leq 0.02\,|y_\infty|$ for all $t\geq t_s$, where $y_\infty$ is the final value of the output. Find $t_s$ in seconds. Give the exact expression; natural logarithms are allowed.

**Reference answer:** $\frac{\log{\left(50 \right)}}{10}$

### q2-d019

Labels: {'A': 'A7', 'B': 'B1', 'C': 'C1', 'D': 'D2'}

**Question:**

A continuous-time system initially at rest satisfies $\dot x=-5x+u$, $y=x-6u$ with time in seconds and dimensionless signals. At time zero $u$ jumps from zero to two and stays there. Give the exact right-hand output $y(0^+)$.

**Reference answer:** $-12$

### q2-d023

Labels: {'A': 'A3', 'B': 'B1', 'C': 'C2', 'D': 'D1'}

**Question:**

From initial rest, a continuous-time unity negative feedback loop has $L(s)=25/[s(s+10)]$, with time in seconds and dimensionless signals. For the unit-slope ramp $r(t)=t$ starting at zero, let $e=r-y$. Give the exact steady-state tracking error.

**Reference answer:** $\frac{2}{5}$

### q2-d027

Labels: {'A': 'A7', 'B': 'B4', 'C': 'C2', 'D': 'D2'}

**Question:**

In normalized continuous time, $\dot x_1=-5x_1+x_2+u$ and $\dot x_2=-x_2+g u$. From the zero state, the same unconstrained real input $u$ drives both equations. For which positive real $g$ does the reachable subspace have dimension less than two? Give the exact exceptional value.

**Reference answer:** $4$

### q2-d031

Labels: {'A': 'A1', 'B': 'B4', 'C': 'C3', 'D': 'D3'}

**Question:**

A vessel has nonnegative dimensionless level $x$ and constant inflow $q>0$. In normalized time its level satisfies $\dot x=q-5x/(1+x)^2$. For which inflows are there two distinct positive equilibrium levels? The interval is $0<q<U$ with both endpoints excluded. Give the exact upper endpoint.

**Reference answer:** $\frac{5}{4}$

### q2-d035

Labels: {'A': 'A7', 'B': 'B6', 'C': 'C3', 'D': 'D2'}

**Question:**

With zero input the normalized system obeys $\dot x_1=-5x_1+15x_2$, $\dot x_2=-5x_2$. A claim says Euclidean energy $E=x_1^2+x_2^2$ can never increase for any initial states because the eigenvalues are negative. Which reasoning is valid? A: the negative eigenvalues prove monotone decay. B: energy initially grows at $(1,1)$ even though every trajectory decays. C: this matrix has a positive eigenvalue because energy initially grows. Give only A, B, or C.

**Reference answer:** B

### q3-d005

Labels: {'A': 'A4', 'B': 'B1', 'C': 'C3', 'D': 'D3'}

**Question:**

Let $D=d/dt$. A scalar continuous-time system with zero input obeys $(D^{7} + 3 D^{6} + 2 D^{5} + 2 D^{4} + D^{3} - 5 D^{2} - 4)y=0$. At $t=0$, the real initial data consist of $y$ and its first six derivatives. What is the dimension of the linear subspace of these data for which $y(t)$ stays bounded on $t\geq0$? Bounded oscillations count even if they never decay. Give one integer.

**Reference answer:** $4$

### q3-d011

Labels: {'A': 'A7', 'B': 'B5', 'C': 'C2', 'D': 'D4'}

**Question:**

A noiseless scalar plant multiplies its dimensionless state by 6 each tick and reports the current state divided by 5. An observer makes its correction before prediction: it adds gain $g$ times the current measurement minus its predicted measurement (the entire innovation is multiplied by $g$) to the current prior estimate, then multiplies the corrected estimate by 6. Choose the gain that makes the next prior estimate exact for every prior error. Give the exact integer $g$.

**Reference answer:** $5$

### q3-d016

Labels: {'A': 'A6', 'B': 'B4', 'C': 'C3', 'D': 'D4'}

**Question:**

A unit-gain discrete delay reproduces its input exactly $d$ ticks later, where the integer delay lies in $0\leq d\leq 59$, inclusive. In separate steady runs apply unit cosines of phase zero at tick zero, at frequencies $2\pi/3$ and $\pi/2$ radians per tick. In each run only the output sample at tick zero is recorded: respectively $-1/2$ and zero. Which residues modulo 12 give all admissible delays? Give the complete set of least nonnegative residues as comma-separated integers in increasing order, enclosed in braces.

**Reference answer:** $\{1, 5, 7, 11\}$