### q3-d050

Labels: {'A': 'A6', 'B': 'B4', 'C': 'C3', 'D': 'D1'}

**Question:**

A plant with a pure transport delay is controlled with a proportional gain $K>0$ in unity negative feedback, so the loop transfer function is $L(s)=\dfrac{K e^{-0.5 s}}{s(s+1)}$ with time in seconds. The closed loop is stable for all sufficiently small $K>0$. Find the supremum of the gains $K$ for which the closed loop is stable. Give $K$ to 4 significant figures.

**Reference answer:** $2.150$

### q3-d052

Labels: {'A': 'A9', 'B': 'B4', 'C': 'C3', 'D': 'D1'}

**Question:**

A continuous plant $P(s)=\dfrac{1}{s(s+1)}$ (time in seconds) is driven through a zero-order hold and its output is sampled every $T=0.5$ s. A discrete proportional controller $u[k]=K\,e[k]$ closes a unity negative feedback loop at the sampling instants. The sampled closed loop is stable for all sufficiently small $K>0$. Find the supremum of the gains $K>0$ for which it is stable. Give $K$ to 4 significant figures.

**Reference answer:** $4.362$

### q3-d054

Labels: {'A': 'A9', 'B': 'B5', 'C': 'C2', 'D': 'D2'}

**Question:**

A sampled plant has state update $x[k+1]=Ax[k]+Bu[k]$ with $A$ having rows $(1,2)$ and $(0,1/2)$ and $B=(0,1)^T$. Design state feedback $u[k]=-k_1x_1[k]-k_2x_2[k]$ that is deadbeat (both closed-loop eigenvalues at $z=0$). Report the ordered triple $(k_1,k_2,N)$, where $N$ is the smallest number of steps after which $x[N]=0$ for every initial state. Give exact values as an ordered triple.

**Reference answer:** $(\frac{1}{2}, \frac{3}{2}, 2)$

### q3-d056

Labels: {'A': 'A4', 'B': 'B1', 'C': 'C2', 'D': 'D1'}

**Question:**

A loop $L(s)=\dfrac{K}{(s+1)^2(s+3)}$ with $K>0$ is closed with unity negative feedback. Report the ordered triple $(K_u,\omega_u,G_0)$ where $K_u$ is the gain at which closed-loop poles first reach the imaginary axis, $\omega_u>0$ is their frequency in rad/s at that gain, and $G_0$ is the closed-loop DC gain $Y(0)/R(0)$ when $K=8$. Give exact values.

**Reference answer:** $(32, \sqrt{7}, \frac{8}{11})$

### q3-d058

Labels: {'A': 'A3', 'B': 'B1', 'C': 'C2', 'D': 'D1'}

**Question:**

With zero initial conditions, the output of a feedback system has Laplace transform $Y(s)=\dfrac{s+3}{(s+1)^2(s^2+2s+5)}$, with time in seconds. Find $y(2)$, the output at $t=2$ s. Give it to 4 significant figures.

**Reference answer:** $0.2169$

### q3-d060

Labels: {'A': 'A5', 'B': 'B1', 'C': 'C2', 'D': 'D1'}

**Question:**

For the positive gain root locus of $1+K\,\dfrac{s+3}{s(s+1)(s+5)}=0$ with $K>0$, two branches start at $s=0$ and $s=-1$, meet on the real axis between them, and break away into the complex plane. Give the breakaway point to 4 significant figures.

**Reference answer:** $-0.5225$