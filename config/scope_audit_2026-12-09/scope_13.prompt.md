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

=== Q2-181 ===
A system has $G(s)=\dfrac{1}{(s+1)(s+3)}$ with time in seconds and zero initial conditions. Its impulse response rises from zero, peaks once and decays. Give the exact time of the peak in seconds.

=== Q2-182 ===
A plant $P(s)=\dfrac{1}{s+1}$ is controlled by the gain $C=4$ in unity negative feedback. The reference is zero and a step output disturbance of size $2$ is added to the plant output, so the measured output is $y=Pu+d$. Give the exact steady-state value of $y$.

=== Q2-183 ===
For $G(s)=\dfrac{100}{s+10}$ with time in seconds, give the exact magnitude $|G(j10)|$ of the frequency response at $10$ rad/s.

=== Q2-184 ===
A closed loop has $T(s)=\dfrac{1}{s^2+0.4s+1}$, time in seconds. Give the exact frequency in rad/s at which $|T(j\omega)|$ is largest.

=== Q2-185 ===
A lead compensator is $C(s)=\dfrac{s+1}{s+9}$. Its phase lead is the phase of $C(j\omega)$ for $\omega>0$. Give the maximum phase lead in degrees to 4 significant figures.

=== Q2-186 ===
A plant $P(s)=\dfrac{1}{s+3}$ is controlled by a PI controller $C(s)=K_p+\dfrac{K_i}{s}$ in unity negative feedback. Choose the gains so the controller zero cancels the plant pole and the closed loop is first order with time constant $0.2$ s. Report the ordered pair $(K_p,K_i)$. Give exact values.

=== Q2-187 ===
An ideal relay with output $\pm 1$ drives the plant $G(s)=\dfrac{6}{s(s+1)(s+2)}$, and the plant output is fed back through negative feedback to the relay input. Use the describing function $N(A)=\dfrac{4}{\pi A}$ of the relay for a sinusoidal input of amplitude $A$. Harmonic balance $1+N(A)G(j\omega)=0$ predicts a limit cycle. Give the predicted amplitude $A$ exactly.

=== Q2-188 ===
A chemical dosing skid has two metering pumps, a stainless mixing chamber and a flow meter calibrated to $0.5\%$; the plant operators log the dosing rate every minute. None of this enters the model below. In normalized units with zero initial conditions the block diagram is: $V=G_1(s)\,(R-2Y)$ with $G_1(s)=\dfrac{2}{s+1}$, and an inner loop with positive feedback $Y=G_2(s)\,(V+Y)$ with $G_2(s)=\dfrac{1}{s+3}$. An earlier layout used negative feedback in the inner loop, giving $Y=G_2(s)\,(V-Y)$, but it was rewired last month; the outer sensor gain of $2$ was kept. For the current wiring described above, give $Y(s)/R(s)$ as a single reduced fraction in $s$.

=== Q2-189 ===
A magnetic levitation rig uses an electromagnet driven by a $48$ V amplifier and a Hall-effect position sensor, and the steel ball has a mass of $30$ g; none of these details enter the model below. In normalized units the linearized model is $\dot x_1=x_2$, $\dot x_2=x_3$, $\dot x_3=2x_1+x_2-2x_3+u$, with state feedback $u=-k_1x_1-k_2x_2-k_3x_3$. An earlier controller placed all three closed-loop eigenvalues at $-2$ and was abandoned because it saturated the amplifier, and an observer for this rig is designed separately. For closed-loop eigenvalues exactly $-1$, $-2$ and $-3$, report the ordered triple $(k_1,k_2,k_3)$. Give exact values.

=== Q2-190 ===
A remotely operated pan stage is controlled over a wireless link whose radio uses a $2.4$ GHz carrier, and the stage motor has a $100{:}1$ gearbox; none of these details enter the model below. With time in seconds, the loop transfer function including the network delay is $L(s)=\dfrac{8\,e^{-0.1s}}{(s+1)(s+2)}$, closed with unity negative feedback, and it has a single gain crossover. Over a wired link the same loop has no delay, and a slower radio mode adds $0.3$ s of delay instead, but neither of those configurations is the one asked about; the operators require a phase margin of at least $30^\circ$. For the loop with the $0.1$ s delay given above, compute the phase margin in degrees, $180^\circ+\angle L(j\omega_c)$ with the phase taken continuously from $0^\circ$ at zero frequency, to 4 significant figures.

=== Q2-191 ===
A winch for a research vessel is driven by a hydraulic motor rated at $15$ kW, with a drum of diameter $0.6$ m; none of these details enter the model below. In normalized units the loop is $1+K\,L(s)=0$ with $L(s)=\dfrac{1}{s(s+4)(s+8)}$ in unity negative feedback and $K>0$. The design places the complex pair of closed-loop poles on the branch leaving the real axis between $0$ and $-4$, at damping ratio exactly $0.5$. A second candidate with damping ratio $0.7$ was also evaluated and rejected as too slow, and for the chosen design the third closed-loop pole lies to the left of $-8$. For damping ratio exactly $0.5$, report the ordered pair $(K,\sigma)$, where $\sigma$ is the common real part of that complex pair. Give exact values.

=== Q2-192 ===
A double integrator $\dot x_1=x_2$, $\dot x_2=u$ is controlled by state feedback $u=-2x_1-3x_2$. Give the closed-loop characteristic polynomial in $s$, monic.

=== Q2-193 ===
Realize $G(s)=\dfrac{2s+1}{s^2+4s+7}$ in controllable canonical form, with $A$ having rows $(0,1)$ and $(-a_0,-a_1)$, $B=(0,1)^T$ and $y=c_0x_1+c_1x_2$. Report the ordered pair $(c_0,c_1)$. Give exact values.

=== Q2-194 ===
For $\dot x=Ax$ with $A$ having rows $(0,1)$ and $(-2,-3)$, give the (1,2) entry (row 1, column 2) of the state-transition matrix $e^{At}$ as an exact function of $t$.

=== Q2-195 ===
A damped pendulum obeys $\ddot\theta+\dot\theta+\sin\theta=u$ in normalized units. A constant input holds it at rest at $\theta=\pi/6$. Linearize about this equilibrium and write the result as $\delta\ddot\theta+\delta\dot\theta+k\,\delta\theta=\delta u$. Give $k$ exactly.
