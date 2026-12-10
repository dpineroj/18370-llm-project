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

=== Q3-004 ===
A sampled disturbance is $y[k]=w[k]+16w[k-1]+55w[k-2]$, where the $w[k]$ are independent, zero-mean, unit-variance random variables for all integer $k$. Before seeing $y[k-1]$ or $y[k]$, predict $y[k]$ using the telemetry available through index $k-2$. Only the output is observed. What is the infimum of the mean squared prediction error over finite linear combinations of available outputs? Give one integer.

=== Q3-005 ===
The plant $G(s)=\dfrac{1}{(s+1)(s+3)}$ (time in seconds) is driven through a zero-order hold, and its output is sampled by an ideal sampler synchronized with the hold, with sampling period $T=0.2$ s. The resulting pulse transfer function $G(z)$ from the hold input sequence to the sampled output has exactly one finite zero. Find that zero. Give it as a single real number to 4 significant figures.

=== Q3-006 ===
A two-degree-of-freedom control loop has plant, feedback controller and reference prefilter
$$
P(s)=\dfrac{5}{(s-0.2)(s+2)},\quad C(s)=\dfrac{1.5(s-0.2)}{s(s+6)},\quad F(s)=\dfrac{2}{s+2}
$$
The prefiltered reference is $R_f(s)=F(s)R(s)$, the error is $e=r_f-y$, the controller output is $U(s)=C(s)E(s)$, and an input disturbance $d$ adds to the controller output, so the plant input is $u+d$ and $Y(s)=P(s)(U(s)+D(s))$. Time is in seconds. With $r(t)=0$ for all $t$, zero initial conditions in every block, and $d(t)$ a unit step applied at $t=0$, find the plant output $y(t)$ at $t=3$ s. Give $y(3)$ as a single number to 4 significant figures.

=== Q3-007 ===
A loop with unity negative feedback has the loop transfer function
$$
L(s)=\dfrac{1(s+2)(s+3)(s+4)}{s(s-0.5)(s^{2}+0.3s+2.25)(s+10)}
$$
The table lists $L(j\omega)$ at selected frequencies $\omega>0$, including every frequency $\omega>0$ at which the locus crosses the negative real axis; entries are rounded to 4 decimal places, and $L(-j\omega)$ is the complex conjugate of $L(j\omega)$.

| $\omega$ (rad/s) | Re $L(j\omega)$ | Im $L(j\omega)$ |
|---|---|---|
| 0.1900 | -5.3738 | 9.3025 |
| 0.2900 | -4.6742 | 4.8283 |
| 0.4800 | -3.4216 | 1.4925 |
| 0.7300 | -2.3831 | 0.0741 |
| 0.7552 | -2.3156 | 0.0000 |
| 1.2000 | -2.1718 | -0.6244 |
| 1.3822 | -3.0920 | 0.0000 |
| 2.0000 | -0.0900 | 0.5793 |
| 3.0000 | -0.0583 | 0.1025 |
| 5.0000 | -0.0272 | 0.0157 |
| 7.7000 | -0.0130 | 0.0028 |
| 13.0000 | -0.0052 | 0.0002 |
| 17.5994 | -0.0030 | 0.0000 |
| 21.0000 | -0.0021 | 0.0000 |
| 34.0000 | -0.0008 | 0.0000 |
| 53.0000 | -0.0004 | 0.0000 |

Use the Nyquist criterion $Z=N+P$ on the standard Nyquist contour: up the imaginary axis, closed by a large semicircle in the right half-plane, and indented by a small semicircle of vanishing radius that passes to the right of $s=0$. Here $P$ is the number of poles of $L(s)$ in the open right half-plane and $N$ is the net number of clockwise encirclements of $-1$ by the image of that contour under $L$. Find $Z$, the number of closed-loop poles (roots of $1+L(s)=0$) in the open right half-plane. Give $Z$ as a single integer.

=== Q3-008 ===
A discrete-time loop with unity negative feedback has the loop transfer function
$$
L(z)=\dfrac{0.5z}{(z-1.5)(z^{2}+0.9025)}
$$
The table lists $L(e^{j\omega})$ for selected $\omega$ in $[0,\pi]$, including $\omega=0$, $\omega=\pi$ and every $\omega$ in $(0,\pi)$ at which the locus crosses the negative real axis; entries are rounded to 4 decimal places, and $L(e^{-j\omega})$ is the complex conjugate of $L(e^{j\omega})$.

