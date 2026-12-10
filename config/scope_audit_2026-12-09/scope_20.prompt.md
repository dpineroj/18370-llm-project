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

=== Q2-286 ===
A loop includes $A(s)=(a-s)/(a+s)$ with $a>0$. Derive the continuous unwrapped phase of this factor at $s=j\omega$, $\omega\ge0$, in radians with phase zero at DC.

=== Q2-287 ===
For a feedback oscillator $H(s)=1/(s^2+2\zeta\omega_n s+\omega_n^2)$, $\zeta,\omega_n>0$, derive the local log-magnitude slope $d\ln|H(j\omega)|/d\ln\omega$ as a function of the normalized frequency $x=\omega/\omega_n>0$ and $\zeta$.

=== Q2-288 ===
A real-rational strictly proper loop $L(s)$ has no imaginary-axis pole and its complete Nyquist curve avoids $-1$. Explain whether replacing it by $L(\tau s)$ for real $\tau>0$ changes the signed encirclement count of $-1$. Use the frequency parametrization.

=== Q2-289 ===
Two sensors in a control loop see the same periodic motion at angular frequency $\omega>0$, but one has a pure delay $\tau\ge0$. From their exact relative phase at this frequency alone, measured modulo $2\pi$, is $\tau$ uniquely identifiable over all nonnegative delays? Give yes or no and an explicit ambiguity.

=== Q2-290 ===
At one frequency the nominal loop value is the negative real number $-a$, $a>0$, and additive complex uncertainty fills the closed disk of radius $r$ centered there, $0<r<a$. For positive real gain $k$, find all $k$ for which the scaled disk excludes $-1$ strictly.

=== Q2-291 ===
A regulated state satisfies $\dot x=(a-bk)x$, with independent uncertain $a\in[a_-,a_+]$, $b\in[b_-,b_+]$, $0<b_-<b_+$, and gain $k\ge0$. Given $\rho>0$ and $a_++\rho>0$, find all gains that ensure $|x(t)|\le e^{-\rho t}|x(0)|$ for every uncertainty and $t\ge0$.

=== Q2-292 ===
For the positive-gain root locus $1+K/[s(s+a)]=0$, $a>0$, let $K_*=a^2/4$. Derive the exact displacements of both closed-loop roots relative to $-a/2$ at $K=K_*+\epsilon$, $\epsilon>0$, in terms of $\epsilon$.

=== Q2-293 ===
For $L(s)=K/(s+a)^2$, $a>0$, $K>0$, can a real point strictly to the left of $-a$ lie on the closed-loop root locus? Give yes or no and justify with the sign of the gain required there.

=== Q2-294 ===
The characteristic equation is $D(s)+K N(s)=0$ for real polynomials $D,N$. At gain $K_0$ a simple pole is $s_0$. Derive $ds/dK$ there in terms of $D,N$, their derivatives, $K_0$ and $s_0$.

=== Q2-295 ===
For $\dot x=Ax$, take $P=P^T>0$, $Q=-(A^TP+PA)>0$, and $V=x^TPx$. Give the largest real $\gamma$ satisfying $\dot V\le-\gamma V$ for all states, in terms of the eigenvalues of a symmetric matrix formed from $P,Q$.

=== Q2-296 ===
A loop uses a stable biproper transfer $G(s)=(s-z)/(s+a)$ with $a,z>0$. Can an exactly inverse, causal, BIBO-stable rational prefilter $F$ satisfy $FG=1$ identically? Answer yes or no and identify the forced pole.

=== Q2-297 ===
A differentiable input drives $\dot x=Ax+Bu$, $y=Cx+Du$ with constant compatible matrices. Derive the exact sensor derivative $\dot y$ as a linear combination of $x,u,\dot u$; keep all feedthrough terms.

=== Q2-298 ===
For $\dot x=Ax+Bu+Ew$, $y=Cx+v$ and $\dot{\hat x}=A\hat x+Bu+L(y-C\hat x)$, derive the error dynamics in terms of $e=\hat x-x$, process disturbance $w$ and measurement error $v$.

=== Q2-299 ===
For a continuous-time LTI plant on $[0,T]$ with fixed $A$, let $W$ be its reachability Gramian for input matrix $B$. Replace $B$ by $\beta B$ with nonzero real $\beta$. Express the new Gramian in terms of $W,\beta$.

=== Q2-300 ===
A noiseless position encoder samples $x(t)$ every $T>0$. Design the unique causal three-tap estimate of instantaneous velocity at $kT$ using $x[k],x[k-1],x[k-2]$ that is exact for every quadratic position trajectory. Return the weight vector in that order.
