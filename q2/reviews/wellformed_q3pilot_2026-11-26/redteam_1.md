### q3-d049

Labels: {'A': 'A6', 'B': 'B1', 'C': 'C2', 'D': 'D1'}

**Question:**

A unity negative feedback loop has loop transfer function $L(s)=\dfrac{10}{s(s+1)(s+5)}$ with time in seconds. It has a single gain crossover frequency $\omega_c$ where $|L(j\omega_c)|=1$. Define the phase margin as $180^\circ+\angle L(j\omega_c)$ with the phase taken continuously from $-90^\circ$ at low frequency. Give the phase margin in degrees to 4 significant figures.

**Reference answer:** $25.39$

### q3-d051

Labels: {'A': 'A3', 'B': 'B1', 'C': 'C3', 'D': 'D1'}

**Question:**

A servo has closed-loop transfer function $T(s)=\dfrac{10}{(s+1)(s^2+2s+10)}$ with time in seconds, zero initial conditions and a unit step reference. Define the 2% settling time as the smallest $t_s$ such that $|y(t)-y_\infty|\leq 0.02\,|y_\infty|$ for all $t\geq t_s$, where $y_\infty$ is the final value. Compute this exact definition (not an envelope approximation). Give $t_s$ in seconds to 3 significant figures.

**Reference answer:** $3.66$

### q3-d053

Labels: {'A': 'A4', 'B': 'B4', 'C': 'C3', 'D': 'D1'}

**Question:**

A plant $P(s)=\dfrac{s+2}{s(s-1)(s+6)}$ is controlled by a proportional gain $K>0$ in unity negative feedback (error $e=r-y$). Let $K^*$ be the gain such that the closed loop is asymptotically stable exactly when $K>K^*$. Report the ordered triple $(a,b,c)$ where $a=K^*$, $b>0$ is the frequency in rad/s of the closed-loop poles on the imaginary axis when $K=K^*$, and $c$ is the signed steady-state value of $e(t)$ for a unit ramp reference when $K=20$. Give exact values.

**Reference answer:** $(10, 2, - \frac{3}{20})$

### q3-d055

Labels: {'A': 'A8', 'B': 'B5', 'C': 'C2', 'D': 'D1'}

**Question:**

A plant $P(s)=\dfrac{1}{s(s+2)}$ is controlled by $C(s)=\dfrac{K(s+1)}{s+p}$ in unity negative feedback. Choose real $K$ and $p$ so that two of the three closed-loop poles are exactly $-2\pm 2j$. Report the ordered triple $(K,p,s_3)$ where $s_3$ is the remaining closed-loop pole. Give exact values.

**Reference answer:** $(\frac{16}{3}, \frac{8}{3}, - \frac{2}{3})$

### q3-d057

Labels: {'A': 'A4', 'B': 'B1', 'C': 'C2', 'D': 'D1'}

**Question:**

A closed-loop system has characteristic polynomial $p(s)=s^6+4s^4+5s^3-6s^2+20s-24$. Counting multiplicity, report the ordered triple $(a,b,c)$ where $a$ is the number of roots with positive real part, $b$ the number on the imaginary axis, and $c$ the number with negative real part. Give three integers.

**Reference answer:** $(3, 2, 1)$

### q3-d059

Labels: {'A': 'A2', 'B': 'B2', 'C': 'C2', 'D': 'D1'}

**Question:**

In a block diagram with zero initial conditions, the outer error is $E=R-Y$. A controller $G_1(s)=\dfrac{1}{s+2}$ acts on $E$, and its output is added to a feedforward signal $\frac{1}{2} R$ to form $V$. The signal $V$ drives an inner loop: $W=V-2Y$ and $Y=G_2(s)W$ with $G_2(s)=\dfrac{3}{s+1}$. Give $Y(s)/R(s)$ as a single reduced fraction in $s$.

**Reference answer:** $\frac{3 \left(s + 4\right)}{2 \left(s^{2} + 9 s + 17\right)}$