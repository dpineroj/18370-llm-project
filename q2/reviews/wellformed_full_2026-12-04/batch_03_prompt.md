You are auditing questions written for an undergraduate control-systems course project. Each question below is malformed in at least one way under these criteria; find the defect:
(a) it is control-systems content from such a course;
(b) it is completely self-contained, with every parameter, transfer function and convention given;
(c) it has exactly one mathematically correct answer up to stated rounding (no competing readings);
(d) it states clearly what is asked and in what form;
(e) it is answerable purely in text, with no figure, image, link or file.
Each question is followed by the answer that was graded correct. Also say if that answer is wrong.

Reply with exactly one line per question, in order, in this form:
<ID>: NONE
or
<ID>: <criterion letter(s) or WRONG-ANSWER> - <the concrete defect in one sentence>
If after checking you find no real defect, write NONE; do not invent one. No other text.

=== Q2-081 ===
QUESTION:
A normalized autonomous closed loop has state equations $\dot x=-x+2y$, $\dot y=-y$. Test the candidate $V=x^2+k y^2$. For which positive integers $k$ through 6, inclusive, is $\dot V$ negative definite? Give the integer set in increasing order.

GRADED ANSWER:
$$
\dot V=2x(-x+2y)+2ky(-y)=-2\bigl[(x-y)^2+(k-1)y^2\bigr].
$$

This is negative at every nonzero state exactly when $k>1$. At $k=1$, it vanishes along $x=y$. Thus the requested set is $\boxed{\{2,3,4,5,6\}}$.

=== Q2-082 ===
QUESTION:
A normalized servo alternates between two closed-loop matrices, each for one second, forever. Mode 1 has rows $(-1,6)$ and $(0,-1)$; mode 2 has rows $(-1,0)$ and $(6,-1)$. Start with mode 1. True or false: this periodic system is asymptotically stable because each mode has both poles at minus one. Answer true or false.

GRADED ANSWER:
False.

=== Q2-083 ===
QUESTION:
A unity negative feedback loop has 8 finite open-loop poles and 6 finite open-loop zeros counting multiplicities, with no cancellations. Along the positive gain root locus, give the number of branches that escape to infinity as one integer.

GRADED ANSWER:
2

=== Q2-084 ===
QUESTION:
A normalized unity negative feedback loop has $L(s)=K(s+6)/s^2$, with positive real gain. Write a nonreal locus point as $s=x+jy$. Eliminate $K$ using the root-locus angle condition. Give $y^2$ as an exact polynomial in $x$ on the nonreal branches.

GRADED ANSWER:
The angle condition requires $s^2/(s+6)$ to be negative real. For $s=x+jy$, its imaginary part is

$$
\operatorname{Im}\!\left(\frac{s^2}{s+6}\right)
=\frac{y(x^2+12x+y^2)}{(x+6)^2+y^2}=0.
$$

Since $y\ne0$ on the nonreal branches, this gives

$$
\boxed{y^2=-x^2-12x,\qquad -12<x<0.}
$$

The interval follows from $y^2>0$. On this curve $s^2/(s+6)=2x<0$, so the angle condition is satisfied.

=== Q2-085 ===
QUESTION:
A normalized unity negative feedback servo has $L(s)=K/[s(s+12)]$. Follow both positive-gain locus branches. At which integer gains $K$ from $32$ to $40$ inclusive do both roots lie in the strict vertical strip $-7<\mathrm{Re}(s)<-5$? Give the integer set in increasing order.

GRADED ANSWER:
$\boxed{\{36,37,38,39,40\}}$

The closed-loop equation $s^2+12s+K=0$ gives $s=-6\pm\sqrt{36-K}$. For $K<36$, both roots lie in the strict strip only if $\sqrt{36-K}<1$, or $K>35$. At $K=35$, the roots are exactly $-7$ and $-5$, so neither qualifies. For $K\ge36$, both roots have real part $-6$.

=== Q2-086 ===
QUESTION:
A normalized unity negative feedback loop has $L(s)=K/[(s+6)^2(s+8)]$. True or false: at the double pole $s=-6$, both positive gain root-locus branches have vertical tangents as they leave at $K=0$. Answer true or false.

GRADED ANSWER:
True.

=== Q2-087 ===
QUESTION:
A strictly proper rational unity negative feedback loop has three more poles than zeros and all its finite poles and zeros lie strictly to the left of minus 6 in normalized units. Its leading numerator and denominator coefficients are positive. True or false: all sufficiently large positive gain settings must stabilize the loop because every finite branch endpoint is stable. Answer true or false.

