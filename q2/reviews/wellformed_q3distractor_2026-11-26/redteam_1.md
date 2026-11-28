### q3-d062

Labels: {'A': 'A4', 'B': 'B4', 'C': 'C2', 'D': 'D3'}

**Question:**

A lab robot arm is driven by a brushed DC motor with armature resistance $2\,\Omega$, armature inductance $5$ mH and a $2048$-count encoder; the amplifier saturates at $24$ V and the motor's open-loop step response settles in about $3$ s. None of these numbers enter the model below. For small motions about the vertical the arm is open-loop unstable, and the plant from motor command to arm angle is $P(s)=\dfrac{s+1}{s(s-2)(s+4)}$. A proportional gain $K>0$ closes a unity negative feedback loop. A trial at $K=4$ was observed to be unstable. Let $K^*$ be the gain such that the closed loop is asymptotically stable exactly when $K>K^*$. Report the ordered pair $(a,b)$ with $a=K^*$ and $b>0$ the frequency in rad/s of the closed-loop poles on the imaginary axis when $K=K^*$. Give exact values.

**Reference answer:** $(16, 2 \sqrt{2})$

### q3-d064

Labels: {'A': 'A7', 'B': 'B5', 'C': 'C2', 'D': 'D2'}

**Question:**

A small satellite carries a reaction wheel of inertia $2\times10^{-3}$ kg m$^2$ and a star tracker accurate to $5$ arcseconds that updates at $10$ Hz; the attitude controller itself was designed separately and is not part of this question. In normalized units one attitude axis is modeled as $\dot x=Ax+Bu$, $y=Cx$ with $A$ having rows $(0,1)$ and $(0,0)$, $B=(0,1)^T$ and $C=(1,0)$. A full-order observer $\dot{\hat x}=A\hat x+Bu+L(y-C\hat x)$ with $L=(l_1,l_2)^T$ must place both estimation-error eigenvalues at $-4$ and $-5$. Report the ordered pair $(l_1,l_2)$. Give exact values.

**Reference answer:** $(9, 20)$

### q3-d066

Labels: {'A': 'A6', 'B': 'B1', 'C': 'C2', 'D': 'D1'}

**Question:**

In a teaching lab, a thermal plate is heated by a $60$ W element and measured with a thermocouple; students previously logged a $25$ s rise time with a different controller, and the room temperature drifts by about $1^\circ$C per hour. With the current controller the loop transfer function is $L(s)=\dfrac{20}{(s+1)(s+2)(s+3)}$, time in seconds, closed with unity negative feedback. Compute the gain margin, defined as $1/|L(j\omega_{180})|$ where $\omega_{180}>0$ is the frequency at which the phase of $L$ is $-180^\circ$. Give the gain margin as a plain ratio, not in decibels, as an exact value.

**Reference answer:** $3$

### q3-d068

Labels: {'A': 'A3', 'B': 'B1', 'C': 'C3', 'D': 'D3'}

**Question:**

A packaging conveyor uses a belt of mass $40$ kg on rollers of radius $5$ cm; an earlier PI tuning gave $12\%$ overshoot and was replaced, and the position sensor has a bandwidth of $200$ Hz, far above the loop bandwidth. In normalized units the belt position obeys $Y(s)=\dfrac{4}{s(s+5)}\,(U(s)+D(s))$, where $D$ is a load at the plant input, and the current controller is the pure gain $U=10\,E$ with unity negative feedback, $E=R-Y$. Starting at time zero the reference is the ramp $r(t)=3t$ and a constant load $d(t)=0.5$ acts from the same instant. Find the steady-state value of $e(t)$, signed, to 3 significant figures.

**Reference answer:** $0.325$