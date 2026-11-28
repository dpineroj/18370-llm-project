### q2-d191

Labels: {'A': 'A10', 'B': 'B1', 'C': 'C2', 'D': 'D1'}

**Question:**

A unity negative feedback loop has loop transfer function $L(s)=\dfrac{4}{s(s+2)}$. The sensitivity function is $S(s)=1/(1+L(s))$. Find the peak sensitivity $M_s=\max_{\omega\geq 0}|S(j\omega)|$. Give $M_s$ to 4 significant figures.

**Reference answer:** $1.468$

### q2-d193

Labels: {'A': 'A10', 'B': 'B1', 'C': 'C1', 'D': 'D1'}

**Question:**

A unity negative feedback loop has $L(s)=\dfrac{10}{s+1}$, time in seconds. An output disturbance at $1$ rad/s is attenuated by the factor $|S(j1)|$, where $S=1/(1+L)$. Give $|S(j1)|$ exactly.

**Reference answer:** $\frac{\sqrt{61}}{61}$

### q2-d195

Labels: {'A': 'A1', 'B': 'B1', 'C': 'C2', 'D': 'D3'}

**Question:**

A DC motor obeys $J\dot\omega=K i-b\omega$ and $L\dot i=V-Ri-K\omega$ with $J=0.01$, $b=0.1$, $K=0.01$, $R=1$ and $L=0.5$ in SI units. For a constant voltage $V$, the speed settles to $\omega_\infty=G_0 V$. Give the exact steady-state gain $G_0$ in rad/s per volt.

**Reference answer:** $\frac{100}{1001}$

### q2-d197

Labels: {'A': 'A1', 'B': 'B1', 'C': 'C1', 'D': 'D3'}

**Question:**

A $2$ kg cart moving on a level track is pushed by a constant force of $3$ N and resisted by viscous friction $0.5\,v$ N, where $v$ is its velocity in m/s. Starting from rest, report the ordered pair $(a,b)$ where $a$ is the terminal velocity in m/s and $b$ is the time constant of the velocity response in seconds. Give exact values.

**Reference answer:** $(6, 4)$

### q2-d199

Labels: {'A': 'A2', 'B': 'B1', 'C': 'C2', 'D': 'D4'}

**Question:**

A system with zero initial conditions has impulse response $h(t)=3e^{-2t}-e^{-5t}$ for $t\geq 0$. Its transfer function has exactly one finite zero. Give that zero exactly.

**Reference answer:** $- \frac{13}{2}$

### q2-d201

Labels: {'A': 'A5', 'B': 'B1', 'C': 'C1', 'D': 'D1'}

**Question:**

The positive gain root locus of $1+K\,\dfrac{(s+1)(s+3)}{s(s+2)(s+4)(s+6)}=0$ has two branches that go to infinity along asymptotes. Give the exact real-axis point where the asymptotes meet.

**Reference answer:** $-4$

### q2-d203

Labels: {'A': 'A9', 'B': 'B1', 'C': 'C1', 'D': 'D1'}

**Question:**

The plant $G(s)=\dfrac{3}{s+2}$ is discretized with a zero-order hold and sampling period $T=0.1$ s to obtain $G_d(z)$. Give the exact DC gain $G_d(1)$.

**Reference answer:** $\frac{3}{2}$

### q2-d205

Labels: {'A': 'A9', 'B': 'B1', 'C': 'C1', 'D': 'D4'}

**Question:**

A discrete-time closed loop has a complex pole pair $0.8\,e^{\pm j\pi/4}$. Its free response is a decaying sinusoid. Give the oscillation period measured in samples, exactly.

**Reference answer:** $8$

### q2-d207

Labels: {'A': 'A3', 'B': 'B1', 'C': 'C2', 'D': 'D1'}

**Question:**

A plant $P(s)=\dfrac{1}{s+1}$ is controlled by the gain $C=4$ in unity negative feedback. The reference is zero and a step output disturbance of size $2$ is added to the plant output, so the measured output is $y=Pu+d$. Give the exact steady-state value of $y$.

**Reference answer:** $\frac{2}{5}$

### q2-d209

Labels: {'A': 'A6', 'B': 'B1', 'C': 'C2', 'D': 'D1'}

**Question:**

A closed loop has $T(s)=\dfrac{1}{s^2+0.4s+1}$, time in seconds. Give the exact frequency in rad/s at which $|T(j\omega)|$ is largest.