GRADED ANSWER:
False.

=== Q2-088 ===
QUESTION:
A stable unity negative feedback loop has peak sensitivity magnitude 6 over all frequencies. Define the modulus margin as the minimum distance of its Nyquist curve from minus one. Give the exact dimensionless modulus margin as a ratio.

GRADED ANSWER:
The modulus margin is $\boxed{\tfrac{1}{6}}$. For unity negative feedback, $S(j\omega)=1/(1+L(j\omega))$, so the minimum Nyquist distance $\min_\omega |1+L(j\omega)|$ is the reciprocal of the peak sensitivity magnitude.

=== Q2-089 ===
QUESTION:
A servo has normalized open-loop transfer $L(s)=6g/s^2$, with scalar gain multiplier $g>0$ and angular frequency in rad/s. Give the unique positive unity-magnitude crossover frequency as an exact expression in $g$, allowing square roots.

GRADED ANSWER:
The unique positive crossover frequency is $\boxed{\omega_c=\sqrt{6g}\ \text{rad/s}}$, since $\lvert L(j\omega_c)\rvert=6g/\omega_c^2=1$.

=== Q2-090 ===
QUESTION:
A continuous-time servo has 6 right-half-plane open-loop poles, counting multiplicities, and none on the imaginary axis. The full Nyquist curve for unity negative feedback avoids minus one and winds around it 6 times counterclockwise. Using the convention that the signed clockwise count equals closed-loop minus open-loop right-half-plane pole count, True or false: the closed loop has no right-half-plane poles. Answer true or false.

GRADED ANSWER:
True.

=== Q2-091 ===
QUESTION:
A feedback loop has exactly one phase crossing at minus 180 degrees, where its magnitude is minus 12 dB. A gain adjustment adds an integer number $m$ of dB uniformly at every frequency. Require at least 6 dB of gain margin after the change. Give the set of admissible integers from zero through 12 inclusive in increasing order.

GRADED ANSWER:
The admissible integers are $\boxed{\{0,1,2,3,4,5,6\}}$. At the $-180^\circ$ crossing, the adjusted magnitude is $-12+m$ dB, so the gain margin is $12-m$ dB. Requiring $12-m\ge 6$ gives $m\le 6$.

=== Q2-092 ===
QUESTION:
A stable unity negative feedback servo has $L(s)=6/(s+1)$. True or false: increasing frequency toward infinity moves the Nyquist point closer to the critical point than it is at the unity-magnitude crossover, even though the high-frequency loop magnitude is smaller. Answer true or false.

GRADED ANSWER:
True.

=== Q2-093 ===
QUESTION:
A fully observable plant has 8 independent state coordinates. Two independent coordinates are measured directly with no noise. A reduced-order observer uses one observer state per unmeasured coordinate and copies the two measurements directly. Give the order of this observer as one integer.

GRADED ANSWER:
6

=== Q2-094 ===
QUESTION:
A normalized three-state control model starts at the zero state and obeys $\dot x_1=u$, $\dot x_2=x_1$, $\dot x_3=6x_1+2u$. For every reachable endpoint give $x_3$ as an exact expression in $x_1,x_2$.

GRADED ANSWER:
Every reachable endpoint satisfies $\boxed{x_3=2x_1+6x_2}$, since $\dot x_3=2\dot x_1+6\dot x_2$ and all three states start at zero.

=== Q2-095 ===
QUESTION:
A normalized plant has $\dot x=-6x+u$ with known input $u$. The only measurement is $y=x+b$ with unknown constant bias $b$. True or false: the augmented state $(x,b)$ is observable from ideal output history even when both initial values are unknown. Answer true or false.

GRADED ANSWER:
True.

=== Q2-096 ===
QUESTION:
A normalized two-state plant has $\dot x_1=-x_1$, $\dot x_2=-2x_2+u$. The feedback hardware permits $u=-k x_2$ for integer $k$ from zero through 6, inclusive. For which settings is the sum of the real parts of the two closed-loop poles strictly below $-5$? Give the integer set in increasing order.

GRADED ANSWER:
$\boxed{\{3,4,5,6\}}$. The closed-loop poles are $-1$ and $-2-k$, so their sum is $-3-k<-5$ exactly when $k>2$.

