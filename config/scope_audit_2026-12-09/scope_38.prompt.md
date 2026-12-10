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

=== Q3-019 ===
A tank of constant cross-sectional area $A>0$ obeys $A\dot h=q-b\sqrt h$ for $h>0$, $b>0$. A sensor reports $y=\alpha h$ with $\alpha>0$.

Starting from $h_0>0$ and shutting off the inflow, find the first time the tank reaches zero. Explain why extrapolating the positive-level solution beyond this time is invalid.

=== Q3-020 ===
A motor satisfies $L\dot i+Ri+k_e\omega=v$ and $J\dot\omega+b\omega=k_t i-\tau$. All six coefficients are positive; voltage and load torque are independent inputs.

From rest derive the load-torque-to-current transfer at fixed zero voltage and justify the sign of its DC gain.

=== Q3-021 ===
A real discrete autonomous system has $x_{k+1}=Ax_k,y_k=Cx_k$ with state dimension $n$. Let $O_m$ stack $C,CA,\ldots,CA^{m-1}$. Exact outputs start at sample zero.

Suppose $O_m$ has full column rank and additive measurement noise has known positive definite covariance $R$. Derive the matrix mapping each stacked measurement $Y$ to the minimizer of $(Y-O_m x)^T R^{-1}(Y-O_m x)$.

=== Q3-022 ===
A stable strictly proper plant has $G(s)=(s+z)/[(s+a)(s+b)]$ with $0<a<b$ and real $z$. Analyze causal zero-state responses.

Find exactly the zero locations for which the resting unit-step response is monotone nondecreasing. Explain why nonnegative residues are sufficient but unnecessary.

=== Q3-023 ===
A stable strictly proper plant has $G(s)=(s+z)/[(s+a)(s+b)]$ with $0<a<b$ and real $z$. Analyze causal zero-state responses.

For $z<a$ derive the time of the sole step extremum and identify whether it is a maximum or minimum.

=== Q3-024 ===
A continuous scalar plant satisfies $\dot x=-ax+bu$ with $a,b>0$. A command is held constant on each interval of duration $T>0$. Set $p=e^{-aT},g=b(1-p)/a$.

For sampled feedback $u_k=-Kx_k$ find gains giving monotone decay to zero in magnitude with no sign reversals, allowing deadbeat convergence.

=== Q3-025 ===
A stable continuous-time two-state real plant has propagator $F(t)=e^{At}$. In a calibration with $x(0)=(1,0)^T$, an exact state-plane trace (both axes dimensionless, time in seconds) is at $(0,2)$ at $t=1$ and $(-1/4,0)$ at $t=2$. Find every real matrix $A$ consistent with these observations. Does knowing that the initial vertical velocity is positive select a unique generator? Justify completeness without assuming normality.

=== Q3-026 ===
A nonloading thermal probe measures $y(t)=x(t)+b$ with unknown constant bias. A calibrated heater makes $\dot x=-a x+u$ in normalized units with $a>0$ and time in seconds. On $0<t<1$ the input is zero and on $1<t<2$ it is a known constant $U>0$. A candidate calibration record claims exact values $y(0)=5,y(1)=3,y(2)=4$ and the right-minus-left slope jump at $1$ is $U=3\log2$ units per second. Decide whether the record uniquely determines $a$, and recover every compatible bias and initial state. Prove that the transcendental sample equation has no missed roots.

=== Q3-027 ===
The exact closed-loop step trace of a unity negative-feedback servo is $y(t)=1-(1+2t)e^{-2t}$ for $t\ge0$ in seconds, from rest. Its series controller and plant have forms $C(s)=K(s+z)/s$, $P(s)=1/((s+a)(s+b))$ with positive parameters and $a\le b$. Identify all parameter quadruples, allowing exact cancellation. For each compatible quadruple determine the transfer from an additive disturbance at the plant input to the output. Is the step trace alone enough to predict the disturbance response?

=== Q3-028 ===
A continuous-time servo has error signal $e(t)=Ae^{-t}+Be^{-2t}+Ce^{-3t}$ in volts, with $t$ in seconds. A signed-error chart gives exact total area zero and exact time-weighted area zero: $\int_0^\infty e(t)\,dt=\int_0^\infty t e(t)\,dt=0$. Its initial ordinate is $1$ volt. Determine the number, direction and exact times of all zero crossings on $t>0$, proving that the two zero-area statements alone would force at least two sign changes for any nonzero continuous exponentially decaying error with finitely many zeros.

=== Q3-029 ===
A cascade of three stable first-order lags has positive time constants and unit DC gain. On a normalized Bode magnitude plot the exact inverse squared magnitudes are $100$ at $1$ rad/s and $8500$ at $2$ rad/s. Independent measurement gives the product of time constants as $6$ seconds cubed. Recover the unordered time constants, or prove the measurements incompatible. Explain whether arbitrary ordering of a feasible triple could change either measurement.

=== Q3-030 ===
A unity negative-feedback servo has strictly proper plant $P(s)=1/[s(s+1)]$ and proportional gain $K>0$. Its reference is a step with unknown positive amplitude $R$. An exact plot of command torque $u(t)=K(R-y(t))$ from rest shows initial ordinate $12$ and first zero crossing with downward slope at time $t_0>0$. At the first negative minimum the ordinate is $-12e^{-\pi/(2\sqrt{15})}$. Recover $K,R$ and give the predicted $t_0$, proving uniqueness even if an overdamped response was initially possible. Time is in seconds.

=== Q3-031 ===
For $\dot x=v,\dot v=u$ starting at $(0,0)$ and ending at $(1,0)$ at time one, an actuator must be silent throughout one interval $[a,a+1/3]$, $0\le a\le2/3$. The scheduler chooses its position and a real square-integrable command. Find all optimal blackout positions minimizing $\int_0^1u^2dt$ and the attained minimum. Prove why moving the blackout either way from an optimum cannot improve the cost.

=== Q3-032 ===
Two stable SISO plants $P_1=(s+1)/(s+3)$ and $P_2=(s+2)/(s+3)$ may each receive a separate stable proper feedforward controller $F_i$ such that $P_iF_i=M$. Demand real rational strictly proper common $M$ of DC gain one and additionally require that $F_i$ have no poles except at $-4$. Find the least possible McMillan degree of $M$ and characterize all models at that degree. Count poles of $M$ after cancellation.

=== Q3-033 ===
A unit mass is acted on by force $u=-k v_n$ held constant over each sampling interval of length $h>0$; $v_n$ is its exact initial velocity on the interval. Find all $k>0$ making the kinetic energy nonincreasing at every instant for every initial velocity. Contrast this with the full range giving strictly decreasing energy between ticks for nonzero tick velocity, proving the boundary behavior.