| $\omega$ (rad/sample) | Re $L(e^{j\omega})$ | Im $L(e^{j\omega})$ |
|---|---|---|
| 0.0000 | -0.5256 | 0.0000 |
| 0.0500 | -0.5199 | -0.0505 |
| 0.3100 | -0.3880 | -0.2078 |
| 0.5400 | -0.2976 | -0.2236 |
| 0.7900 | -0.2724 | -0.2189 |
| 1.0500 | -0.3220 | -0.2320 |
| 1.2800 | -0.5132 | -0.2796 |
| 1.4976 | -1.6921 | 0.0000 |
| 1.6100 | 0.1718 | 2.2142 |
| 1.8700 | 0.3433 | 0.2631 |
| 2.1000 | 0.2092 | 0.1126 |
| 2.3600 | 0.1492 | 0.0561 |
| 2.6100 | 0.1225 | 0.0302 |
| 2.8400 | 0.1103 | 0.0151 |
| 3.1000 | 0.1052 | 0.0020 |
| 3.1416 | 0.1051 | 0.0000 |

Use the discrete-time Nyquist criterion $Z=N+P$, where $P$ is the number of poles of $L(z)$ with $|z|>1$ and $N$ is the net number of clockwise encirclements of $-1$ by $L(e^{j\omega})$ as $\omega$ increases from $-\pi$ to $\pi$. Find $Z$, the number of closed-loop poles (roots of $1+L(z)=0$) with $|z|>1$. Give $Z$ as a single integer.

=== Q3-009 ===
A plant
$$
P(s)=\dfrac{1(s+0.5)(s+3)(s+6)}{(s-1)(s^{2}+s+100)(s+0.5)(s+0.5)}
$$
is controlled by a constant gain $K>0$ in a loop with unity negative feedback, so the loop transfer function is $K\,P(s)$. The table lists $P(j\omega)$ at selected frequencies, including every frequency $\omega>0$ at which $P(j\omega)$ crosses the negative real axis; entries are rounded to 4 decimal places, and $P(-j\omega)$ is the complex conjugate of $P(j\omega)$.

| $\omega$ (rad/s) | Re $P(j\omega)$ | Im $P(j\omega)$ |
|---|---|---|
| 0.0000 | -0.3600 | 0.0000 |
| 0.6300 | -0.1952 | 0.0063 |
| 0.7032 | -0.1773 | 0.0000 |
| 0.8900 | -0.1394 | -0.0133 |
| 1.3000 | -0.0848 | -0.0282 |
| 1.9000 | -0.0446 | -0.0321 |
| 2.5000 | -0.0251 | -0.0304 |
| 3.4000 | -0.0109 | -0.0269 |
| 4.5000 | -0.0026 | -0.0242 |
| 5.8000 | 0.0028 | -0.0237 |
| 7.8000 | 0.0095 | -0.0321 |
| 10.4504 | -0.0856 | 0.0000 |
| 11.0000 | -0.0469 | 0.0160 |
| 17.0000 | -0.0051 | 0.0025 |
| 23.0000 | -0.0023 | 0.0008 |
| 31.0000 | -0.0011 | 0.0003 |

For how many integers $K$ with $1\leq K\leq 20$ are all closed-loop poles (roots of $1+K\,P(s)=0$) in the open left half-plane? Give one integer.

=== Q3-010 ===
A real discrete system is $x_{k+1}=Ax_k+Bu_k$ with full state observations. Collect simultaneous columns into $X,U,X_+$ where each column is a current state, applied input and successor. Write $Z=\begin{bmatrix}X\\ U\end{bmatrix}$. Measurements are exact unless the task specifies an error.

Suppose $Z$ is square invertible and only the measured successor matrix is perturbed from $X_+$ to $X_++E$. Derive a sharp bound for the induced matrix 2-norm of the identification error when $\|E\|_2\le\epsilon$.

=== Q3-011 ===
Let $A=\lambda I+N$ where $N$ is the $n\times n$ upper shift ($N_{i,i+1}=1$ only), $n\ge2$ and $\lambda$ real. Use continuous time and real states.