=== Q2-097 ===
QUESTION:
An exact-model observer-based continuous-time regulator has a single plant state. Both state feedback and observer error feedback place their individual poles at minus 6 per second. In plant-state and estimate error coordinates the joint system is triangular. True or false: the repeated joint pole guarantees two independent eigenvectors for every such regulator. Answer true or false.

GRADED ANSWER:
False.

=== Q2-098 ===
QUESTION:
A speed servo uses a parallel PI controller. Its proportional gain is two in normalized units. Choose the positive integral gain so the proportional and integral contributions have equal magnitudes for sinusoidal error at 6 rad/s. Give the integral gain as one integer in normalized units.

GRADED ANSWER:
12

=== Q2-099 ===
QUESTION:
A normalized position plant has $\dot x=v$, $\dot v=-6v+u$. Design negative state feedback $u=-a x-b v$ so the closed-loop poles are $-p$ and $-2p$ for any specified $p>0$. Give the single controller law $u(x,v)$ as an exact expression in $x,v,p$.

GRADED ANSWER:
$$
\boxed{u(x,v)=-2p^2x+(6-3p)v}
$$

=== Q2-100 ===
QUESTION:
At initial rest a normalized plant is $P(s)=1/s$. The controller is $U=(6+1)(bR-Y)+6(R-Y)/s$, with scalar setpoint weight $b$. Design the reference path so the mode at $s=-6$ is absent from the reference response and the DC gain stays one. Give the resulting reduced reference controller $U/R$ with $Y$ held at zero, as a rational function of $s$.

GRADED ANSWER:
Set $b=\tfrac17$. With $Y$ held at zero, the reference controller is

$$
\boxed{\left.\frac{U}{R}\right|_{Y=0}=7b+\frac{6}{s}=\frac{s+6}{s}.}
$$

To see why, substitute $U=sY$ into the controller equation. The closed-loop reference response is

$$
\frac{Y}{R}=\frac{7bs+6}{(s+1)(s+6)}.
$$

At $b=\tfrac17$, the numerator is $s+6$, so the $-6$ mode cancels and $Y/R=1/(s+1)$, with DC gain one.

=== Q2-101 ===
QUESTION:
A normalized stage obeys $2\ddot x+6\dot x+x=u$. Its stabilizing feedback contributes zero command at zero tracking error and zero velocity error. Design a feedforward command for exact tracking of $x_d(t)=t^2$ with matching initial state. Give the exact feedforward input as a polynomial in $t$.

GRADED ANSWER:
$$
\boxed{u_{\mathrm{ff}}(t)=t^2+12t+4.}
$$

Along the desired trajectory, the feedback command is zero, so $u_{\mathrm{ff}}=2\ddot x_d+6\dot x_d+x_d$. Substituting $x_d=t^2$, $\dot x_d=2t$, and $\ddot x_d=2$ gives the stated polynomial and exact tracking from the matching initial state.

=== Q2-102 ===
QUESTION:
A normalized loop-shaping design requires a first-order compensator $C(s)=k(s+2)/(s+p)$, $k,p>0$. Impose high-frequency gain one and DC gain 6. Give the designed compensator $C(s)$ as one reduced rational function.

GRADED ANSWER:
The high-frequency gain fixes $k=1$, and the DC gain then gives $2/p=6$, so $p=1/3$. Thus

$$
\boxed{C(s)=\frac{3s+6}{3s+1}}.
$$

=== Q2-103 ===
QUESTION:
A continuous-time servo has an unforced closed-loop mode at minus 6 per second. With exact sampling at intervals of one second, give the corresponding discrete pole as an exact real number, allowing exponentials.

GRADED ANSWER:
The discrete pole is exactly $\boxed{e^{-6}}$, since exact sampling maps $s$ to $z=e^{sT}$ with $s=-6\,\mathrm{s}^{-1}$ and $T=1\,\mathrm{s}$.

=== Q2-104 ===
QUESTION:
A sampled servo uses a controller with one-sided transfer $U(z)/E(z)=2+6/(1-z^{-1})$, with zero prehistory. Let $a=e[k]$ and $b=e[k-1]$. Give the exact command increment $u[k]-u[k-1]$ as an expression in $a,b$.

GRADED ANSWER:
$$
u[k]-u[k-1]=2(a-b)+6a=\boxed{8a-2b}.
$$

