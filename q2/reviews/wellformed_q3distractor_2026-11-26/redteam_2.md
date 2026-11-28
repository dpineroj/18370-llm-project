### q3-d063

Labels: {'A': 'A9', 'B': 'B4', 'C': 'C2', 'D': 'D1'}

**Question:**

A microcontroller with a $12$-bit ADC and a $168$ MHz clock runs a position loop; an older firmware sampled at $100$ Hz, the new one at $1$ kHz, and the quantization noise is negligible at this resolution. The identified discrete-time open-loop transfer function at the new rate, including hold and sampling, is $G(z)=\dfrac{K(z+0.5)}{(z-1)(z-0.5)}$, and the loop is closed with unity negative feedback with $K>0$. The closed loop is stable for small $K>0$. Find the supremum of the gains $K$ for which it is stable. Give the exact value.

**Reference answer:** $1$

### q3-d065

Labels: {'A': 'A5', 'B': 'B1', 'C': 'C2', 'D': 'D1'}

**Question:**

A pump-speed loop was first designed with a lead compensator that gave $45^\circ$ phase margin at $3$ rad/s; that compensator was removed, and the plant's actuator also has a $0.2$ s rate limit that is never reached in small-signal operation. With only a positive gain $K$ in unity negative feedback, the root locus is that of $1+K\,L(s)=0$ with $L(s)=\dfrac{1}{s(s+3)(s+6)}$. As $K$ increases from zero, two branches cross into the right half-plane. Report the ordered pair $(a,b)$ with $a$ the gain at which they cross the imaginary axis and $b>0$ the crossing frequency in rad/s. Give exact values.

**Reference answer:** $(162, 3 \sqrt{2})$

### q3-d067

Labels: {'A': 'A1', 'B': 'B1', 'C': 'C2', 'D': 'D3'}

**Question:**

A water tank has cross-sectional area $0.5$ m$^2$, a height of $2$ m, an outlet orifice of diameter $3$ cm, and a level sensor with $1$ mm resolution; the plant engineers also note that the inlet valve has a $2$ s stroke time. In normalized units the level dynamics, which already includes the tank area, orifice and gravity constants, are $\dot h=-2\sqrt{h}+u$ with $h>0$. The tank is to be held at the equilibrium level $h=4$. Report the ordered pair $(a,b)$ where $a$ is the constant inflow $u$ that holds this equilibrium and $b$ is the pole of the linearized model $\delta\dot h=b\,\delta h+\delta u$ about it. Give exact values.

**Reference answer:** $(4, - \frac{1}{2})$

### q3-d069

Labels: {'A': 'A3', 'B': 'B1', 'C': 'C2', 'D': 'D3'}

**Question:**

A quadcopter weighs $1.2$ kg, has four rotors, and runs on a $14.8$ V battery; its design brief asked for an overshoot below $10\%$, and an extra filter pole at $s=-20$ was considered during design but was not installed. After tuning, the altitude loop from commanded to actual altitude has closed-loop transfer function exactly $T(s)=\dfrac{13}{s^2+4s+13}$, with time in seconds and zero initial conditions. For a unit step command, compute the percent overshoot, defined as $100\,(y_{\max}-y_\infty)/y_\infty$. Give it to 4 significant figures.

**Reference answer:** $12.31$