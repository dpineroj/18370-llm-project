### q2-d080

Labels: {'A': 'A1', 'B': 'B4', 'C': 'C2', 'D': 'D3'}

**Question:**

A normalized angle servo obeys $\ddot q+2\dot q+6\sin q=u$ with torque limits $-2\leq u\leq2$, inclusive. At a constant commanded angle, zero tracking error requires a static equilibrium. Which integers $m=6\sin q$ permit such an equilibrium? Give the complete integer set in increasing order.

**Reference answer:** $\{-2, -1, 0, 1, 2\}$

### q2-d084

Labels: {'A': 'A2', 'B': 'B2', 'C': 'C2', 'D': 'D1'}

**Question:**

At initial rest a normalized servo has $P(s)=1/(s+6)$, $C(s)=2/s$, $U=C(R-Y)$ and $Y=PU$. Give the exact reference-to-actuator transfer $U(s)/R(s)$ as a single rational function.

**Reference answer:** $\frac{2 s + 12}{s^{2} + 6 s + 2}$

### q2-d088

Labels: {'A': 'A3', 'B': 'B1', 'C': 'C1', 'D': 'D4'}

**Question:**

A stable unity-gain first-order position servo starts at rest and has closed-loop time constant 6 seconds. Its rise time for a positive reference step is measured from 10 to 90 percent of the final displacement. Give the exact rise time in seconds, allowing natural logarithms.

**Reference answer:** $6 \log{\left(9 \right)}$

### q2-d092

Labels: {'A': 'A3', 'B': 'B6', 'C': 'C1', 'D': 'D4'}

**Question:**

A stable linear position servo starts from rest and has nonzero positive final gain. Its step response has a finite peak above its final value. True or false: multiplying a positive reference step by 6 preserves percent overshoot because both peak excess and final change scale by the same factor. Answer true or false.

**Reference answer:** true

### q2-d096

Labels: {'A': 'A4', 'B': 'B4', 'C': 'C3', 'D': 'D2'}

**Question:**

A normalized autonomous closed loop has state equations $\dot x=-x+2y$, $\dot y=-y$. Test the candidate $V=x^2+k y^2$. For which positive integers $k$ through 6, inclusive, is $\dot V$ negative definite? Give the integer set in increasing order.

**Reference answer:** $\{2, 3, 4, 5, 6\}$

### q2-d100

Labels: {'A': 'A5', 'B': 'B4', 'C': 'C3', 'D': 'D1'}

**Question:**

A normalized unity negative feedback servo has $L(s)=K/[s(s+12)]$. Follow both positive-gain locus branches. At which integer gains $K$ from $32$ to $40$ inclusive do both roots lie in the strict vertical strip $-7<\mathrm{Re}(s)<-5$? Give the integer set in increasing order.

**Reference answer:** $\{36, 37, 38, 39, 40\}$

### q2-d104

Labels: {'A': 'A6', 'B': 'B2', 'C': 'C2', 'D': 'D1'}

**Question:**

A servo has normalized open-loop transfer $L(s)=6g/s^2$, with scalar gain multiplier $g>0$ and angular frequency in rad/s. Give the unique positive unity-magnitude crossover frequency as an exact expression in $g$, allowing square roots.

**Reference answer:** $\sqrt{6} \sqrt{g}$

### q2-d108

Labels: {'A': 'A7', 'B': 'B1', 'C': 'C1', 'D': 'D4'}

**Question:**

A fully observable plant has 8 independent state coordinates. Two independent coordinates are measured directly with no noise. A reduced-order observer uses one observer state per unmeasured coordinate and copies the two measurements directly. Give the order of this observer as one integer.

**Reference answer:** $6$

### q2-d112

Labels: {'A': 'A7', 'B': 'B6', 'C': 'C3', 'D': 'D4'}

**Question:**

An exact-model observer-based continuous-time regulator has a single plant state. Both state feedback and observer error feedback place their individual poles at minus 6 per second. In plant-state and estimate error coordinates the joint system is triangular. True or false: the repeated joint pole guarantees two independent eigenvectors for every such regulator. Answer true or false.

**Reference answer:** false

### q2-d116

Labels: {'A': 'A8', 'B': 'B5', 'C': 'C3', 'D': 'D3'}

**Question:**

A normalized stage obeys $2\ddot x+6\dot x+x=u$. Its stabilizing feedback contributes zero command at zero tracking error and zero velocity error. Design a feedforward command for exact tracking of $x_d(t)=t^2$ with matching initial state. Give the exact feedforward input as a polynomial in $t$.

**Reference answer:** $t^{2} + 12 t + 4$

### q2-d120

Labels: {'A': 'A9', 'B': 'B6', 'C': 'C1', 'D': 'D4'}

**Question:**

A sampled servo stores its commands in a shift register. At every tick it can output one delayed command, with the delay fixed at a nonnegative integer number of whole samples. True or false: this device alone implements an exact delay of 13 half-sample periods for arbitrary continuous command waveforms. Answer true or false.

**Reference answer:** false

### q2-d124

Labels: {'A': 'A10', 'B': 'B2', 'C': 'C2', 'D': 'D1'}

**Question:**

A normalized unity negative feedback system has nominal loop $L(s)=6/s$ and actual loop $L(s)(1+d)$ with scalar perturbation $d$. Divide the actual return difference by the nominal return difference to obtain $1+d M(s)$. Give the exact rational coefficient $M(s)$.

**Reference answer:** $\frac{6}{s + 6}$

### q3-d033

Labels: {'A': 'A1', 'B': 'B2', 'C': 'C1', 'D': 'D3'}

**Question:**

A normalized feedback test displaces the plant state and setpoint together: the local measurement is $y=x^2+xr$, and the test injects a signed perturbation $h$ along $(x,r)=(6+h,-6-2h)$. Give the exact coefficient of the term linear in $h$ in the actuator law $u=-g y$ as an expression in $g$.

**Reference answer:** $6 g$

### q3-d037

Labels: {'A': 'A3', 'B': 'B4', 'C': 'C1', 'D': 'D4'}

**Question:**

A position regulator has signed final value $-60$ mm. Its specified band is the closed interval whose endpoints are 90 and 105 percent of that signed final value, sorted after multiplication. At indices 0 through 5 respectively the recorded positions in mm are $-64,-63,-60,-54,-53,-61$. Give the integer set of indices whose samples lie inside the band; both endpoints count.

**Reference answer:** $\{1, 2, 3, 5\}$

### q3-d041

Labels: {'A': 'A5', 'B': 'B1', 'C': 'C2', 'D': 'D1'}

**Question:**

A normalized servo has $1+K L(s)=0$ with strictly negative real $K$ and $L(s)=(s+6)/[s(s+12)]$. At the candidate pole $s=-6+6j$ an adjustable series network supplies phase. Its magnitude can be chosen freely. Give the required added phase in degrees, with clockwise rotation positive and the representative in $(-180,180]$. Give one signed integer.

**Reference answer:** $-90$

### q3-d045

Labels: {'A': 'A7', 'B': 'B4', 'C': 'C3', 'D': 'D2'}

**Question:**

A sampled observer has normalized estimation error $e[k+1]=F e[k]$ and reported residual $r[k]=c e[k]$. The rows of $F$ are $(0,1,0),(0,0,6),(0,0,0)$ and $c=(0,1,-6)$. A logger stamps $r[k]$ with integer time $j=k+1$. For which stamps $1\leq j\leq5$ is the logged residual guaranteed zero for every initial error? Give the integer set in increasing order.

**Reference answer:** $\{3, 4, 5\}$