=== Q2-105 ===
QUESTION:
A sampled servo stores its commands in a shift register. At every tick it can output one delayed command, with the delay fixed at a nonnegative integer number of whole samples. True or false: this device alone implements an exact delay of 13 half-sample periods for arbitrary continuous command waveforms. Answer true or false.

GRADED ANSWER:
False.

=== Q2-106 ===
QUESTION:
A scalar sampled plant follows $x[k+1]=2x[k]+u[k]$. On reception the controller sets $u[k]=-(2-1/64)x[k]$. For lost packets the actuator applies zero. Each repeated cycle consists of one reception followed by $m$ losses. For which integers $0\leq m\leq 7$ do all states tend to zero as time advances? Give the integer set in increasing order.

GRADED ANSWER:
$\boxed{\{0,1,2,3,4,5\}}$

A reception multiplies the state by $1/64$, and each loss doubles it. The multiplier over one cycle is therefore $2^m/64=2^{m-6}$. All states tend to zero exactly when this multiplier is less than $1$, which requires $m<6$.

=== Q2-107 ===
QUESTION:
A normalized cart obeys $\dot x=u$. Every second a sampled controller measures $x$ exactly and holds $u$ at the nearest integer to $-6x$ until the next tick. Initially $x=1/24$. True or false: this nonzero initial position persists at every sample and throughout every hold interval. Answer true or false.

GRADED ANSWER:
True.

=== Q2-108 ===
QUESTION:
In a PI anti-windup loop the ordinary error integral input is zero. The actual actuator output is 6 V below the unsaturated controller command. The anti-windup correction to the integral contribution obeys the tracking time constant rule: actual minus commanded output divided by two seconds. Give the signed instantaneous rate of the integral contribution in V/s as an exact number.

GRADED ANSWER:
$-3\ \text{V/s}$

=== Q2-109 ===
QUESTION:
A normalized unity negative feedback system has nominal loop $L(s)=6/s$ and actual loop $L(s)(1+d)$ with scalar perturbation $d$. Divide the actual return difference by the nominal return difference to obtain $1+d M(s)$. Give the exact rational coefficient $M(s)$.

GRADED ANSWER:
$$
\frac{1+(6/s)(1+d)}{1+6/s}
=\frac{s+6+6d}{s+6}
=1+d\,\frac{6}{s+6}.
$$

Thus $\boxed{M(s)=\frac{6}{s+6}}$.

=== Q2-110 ===
QUESTION:
A feedback actuator passes its normalized input unchanged between minus 6 and plus 6 and clips to the nearest limit outside that interval. True or false: the actuator belongs to the closed sector from zero to one, where sector means the output-to-input ratio is in that interval for every nonzero real input. Answer true or false.

GRADED ANSWER:
True.

=== Q2-111 ===
QUESTION:
A normalized thermostat switches instantaneously at temperatures $-h$ and $+h$. It heats at constant rate 2 from the lower to the upper threshold and cools at constant rate 1 on the return. Require every complete on or off interval in the resulting cycle to last at least 6 time units. Which integer half-widths $1\leq h\leq 8$ qualify? Give the integer set in increasing order.

GRADED ANSWER:
$\boxed{\{6,7,8\}}$. The temperature changes by $2h$ on each leg, so heating takes $h$ time units and cooling takes $2h$. Both intervals last at least 6 exactly when $h\ge 6$.

=== Q2-112 ===
QUESTION:
A stable continuous-time feedback design satisfies the Bode sensitivity integral: the integral of the natural logarithm of sensitivity magnitude over all positive angular frequencies is zero. Below 6 rad/s this logarithm has strictly negative integrated area. True or false: sensitivity magnitude must exceed one somewhere above 6 rad/s to satisfy the stated integral. Answer true or false.

GRADED ANSWER:
True.

=== Q2-113 ===
QUESTION:
A zero-input system starts at $(x_0,y_0)=(1,0)$. At even ticks $k$ update $(x,y)$ to $(x/2+(5/4)y,y/2)$; at odd ticks update to $(x/2,-(5/4)x+y/2)$. Both coordinates on the right are pre-update values. Let $v_k=(x_k,y_k)$. Find the least positive integer $m$ for which $\|v_{k+m}-v_k\|$ tends to zero as $k$ tends to infinity, using the Euclidean norm. Give the integer, or give zero if no such integer exists.

GRADED ANSWER:
The least such integer is $\boxed{4}$.

Let $A$ and $B$ be the even- and odd-tick update matrices, respectively. The two-tick map is

