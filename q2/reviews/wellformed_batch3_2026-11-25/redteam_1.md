### q2-d036

Labels: {'A': 'A1', 'B': 'B1', 'C': 'C1', 'D': 'D3'}

**Question:**

A lossless gear makes load speed equal motor speed divided by 5. The load inertia is 75 kg m squared and motor inertia is 2 kg m squared. Neglect other inertia. Using kinetic energy equivalence, give the exact total inertia referred to the motor in kg m squared.

**Reference answer:** $5$

### q2-d040

Labels: {'A': 'A2', 'B': 'B3', 'C': 'C1', 'D': 'D4'}

**Question:**

A minimal causal continuous-time rational SISO transfer has 7 finite poles and 5 finite zeros, counting multiplicities, and a nonzero numerator. Can it have a nonzero instantaneous feedthrough from input to output? Answer true or false.

**Reference answer:** false

### q2-d044

Labels: {'A': 'A3', 'B': 'B1', 'C': 'C1', 'D': 'D4'}

**Question:**

A stable underdamped second-order low-pass servo has positive DC gain, no zeros, and damped angular frequency 5 rad/s. Starting from rest, apply a positive unit step. Give the first peak time in seconds in exact form; pi is allowed.

**Reference answer:** $\frac{\pi}{5}$

### q2-d048

Labels: {'A': 'A4', 'B': 'B4', 'C': 'C3', 'D': 'D2'}

**Question:**

A dimensionless autonomous sampled system updates $(x,y)$ to $(g y,x/5)$, with real $g\geq0$. For every nonzero state require the Euclidean energy $x^2+y^2$ to decrease strictly on each tick. The admissible gains are $0\leq g<U$. Give the exact excluded upper endpoint $U$.

**Reference answer:** $1$

### q2-d052

Labels: {'A': 'A5', 'B': 'B1', 'C': 'C1', 'D': 'D4'}

**Question:**

A positive-gain root locus has three simple open-loop poles at minus 6, minus 7, and minus 8 and one finite zero at minus 5, all in inverse seconds. There are no other poles or zeros. Give the real-axis intersection of its infinite-branch asymptotes in inverse seconds.

**Reference answer:** $-8$

### q2-d057

Labels: {'A': 'A6', 'B': 'B2', 'C': 'C2', 'D': 'D4'}

**Question:**

At 2 rad/s a stable real LTI device has an in-phase gain of 5 and a quadrature gain of minus 2, i.e. the imaginary part of its frequency response is $-2$ using a cosine reference. In steady state with dimensionless input $u(t)=3\cos(2t)$, give the exact real output in sine and cosine terms for time in seconds.

**Reference answer:** $6 \sin{\left(2 t \right)} + 15 \cos{\left(2 t \right)}$

### q2-d061

Labels: {'A': 'A7', 'B': 'B5', 'C': 'C3', 'D': 'D2'}

**Question:**

A dimensionless sampled system has zero initial state and updates $p[k+1]=p[k]+v[k]$, $v[k+1]=v[k]+u[k]$. Reach $p[3]=10$, $v[3]=0$ using three real commands. Minimize input energy $u[0]^2+u[1]^2+u[2]^2$. Give the exact optimal first command $u[0]$.

**Reference answer:** $5$

### q2-d065

Labels: {'A': 'A8', 'B': 'B3', 'C': 'C1', 'D': 'D4'}

**Question:**

A PID loop uses a proportional path on error and an ideal differentiator of gain 5 on the negative measurement only. A reference step of amplitude 2 occurs while the measured position is continuous and has bounded derivative. Does the derivative path produce an impulse at the step instant? Answer true or false.

**Reference answer:** false

### q2-d069

Labels: {'A': 'A9', 'B': 'B2', 'C': 'C2', 'D': 'D3'}

**Question:**

A normalized tank level satisfies $\dot x=-5x+u$ with time in seconds. The command is held constant over each sampling interval of length $T>0$ seconds. For arbitrary initial level write the exact coefficient multiplying the current command in the one-step update as a function of $T$. Give a single expression; exponentials allowed.

**Reference answer:** $\frac{1}{5} - \frac{e^{- 5 T}}{5}$

### q2-d074

Labels: {'A': 'A10', 'B': 'B4', 'C': 'C3', 'D': 'D3'}

**Question:**

A normalized relay actuator has dead zone $d=5$ and describing function $N(A)=4\sqrt{1-(d/A)^2}/(\pi A)$ for sinusoid amplitude $A>d$. At the only eligible phase crossing the plant gain is $-k$, $k>0$. Under harmonic balance the amplitude equation is $kN(A)=1$. Give the exact least admissible $k$, allowing $\pi$ and including tangency.

**Reference answer:** $\frac{5 \pi}{2}$

### q3-d017

Labels: {'A': 'A1', 'B': 'B2', 'C': 'C3', 'D': 'D3'}

**Question:**

A normalized actuator obeys $\dot x=u x$. Its nominal command is $u_0=0$ until time zero and $u_0=1$ thereafter, with $x_0(0)=5$. Linearize for $t>0$ about the resulting nominal trajectory. In the first-order perturbation equation for $\delta\dot x$, give the exact coefficient of $\delta u$ as a function of $t$.

**Reference answer:** $5 e^{t}$

### q3-d022

Labels: {'A': 'A4', 'B': 'B4', 'C': 'C2', 'D': 'D3'}

**Question:**

The normalized positive-feedback model $\dot x=x^2$ starts at integer $x(0)=m$ with $-2\leq m\leq 6$. For which $m$ does its forward trajectory stay finite throughout the closed interval $0\leq t\leq 1/5$, including its endpoint? Give the set of integers in increasing order.

**Reference answer:** $\{-2, -1, 0, 1, 2, 3, 4\}$

### q3-d026

Labels: {'A': 'A7', 'B': 'B5', 'C': 'C3', 'D': 'D2'}

**Question:**

A normalized sampled plant obeys $p[k+1]=p[k]+v[k]+u[k]$, $v[k+1]=v[k]$, with same-index sensor $y[k]=p[k]+2u[k]$. Commands are $u[0]=5$, $u[1]=0$ and measurements are $y[0]=11$, $y[1]=11$. Initialize a plant-copy observer at $k=0$ to reproduce both measurements exactly under these commands. Give its required initial velocity as one signed integer.

**Reference answer:** $5$

### q3-d030

Labels: {'A': 'A9', 'B': 'B3', 'C': 'C3', 'D': 'D3'}

**Question:**

An ideal undamped stage satisfies $\ddot x+25x=u$ in normalized time and starts from rest at zero position. A zero-order hold applies $u=1$ continuously, with sampling period $2\pi/5$. The sampled positions all equal zero. Is the continuous position identically zero throughout the first hold interval? Answer true or false.

**Reference answer:** false