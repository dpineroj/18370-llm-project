### q2-d192

Labels: {'A': 'A10', 'B': 'B1', 'C': 'C1', 'D': 'D1'}

**Question:**

A servo has closed-loop transfer function $T(s)=\dfrac{16}{s^2+4\sqrt{2}\,s+16}$, time in seconds. Define the bandwidth as the lowest frequency $\omega_B>0$ at which $|T(j\omega_B)|=|T(0)|/\sqrt{2}$. Give the exact bandwidth in rad/s.

**Reference answer:** $4$

### q2-d194

Labels: {'A': 'A10', 'B': 'B4', 'C': 'C2', 'D': 'D1'}

**Question:**

A stable plant $G(s)=\dfrac{2}{s+1}$ is connected in feedback with an unknown stable linear block $\Delta$. By the small-gain theorem, the loop is stable for every such $\Delta$ whose H-infinity norm (peak gain over frequency) is strictly less than a bound $\gamma$. Give the largest bound $\gamma$ that this small-gain argument guarantees, exactly.

**Reference answer:** $\frac{1}{2}$

### q2-d196

Labels: {'A': 'A1', 'B': 'B2', 'C': 'C2', 'D': 'D3'}

**Question:**

An input voltage $u$ drives a resistor $R$ into node 1, which has capacitor $C$ to ground; node 1 connects through a second resistor $R$ to node 2, which has a second capacitor $C$ to ground, and the output is the node 2 voltage with no load. In normalized units $R=C=1$. Give the exact slower (closer to zero) pole of the transfer function from $u$ to the output.

**Reference answer:** $- \frac{3}{2} + \frac{\sqrt{5}}{2}$

### q2-d198

Labels: {'A': 'A2', 'B': 'B1', 'C': 'C2', 'D': 'D1'}

**Question:**

A system with zero initial conditions has $G(s)=\dfrac{2-s}{(s+1)(s+3)}$. For a unit step input, give the exact initial slope $\dot y(0^+)$ of the output.

**Reference answer:** $-1$

### q2-d200

Labels: {'A': 'A2', 'B': 'B2', 'C': 'C2', 'D': 'D2'}

**Question:**

A system has $\dot x=Ax+Bu$, $y=Cx$ with $A$ having rows $(0,1)$ and $(-6,-5)$, $B=(0,1)^T$ and $C=(2,1)$. Give the transfer function $Y(s)/U(s)$ in reduced form.

**Reference answer:** $\frac{1}{s + 3}$

### q2-d202

Labels: {'A': 'A5', 'B': 'B1', 'C': 'C2', 'D': 'D1'}

**Question:**

For the positive gain root locus of $1+K\,\dfrac{s+3}{s(s+1)(s+5)}=0$, consider the parts of the real axis that belong to the locus between finite poles and zeros (exclude any segment extending to minus infinity). Give their total length exactly.

**Reference answer:** $3$

### q2-d204

Labels: {'A': 'A9', 'B': 'B1', 'C': 'C2', 'D': 'D1'}

**Question:**

A discrete-time plant $G(z)=\dfrac{1}{z-0.9}$ is controlled by the gain $K=0.25$ in unity negative feedback. For a unit step reference, give the exact final value of the output.

**Reference answer:** $\frac{5}{7}$

### q2-d206

Labels: {'A': 'A3', 'B': 'B1', 'C': 'C2', 'D': 'D1'}

**Question:**

A system has $G(s)=\dfrac{1}{(s+1)(s+3)}$ with time in seconds and zero initial conditions. Its impulse response rises from zero, peaks once and decays. Give the exact time of the peak in seconds.

**Reference answer:** $\log{\left(\sqrt{3} \right)}$

### q2-d208

Labels: {'A': 'A6', 'B': 'B1', 'C': 'C1', 'D': 'D1'}

**Question:**

For $G(s)=\dfrac{100}{s+10}$ with time in seconds, give the exact magnitude $|G(j10)|$ of the frequency response at $10$ rad/s.

**Reference answer:** $5 \sqrt{2}$

### q2-d210

Labels: {'A': 'A8', 'B': 'B1', 'C': 'C1', 'D': 'D1'}

**Question:**

A lead compensator is $C(s)=\dfrac{s+1}{s+9}$. Its phase lead is the phase of $C(j\omega)$ for $\omega>0$. Give the maximum phase lead in degrees to 4 significant figures.

**Reference answer:** $53.13$

### q2-d212

