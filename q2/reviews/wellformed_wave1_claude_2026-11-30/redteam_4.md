### q2-d237

Labels: {'A': 'A1', 'B': 'B1', 'C': 'C2', 'D': 'D3'}

**Question:**

A series RLC circuit with $R=2\ \Omega$, $L=1$ H and $C=0.25$ F is driven by a source voltage $v_s$, and the output is the capacitor voltage $v_C$. Writing $V_C/V_s=\dfrac{\omega_n^2}{s^2+2\zeta\omega_n s+\omega_n^2}$, report the ordered pair $(\omega_n,\zeta)$ with $\omega_n$ in rad/s. Give exact values.

**Reference answer:** $(2, \frac{1}{2})$

### q2-d244

Labels: {'A': 'A3', 'B': 'B1', 'C': 'C2', 'D': 'D1'}

**Question:**

A system $G(s)=\dfrac{1}{s+2}$ has impulse response $h(t)$. Give the exact value of $\int_0^\infty h(t)^2\,dt$.

**Reference answer:** $\frac{1}{4}$

### q2-d248

Labels: {'A': 'A8', 'B': 'B1', 'C': 'C1', 'D': 'D4'}

**Question:**

A PI controller is written $C(s)=K_p\left(1+\dfrac{1}{T_i s}\right)$ with gain $K_p=2$ and reset time $T_i=0.5$ s. Give the location of its zero in the $s$-plane exactly.

**Reference answer:** $-2$

### q2-d252

Labels: {'A': 'A9', 'B': 'B1', 'C': 'C1', 'D': 'D4'}

**Question:**

A continuous closed-loop pole at $s=-2$ is sampled with period $T$, so it maps to $z=e^{sT}$. Choose the sampling period so the discrete pole is $e^{-0.2}$. Give $T$ in seconds exactly.

**Reference answer:** $\frac{1}{10}$

### q2-d256

Labels: {'A': 'A9', 'B': 'B1', 'C': 'C2', 'D': 'D3'}

**Question:**

A cart obeys $\ddot x=u$ with state $(x,\dot x)$. It is discretized with a zero-order hold and period $T=0.2$ s, giving $x[k+1]=A_dx[k]+B_du[k]$. Give the first entry of $B_d$ exactly.

**Reference answer:** $\frac{1}{50}$

### q2-d260

Labels: {'A': 'A9', 'B': 'B1', 'C': 'C1', 'D': 'D1'}

**Question:**

A stable discrete system has $H(z)=\dfrac{z+1}{z^2-0.5z}$. Give the exact sum $\sum_{k=0}^{\infty}h[k]$ of its impulse response.

**Reference answer:** $4$

### q2-d264

Labels: {'A': 'A2', 'B': 'B2', 'C': 'C2', 'D': 'D1'}

**Question:**

A plant $P(s)=\dfrac{1}{s+2}$ is controlled by $C(s)=\dfrac{4}{s}$ in unity negative feedback, and a disturbance $d$ adds at the plant input. With the reference at zero, give $Y(s)/D(s)$ as a single reduced fraction in $s$.

**Reference answer:** $\frac{s}{s^{2} + 2 s + 4}$

### q2-d268

Labels: {'A': 'A2', 'B': 'B1', 'C': 'C1', 'D': 'D3'}

**Question:**

A system with zero initial conditions obeys $\ddot y+3\dot y+2y=\dot u+4u$. Its transfer function $Y(s)/U(s)$ has one finite zero. Give it exactly.

**Reference answer:** $-4$

### q2-d272

Labels: {'A': 'A2', 'B': 'B2', 'C': 'C2', 'D': 'D1'}

**Question:**

A forward path $G(s)=\dfrac{10}{s(s+2)}$ is closed by negative feedback through a sensor $H(s)=\dfrac{1}{s+5}$. Give the closed-loop characteristic polynomial as a monic polynomial in $s$.

**Reference answer:** $s^{3} + 7 s^{2} + 10 s + 10$

### q2-d276

Labels: {'A': 'A4', 'B': 'B1', 'C': 'C1', 'D': 'D2'}

**Question:**

