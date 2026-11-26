### q2-d037

Labels: {'A': 'A1', 'B': 'B6', 'C': 'C3', 'D': 'D3'}

**Question:**

Two bodies are thermally isolated from their surroundings. Their heat capacities are 2 and 10 J/K. Heat flows from body 1 to body 2 at a rate of 3 W/K times their temperature difference. Justify the existence of a conserved mean by finding the linear invariant $aT_1+bT_2$ that equals the common temperature when $T_1=T_2$. Show the heat balance and end with the exact coefficient $b$.

**Reference answer:** $\frac{5}{6}$

### q2-d041

Labels: {'A': 'A2', 'B': 'B1', 'C': 'C2', 'D': 'D1'}

**Question:**

At initial rest a continuous-time plant has $G(s)=(s+8)/[(s+5)(s+7)]$ in normalized units. For a unit impulse, what coefficient multiplies $e^{-5t}$ in the output for $t>0$? Give the exact signed coefficient.

**Reference answer:** $\frac{3}{2}$

### q2-d045

Labels: {'A': 'A3', 'B': 'B2', 'C': 'C2', 'D': 'D1'}

**Question:**

A continuous-time filter at initial rest has $G(s)=5/(s+5)$, with time in seconds. Its input is one from $t=0$ until the pulse ends at $t=2$ s, and zero thereafter. Give the exact output as a function of elapsed time $h=t-2>0$, allowing exponentials.

**Reference answer:** $\left(1 - e^{-10}\right) e^{- 5 h}$

### q2-d049

Labels: {'A': 'A4', 'B': 'B6', 'C': 'C3', 'D': 'D3'}

**Question:**

An unforced unit mass obeys $\ddot x+5\dot x+7x=0$ in normalized units. Its mechanical energy satisfies $\dot E=-5\dot x^2$. Explain why examining instants with zero energy derivative alone is insufficient. For the derivative to remain zero for all future time, what must the initial displacement be? Justify using the equation of motion and end with its exact value.

**Reference answer:** $0$

### q2-d053

Labels: {'A': 'A5', 'B': 'B3', 'C': 'C2', 'D': 'D1'}

**Question:**

A normalized unity negative feedback loop has $L(s)=K/[(s+7)((s+5)^2+1)]$. As positive gain increases from zero, does the pole initially at $-5+j$ move toward larger real part? Answer true or false.

**Reference answer:** true

### q2-d058

Labels: {'A': 'A6', 'B': 'B4', 'C': 'C2', 'D': 'D1'}

**Question:**

A unity-DC low-pass filter has $G(s)=p/(s+p)$ with positive corner frequency $p$ in rad/s. At angular frequency 15 rad/s the squared amplitude gain must be at most $1/10$, inclusive. Find the largest admissible $p$. Give the exact value in rad/s.

**Reference answer:** $5$

### q2-d062

Labels: {'A': 'A7', 'B': 'B3', 'C': 'C1', 'D': 'D4'}

**Question:**

A continuous-time LTI plant has one unobservable mode, a simple pole at minus 5 per second. Every other mode is observable. With exact measurements and a known input, is the pair detectable, so an observer can asymptotically eliminate every initial estimation error? Answer true or false.

**Reference answer:** true

### q2-d066

Labels: {'A': 'A8', 'B': 'B5', 'C': 'C3', 'D': 'D4'}

**Question:**

A normalized unity negative feedback servo has zero initial conditions. Near $s=0$ its loop gain is a finite positive constant times $s^{-m}$ to leading order, where $m$ is the nonnegative number of uncancelled integrators. Other dynamics may be designed to ensure strict closed-loop stability. To make tracking error tend to zero for $r(t)=5t^2$ applied from time zero, choose the smallest feasible $m$. Give one integer.

**Reference answer:** $3$

### q2-d071

Labels: {'A': 'A9', 'B': 'B5', 'C': 'C3', 'D': 'D4'}

**Question:**

A sampled servo uses a causal moving average of consecutive samples with equal weights summing to one. Reject two additive sinusoidal sensor disturbances, of periods 5 and 6 samples, exactly for every phase. Give the smallest positive integer window length in samples.

**Reference answer:** $30$

### q2-d075

Labels: {'A': 'A10', 'B': 'B6', 'C': 'C3', 'D': 'D4'}

**Question:**

At one specified frequency the nominal open-loop Nyquist point is $-1+15j$. Additive uncertainty permits every complex perturbation in the closed disk of radius $r\geq0$ centered at zero. Justify whether every allowed perturbed point stays at least 5 units from the critical point $-1$ by finding the limiting perturbation direction. End with the largest admissible $r$ as one integer.

**Reference answer:** $10$

### q3-d018

Labels: {'A': 'A1', 'B': 'B3', 'C': 'C2', 'D': 'D2'}

**Question:**

A normalized continuous-time plant satisfies $\dot x=-x+u$, $y=x+5u$ and instantaneous positive feedback $u=r+y/5$. At time zero $x(0)=0$ and $r(0)=1$. Does this interconnection admit a finite real pair of simultaneous values for $u(0),y(0)$? Answer true or false.

**Reference answer:** false

### q3-d023

Labels: {'A': 'A6', 'B': 'B1', 'C': 'C2', 'D': 'D1'}

**Question:**

A stable low-pass cascade has $G(s)=(5/(s+5))^6$, with time in seconds. Continue its unwrapped phase continuously from zero degrees at zero frequency along positive angular frequencies. At 5 rad/s give the signed phase in degrees as one integer.

**Reference answer:** $-270$

### q3-d027

Labels: {'A': 'A8', 'B': 'B5', 'C': 'C2', 'D': 'D4'}

**Question:**

A sampled PI servo transfers from manual output 15 V to automatic mode. In normalized signal units the first automatic command before integration is $u=2(r/2-y)+I$, in volts. The reference and measurement are both 5. Choose the stored integral contribution so that the switch produces no command jump. Give $I$ in volts as one integer.

**Reference answer:** $20$

### q3-d031

Labels: {'A': 'A10', 'B': 'B1', 'C': 'C2', 'D': 'D3'}

**Question:**

A displacement sensor with backlash has half-gap 5 mm. Its output stays fixed while the input is within 5 mm of the current output, then follows the moving input at exactly that separation. Input and output start at zero. The input moves continuously and monotonically to 15 mm, then reverses and moves monotonically to 9 mm. Give the final sensor output in mm as one integer.

**Reference answer:** $10$