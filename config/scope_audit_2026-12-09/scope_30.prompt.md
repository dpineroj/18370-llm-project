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

=== Q2-436 ===
For $Y(s)=\dfrac{2}{s(s^{2}-s+6)}$, does the final value theorem give the correct value of $\lim_{t\to\infty}y(t)$ (that is, does that limit exist and equal $\lim_{s\to0}sY(s)$)? Answer true or false.

=== Q2-437 ===
Classify the equilibrium $x=0$ of $\dot x_{1}=0$, $\dot x_{2}=0$ in the Lyapunov sense. Answer with exactly one of: asymptotically stable, stable but not asymptotically stable, unstable.

=== Q2-438 ===
The plant $P(s)=\dfrac{5}{s(s+1)}$ is in a unity negative-feedback loop. Which of the following is the simplest controller that gives zero steady-state error to a unit step reference, assuming its gains are chosen so that the loop is stable? Answer with exactly one of: P, PD, PI.

=== Q2-439 ===
Find the sequence $x[k]$, $k\geq0$, whose z-transform is $X(z)=\dfrac{z}{(z-1)(z-0.5)}$. Give $x[k]$ as a closed-form expression in $k$.

=== Q2-440 ===
Two identical RC sections (each a series resistor $R$ followed by a capacitor $C$ to ground) are cascaded with no buffer between them, so each section loads the one before it. The output is the voltage across the second capacitor, with no external load. Give $V_{o}(s)/V_{i}(s)$ as a simplified rational expression in $s$, $R$ and $C$.

=== Q2-441 ===
The stable system $G(s)=\dfrac{s^{2}+1}{(s+1)(s+2)(s+3)}$ is driven by $u(t)=\sin 1t$. Is its steady-state output identically zero? Answer true or false.

=== Q2-442 ===
A PI controller is written in parallel form $C(s)=k_{p}+\dfrac{k_{i}}{s}$ and, equivalently, in ideal form $C(s)=K\left(1+\dfrac{1}{T_{i}s}\right)$, with all gains positive. Give $T_{i}$ as an expression in $k_{p}$ and $k_{i}$.

=== Q2-443 ===
Can the discrete-time transfer function $H(z)=\dfrac{z^{2}-z}{z-0.3}$ be implemented by a causal system, one whose output at step $k$ depends only on inputs up to step $k$? Answer true or false.

=== Q2-444 ===
A unity negative-feedback loop with $L(s)=\dfrac{10(s+2)}{s^{2}(s+5)}$ is driven by the unit step $r(t)=1$, for $t\geq0$. Is the steady-state tracking error zero, finite and nonzero, or unbounded? Answer with exactly one of: zero, finite nonzero, unbounded.

=== Q2-445 ===
A transfer function $G(s)$ has poles at $s=-p_{1}$ and $s=-p_{2}$ and no finite zeros (with $p_{1}$, $p_{2}$ positive), and its DC gain is $G(0)=1$. Give $G(s)$ as an expression in $s$, $p_{1}$ and $p_{2}$.

=== Q2-446 ===
Give the unit-ramp response $y(t)$, $t\geq0$, of $G(s)=\dfrac{a}{s+a}$ (initially at rest, input $u(t)=t$ for $t\geq0$) as an expression in $t$ and $a$.

=== Q2-447 ===
Claim: for every real-coefficient rational open-loop transfer function $L(s)$, the root locus of $1+KL(s)=0$ for $K>0$ is symmetric about the real axis. Is the claim true or false? Answer true or false.

=== Q2-448 ===
Claim: for a stable minimum-phase transfer function whose Bode magnitude falls at a constant $-40$ dB/decade over several decades on both sides of a frequency $\omega_{0}$, the phase at $\omega_{0}$ is close to $-180^{\circ}$. Is the claim true or false? Answer true or false.

=== Q2-449 ===
Claim: every single-input single-output state-space model written in controllable canonical form (companion-form $A$, input matrix $B=(0,\dots,0,1)^{T}$) is observable. Is the claim true or false? Answer true or false.

=== Q2-450 ===
Claim: under the mapping $z=e^{sT}$ with sampling period $T>0$, a ray of constant damping ratio $\zeta$ (with $0<\zeta<1$) in the s-plane maps to a circle centered at the origin of the z-plane. Is the claim true or false? Answer true or false.
