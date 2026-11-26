### q2-d078

Labels: {'A': 'A1', 'B': 'B1', 'C': 'C2', 'D': 'D3'}

**Question:**

A tank servo in normalized units has inlet flow $u^2$, outlet flow $h$, and level dynamics $\dot h=u^2-h$. At equilibrium $u=6$ a small-signal controller commands $\delta u=-2\delta h$. Give the signed coefficient multiplying $\delta h$ in the linearized closed-loop level equation as one integer.

**Reference answer:** $-25$

### q2-d082

Labels: {'A': 'A1', 'B': 'B3', 'C': 'C3', 'D': 'D3'}

**Question:**

A normalized cart obeys $6\ddot x=u+d$, where $d$ is an arbitrary smooth disturbance. An ideal acceleration feedback path sets $u=(6-2)\ddot x-x$. True or false: with this path connected, arbitrary initial position and velocity still define a unique second-order trajectory for every such disturbance. Answer true or false.

**Reference answer:** true

### q2-d086

Labels: {'A': 'A2', 'B': 'B5', 'C': 'C3', 'D': 'D1'}

**Question:**

At initial rest a stable inner servo has command-to-position transfer $T(s)=6/(s+6)$. Design a stable proper series command compensator $F(s)$ so that $T(s)F(s)=1/(s+1)$ identically. Give the reduced rational function $F(s)$.

**Reference answer:** $\frac{s + 6}{6 s + 6}$

### q2-d090

Labels: {'A': 'A3', 'B': 'B4', 'C': 'C2', 'D': 'D3'}

**Question:**

A normalized position servo commands velocity directly, $\dot x=u$, with $|u|\leq2$. It starts at $x(0)=0$. For which integer deadlines $T$ from zero through 8, inclusive, can it reach $x=12$ by time $T$ using a piecewise constant command? Give the complete integer set in increasing order.

**Reference answer:** $\{6, 7, 8\}$

### q2-d094

Labels: {'A': 'A4', 'B': 'B2', 'C': 'C2', 'D': 'D3'}

**Question:**

An unforced normalized mass obeys $\ddot x=u$ and the servo applies $u=-6x-2\dot x$. Write $v=\dot x$ and use $V=(v^2+6x^2)/2$. Give the exact expression for $\dot V$ in terms of $x,v$.

**Reference answer:** $- 2 v^{2}$

### q2-d098

Labels: {'A': 'A5', 'B': 'B1', 'C': 'C1', 'D': 'D4'}

**Question:**

A unity negative feedback loop has 8 finite open-loop poles and 6 finite open-loop zeros counting multiplicities, with no cancellations. Along the positive gain root locus, give the number of branches that escape to infinity as one integer.

**Reference answer:** $2$

### q2-d102

Labels: {'A': 'A5', 'B': 'B6', 'C': 'C2', 'D': 'D4'}

**Question:**

A strictly proper rational unity negative feedback loop has three more poles than zeros and all its finite poles and zeros lie strictly to the left of minus 6 in normalized units. Its leading numerator and denominator coefficients are positive. True or false: all sufficiently large positive gain settings must stabilize the loop because every finite branch endpoint is stable. Answer true or false.

**Reference answer:** false

### q2-d106

Labels: {'A': 'A6', 'B': 'B4', 'C': 'C2', 'D': 'D4'}

**Question:**

A feedback loop has exactly one phase crossing at minus 180 degrees, where its magnitude is minus 12 dB. A gain adjustment adds an integer number $m$ of dB uniformly at every frequency. Require at least 6 dB of gain margin after the change. Give the set of admissible integers from zero through 12 inclusive in increasing order.

**Reference answer:** $\{0, 1, 2, 3, 4, 5, 6\}$

### q2-d110

Labels: {'A': 'A7', 'B': 'B3', 'C': 'C3', 'D': 'D2'}

**Question:**

A normalized plant has $\dot x=-6x+u$ with known input $u$. The only measurement is $y=x+b$ with unknown constant bias $b$. True or false: the augmented state $(x,b)$ is observable from ideal output history even when both initial values are unknown. Answer true or false.

**Reference answer:** true

