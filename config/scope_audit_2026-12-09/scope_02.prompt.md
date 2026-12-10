You are checking questions submitted for an undergraduate course project in 18-370 Fundamentals of Control (an introductory feedback-control course). The project rules say each question must "be a control theory question, drawing on material from this course". The course's own topic list is:
  A1  Modeling and system representation (ODEs, block diagrams, linearization)
  A2  Transfer functions, poles and zeros
  A3  Time-domain response (transient specs, steady-state error, final value)
  A4  Stability tests (Routh-Hurwitz, pole location, BIBO)
  A5  Root locus
  A6  Frequency response (Bode, Nyquist, gain and phase margin)
  A7  State-space (controllability, observability, eigenvalues, canonical forms)
  A8  Controller design (P, PI, PD, PID, lead/lag, pole placement)
  A9  Discrete-time and sampling
  A10 Other (name it)

For each question, give its single best topic label, then a scope verdict:
  IN          clearly control theory at the level of an introductory feedback-control course
  BORDERLINE  control-related but plausibly beyond or beside such a course (name what is beyond it)
  OUT         not really a control question (e.g. pure signals-and-systems, pure math, circuits, mechanics with no control content)

Reply with exactly one line per question, in order, in this form:
<ID> | <A-label> | <IN, BORDERLINE or OUT> | <for A10, BORDERLINE or OUT: the topic and the reason in one sentence; otherwise ->
Judge only scope, not correctness or clarity. No other text.

=== Q2-016 ===
At initial rest a discrete-time filter has transfer $H(z)=z^{-5}$, using $z^{-1}$ for one sample of delay. The input is the unit sample at $k=0$, with integer sample index $k$. Give the exact impulse response $h[k]$ as a shifted Kronecker delta (the two indices must coincide).

=== Q2-017 ===
A massless spring of stiffness 10 N/m is in series with an ideal viscous dashpot of coefficient 5 N s/m. Both are initially unloaded with zero elongation. Total extension jumps to 1 m at time zero and is held fixed. Tensile force is positive. For time $t>0$ in seconds, give the exact tensile force $F(t)$ in newtons.

=== Q2-018 ===
A lead network has $C(s)=(s+z)/(s+20)$ with $0<z<20$ in inverse seconds. Choose $z$ so that the phase lead relative to DC is greatest at 10 rad/s. Give the exact positive zero parameter $z$ in inverse seconds.

=== Q2-019 ===
A stable real filter has $G(s)=(s+5)/(s+7)$ with time in seconds. In sinusoidal steady state at angular frequency $w$ in rad/s, find the square of the output-to-input amplitude ratio. Give an exact rational function of $w$.

=== Q2-020 ===
In normalized continuous time, $\dot x_1=-5x_1+x_2+u$ and $\dot x_2=-x_2+g u$. From the zero state, the same unconstrained real input $u$ drives both equations. For which positive real $g$ does the reachable subspace have dimension less than two? Give the exact exceptional value.

=== Q2-021 ===
A standard underdamped second-order low-pass servo has unit DC gain, no zeros, natural frequency 5 rad/s and zero initial state. For a unit step, require fractional overshoot (peak excess divided by final value) at most $e^{-\pi/5}$. Within $0<\zeta<1$ the admissible range is $b\leq\zeta<1$. Give the exact lower endpoint $b$; radicals are allowed.

=== Q2-022 ===
From initial rest the normalized system $\dot x_1=-5x_1+u$, $\dot x_2=-5x_2+x_1$, $\dot x_3=-5x_3+x_2$ measures $y=-x_2+10x_3$. For a unit step, which argument correctly explains whether the output must take both signs? Use right derivatives at zero. A: the initial slope is negative and the final value positive. B: the slope is zero, the initial curvature negative and the final value positive. C: real negative poles force a nonnegative step response. Give only A, B, or C.

=== Q2-023 ===
In normalized continuous time, $G(s)=1/(s-5)$ starts at zero initial state. The input for $t\geq0$ is $u(t)=1-2e^{-5t}$. Which explanation correctly assesses this experiment and BIBO stability? A: bounded response to this input proves stability. B: an unstable pole forces divergence for this particular input. C: this input suppresses the growing mode, but another bounded input excites it. Give only A, B, or C.

=== Q2-024 ===
A vessel has nonnegative dimensionless level $x$ and constant inflow $q>0$. In normalized time its level satisfies $\dot x=q-5x/(1+x)^2$. For which inflows are there two distinct positive equilibrium levels? The interval is $0<q<U$ with both endpoints excluded. Give the exact upper endpoint.

=== Q2-025 ===
A dimensionless sampled system obeys $x[k+1]=-5x[k]+u[k]$, one update per second. Only even ticks are measured. At each even tick set $u=-g x[k]$ and keep it held unchanged for that update and the next. For arbitrary initial $x[0]$, choose the real gain that makes $x[2]=0$. Give the exact signed gain.

=== Q2-026 ===
In normalized units a unity negative feedback loop uses $P(s)=1/(s+5)$ and $C(s)=k_p+k_i/s$, with zero initial conditions. For a unit-slope ramp require steady tracking error $1/5$. Also require a closed-loop characteristic pole at $s=-10$. Select positive PI gains satisfying both requirements. Give only the exact proportional gain $k_p$.

=== Q2-027 ===
A continuous-time unity negative feedback loop has $L(s)=10e^{-sT}/(s+5)$, where $T\geq0$ is a pure delay in seconds. With frequencies in rad/s, determine the delay interval from zero to the first loss of strict characteristic-root stability. It has the form $0\leq T<U$. Give the exact endpoint $U$ in seconds; radicals and pi are allowed.

=== Q2-028 ===
With zero input the normalized system obeys $\dot x_1=-5x_1+15x_2$, $\dot x_2=-5x_2$. A claim says Euclidean energy $E=x_1^2+x_2^2$ can never increase for any initial states because the eigenvalues are negative. Which reasoning is valid? A: the negative eigenvalues prove monotone decay. B: energy initially grows at $(1,1)$ even though every trajectory decays. C: this matrix has a positive eigenvalue because energy initially grows. Give only A, B, or C.

=== Q2-029 ===
A lossless gear makes load speed equal motor speed divided by 5. The load inertia is 75 kg m squared and motor inertia is 2 kg m squared. Neglect other inertia. Using kinetic energy equivalence, give the exact total inertia referred to the motor in kg m squared.

=== Q2-030 ===
Two bodies are thermally isolated from their surroundings. Their heat capacities are 2 and 10 J/K. Heat flows from body 1 to body 2 at a rate of 3 W/K times their temperature difference. Justify the existence of a conserved mean by finding the linear invariant $aT_1+bT_2$ that equals the common temperature when $T_1=T_2$. Show the heat balance and end with the exact coefficient $b$.