**Reference answer:** $\frac{\sqrt{23}}{5}$

### q2-d211

Labels: {'A': 'A8', 'B': 'B5', 'C': 'C2', 'D': 'D1'}

**Question:**

A plant $P(s)=\dfrac{1}{s+3}$ is controlled by a PI controller $C(s)=K_p+\dfrac{K_i}{s}$ in unity negative feedback. Choose the gains so the controller zero cancels the plant pole and the closed loop is first order with time constant $0.2$ s. Report the ordered pair $(K_p,K_i)$. Give exact values.

**Reference answer:** $(5, 15)$

### q3-d073

Labels: {'A': 'A4', 'B': 'B4', 'C': 'C3', 'D': 'D1'}

**Question:**

A conveyor tension loop runs on a programmable logic controller with a $2$ ms scan time, and its load cell is calibrated monthly; maintenance records show the drive was rewound last spring. None of these facts enter the model below. In normalized units the current design closes a unity negative feedback loop around $L(s)=\dfrac{K(s+3)}{s(s+1)(s+2)(s+4)}$ with a gain $K>0$, and the closed loop is stable for small $K>0$. For comparison, an older version of the same loop used $L(s)=\dfrac{K}{s(s+1)(s+2)}$ and was stable for $0<K<6$; that version is no longer installed, and a tension specification of $\pm 2\%$ is met at the current operating gain. For the current design only, find the supremum of the gains $K$ for which the closed loop is stable, to 4 significant figures.

**Reference answer:** $9.646$

### q3-d075

Labels: {'A': 'A2', 'B': 'B2', 'C': 'C3', 'D': 'D1'}

**Question:**

A chemical dosing skid has two metering pumps, a stainless mixing chamber and a flow meter calibrated to $0.5\%$; the plant operators log the dosing rate every minute. None of this enters the model below. In normalized units with zero initial conditions the block diagram is: $V=G_1(s)\,(R-2Y)$ with $G_1(s)=\dfrac{2}{s+1}$, and an inner loop with positive feedback $Y=G_2(s)\,(V+Y)$ with $G_2(s)=\dfrac{1}{s+3}$. An earlier layout used negative feedback in the inner loop, giving $Y=G_2(s)\,(V-Y)$, but it was rewired last month; the outer sensor gain of $2$ was kept. For the current wiring described above, give $Y(s)/R(s)$ as a single reduced fraction in $s$.

**Reference answer:** $\frac{2}{s^{2} + 3 s + 6}$

### q3-d077

Labels: {'A': 'A9', 'B': 'B4', 'C': 'C2', 'D': 'D1'}

**Question:**

A digital temperature loop for a reflow oven runs on a $32$-bit processor with a $16$-bit ADC, and the heater uses solid-state relays; none of these details enter the model below. The identified discrete open-loop transfer function is $G(z)=\dfrac{K(z+0.2)}{(z-0.8)(z-0.5)}$, closed with unity negative feedback and a gain $K>0$; the closed loop is stable for small $K>0$. The same oven was previously run with a slower sampling period, for which the identified model had poles at $0.64$ and $0.25$ instead; that model is not the one asked about, and the current loop meets the $\pm 1^\circ$C regulation requirement at its operating gain. For the current model $G(z)$ above, find the supremum of the gains $K$ for which the closed loop is stable. Give the exact value.

**Reference answer:** $3$

### q3-d079

Labels: {'A': 'A6', 'B': 'B1', 'C': 'C3', 'D': 'D1'}

**Question:**

A remotely operated pan stage is controlled over a wireless link whose radio uses a $2.4$ GHz carrier, and the stage motor has a $100{:}1$ gearbox; none of these details enter the model below. With time in seconds, the loop transfer function including the network delay is $L(s)=\dfrac{8\,e^{-0.1s}}{(s+1)(s+2)}$, closed with unity negative feedback, and it has a single gain crossover. Over a wired link the same loop has no delay, and a slower radio mode adds $0.3$ s of delay instead, but neither of those configurations is the one asked about; the operators require a phase margin of at least $30^\circ$. For the loop with the $0.1$ s delay given above, compute the phase margin in degrees, $180^\circ+\angle L(j\omega_c)$ with the phase taken continuously from $0^\circ$ at zero frequency, to 4 significant figures.

**Reference answer:** $49.33$