A scalar sampled system obeys $x[k+1]=\frac{1}{2}x[k]$. Its quadratic Lyapunov function $V=Px^2$ satisfies the discrete Lyapunov equation $aPa-P=-1$ with $a=\frac{1}{2}$. Give the exact value of $P$.

**Reference answer:** $\frac{4}{3}$

### q2-d280

Labels: {'A': 'A4', 'B': 'B6', 'C': 'C1', 'D': 'D4'}

**Question:**

A pure integrator has transfer function $G(s)=1/s$ and impulse response $h(t)=1$ for $t\geq 0$. True or false: the integrator is BIBO stable because its impulse response is bounded. Answer true or false.

**Reference answer:** false

### q2-d284

Labels: {'A': 'A6', 'B': 'B2', 'C': 'C2', 'D': 'D4'}

**Question:**

A stable minimum phase first-order system with positive DC gain has an asymptotic Bode magnitude plot that is flat at $20$ dB below $2$ rad/s and falls at $-20$ dB/decade above $2$ rad/s. Give its transfer function $G(s)$ exactly.

**Reference answer:** $\frac{20}{s + 2}$

### q2-d288

Labels: {'A': 'A9', 'B': 'B2', 'C': 'C1', 'D': 'D3'}

**Question:**

A digital controller computes $y[k]=0.6\,y[k-1]+0.2\,u[k]+0.4\,u[k-1]$ with zero initial conditions. Give its transfer function $Y(z)/U(z)$ as a single ratio of polynomials in $z$.

**Reference answer:** $\frac{z + 2}{5 z - 3}$

### q2-d292

Labels: {'A': 'A6', 'B': 'B1', 'C': 'C1', 'D': 'D4'}

**Question:**

A pure time delay of $0.1$ s has transfer function $e^{-0.1s}$. Give its phase at $10$ rad/s in degrees, taking the value in $(-180,180]$, to 4 significant figures.

**Reference answer:** $-57.30$

### q2-d296

Labels: {'A': 'A6', 'B': 'B1', 'C': 'C3', 'D': 'D1'}

**Question:**

A unity negative feedback loop has $L(s)=\dfrac{100}{(s+1)(s+2)(s+3)}$, which has no open-loop right half-plane poles. Give the net number of clockwise encirclements of the point $-1$ by the Nyquist plot of $L$ over the full Nyquist contour.

**Reference answer:** $2$

### q2-d300

Labels: {'A': 'A5', 'B': 'B1', 'C': 'C2', 'D': 'D4'}

**Question:**

A negative gain root locus ($K<0$) has three open-loop poles and no finite zeros. Give the smallest positive angle, in degrees measured from the positive real axis, of its asymptotes.

**Reference answer:** $120$

### q2-d304

Labels: {'A': 'A5', 'B': 'B1', 'C': 'C3', 'D': 'D1'}

**Question:**

A unity negative feedback loop has $L(s)=\dfrac{K}{s(s+2)(s+5)}$. With $K=10$, give the exact sum of the three closed-loop poles.

**Reference answer:** $-7$

### q2-d308

Labels: {'A': 'A4', 'B': 'B4', 'C': 'C1', 'D': 'D1'}

**Question:**

A closed loop has characteristic polynomial $s^2+(k-1)s+(2-k)$ with real gain $k$. The loop is asymptotically stable exactly for $k$ in an open interval $(a,b)$. Report the ordered pair $(a,b)$ exactly.

**Reference answer:** $(1, 2)$

### q2-d312

Labels: {'A': 'A6', 'B': 'B5', 'C': 'C1', 'D': 'D4'}

**Question:**

An integrator controller $K/s$ with $K>0$ must have magnitude $0$ dB at $10$ rad/s. Give the exact gain $K$.

**Reference answer:** $10$

### q3-d084

Labels: {'A': 'A3', 'B': 'B1', 'C': 'C2', 'D': 'D4'}

**Question:**

A plotted unit-step response of a stable underdamped second-order system with no zeros and unit DC gain starts at zero, rises, and reaches its first and largest maximum $y=1.25$ at $t=0.5$ s before settling to $1$. Find the undamped natural frequency $\omega_n$ in rad/s. Give it to 4 significant figures.

**Reference answer:** $6.868$