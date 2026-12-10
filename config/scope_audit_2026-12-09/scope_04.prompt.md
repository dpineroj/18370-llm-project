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

=== Q2-046 ===
At 2 rad/s a stable real LTI device has an in-phase gain of 5 and a quadrature gain of minus 2, i.e. the imaginary part of its frequency response is $-2$ using a cosine reference. In steady state with dimensionless input $u(t)=3\cos(2t)$, give the exact real output in sine and cosine terms for time in seconds.

=== Q2-047 ===
A real stable causal device has positive DC gain, one pole at $-7$ and one real zero of unknown sign with absolute value 5 in inverse seconds. Only its magnitude at every angular frequency and its positive DC gain are measured. Can those data determine the sign of the zero? Justify by comparing the two candidate numerator magnitudes and end with true or false.

=== Q2-048 ===
A dimensionless state-space sensor has no feedthrough and reads $y=x_1+5x_2$. The new coordinates are $z_1=x_1+x_2$ and $z_2=x_1-x_2$. Give the exact expression for $y$ in terms of $z_1,z_2$.

=== Q2-049 ===
A dimensionless sampled system has zero initial state and updates $p[k+1]=p[k]+v[k]$, $v[k+1]=v[k]+u[k]$. Reach $p[3]=10$, $v[3]=0$ using three real commands. Minimize input energy $u[0]^2+u[1]^2+u[2]^2$. Give the exact optimal first command $u[0]$.

=== Q2-050 ===
A continuous-time LTI plant has one unobservable mode, a simple pole at minus 5 per second. Every other mode is observable. With exact measurements and a known input, is the pair detectable, so an observer can asymptotically eliminate every initial estimation error? Answer true or false.

=== Q2-051 ===
An unforced normalized system obeys $\dot x_1=x_2$, $\dot x_2=14x_1+5x_2$. For which positive slope $m$ is $x_2=m x_1$ an invariant line for all initial states on that line? Give the exact $m$.

=== Q2-052 ===
A damped stage in SI units obeys $2\ddot x+3\dot x+5x=F+u$. A constant load $F=15$ N is applied from rest, and position feedback gives $u=-kx$ with $k\geq0$. Require final displacement at most 1 m, inclusive. Give the exact smallest admissible $k$ in N/m.

=== Q2-053 ===
A PID loop uses a proportional path on error and an ideal differentiator of gain 5 on the negative measurement only. A reference step of amplitude 2 occurs while the measured position is continuous and has bounded derivative. Does the derivative path produce an impulse at the step instant? Answer true or false.

=== Q2-054 ===
A normalized unity negative feedback servo has zero initial conditions. Near $s=0$ its loop gain is a finite positive constant times $s^{-m}$ to leading order, where $m$ is the nonnegative number of uncancelled integrators. Other dynamics may be designed to ensure strict closed-loop stability. To make tracking error tend to zero for $r(t)=5t^2$ applied from time zero, choose the smallest feasible $m$. Give one integer.

=== Q2-055 ===
A cosine at 15 Hz is sampled at a uniform rate of 20 samples/s starting at time zero, with zero phase. Give the frequency in Hz of the identical sampled cosine in the closed baseband from zero to 10 Hz as one integer.

=== Q2-056 ===
A normalized tank level satisfies $\dot x=-5x+u$ with time in seconds. The command is held constant over each sampling interval of length $T>0$ seconds. For arbitrary initial level write the exact coefficient multiplying the current command in the one-step update as a function of $T$. Give a single expression; exponentials allowed.

=== Q2-057 ===
A sampled servo uses a causal moving average of consecutive samples with equal weights summing to one. Reject two additive sinusoidal sensor disturbances, of periods 5 and 6 samples, exactly for every phase. Give the smallest positive integer window length in samples.

=== Q2-058 ===
With unity negative feedback around $G(s,a)=a/(s+a)$, let $T$ be the reference-to-output transfer. The scalar $a>0$ varies in both occurrences. Evaluate the normalized parameter sensitivity $(a/T)\partial T/\partial a$ at $a=5$. Give an exact rational function of $s$.

=== Q2-059 ===
A position servo commands a valve with upper limit 5 V. Its unsaturated command is 6 V and instantaneous error is negative. Under conditional integration the integrator freezes only when the proposed integral increment drives the command farther beyond the active limit. Integral gain is positive and the proposed increment has the sign of the error. Is the integrator enabled at this instant? Answer true or false.

=== Q2-060 ===
A normalized relay actuator has dead zone $d=5$ and describing function $N(A)=4\sqrt{1-(d/A)^2}/(\pi A)$ for sinusoid amplitude $A>d$. At the only eligible phase crossing the plant gain is $-k$, $k>0$. Under harmonic balance the amplitude equation is $kN(A)=1$. Give the exact least admissible $k$, allowing $\pi$ and including tangency.
