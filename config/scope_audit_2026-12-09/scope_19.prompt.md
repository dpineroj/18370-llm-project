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

=== Q2-271 ===
For $L(s)=2(s+3)/[s(s-1)]$, indent the Nyquist contour around the origin by $s=\epsilon e^{j\theta}$, with $\theta$ increasing from $-\pi/2$ to $+\pi/2$. Derive the finite limiting curve $\lim_{\epsilon\downarrow0}\epsilon L(\epsilon e^{j\theta})$ as a function of $\theta$. State whether its continuously unwrapped argument increases or decreases.

=== Q2-272 ===
Consider the positive gain root locus of $1+K\,\dfrac{(s+1)^2}{s^3(s+10)}=0$, $K>0$. For small $K$ some closed-loop poles lie in the right half-plane, and the closed loop is asymptotically stable exactly when $K>K^*$. Report the ordered pair $(a,b)$ with $a=K^*$ and $b>0$ the frequency in rad/s at which branches cross the imaginary axis when $K=K^*$. Give exact values.

=== Q2-273 ===
A thermal loop obeys $C\dot T=-h(T-T_a)+u$ with known positive $C,h$ and measured ambient temperature $T_a(t)$. For a differentiable reference $r(t)$ set $u=u_f-k(T-r)$, $k>0$. Design the unique $u_f(t)$ independent of $T$ for which $T=r$ is an exact trajectory whenever initialized on it.

=== Q2-274 ===
An ideal gear imposes $\theta_m=n\theta_L$ with $n>0$. A torsional spring at the load stores $k\theta_L^2/2$; the motor angle is the generalized coordinate. Derive the signed motor-side restoring torque as a function of $\theta_m$, $k$, and $n$.

=== Q2-275 ===
A gravity tank satisfies $A\dot h=u-c\sqrt h$ with $A,c>0$. At a positive equilibrium inflow $u_0$, derive the small-signal time constant from inflow perturbation to level perturbation as a function of $A,c,u_0$.

=== Q2-276 ===
At rest, dry friction can take any torque in $[-F,F]$, $F>0$. A position servo applies $K(r-x)$ and a constant disturbance adds $d$, with $K>0$. In terms of $F,K,d$, give the closed interval of errors $e=r-x$ at which rest equilibrium is possible.

=== Q2-277 ===
Two opposed cables provide net force $F=t_1-t_2$ and are preloaded by the exact constraint $t_1+t_2=P$. The limits are $0\le t_i\le M$ with $M<P<2M$. Give the closed interval of achievable $F$ in terms of $P,M$.

=== Q2-278 ===
A servo must generate a specified real torque $v=u_1+u_2$ with two unconstrained actuators. Given $a,b>0$, derive the unique allocation $(u_1,u_2)$ minimizing $a u_1^2+b u_2^2$.

=== Q2-279 ===
A unity negative feedback loop is internally stable and $P(s)=(s-z)/(s+a)^2$, $z,a>0$. A proper controller $C(s)$ has no pole at $z$. For the unit-step response $y$ at initial rest assume $y(t)$ tends to a positive limit. Explain why $y(t)$ must be negative at some time, using the Laplace transform evaluated at $z$.

=== Q2-280 ===
For continuous-time $\dot x=Ax$, $y=Cx$, suppose $Av=\lambda v$ and $Cv=0$ for nonzero $v$. Prove in one line that no constant observer injection $L$ can move the error eigenvalue associated with $v$. Use error matrix $A-LC$.

=== Q2-281 ===
Starting at zero, $\dot x=Ax+Bu$ with $A$ real and $B$ a column. A nonzero real row $w^T$ satisfies $w^TA=\lambda w^T$ and $w^TB=0$. Is any target $x_f$ with $w^Tx_f=1$ reachable in finite time by a piecewise continuous input? Give yes or no and justify using a scalar differential equation.

=== Q2-282 ===
Let $P(s)=s/(s+1)$ and $C(s)=k/s$ with $k>0$ in unity negative feedback at initial rest. For a unit step reference, can the controller output converge to a finite constant? Decide and justify from the unreduced reference-to-control map.

=== Q2-283 ===
With zero initial conditions take $u=k_d s e$, $y=u/(s+a)$, $e=r-y$, $a,k_d>0$. For a unit step $r$, derive the coefficient of the Dirac impulse in $u(t)$ as a function of $k_d$. Use the ideal differentiator as written.

=== Q2-284 ===
A measured disturbance enters through $Y=P U+D W$ where $P=1/(s+a)$, $D=1/[(s+b)(s+c)]$, and $a,b,c>0$. With $U=-K Y+F W$, $K>0$, derive the unique transfer $F$ which cancels the disturbance-to-output response at zero initial conditions.

=== Q2-285 ===
Let $P(s)=1/(s-p)$, $p>0$, and let $C$ internally stabilize unity negative feedback. Explain why $T(p)=1$ for the complementary sensitivity $T=PC/(1+PC)$, using stability of the plant-input-disturbance map $P/(1+PC)$.