### q2-d114

Labels: {'A': 'A8', 'B': 'B5', 'C': 'C2', 'D': 'D2'}

**Question:**

A normalized position plant has $\dot x=v$, $\dot v=-6v+u$. Design negative state feedback $u=-a x-b v$ so the closed-loop poles are $-p$ and $-2p$ for any specified $p>0$. Give the single controller law $u(x,v)$ as an exact expression in $x,v,p$.

**Reference answer:** $- 2 p^{2} x - v \left(3 p - 6\right)$

### q2-d118

Labels: {'A': 'A9', 'B': 'B1', 'C': 'C1', 'D': 'D4'}

**Question:**

A continuous-time servo has an unforced closed-loop mode at minus 6 per second. With exact sampling at intervals of one second, give the corresponding discrete pole as an exact real number, allowing exponentials.

**Reference answer:** $e^{-6}$

### q2-d122

Labels: {'A': 'A9', 'B': 'B3', 'C': 'C3', 'D': 'D3'}

**Question:**

A normalized cart obeys $\dot x=u$. Every second a sampled controller measures $x$ exactly and holds $u$ at the nearest integer to $-6x$ until the next tick. Initially $x=1/24$. True or false: this nonzero initial position persists at every sample and throughout every hold interval. Answer true or false.

**Reference answer:** true

### q2-d126

Labels: {'A': 'A10', 'B': 'B4', 'C': 'C3', 'D': 'D3'}

**Question:**

A normalized thermostat switches instantaneously at temperatures $-h$ and $+h$. It heats at constant rate 2 from the lower to the upper threshold and cools at constant rate 1 on the return. Require every complete on or off interval in the resulting cycle to last at least 6 time units. Which integer half-widths $1\leq h\leq 8$ qualify? Give the integer set in increasing order.

**Reference answer:** $\{6, 7, 8\}$

### q3-d035

Labels: {'A': 'A2', 'B': 'B2', 'C': 'C3', 'D': 'D1'}

**Question:**

At initial rest a normalized feedback experiment obeys $Y=(U+D)/(s+6)$ and $U=-2(Y+N)$. Here $D$ adds at the physical input and $N$ is an arbitrary unknown sensor disturbance. The logger provides $U$ and $M=Y+U/(s+1)$, not the controller's sensor reading. To recover $D$ exactly as $D=A(s)M+B(s)U$, give only the reduced rational coefficient $B(s)$.

**Reference answer:** $\frac{- 2 s - 7}{s + 1}$

### q3-d039

Labels: {'A': 'A4', 'B': 'B4', 'C': 'C2', 'D': 'D3'}

**Question:**

A normalized position actuator has $\dot x=u$ and feedback $u=-(x+1)(x-2)(x-8)$. Before feedback starts a fixture sets the initialization $x(0^+)=2-x(0^-)$. Which integer pre-reset positions from $-2$ through 6, inclusive, lead to convergence to $-1$ under the post-reset dynamics? Give the integer set in increasing order.

**Reference answer:** $\{1, 2, 3, 4, 5, 6\}$

### q3-d043

Labels: {'A': 'A6', 'B': 'B4', 'C': 'C3', 'D': 'D1'}

**Question:**

In normalized time a unity negative feedback delay loop has $L(s)=(-6+2e^{-s}+2e^{-2s})/m$. For integers $1\leq m\leq 10$, identify all settings for which the Nyquist curve passes exactly through $-1$ at some angular frequency $0<\omega\leq\pi$. Use only those positive frequencies. Give the integer set in increasing order.

**Reference answer:** $\{6, 8\}$

### q3-d047

Labels: {'A': 'A8', 'B': 'B4', 'C': 'C3', 'D': 'D3'}

**Question:**

A normalized flywheel obeys $\dot v=u$ and starts at $v(0)=2$. Design a velocity regulator $u=-k v$ with integer $0\leq k\leq 6$. It must bring speed asymptotically to zero and satisfy the inclusive energy limit $\int_0^\infty u(t)^2\,dt\leq 10$. Give all admissible integer gains in increasing order.

**Reference answer:** $\{1, 2, 3, 4, 5\}$