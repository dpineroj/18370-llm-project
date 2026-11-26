### q2-d005

Labels: {'A': 'A4', 'B': 'B4', 'C': 'C3', 'D': 'D1'}

**Question:**

A continuous-time unity negative feedback loop has $L(s)=K/[s(s+5)(s+p)]$, where $p$ is constant but unknown in $[5,7]$. Find the range of real gains for which every characteristic root has strictly negative real part for every allowed $p$. The range has the form $0<K<U$, excluding both endpoints. Give the exact upper endpoint $U$.

**Reference answer:** $250$

### q2-d010

Labels: {'A': 'A3', 'B': 'B5', 'C': 'C2', 'D': 'D3'}

**Question:**

A carriage initially at rest at the origin obeys $\ddot x=u$ with $x$ in metres. A zero-order hold of period 3 seconds applies acceleration $+h$ for one interval, then $-h$ for one interval of equal duration. Choose $h$ so the carriage stops at $x=15$ m at the second interval's end. Give the exact acceleration amplitude in metres per second squared.

**Reference answer:** $\frac{5}{3}$

### q2-d014

Labels: {'A': 'A8', 'B': 'B5', 'C': 'C2', 'D': 'D3'}

**Question:**

A mass-spring system with no external force other than the actuator force $u$ obeys $5\ddot x+2\dot x+125x=u$, with displacement $x$ in metres, force in newtons and time in seconds. The actuator opposes velocity: $u=-k\dot x$. Find the nonnegative gain $k$ for which the closed loop has a repeated negative pole. Give the exact $k$ in N s/m.

**Reference answer:** $48$

### q2-d018

Labels: {'A': 'A6', 'B': 'B1', 'C': 'C1', 'D': 'D4'}

**Question:**

A continuous-time negative feedback loop has a unique unity-gain crossover at 10 rad/s. There the unwrapped open-loop phase is -130 degrees. What additional phase lag at that crossover would bring the phase to minus 180 degrees? Give the phase margin as a positive number of degrees.

**Reference answer:** $50$

### q2-d022

Labels: {'A': 'A1', 'B': 'B2', 'C': 'C2', 'D': 'D3'}

**Question:**

A massless spring of stiffness 10 N/m is in series with an ideal viscous dashpot of coefficient 5 N s/m. Both are initially unloaded with zero elongation. Total extension jumps to 1 m at time zero and is held fixed. Tensile force is positive. For time $t>0$ in seconds, give the exact tensile force $F(t)$ in newtons.

**Reference answer:** $10 e^{- 2 t}$

### q2-d026

Labels: {'A': 'A6', 'B': 'B2', 'C': 'C2', 'D': 'D1'}

**Question:**

A stable real filter has $G(s)=(s+5)/(s+7)$ with time in seconds. In sinusoidal steady state at angular frequency $w$ in rad/s, find the square of the output-to-input amplitude ratio. Give an exact rational function of $w$.

**Reference answer:** $\frac{w^{2} + 25}{w^{2} + 49}$

### q2-d030

Labels: {'A': 'A4', 'B': 'B6', 'C': 'C3', 'D': 'D1'}

**Question:**

In normalized continuous time, $G(s)=1/(s-5)$ starts at zero initial state. The input for $t\geq0$ is $u(t)=1-2e^{-5t}$. Which explanation correctly assesses this experiment and BIBO stability? A: bounded response to this input proves stability. B: an unstable pole forces divergence for this particular input. C: this input suppresses the growing mode, but another bounded input excites it. Give only A, B, or C.

**Reference answer:** C

### q2-d034

Labels: {'A': 'A6', 'B': 'B4', 'C': 'C3', 'D': 'D1'}

**Question:**

A continuous-time unity negative feedback loop has $L(s)=10e^{-sT}/(s+5)$, where $T\geq0$ is a pure delay in seconds. With frequencies in rad/s, determine the delay interval from zero to the first loss of strict characteristic-root stability. It has the form $0\leq T<U$. Give the exact endpoint $U$ in seconds; radicals and pi are allowed.

**Reference answer:** $\frac{2 \sqrt{3} \pi}{45}$

### q3-d004

Labels: {'A': 'A6', 'B': 'B1', 'C': 'C3', 'D': 'D1'}

**Question:**

A discrete-time unity negative feedback loop has $L(z)=4(z-1/2)/(z-2)^2$ and sensitivity $S(z)=1/(1+L(z))$. Traverse $z=e^{j\theta}$ once counterclockwise as $\theta$ increases from zero to $2\pi$. What is the signed winding number of the curve $S(z)$ about the point $+1$ in the complex plane? Count counterclockwise turns positively. Give one integer.

**Reference answer:** $1$

### q3-d010

Labels: {'A': 'A4', 'B': 'B4', 'C': 'C2', 'D': 'D1'}

**Question:**

A causal discrete-time closed loop in dimensionless units has transfer $T(z)=5/(5z^2-Kz+4)$, where $K$ is a nonnegative integer. Find the integer gain range for both poles strictly inside the unit circle. Write it as $0\leq K\leq M$ with integer endpoints included. Give only $M$.

**Reference answer:** $8$

### q3-d015

Labels: {'A': 'A3', 'B': 'B2', 'C': 'C2', 'D': 'D3'}

**Question:**

In normalized continuous time a causal system at initial rest for $t<0$ obeys $y''+10y'+25y=\delta'(t)$, where the right side is the derivative of the unit Dirac impulse. Derive the response at strictly positive time. Give the exact expression for $y(t)$ for $t>0$.

**Reference answer:** $- \left(5 t - 1\right) e^{- 5 t}$