With one input column $b$, find the exact condition on its entries for controllability. Identify a triangular matrix certifying it.

=== Q3-012 ===
Let $G(s)=(s+2)/(s+3)^2$. For each real $a>0$ form $H_a(s)=G(s)(a-s)/(a+s)$. All transfers are causal, and frequency is real.

Classify the values of $a$ at which the minimal order of $H_a$ changes and give the order in each case. Distinguish pole coincidence from actual cancellation.

=== Q3-013 ===
Let $P=N/D$ where $N,D$ are nonzero coprime real polynomials with $\deg N<\deg D$. The sensor is $M=A/B$ with coprime nonzero real polynomials and $\deg A\le\deg B$. Close the negative feedback loop $y=P(r-My)$.

Derive the reduced denominator of the command map using a polynomial greatest common divisor. Prove that cross-cancellation can occur even when each component is individually coprime.

=== Q3-014 ===
A sampled observer has error dynamics $e_{k+1}=(A-LC)e_k$, where $A=\begin{pmatrix}1&1\\0&1\end{pmatrix}$, $C=(1,0)$ and $L=(p,q)^T$. A hardware constraint limits $|q|\le1/4$. Find the smallest possible spectral radius and all gains attaining it. Prove global optimality over real $p,q$, including repeated and complex error poles.

=== Q3-015 ===
A normalized unity-DC stable transfer has impulse response $g(t)=A e^{-t}-B e^{-2t}+C e^{-3t}$ for $t\ge0$, with $A,C>0$, $B\ge0$. For a given $A,C$ first disregard DC normalization and derive the exact largest $B$ allowing a nondecreasing step response. Then specify the necessary and sufficient condition on $A,C$ for the unity-DC choice of $B$ to be admissible.

=== Q3-016 ===
A scalar digital servo iterates $x_{k+1}=x_k-\Delta\lfloor x_k/\Delta+1/2\rfloor$ for $\Delta>0$. A second identical stage is then clocked repeatedly with the same law but an offset reference $r$; its update is $x\mapsto x-\Delta\lfloor(x-r)/\Delta+1/2\rfloor$. Starting from arbitrary $x_0$, alternate the first and second stages forever. Determine exactly which $r$ guarantee a constant trajectory after finitely many updates for every initial state and prove what happens to the other residue classes.

=== Q3-017 ===
The normalized continuous-time SISO plant is $P(s)=\frac{4}{s^{2} + 2 s + 4}$. Use causal real-rational transfers, zero initial state and unity negative feedback $u=C(r-y-n)$, $y=P(u+d)$. Signals $r,n,d$ are the command, measurement noise and plant-input disturbance. Set unspecified external inputs to zero. Tracking error means $r-y$. Controller uniqueness is up to equality of transfer functions.

(a) Restrict $C/(1+PC)=1/(1+\tau s)$ to $\tau>0$. Determine exactly the possible values of $M=\int_0^\infty t\,g(t)dt$ for the command impulse response $g$. Prove every claimed value is attained by an internally stabilizing controller.

(b) In a separate nominal experiment set $C/(1+PC)=1/(1+s)$. Compare two unit steps from rest: one applied directly to the plant input with the loop open, the other to the command with the nominal loop closed. Compute the open-loop final output minus the closed-loop final output.

=== Q3-018 ===
The normalized continuous-time SISO plant is $P(s)=- \frac{s - 1}{\left(s + 1\right)^{2}}$. Use causal real-rational transfers, zero initial state and unity negative feedback $u=C(r-y-n)$, $y=P(u+d)$. Signals $r,n,d$ are the command, measurement noise and plant-input disturbance. Set unspecified external inputs to zero. Tracking error means $r-y$. Controller uniqueness is up to equality of transfer functions.

(a) Fix $C/(1+PC)=1/(1+s)$. Apply a command prefilter $F=(1+a s)/(1+s)$ only to $r$. Find the unique real $a$ making the signed unit-step tracking-error area zero for the original command. Prove the prefilter preserves internal stability.

(b) In a separate nominal experiment set $C/(1+PC)=1/(1+s)$. Add a unit sensor bias at time zero with zero command. Derive the final true output and final measured output separately.
