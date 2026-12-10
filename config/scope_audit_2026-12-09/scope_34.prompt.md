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

=== Q2-496 ===
A plant is known to have the form $G(s)=\dfrac{K}{\tau s+1}$ with $K>0$ and $\tau>0$. Measurements give a DC gain of $5$ and a phase of $-45^{\circ}$ at $\omega=1$ rad/s. Give $G(s)$ as an expression in $s$.

=== Q2-497 ===
The controller $C(s)=k_{p}+k_{d}s$ (with $k_{p},k_{d}>0$) is placed in unity negative feedback around $P(s)=\dfrac{3}{s+1}$. Give the value $y(0^{+})$ of the closed-loop output just after a unit step is applied to the reference, as an expression in $k_{p}$ and $k_{d}$.

=== Q2-498 ===
The plant $G(s)=\dfrac{K}{s+a}$ (with $K,a>0$) is in a negative-feedback loop whose sensor has constant gain $h>0$, and the reference passes through a constant prefilter $N$ before the summing junction (plant input $=Nr-hy$). Assuming the loop is stable, give the value of $N$ that makes the closed-loop DC gain from $r$ to $y$ equal to 1, as an expression in $K$, $a$ and $h$.

=== Q2-499 ===
Two first-order blocks are connected in series: the input $u$ drives $G_{1}(s)=\dfrac{1}{s+1}$, whose output drives $G_{2}(s)=\dfrac{s+1}{s+5}$, whose output is $y$. The series system is realized with two states, one state from a minimal realization of each block. Is this two-state realization controllable from $u$ and observable from $y$? Answer with exactly one of: controllable and observable, controllable but not observable, observable but not controllable, neither.

=== Q2-500 ===
A stable plant $P(s)=\dfrac{3}{s+2}$ is in unity negative feedback with the PI controller $C(s)=k_{p}+\dfrac{k_{i}}{s}$, and the gains $k_{p},k_{i}>0$ make the loop stable. With the reference held at zero, a unit step load disturbance is added at the plant input. Give $\int_{0}^{\infty}e(t)\,dt$, where $e=r-y$, as an expression in $k_{p}$ and $k_{i}$.

=== Q2-501 ===
Two masses $m_{1}$ and $m_{2}$ slide without friction and are joined by a spring of stiffness $k$. A force $f$ acts on $m_{1}$, and the output is the position of $m_{1}$. The transfer function from $f$ to that position has a pair of zeros on the imaginary axis at $s=\pm i\omega_{z}$. Give $\omega_{z}$ in rad/s as an expression in $m_{1}$, $m_{2}$ and $k$.

=== Q2-502 ===
A DC motor speed loop obeys $J\dot{\omega}+b\omega=K_{m}u+T_{L}$, where $J,b,K_{m}>0$ and the constant load torque $T_{L}>0$ aids the motion. The proportional controller is $u=k_{p}(r-\omega)$ with $k_{p}>0$ and a constant reference $r$. Give the steady-state speed error $r-\omega$ as an expression in $J$, $b$, $K_{m}$, $k_{p}$, $r$ and $T_{L}$.

=== Q2-503 ===
The system $\dot{x}=Ax+Bu$, $y=Cx$ has $A$ with rows $(0,1)$ and $(-2,-3)$, $B=(0,1)^{T}$ and $C=(1,0)$. The control is $u=-Kx+Nr$ with the row vector $K=(4,2)$ and a constant scalar $N$. What value of $N$ makes the closed-loop DC gain from $r$ to $y$ equal to 1? Give the exact value.

=== Q2-504 ===
A two-state system $\dot{x}=Ax+Bu$, $y=x_{1}$, with $B=(0,1)^{T}$, has state transition matrix $e^{At}$ with first row $(2 e^{- t} - e^{- 2 t},\ e^{- t} - e^{- 2 t})$ and second row $(- 2 e^{- t} + 2 e^{- 2 t},\ - e^{- t} + 2 e^{- 2 t})$ for $t\geq0$. Give the transfer function from $u$ to $y$ as an expression in $s$.

=== Q2-505 ===
For the unity negative-feedback loop with $L(s)=\dfrac{K}{(s+a)^{2}}$, where $K>0$ and $a>0$, consider the sensitivity function $S=1/(1+L)$. Claim: for every $K>0$ and $a>0$, $|S(i\omega)|\leq1$ at every frequency $\omega$. Is the claim true or false?

=== Q2-506 ===
For the unity negative-feedback loop with $L(s)=\dfrac{K}{s(s+1)}$, $K>0$, choose $K$ so that the phase margin is exactly $45^{\circ}$. With that $K$, what is the steady-state error $e=r-y$ to the unit ramp reference $r(t)=t$? Give the exact value.

=== Q2-507 ===
A stable LTI system has impulse response $g(t)=e^{-t}-e^{-3t}$ for $t\geq0$ (and zero for $t<0$). What is the gain $|G(i\omega)|$ of its frequency response at $\omega=\sqrt{3}$ rad/s? Give the exact value.

=== Q2-508 ===
The system $\dot{x}_{1}=x_{2}$, $\dot{x}_{2}=-x_{2}+u\cos x_{1}$ is linearized about the equilibrium $x_{1}=0$, $x_{2}=0$, $u=0$. Is the linearized model controllable? Answer true or false.

=== Q2-509 ===
The closed-loop characteristic polynomial of a system is $s^{3}+(5+a)s^{2}+(6+a)s+2a$, where $a\geq0$ is a design parameter. Rewrite the characteristic equation in the form $1+aL(s)=0$, with $L$ independent of $a$, so that root-locus rules apply to $a$. Give $L(s)$ in lowest terms as an expression in $s$.

=== Q2-510 ===
For the characteristic equation $1+KL(s)=0$ with $L(s)=\dfrac{1}{(s+1)(s+2)}$, consider only negative gains $K<0$. Claim: the whole real-axis segment $s<-2$ belongs to the root locus for $K<0$. Is the claim true or false?
