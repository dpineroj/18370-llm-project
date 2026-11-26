### q2-d002

Labels: {'A': 'A1', 'B': 'B1', 'C': 'C2', 'D': 'D3'}

**Question:**

A spring has restoring force magnitude $F(x)=5x+5x^3$ N for extension $x\geq0$ in metres. A constant load of 50 N holds it at static equilibrium. Find the incremental stiffness, defined as the derivative of force magnitude with respect to extension at this load. Give the exact value in N/m.

**Reference answer:** $65$

### q2-d007

Labels: {'A': 'A6', 'B': 'B1', 'C': 'C2', 'D': 'D1'}

**Question:**

A continuous-time unity negative feedback loop has $L(s)=5/[s(s+4)(s+16)]$. At positive angular frequency $\omega$ in rad/s, find the gain margin as a ratio, defined as $1/|L(j\omega)|$ where the loop response is negative real. Give the exact dimensionless ratio.

**Reference answer:** $256$

### q2-d012

Labels: {'A': 'A9', 'B': 'B4', 'C': 'C3', 'D': 'D2'}

**Question:**

A continuous-time autonomous system has $\dot x_1=-4x_1-5x_2$, $\dot x_2=5x_1-4x_2$. Use forward Euler: at each step add $T$ times the current derivative to the state. For which positive step sizes does every initial state converge to zero? Write the range as $0<T<U$, excluding both boundaries. Give only the exact $U$ in seconds.

**Reference answer:** $\frac{8}{41}$

### q2-d016

Labels: {'A': 'A2', 'B': 'B1', 'C': 'C1', 'D': 'D4'}

**Question:**

A continuous-time first-order sensor has a single real mode. Its unforced deviation from equilibrium, initially nonzero, has a time constant of 5 s (the deviation falls to its initial value divided by $e$). Give the exact pole in inverse seconds.

**Reference answer:** $- \frac{1}{5}$

### q2-d020

Labels: {'A': 'A4', 'B': 'B1', 'C': 'C1', 'D': 'D4'}

**Question:**

For a real continuous-time cubic characteristic polynomial, the complete first column of its Routh array, from top to bottom, is $1,5,-6,5$ in normalized units. How many characteristic roots have strictly positive real part, counting multiplicity? Give one integer.

**Reference answer:** $2$

### q2-d024

Labels: {'A': 'A8', 'B': 'B5', 'C': 'C2', 'D': 'D1'}

**Question:**

A lead network has $C(s)=(s+z)/(s+20)$ with $0<z<20$ in inverse seconds. Choose $z$ so that the phase lead relative to DC is greatest at 10 rad/s. Give the exact positive zero parameter $z$ in inverse seconds.

**Reference answer:** $5$

### q2-d028

Labels: {'A': 'A3', 'B': 'B4', 'C': 'C2', 'D': 'D4'}

**Question:**

A standard underdamped second-order low-pass servo has unit DC gain, no zeros, natural frequency 5 rad/s and zero initial state. For a unit step, require fractional overshoot (peak excess divided by final value) at most $e^{-\pi/5}$. Within $0<\zeta<1$ the admissible range is $b\leq\zeta<1$. Give the exact lower endpoint $b$; radicals are allowed.

**Reference answer:** $\frac{\sqrt{26}}{26}$

### q2-d032

Labels: {'A': 'A9', 'B': 'B5', 'C': 'C3', 'D': 'D2'}

**Question:**

A dimensionless sampled system obeys $x[k+1]=-5x[k]+u[k]$, one update per second. Only even ticks are measured. At each even tick set $u=-g x[k]$ and keep it held unchanged for that update and the next. For arbitrary initial $x[0]$, choose the real gain that makes $x[2]=0$. Give the exact signed gain.

**Reference answer:** $- \frac{25}{4}$

### q3-d002

Labels: {'A': 'A9', 'B': 'B1', 'C': 'C3', 'D': 'D2'}

**Question:**

A zero-input system starts at $(x_0,y_0)=(1,0)$. At even ticks $k$ update $(x,y)$ to $(x/2+(5/4)y,y/2)$; at odd ticks update to $(x/2,-(5/4)x+y/2)$. Both coordinates on the right are pre-update values. Let $v_k=(x_k,y_k)$. Find the least positive integer $m$ for which $\|v_{k+m}-v_k\|$ tends to zero as $k$ tends to infinity, using the Euclidean norm. Give the integer, or give zero if no such integer exists.

**Reference answer:** $4$

### q3-d008

Labels: {'A': 'A5', 'B': 'B3', 'C': 'C3', 'D': 'D1'}

**Question:**

For normalized continuous-time unity negative feedback let $L(s)=K/[s(s^2+15s+75)]$. Compare the distinct real poles of the closed loop at $K=124$ and $K=126$. A stationary root-locus point occurs at $s=-5$ for $K=125$. Does the number of distinct real poles decrease between the first and second gain? Answer true or false.

**Reference answer:** false

### q3-d013

Labels: {'A': 'A8', 'B': 'B5', 'C': 'C1', 'D': 'D1'}

**Question:**

In a normalized continuous-time unity negative feedback loop the plant is $P(s)=(s+5)/[(s+10)(s+15)]$. The only controller is a finite real constant $K$. Design $K$ to place a closed-loop characteristic root exactly at $s=-5$. If every finite gain works, answer ALL; if no finite gain works, answer NONE; otherwise give the exact gain.

**Reference answer:** NONE