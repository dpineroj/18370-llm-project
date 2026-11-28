### q3-d070

Labels: {'A': 'A4', 'B': 'B4', 'C': 'C2', 'D': 'D3'}

**Question:**

A lab robot arm is driven by a brushed DC motor with armature resistance $2\,\Omega$, armature inductance $5$ mH and a $2048$-count encoder; the amplifier saturates at $24$ V and the shaft bearings are rated for $10^4$ hours. None of these numbers enter the model below. For small motions about the vertical the arm is open-loop unstable, and the plant from motor command to arm angle is $P(s)=\dfrac{s+1}{s(s-2)(s+4)}$. A proportional gain $K>0$ closes a unity negative feedback loop. A trial at $K=4$ was observed to be unstable. Let $K^*$ be the gain such that the closed loop is asymptotically stable exactly when $K>K^*$. Report the ordered pair $(a,b)$ with $a=K^*$ and $b>0$ the frequency in rad/s of the closed-loop poles on the imaginary axis when $K=K^*$. Give exact values.

**Reference answer:** $(16, 2 \sqrt{2})$

### q3-d071

Labels: {'A': 'A1', 'B': 'B1', 'C': 'C2', 'D': 'D3'}

**Question:**

A municipal water tank is monitored by a level sensor with $1$ mm resolution that reports every $2$ s, its inlet valve has a $2$ s stroke time, and the site logs show the pump was replaced last year. In dimensionless units (level and time both normalized, with all tank constants absorbed so the equation already includes them) the level obeys $\dot h=-2\sqrt{h}+u$ with $h>0$. The tank is to be held at the equilibrium level $h=4$. Report the ordered pair $(a,b)$ where $a$ is the constant inflow $u$ that holds this equilibrium and $b$ is the pole of the linearized model $\delta\dot h=b\,\delta h+\delta u$ about it. Give exact values.

**Reference answer:** $(4, - \frac{1}{2})$

### q3-d072

Labels: {'A': 'A5', 'B': 'B1', 'C': 'C2', 'D': 'D1'}

**Question:**

A pump-speed loop was first designed with a lead compensator that gave $45^\circ$ phase margin at $3$ rad/s; that compensator was removed, and the plant's actuator also has a speed rate limit of $50$ rpm per second that is never reached in small-signal operation. With only a positive gain $K$ in unity negative feedback, the root locus is that of $1+K\,L(s)=0$ with $L(s)=\dfrac{1}{s(s+3)(s+6)}$. As $K$ increases from zero, two branches cross into the right half-plane. Report the ordered pair $(a,b)$ with $a$ the gain at which they cross the imaginary axis and $b>0$ the crossing frequency in rad/s. Give exact values.

**Reference answer:** $(162, 3 \sqrt{2})$