Labels: {'A': 'A10', 'B': 'B1', 'C': 'C3', 'D': 'D1'}

**Question:**

An ideal relay with output $\pm 1$ drives the plant $G(s)=\dfrac{6}{s(s+1)(s+2)}$, and the plant output is fed back through negative feedback to the relay input. Use the describing function $N(A)=\dfrac{4}{\pi A}$ of the relay for a sinusoidal input of amplitude $A$. Harmonic balance $1+N(A)G(j\omega)=0$ predicts a limit cycle. Give the predicted amplitude $A$ exactly.

**Reference answer:** $\frac{4}{\pi}$

### q3-d074

Labels: {'A': 'A3', 'B': 'B1', 'C': 'C3', 'D': 'D3'}

**Question:**

A telescope azimuth drive uses a direct-drive motor and a $24$-bit absolute encoder, and its enclosure is temperature controlled; none of these details enter the model below. In normalized units the azimuth angle obeys $Y(s)=\dfrac{5}{s(s+2)}\,(U(s)+D(s))$, where $D$ is a torque load at the plant input, and the current controller is $U=8E$ with unity negative feedback, $E=R-Y$. From time zero the reference is the ramp $r(t)=2t$ and a constant load $d(t)=0.4$ acts from the same instant. A PI controller $U=(8+2/s)E$ was also evaluated on this drive and would remove the ramp error entirely, but it was rejected because of its overshoot, and with no load the current loop's ramp error is $0.1$. For the current proportional controller with the load acting, find the steady-state value of $e(t)$, signed, to 3 significant figures.

**Reference answer:** $0.0500$

### q3-d076

Labels: {'A': 'A8', 'B': 'B5', 'C': 'C2', 'D': 'D1'}

**Question:**

A camera gimbal uses a brushless motor with a $12$-pole rotor and a magnetic encoder, powered from a $3$-cell battery; none of these details enter the model below. In normalized units the plant is $P(s)=\dfrac{1}{s(s+1)}$ and the compensator is $C(s)=\dfrac{K(s+z)}{s+10}$ with the pole fixed at $-10$, in unity negative feedback. The gains $K$ and $z$ are to be chosen so that two of the three closed-loop poles are exactly $-2\pm 2j$. A competing design with the compensator pole at $-20$ was also worked out but was not selected, and the gimbal specification also limits the closed-loop bandwidth to $20$ rad/s. For the compensator with its pole at $-10$, report the ordered triple $(K,z,s_3)$, where $s_3$ is the remaining closed-loop pole. Give exact values.

**Reference answer:** $(26, \frac{28}{13}, -7)$

### q3-d078

Labels: {'A': 'A7', 'B': 'B5', 'C': 'C2', 'D': 'D2'}

**Question:**

A magnetic levitation rig uses an electromagnet driven by a $48$ V amplifier and a Hall-effect position sensor, and the steel ball has a mass of $30$ g; none of these details enter the model below. In normalized units the linearized model is $\dot x_1=x_2$, $\dot x_2=x_3$, $\dot x_3=2x_1+x_2-2x_3+u$, with state feedback $u=-k_1x_1-k_2x_2-k_3x_3$. An earlier controller placed all three closed-loop eigenvalues at $-2$ and was abandoned because it saturated the amplifier, and an observer for this rig is designed separately. For closed-loop eigenvalues exactly $-1$, $-2$ and $-3$, report the ordered triple $(k_1,k_2,k_3)$. Give exact values.

**Reference answer:** $(8, 12, 4)$

### q3-d080

Labels: {'A': 'A5', 'B': 'B5', 'C': 'C3', 'D': 'D1'}

**Question:**

A winch for a research vessel is driven by a hydraulic motor rated at $15$ kW, with a drum of diameter $0.6$ m; none of these details enter the model below. In normalized units the loop is $1+K\,L(s)=0$ with $L(s)=\dfrac{1}{s(s+4)(s+8)}$ in unity negative feedback and $K>0$. The design places the complex pair of closed-loop poles on the branch leaving the real axis between $0$ and $-4$, at damping ratio exactly $0.5$. A second candidate with damping ratio $0.7$ was also evaluated and rejected as too slow, and for the chosen design the third closed-loop pole lies to the left of $-8$. For damping ratio exactly $0.5$, report the ordered pair $(K,\sigma)$, where $\sigma$ is the common real part of that complex pair. Give exact values.

**Reference answer:** $(\frac{1792}{27}, - \frac{4}{3})$