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

=== Q2-106 ===
A scalar sampled plant follows $x[k+1]=2x[k]+u[k]$. On reception the controller sets $u[k]=-(2-1/64)x[k]$. For lost packets the actuator applies zero. Each repeated cycle consists of one reception followed by $m$ losses. For which integers $0\leq m\leq 7$ do all states tend to zero as time advances? Give the integer set in increasing order.

=== Q2-107 ===
A normalized cart obeys $\dot x=u$. Every second a sampled controller measures $x$ exactly and holds $u$ at the nearest integer to $-6x$ until the next tick. Initially $x=1/24$. True or false: this nonzero initial position persists at every sample and throughout every hold interval. Answer true or false.

=== Q2-108 ===
In a PI anti-windup loop the ordinary error integral input is zero. The actual actuator output is 6 V below the unsaturated controller command. The anti-windup correction to the integral contribution obeys the tracking time constant rule: actual minus commanded output divided by two seconds. Give the signed instantaneous rate of the integral contribution in V/s as an exact number.

=== Q2-109 ===
A normalized unity negative feedback system has nominal loop $L(s)=6/s$ and actual loop $L(s)(1+d)$ with scalar perturbation $d$. Divide the actual return difference by the nominal return difference to obtain $1+d M(s)$. Give the exact rational coefficient $M(s)$.

=== Q2-110 ===
A feedback actuator passes its normalized input unchanged between minus 6 and plus 6 and clips to the nearest limit outside that interval. True or false: the actuator belongs to the closed sector from zero to one, where sector means the output-to-input ratio is in that interval for every nonzero real input. Answer true or false.

=== Q2-111 ===
A normalized thermostat switches instantaneously at temperatures $-h$ and $+h$. It heats at constant rate 2 from the lower to the upper threshold and cools at constant rate 1 on the return. Require every complete on or off interval in the resulting cycle to last at least 6 time units. Which integer half-widths $1\leq h\leq 8$ qualify? Give the integer set in increasing order.

=== Q2-112 ===
A stable continuous-time feedback design satisfies the Bode sensitivity integral: the integral of the natural logarithm of sensitivity magnitude over all positive angular frequencies is zero. Below 6 rad/s this logarithm has strictly negative integrated area. True or false: sensitivity magnitude must exceed one somewhere above 6 rad/s to satisfy the stated integral. Answer true or false.

=== Q2-113 ===
A zero-input system starts at $(x_0,y_0)=(1,0)$. At even ticks $k$ update $(x,y)$ to $(x/2+(5/4)y,y/2)$; at odd ticks update to $(x/2,-(5/4)x+y/2)$. Both coordinates on the right are pre-update values. Let $v_k=(x_k,y_k)$. Find the least positive integer $m$ for which $\|v_{k+m}-v_k\|$ tends to zero as $k$ tends to infinity, using the Euclidean norm. Give the integer, or give zero if no such integer exists.

=== Q2-114 ===
A continuous-time system with zero input and arbitrary real initial state satisfies $\dot x_1=x_2$, $\dot x_2=x_3$, $\dot x_3=x_4$, $\dot x_4=0$. Its only measurement is $y=x_2+2x_3$. At time zero you know $y(0)$ and its exact right derivatives through order $m$. What is the smallest nonnegative $m$ that uniquely determines $x_2(0)$ for every initial state? Give the integer, or give $-1$ if impossible.

=== Q2-115 ===
A discrete-time unity negative feedback loop has $L(z)=4(z-1/2)/(z-2)^2$ and sensitivity $S(z)=1/(1+L(z))$. Traverse $z=e^{j\theta}$ once counterclockwise as $\theta$ increases from zero to $2\pi$. What is the signed winding number of the curve $S(z)$ about the point $+1$ in the complex plane? Count counterclockwise turns positively. Give one integer.

=== Q2-116 ===
Let $D=d/dt$. A scalar continuous-time system with zero input obeys $(D^{7} + 3 D^{6} + 2 D^{5} + 2 D^{4} + D^{3} - 5 D^{2} - 4)y=0$. At $t=0$, the real initial data consist of $y$ and its first six derivatives. What is the dimension of the linear subspace of these data for which $y(t)$ stays bounded on $t\geq0$? Bounded oscillations count even if they never decay. Give one integer.

=== Q2-117 ===
For normalized continuous-time unity negative feedback let $L(s)=K/[s(s^2+15s+75)]$. Compare the distinct real poles of the closed loop at $K=124$ and $K=126$. A stationary root-locus point occurs at $s=-5$ for $K=125$. Does the number of distinct real poles decrease between the first and second gain? Answer true or false.

=== Q2-118 ===
An unforced scalar system in normalized units obeys $\dot x=-5x^3$. At the equilibrium zero take $V=x^2$. Does there exist a single constant $c>0$ such that $\dot V\leq-cV$ for all sufficiently small nonzero real states? Answer true or false.

=== Q2-119 ===
A noiseless scalar plant multiplies its dimensionless state by 6 each tick and reports the current state divided by 5. An observer makes its correction before prediction: it adds gain $g$ times the current measurement minus its predicted measurement (the entire innovation is multiplied by $g$) to the current prior estimate, then multiplies the corrected estimate by 6. Choose the gain that makes the next prior estimate exact for every prior error. Give the exact integer $g$.

=== Q2-120 ===
In a normalized continuous-time unity negative feedback loop the plant is $P(s)=(s+5)/[(s+10)(s+15)]$. The only controller is a finite real constant $K$. Design $K$ to place a closed-loop characteristic root exactly at $s=-5$. If every finite gain works, answer ALL; if no finite gain works, answer NONE; otherwise give the exact gain.