$$
v_{2n+2}=BA\,v_{2n},\qquad
BA=\begin{pmatrix}1/4&5/8\\-5/8&-21/16\end{pmatrix}.
$$

Decompose the initial state as

$$
v_0=\underbrace{(-1/3,\,2/3)}_{w}+\underbrace{(4/3,\,-2/3)}_{u}.
$$

Direct multiplication gives $BAw=-w$ and $BAu=-u/16$. Thus $v_{2n}=(-1)^n w+(-1/16)^n u$, and $v_{2n+1}=Av_{2n}$.

The decaying term vanishes, so the four residue classes of $k$ modulo $4$ have respective limits

$$
w,\quad Aw=(2/3,\,1/3),\quad -w,\quad -Aw.
$$

A shift by $4$ therefore has vanishing difference. Since the four limits are distinct, shifts by $1,2,$ or $3$ have nonvanishing difference even along $k=4n$.

=== Q2-114 ===
QUESTION:
A continuous-time system with zero input and arbitrary real initial state satisfies $\dot x_1=x_2$, $\dot x_2=x_3$, $\dot x_3=x_4$, $\dot x_4=0$. Its only measurement is $y=x_2+2x_3$. At time zero you know $y(0)$ and its exact right derivatives through order $m$. What is the smallest nonnegative $m$ that uniquely determines $x_2(0)$ for every initial state? Give the integer, or give $-1$ if impossible.

GRADED ANSWER:
2

=== Q2-115 ===
QUESTION:
A discrete-time unity negative feedback loop has $L(z)=4(z-1/2)/(z-2)^2$ and sensitivity $S(z)=1/(1+L(z))$. Traverse $z=e^{j\theta}$ once counterclockwise as $\theta$ increases from zero to $2\pi$. What is the signed winding number of the curve $S(z)$ about the point $+1$ in the complex plane? Count counterclockwise turns positively. Give one integer.

GRADED ANSWER:
+1

=== Q2-116 ===
QUESTION:
Let $D=d/dt$. A scalar continuous-time system with zero input obeys $(D^{7} + 3 D^{6} + 2 D^{5} + 2 D^{4} + D^{3} - 5 D^{2} - 4)y=0$. At $t=0$, the real initial data consist of $y$ and its first six derivatives. What is the dimension of the linear subspace of these data for which $y(t)$ stays bounded on $t\geq0$? Bounded oscillations count even if they never decay. Give one integer.

GRADED ANSWER:
4

=== Q2-117 ===
QUESTION:
For normalized continuous-time unity negative feedback let $L(s)=K/[s(s^2+15s+75)]$. Compare the distinct real poles of the closed loop at $K=124$ and $K=126$. A stationary root-locus point occurs at $s=-5$ for $K=125$. Does the number of distinct real poles decrease between the first and second gain? Answer true or false.

GRADED ANSWER:
**False.** The closed-loop characteristic equation is $(s+5)^3=125-K$. At $K=124$, the only real pole is $s=-4$; at $K=126$, it is $s=-6$. The triple pole at $K=125$ does not change the count: there is one distinct real pole at each gain.

=== Q2-118 ===
QUESTION:
An unforced scalar system in normalized units obeys $\dot x=-5x^3$. At the equilibrium zero take $V=x^2$. Does there exist a single constant $c>0$ such that $\dot V\leq-cV$ for all sufficiently small nonzero real states? Answer true or false.

GRADED ANSWER:
False. For $x\ne 0$, the inequality requires $c\le -\dot V/V=10x^2$, which tends to zero as $x\to 0$.

=== Q2-119 ===
QUESTION:
A noiseless scalar plant multiplies its dimensionless state by 6 each tick and reports the current state divided by 5. An observer makes its correction before prediction: it adds gain $g$ times the current measurement minus its predicted measurement (the entire innovation is multiplied by $g$) to the current prior estimate, then multiplies the corrected estimate by 6. Choose the gain that makes the next prior estimate exact for every prior error. Give the exact integer $g$.

GRADED ANSWER:
$\boxed{g=5}$

=== Q2-120 ===
QUESTION:
In a normalized continuous-time unity negative feedback loop the plant is $P(s)=(s+5)/[(s+10)(s+15)]$. The only controller is a finite real constant $K$. Design $K$ to place a closed-loop characteristic root exactly at $s=-5$. If every finite gain works, answer ALL; if no finite gain works, answer NONE; otherwise give the exact gain.

GRADED ANSWER:
NONE
