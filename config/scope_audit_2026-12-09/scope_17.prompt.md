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

=== Q2-241 ===
A stable minimum phase first-order system with positive DC gain has an asymptotic Bode magnitude plot that is flat at $20$ dB below $2$ rad/s and falls at $-20$ dB/decade above $2$ rad/s. Give its transfer function $G(s)$ exactly.

=== Q2-242 ===
An integrating plant $\dot y=w$ is driven through an actuator with a dead zone: $w=0$ when $|v|\leq 0.5$, $w=v-0.5$ when $v>0.5$, and $w=v+0.5$ when $v<-0.5$. The controller is $v=2(r-y)$ with a constant reference. The output can come to rest anywhere the actuator output is zero. Give the largest possible magnitude of the steady-state error $r-y$ exactly.

=== Q2-243 ===
An unforced nonlinear system obeys $\dot x=x-x^3$. How many equilibria does it have on the real line? Give one integer.

=== Q2-244 ===
A static actuator has output $y=u^3$. At the operating point $u_0=2$ its local gain is $dy/du$. A scheduled controller gain $K_c$ in series must make the local loop gain $K_c\,dy/du$ equal to $6$. Give $K_c$ exactly.

=== Q2-245 ===
A digital controller computes $y[k]=0.6\,y[k-1]+0.2\,u[k]+0.4\,u[k-1]$ with zero initial conditions. Give its transfer function $Y(z)/U(z)$ as a single ratio of polynomials in $z$.

=== Q2-246 ===
A discrete system $H(z)=\dfrac{0.5}{z-0.5}$ with zero initial conditions is driven by a unit step applied at $k=0$. Give the output $y[3]$ exactly.

=== Q2-247 ===
A system matrix $A$ has rows $(1,2)$ and $(3,4)$. After a change of coordinates $z=T^{-1}x$ with an invertible $T$, the new system matrix is $T^{-1}AT$. Give $\det(T^{-1}AT)$ exactly.

=== Q2-248 ===
For $G(s)=\dfrac{100}{(s+1)(s+10)}$, give the low-frequency (DC) gain in dB, exactly.

=== Q2-249 ===
For $G(s)=\dfrac{10(s+1)}{s^2(s+10)}$, give the slope of the asymptotic Bode magnitude plot at very high frequency, in dB/decade, as an exact integer.

=== Q2-250 ===
A compensator is $C(s)=\dfrac{10(s+1)}{s+10}$. Give its high-frequency gain, the limit of $|C(j\omega)|$ as $\omega\to\infty$, as an exact number.

=== Q2-251 ===
The type-1 loop $L(s)=\dfrac{20}{s(s+5)}$ has a low-frequency asymptote on its Bode magnitude plot that is a straight line of slope $-20$ dB/decade. At what frequency, in rad/s, does this low-frequency asymptote cross $0$ dB? Give the exact value.

=== Q2-252 ===
A unity negative feedback loop has $L(s)=\dfrac{100}{(s+1)(s+2)(s+3)}$, which has no open-loop right half-plane poles. Give the net number of clockwise encirclements of the point $-1$ by the Nyquist plot of $L$ over the full Nyquist contour.

=== Q2-253 ===
A standard second-order closed loop $T(s)=\dfrac{\omega_n^2}{s^2+2\zeta\omega_n s+\omega_n^2}$ has damping ratio $\zeta=0.3$. Give its resonant peak, the maximum of $|T(j\omega)|$ over $\omega$, as a plain ratio to 4 significant figures.

=== Q2-254 ===
For the positive gain root locus of $1+K\,\dfrac{s^2+4s+8}{s(s+4)}=0$, define the arrival angle at the zero $z_0=-2+2j$ as the angle of $s-z_0$, measured counterclockwise from the positive real axis in degrees in $(-180,180]$, for locus points $s$ approaching $z_0$ as $K\to\infty$. Give the exact arrival angle.

=== Q2-255 ===
For the positive gain root locus of $1+\dfrac{K}{s(s+4)}=0$, the two branches meet on the real axis and break away. Give the exact value of $K$ at the breakaway point.
