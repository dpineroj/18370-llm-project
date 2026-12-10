# Criterion (a) decision sheet, 2026-12-09

Criterion (a): "be a control theory question, drawing on material from this course."

Evidence for "this course": the class website's topic list (syllabus.md), the official topic list in
reference/diversity_prompt.md (A1-A9: modeling, transfer functions, time response, stability tests, root locus,
frequency response, state space, controller design, discrete time), and the 147 assigned problems (which also cover
Lyapunov functions, robustness/uncertainty, the Bode sensitivity integral, windup, op-amp and RLC circuits).
The gpt-5.4 audit (scope.md) flagged 133 of 600 against a generic introductory course.

## Q2: proposed removals (44)

In none of the three sources, or not a control question. Q2 is far above its threshold (537 vs 60) and the
leaderboard top (187), so a removal costs nothing and removes a possible -1.

| ID | Why | Question (start) |
|---|---|---|
| Q2-123 | modular-arithmetic delay puzzle (no control content) | A unit-gain discrete delay reproduces its input exactly $d$ ticks later, where the integer delay lies in $0\leq d\leq 59$, inclusive. In sep... |
| Q2-311 | backlash geometry, no dynamics (no control content) | An actuator has ideal backlash of half-width $b>0$. At reversal it is in contact on the positive flank with motor position $m=y+b$ and fixed... |
| Q2-531 | braking-distance mechanics (no control content) | A cart moving toward a target has $\dot x=v$ and, under full braking while $v>0$, $\dot v=-a-bv$ with $a,b>0$. The brake is released at the ... |
| Q2-536 | noise covariance of a differencer (signal processing) | A digital sensor samples real zero-mean noise $w_k$ with $\mathbb{E}[w_iw_j]=0$ for $i\ne j$ and $\mathbb{E}[w_k^2]=v>0$ for all integer ind... |
| Q2-128 | finite escape time of a nonlinear ODE | The normalized positive-feedback model $\dot x=x^2$ starts at integer $x(0)=m$ with $-2\leq m\leq 6$. For which $m$ does its forward traject... |
| Q2-060 | describing function (nonlinear) | A normalized relay actuator has dead zone $d=5$ and describing function $N(A)=4\sqrt{1-(d/A)^2}/(\pi A)$ for sinusoid amplitude $A>d$. At th... |
| Q2-187 | describing function (nonlinear) | An ideal relay with output $\pm 1$ drives the plant $G(s)=\dfrac{6}{s(s+1)(s+2)}$, and the plant output is fed back through negative feedbac... |
| Q2-418 | describing function (nonlinear) | An ideal relay outputs $+h$ when its input is positive and $-h$ when its input is negative. Give its describing function $N(E)$ for the sinu... |
| Q2-111 | relay thermostat with hysteresis (nonlinear) | A normalized thermostat switches instantaneously at temperatures $-h$ and $+h$. It heats at constant rate 2 from the lower to the upper thre... |
| Q2-308 | sliding mode / Filippov (nonlinear) | A relay-controlled planar plant has modes $(\dot x,\dot y)=(a,b)$ for $x<0$ and $(-c,d)$ for $x>0$, $a,c>0$. At $x=0$ use the convex combina... |
| Q2-242 | dead-zone actuator (nonlinear) | An integrating plant $\dot y=w$ is driven through an actuator with a dead zone: $w=0$ when $/v/\leq 0.5$, $w=v-0.5$ when $v>0.5$, and $w=v+0... |
| Q2-523 | dead-zone actuator (nonlinear) | An actuator with a dead zone (zero output for inputs between $-0.5$ and $0.5$, and output equal to input minus $0.5$ in magnitude outside th... |
| Q2-137 | backlash/hysteresis sensor (nonlinear) | A displacement sensor with backlash has half-gap 5 mm. Its output stays fixed while the input is within 5 mm of the current output, then fol... |
| Q2-319 | feedback linearisation (nonlinear) | A nonlinear process obeys $\dot x=f(x)+g(x)u$, $y=h(x)$ on an interval where $h'(x)g(x)\ne0$. Design the unique static state feedback $u(x,v... |
| Q2-145 | reset-map basins of attraction (hybrid) | A normalized position actuator has $\dot x=u$ and feedback $u=-(x+1)(x-2)(x-8)$. Before feedback starts a fixture sets the initialization $x... |
| Q2-309 | reset compensator (hybrid) | A reset compensator obeys $\dot z=e_0$ between events $T>0$ apart, where $e_0$ is a fixed real constant. At each event $z^+=q z^-$ with $/q/... |
| Q2-277 | control allocation | Two opposed cables provide net force $F=t_1-t_2$ and are preloaded by the exact constraint $t_1+t_2=P$. The limits are $0\le t_i\le M$ with ... |
| Q2-278 | control allocation | A servo must generate a specified real torque $v=u_1+u_2$ with two unconstrained actuators. Given $a,b>0$, derive the unique allocation $(u_... |
| Q2-528 | control allocation | Two signed motor commands produce total force $f=u+v$. A shared power converter permits precisely the commands satisfying $(u-v)^2+(u+2v)^2\... |
| Q2-313 | MIMO transmission zeros | For $\dot x=Ax+Bu$, $y=Cx$ with no direct feedthrough, use $u=v-Kx$. Show by an invertible block column operation why the values of $s$ at w... |
| Q2-314 | MIMO transmission zeros | A square rational two-input two-output plant $G(s)$ has full normal rank. Swapping the two sensor channels gives $G_m=JG$ with $J=[0,1;1,0]$... |
| Q2-082 | switched/periodic stability | A normalized servo alternates between two closed-loop matrices, each for one second, forever. Mode 1 has rows $(-1,6)$ and $(0,-1)$; mode 2 ... |
| Q2-113 | periodic time-varying system | A zero-input system starts at $(x_0,y_0)=(1,0)$. At even ticks $k$ update $(x,y)$ to $(x/2+(5/4)y,y/2)$; at odd ticks update to $(x/2,-(5/4)... |
| Q2-127 | time-varying stability | In normalized time an unforced scalar system satisfies $\dot x=(-1+5\cos t)x$. Call it uniformly exponentially stable if some finite $M$ and... |
| Q2-316 | switched periodic monodromy | A periodic switched linear system spends $t_1>0$ in mode $A_1$, then $t_2>0$ in mode $A_2$, without resets. Assume the matrices commute. Giv... |
| Q2-352 | switched periodic orbit | In normalized units $\dot h=u^2-h$. At $h=36$ the nominal actuator alternates between $+6$ for the first half of each 2 s period and $-6$ fo... |
| Q2-489 | time-varying stability | Classify the equilibrium $x=0$ of the time-varying system $\dot x=-\dfrac{x}{1+t}$ for $t\geq0$, with initial time $t_{0}=0$. Answer with ex... |
| Q2-301 | multirate lifting | In $x[k+1]=Ax[k]+Bu[k]$, a slow controller issues $v[m]$ and the actuator applies $u[2m]=v[m]$, $u[2m+1]=-v[m]$. With $X[m]=x[2m]$, derive t... |
| Q2-106 | packet-loss sampled data | A scalar sampled plant follows $x[k+1]=2x[k]+u[k]$. On reception the controller sets $u[k]=-(2-1/64)x[k]$. For lost packets the actuator app... |
| Q2-107 | quantised sampled data | A normalized cart obeys $\dot x=u$. Every second a sampled controller measures $x$ exactly and holds $u$ at the nearest integer to $-6x$ unt... |
| Q2-329 | parameter identifiability | A pressure tank at a single measured steady point follows $0=u-a\sqrt h-bh$, with measured $h>0,u>0$ and unknown positive $a,b$. Can both le... |
| Q2-130 | passivity / positive realness | A normalized linear mechanical impedance has force-to-velocity ratio $Z(s)=1+k/(s+5)$. For sinusoidal velocity of unit peak amplitude the me... |
| Q2-356 | Abel summation of a z-series | In causal discrete time let $H(z)=(z+1)/(z^2-z/2)$ and close unity negative feedback with forward transfer $H$. From initial rest, does the ... |
| Q2-283 | Dirac coefficient of an ideal differentiator | With zero initial conditions take $u=k_d s e$, $y=u/(s+a)$, $e=r-y$, $a,k_d>0$. For a unit step $r$, derive the coefficient of the Dirac imp... |
| Q2-331 | robust forward invariance | For $\dot e=-ae+d(t)$ with $a>0$ and arbitrary piecewise continuous disturbances $/d(t)/\le D$, $D>0$, find all $R\ge0$ such that the interv... |
| Q2-327 | continuum of equilibria | Two parallel controller states obey $\dot z_1=e$, $\dot z_2=e$ and influence the plant only through $u=z_1+z_2$. At constant reference the c... |
| Q2-210 | spectral factorisation from magnitude data | A stable, minimum phase, rational $G(s)$ with positive DC gain has squared magnitude $/G(j\omega)/^2=\dfrac{1}{\omega^2+4}$ for all real $\o... |
| Q2-348 | group delay from frequency-response data | For an internally stable unity negative feedback loop, $T=L/(1+L)$. At $\omega=4$ rad/s, $L(j\omega)=j$, $d\log /L(j\omega)//d\omega=3$ s (n... |
| Q2-346 | impulse-response moments | Two stable, strictly proper causal servo elements have unit DC gains and finite first impulse-response moments of 5 s and 7 s. Cascade them ... |
| Q2-315 | internal-model annihilator design | A digital tracking compensator uses an internal model with a monic polynomial in the forward shift $E$, where $(Er)[k]=r[k+1]$. Design the l... |
| Q2-075 | time-optimal reachability under saturation | A normalized position servo commands velocity directly, $\dot x=u$, with $/u/\leq2$. It starts at $x(0)=0$. For which integer deadlines $T$ ... |
| Q2-312 | rate-limited exact tracking | A plant obeys $\dot y=-a y+u$, $a>0$, and the actuator limits $/\dot u/\le S$, $S>0$, with no amplitude bound. With consistent initial condi... |
| Q2-325 | bounded-actuation tracking feasibility | A unit mass obeys $\ddot y=u$ with locally bounded actuator force. At a switching instant a continuous reference position has a nonzero jump... |
| Q2-072 | finite-dimensional realisation of a pure delay | A positioning loop includes a pure transport delay of 6 seconds on its command link. True or false: a finite-dimensional continuous-time LTI... |

## Q3: at risk (5), your call

A Q3 question is worth +1 if the baseline misses it and -1 if judged malformed, so keeping one pays off unless
it is more likely than not to be ruled out of scope. Q3 stands at 63 against a leaderboard top of 57.

| ID | Why | Question (start) |
|---|---|---|
| Q3-060 | describing function: nonlinear, in none of syllabus, topic list or problem set. Highest risk. | A plant has transfer function $$ G(s) = \frac{8s}{(s+1)^4} $$ with input $u$ and output $y$. It is connected to an ideal relay of output level $d = 2$ in a loop... |
| Q3-016 | quantised nonlinear servo: nonlinear, not on the syllabus. | A scalar digital servo iterates $x_{k+1}=x_k-\Delta\lfloor x_k/\Delta+1/2\rfloor$ for $\Delta>0$. A second identical stage is then clocked repeatedly with the s... |
| Q3-025 | recovering A from samples via the matrix logarithm: uses the ODE solution (10/19), but identification is not taught. | A stable continuous-time two-state real plant has propagator $F(t)=e^{At}$. In a calibration with $x(0)=(1,0)^T$, an exact state-plane trace (both axes dimensio... |
| Q3-032 | McMillan-degree model matching: state-space realisation (9/28) adjacent; minimal-degree matching is not taught. | Two stable SISO plants $P_1=(s+1)/(s+3)$ and $P_2=(s+2)/(s+3)$ may each receive a separate stable proper feedforward controller $F_i$ such that $P_iF_i=M$. Dema... |
| Q3-004 | optimal prediction of a moving-average sequence: estimation (Kalman, 11/11) adjacent, but time-series prediction is not taught. | A sampled disturbance is $y[k]=w[k]+16w[k-1]+55w[k-2]$, where the $w[k]$ are independent, zero-mean, unit-variance random variables for all integer $k$. Before ... |

## Flagged by the auditor but cleared by the class syllabus (12 examples)

| ID | Taught as |
|---|---|
| Q2-196 | LQR (11/4, 11/9) |
| Q2-534 | minimum-energy control (LQR / optimisation-based control, 11/4) |
| Q2-355 | quadratic-cost gain optimisation (LQR, 11/4) |
| Q2-299 | controllability Gramian (10/19) |
| Q2-049 | minimum-energy reachability (controllability Gramian, 10/19) |
| Q2-093 | reduced-order observer (state estimator, 10/21) |
| Q2-097 | observer-based regulator (estimator-controller co-design, 11/2) |
| Q2-468 | Luenberger observer (state estimator, 10/21) |
| Q2-471 | observer-based state feedback (separation, 11/2) |
| Q3-031 | energy-optimal control (optimisation-based control, 11/4) |
| Q3-021 | covariance-weighted state reconstruction (state estimation, 10/28; Kalman, 11/11) |
| Q3-014 | observer gain design (state estimator, 10/21) |

The other 84 flags (including those above) are in the syllabus, the official topic list or the problem
set. Full list with the auditor notes: scope.md.
