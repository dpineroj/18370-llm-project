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

=== Q2-406 ===
Classify the system $G(s)=\dfrac{2}{s(s^{2}+4)}$ as asymptotically stable, marginally stable, or unstable, judged by its poles and their multiplicities. Answer with exactly one of: asymptotically stable, marginally stable, unstable.

=== Q2-407 ===
Is the unit step response of $G(s)=\dfrac{4}{s^{2}+2s+4}$ underdamped, critically damped, or overdamped? Answer with exactly one of: underdamped, critically damped, overdamped.

=== Q2-408 ===
Claim: for every real $2\times2$ matrix $A$ with $\operatorname{tr}A<0$ and $\det A>0$, both eigenvalues of $A$ have negative real part. Is the claim true or false? Answer true or false.

=== Q2-409 ===
Is the state matrix of the system $\dot x_{1}=-3x_{1}+x_{2}$, $\dot x_{2}=-3x_{2}$ diagonalizable by a similarity transformation (that is, does it have two linearly independent eigenvectors)? Answer true or false.

=== Q2-410 ===
A PID controller is $C(s)=k_{p}+k_{i}/s+k_{d}s$ with nonnegative gains. Claim: with $k_{i}>0$, the integral term makes $|C(j\omega)|$ grow without bound as $\omega\to\infty$. Is the claim true or false? Answer true or false.

=== Q2-411 ===
The plant $P(s)=\dfrac{K}{s}$ is driven through a zero-order hold, and its output is sampled every $T$ seconds by a sampler synchronized with the hold. Give the pulse transfer function $P(z)$ from the hold input sequence to the sampled output as a simplified expression in $z$, $K$ and $T$.

=== Q2-412 ===
Classify the equilibrium at the origin of $\dot x_{1}=x_{1}+2x_{2}$, $\dot x_{2}=3x_{1}+2x_{2}$ as a stable node, unstable node, saddle, stable focus, unstable focus, or center. Answer with exactly one of: stable node, unstable node, saddle, stable focus, unstable focus, center.

=== Q2-413 ===
The plant $P(s)=\dfrac{2}{(s-3)(s+2)}$ is controlled by $C(s)=\dfrac{2(s-3)}{s+3}$ in unity negative feedback; the controller zero exactly cancels the plant pole at $s=3$, and $PC/(1+PC)$ has all its poles in the open left half-plane. Claim: this feedback loop is internally stable. Is the claim true or false? Answer true or false.

=== Q2-414 ===
A state-space model $\dot x=Ax+Bu$, $y=Cx+Du$ is rewritten in new coordinates $z=Tx$ with an invertible matrix $T$. Claim: under this change of coordinates, the eigenvalues of the state matrix change. Is the claim true or false? Answer true or false.

=== Q2-415 ===
For $\dot x=-3x+u$ with initial condition $x(0)=1$, let $x_{1}(t)$ be the response to an input $u_{1}(t)$ and $x_{2}(t)$ the response to $u_{2}(t)$, both from this same initial condition. Claim: for every pair of inputs, the response to $u_{1}+u_{2}$ (again from the same initial condition) is $x_{1}(t)+x_{2}(t)$. Is the claim true or false? Answer true or false.

=== Q2-416 ===
Does the Nyquist plot of $L(j\omega)$ for $L(s)=\dfrac{10}{s(s+1)}$ cross the negative real axis at some finite frequency $\omega>0$? Answer true or false.

=== Q2-417 ===
Two stable systems have dominant closed-loop poles at (A) $s=-4$ and (B) $s=-0.5\pm 5j$. Using the standard 2% settling-time estimate $4/\sigma$, where $\sigma$ is the distance of the dominant poles from the imaginary axis, which system settles faster? Answer with exactly one of: A, B.

=== Q2-418 ===
An ideal relay outputs $+h$ when its input is positive and $-h$ when its input is negative. Give its describing function $N(E)$ for the sinusoidal input $E\sin\omega t$ as an expression in $h$ and $E$.

=== Q2-419 ===
The discrete-time system $y[k]=-y[k-1]+u[k]-u[k-2]$ is at rest before $k=0$ (all past inputs and outputs are zero). Is the map from the input sequence $u$ to the output sequence $y$ BIBO stable? Answer true or false.

=== Q2-420 ===
The two-state model $\dot x_{1}=-3x_{1}+u$, $\dot x_{2}=-x_{2}-u$, $y=x_{1}+x_{2}$ has scalar input $u$ and scalar output $y$. Is this realization minimal (both controllable and observable)? Answer true or false.
