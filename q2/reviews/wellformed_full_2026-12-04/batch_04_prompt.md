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

=== Q2-121 ===
QUESTION:
In normalized continuous time, two blocks at initial rest obey $v=G_1 u$, $y=G_2(v+d)$, $u=-10y$, where $G_1=(s+5)/(s-5)$ and $G_2=1/(s+5)$ in Laplace notation. Derive the reduced transfer from the interstage disturbance $d$ to the output $y$. Give the exact ratio $Y(s)/D(s)$ as a single fraction in $s$.

GRADED ANSWER:
Substituting $V=-10G_1Y$ into $Y=G_2(V+D)$ gives $(1+10G_1G_2)Y=G_2D$. Since $G_1G_2=1/(s-5)$,

$$
\frac{Y(s)}{D(s)}
=\frac{1/(s+5)}{1+10/(s-5)}
=\boxed{\frac{s-5}{(s+5)^2}}.
$$

=== Q2-122 ===
QUESTION:
In normalized continuous time a causal system at initial rest for $t<0$ obeys $y''+10y'+25y=\delta'(t)$, where the right side is the derivative of the unit Dirac impulse. Derive the response at strictly positive time. Give the exact expression for $y(t)$ for $t>0$.

GRADED ANSWER:
Taking the Laplace transform from $0^-$, initial rest gives $(s+5)^2Y(s)=s$, since $\mathcal L\{\delta'(t)\}=s$. Thus

$$
Y(s)=\frac{s}{(s+5)^2}
=\frac{1}{s+5}-\frac{5}{(s+5)^2}.
$$

Inverting term by term gives

$$
\boxed{y(t)=(1-5t)e^{-5t},\qquad t>0.}
$$

=== Q2-123 ===
QUESTION:
A unit-gain discrete delay reproduces its input exactly $d$ ticks later, where the integer delay lies in $0\leq d\leq 59$, inclusive. In separate steady runs apply unit cosines of phase zero at tick zero, at frequencies $2\pi/3$ and $\pi/2$ radians per tick. In each run only the output sample at tick zero is recorded: respectively $-1/2$ and zero. Which residues modulo 12 give all admissible delays? Give the complete set of least nonnegative residues as comma-separated integers in increasing order, enclosed in braces.

GRADED ANSWER:
{1,5,7,11}

=== Q2-124 ===
QUESTION:
A normalized actuator obeys $\dot x=u x$. Its nominal command is $u_0=0$ until time zero and $u_0=1$ thereafter, with $x_0(0)=5$. Linearize for $t>0$ about the resulting nominal trajectory. In the first-order perturbation equation for $\delta\dot x$, give the exact coefficient of $\delta u$ as a function of $t$.

GRADED ANSWER:
The coefficient of $\delta u$ is $\boxed{5e^t}$ for $t>0$. Since $u_0=1$, the nominal trajectory satisfies $\dot x_0=x_0$ with $x_0(0)=5$, so $x_0(t)=5e^t$. Linearizing $ux$ gives

$$
\delta\dot x=u_0\,\delta x+x_0(t)\,\delta u
=\delta x+5e^t\,\delta u.
$$

=== Q2-125 ===
QUESTION:
A normalized continuous-time plant satisfies $\dot x=-x+u$, $y=x+5u$ and instantaneous positive feedback $u=r+y/5$. At time zero $x(0)=0$ and $r(0)=1$. Does this interconnection admit a finite real pair of simultaneous values for $u(0),y(0)$? Answer true or false.

GRADED ANSWER:
False.

=== Q2-126 ===
QUESTION:
The causal zero-state output has Laplace transform $Y(s)=1/s+5/(s^2+25)$. A prediction gives 1 for the ordinary limit of $y(t)$ as $t$ tends to infinity. Is that prediction valid? Answer true or false.

GRADED ANSWER:
False.

=== Q2-127 ===
QUESTION:
In normalized time an unforced scalar system satisfies $\dot x=(-1+5\cos t)x$. Call it uniformly exponentially stable if some finite $M$ and $\alpha>0$ give $|x(t)|\leq M e^{-\alpha(t-t_0)}|x(t_0)|$ for every $t\geq t_0$. Is the zero solution uniformly exponentially stable? Answer true or false.

GRADED ANSWER:
True.

=== Q2-128 ===
QUESTION:
The normalized positive-feedback model $\dot x=x^2$ starts at integer $x(0)=m$ with $-2\leq m\leq 6$. For which $m$ does its forward trajectory stay finite throughout the closed interval $0\leq t\leq 1/5$, including its endpoint? Give the set of integers in increasing order.

GRADED ANSWER:
$\boxed{\{-2,-1,0,1,2,3,4\}}$

The solution $x(t)=\frac{m}{1-mt}$ stays finite for all $t\ge 0$ when $m\le 0$. For $m>0$, it blows up at $t=1/m$, so finiteness on the closed interval requires $1/m>1/5$, or $m<5$. Thus $m=5$ is excluded because it blows up exactly at the endpoint.

=== Q2-129 ===
QUESTION:
A stable low-pass cascade has $G(s)=(5/(s+5))^6$, with time in seconds. Continue its unwrapped phase continuously from zero degrees at zero frequency along positive angular frequencies. At 5 rad/s give the signed phase in degrees as one integer.

GRADED ANSWER:
-270

=== Q2-130 ===
QUESTION:
A normalized linear mechanical impedance has force-to-velocity ratio $Z(s)=1+k/(s+5)$. For sinusoidal velocity of unit peak amplitude the mean absorbed power is $\mathrm{Re}(Z(j\omega))/2$. Which integer gains in $-7\leq k\leq0$ give nonnegative mean power at every $\omega\geq0$, including zero under the stated formula? Give the integer set in increasing order.

GRADED ANSWER:
$\boxed{\{-5,-4,-3,-2,-1,0\}}$

For $k\le 0$, $\operatorname{Re} Z(j\omega)=1+\frac{5k}{25+\omega^2}$ is minimized at $\omega=0$. The minimum mean power is therefore $\frac12(1+k/5)$, which is nonnegative exactly when $k\ge -5$.

=== Q2-131 ===
QUESTION:
An unforced normalized two-state model obeys $\dot x_1=-5x_1+x_2$, $\dot x_2=-5x_2$. A second model obeys $\dot z_i=-5z_i$ for both states. Can an invertible constant linear change of state coordinates transform the first dynamics into the second? Answer true or false.

GRADED ANSWER:
False. The second system’s matrix is $-5I$, which is similar only to itself. The first system’s matrix has a nonzero off-diagonal entry.

=== Q2-132 ===
QUESTION:
A normalized sampled plant obeys $p[k+1]=p[k]+v[k]+u[k]$, $v[k+1]=v[k]$, with same-index sensor $y[k]=p[k]+2u[k]$. Commands are $u[0]=5$, $u[1]=0$ and measurements are $y[0]=11$, $y[1]=11$. Initialize a plant-copy observer at $k=0$ to reproduce both measurements exactly under these commands. Give its required initial velocity as one signed integer.

GRADED ANSWER:
+5

=== Q2-133 ===
QUESTION:
A sampled PI servo transfers from manual output 15 V to automatic mode. In normalized signal units the first automatic command before integration is $u=2(r/2-y)+I$, in volts. The reference and measurement are both 5. Choose the stored integral contribution so that the switch produces no command jump. Give $I$ in volts as one integer.

GRADED ANSWER:
20

=== Q2-134 ===
QUESTION:
A normalized controller applies $u=5(r-y_m)-K s y_m/(1+s/5)$ in the Laplace domain. During a sensor bench test both the true output and reference are held at zero and measurement noise is added to $y_m$. Choose $K>0$ so the limiting magnitude from noise to command at infinite frequency equals 15. Give $K$ as one integer.

GRADED ANSWER:
2

=== Q2-135 ===
QUESTION:
Discretize $G(s)=25/(s+5)^2$ by the bilinear substitution $s=5(z-1)/(z+1)$, with no further gain scaling. Write the reduced result as a ratio of polynomials in $z$ with monic denominator. Give only the exact numerator as a polynomial in $z$.

GRADED ANSWER:
$\frac14 z^2+\frac12 z+\frac14$

=== Q2-136 ===
QUESTION:
An ideal undamped stage satisfies $\ddot x+25x=u$ in normalized time and starts from rest at zero position. A zero-order hold applies $u=1$ continuously, with sampling period $2\pi/5$. The sampled positions all equal zero. Is the continuous position identically zero throughout the first hold interval? Answer true or false.

GRADED ANSWER:
False.

=== Q2-137 ===
QUESTION:
A displacement sensor with backlash has half-gap 5 mm. Its output stays fixed while the input is within 5 mm of the current output, then follows the moving input at exactly that separation. Input and output start at zero. The input moves continuously and monotonically to 15 mm, then reverses and moves monotonically to 9 mm. Give the final sensor output in mm as one integer.

GRADED ANSWER:
10

=== Q2-138 ===
QUESTION:
In normalized continuous time with zero initial conditions, a feedback test sets the plant input to $U(s)=R(s)-2Y(s)$, where $R$ is the reference and $Y$ is the physical output before the sensor gain. The exact measured reference-to-output transfer is $Y(s)/R(s)=8/(s+16)$. Give the plant transfer $Y(s)/U(s)$ as one reduced rational function of $s$.

GRADED ANSWER:
$$
\boxed{\frac{Y(s)}{U(s)}=\frac{8}{s}}
$$

=== Q2-139 ===
QUESTION:
A normalized feedback test displaces the plant state and setpoint together: the local measurement is $y=x^2+xr$, and the test injects a signed perturbation $h$ along $(x,r)=(6+h,-6-2h)$. Give the exact coefficient of the term linear in $h$ in the actuator law $u=-g y$ as an expression in $g$.

GRADED ANSWER:
The coefficient is $\boxed{6g}$. Along the perturbation, $x+r=-h$, so $u=-g\,x(x+r)=-g(6+h)(-h)=6gh+gh^2$.

=== Q2-140 ===
QUESTION:
In normalized units a flywheel has prescribed inertia $J(t)=6+t$ and angular momentum $J(t)v(t)$. Net torque equals its time derivative. A servo commands torque $u=-2(v-1)+1$, with no other torques. For two trajectories subjected to this same control law, their initial speed difference at $t=0$ is one. Give their exact signed speed difference at $t\geq0$ as a function of $t$, using the same trajectory order as initially.

GRADED ANSWER:
The signed speed difference is $\displaystyle \boxed{\Delta v(t)=\left(\frac{6}{6+t}\right)^3}$ for $t\ge 0$.

Subtracting the two torque equations in the initial trajectory order gives $\frac{d}{dt}[(6+t)\Delta v]=-2\Delta v$. By the product rule, $(6+t)\Delta v'=-3\Delta v$. Integrating with $\Delta v(0)=1$ gives the stated result, which remains positive.

=== Q2-141 ===
QUESTION:
At initial rest a normalized feedback experiment obeys $Y=(U+D)/(s+6)$ and $U=-2(Y+N)$. Here $D$ adds at the physical input and $N$ is an arbitrary unknown sensor disturbance. The logger provides $U$ and $M=Y+U/(s+1)$, not the controller's sensor reading. To recover $D$ exactly as $D=A(s)M+B(s)U$, give only the reduced rational coefficient $B(s)$.

GRADED ANSWER:
$-\dfrac{2s+7}{s+1}$

=== Q2-142 ===
QUESTION:
A normalized servo has $P(s)=1/s$, $C(s)=s/(s+6)$, $Y=PU$ and $U=C E-2Y$. Normally $E=R-3Y$. In a loop test the outer junction is opened, an independent $E$ is injected, and the inner loop stays closed. The analyzer reports the signed signal that would be subtracted, defined here as $-3Y/E$. Give that exact signed rational function of $s$.

GRADED ANSWER:
With the outer junction open, $E$ is independent. Substituting $U=sY$ into the inner-loop equation gives $(s+2)Y=C(s)E$. The analyzer therefore reports

$$
\boxed{-\frac{3Y}{E}=-\frac{3s}{(s+6)(s+2)}}.
$$

=== Q2-143 ===
QUESTION:
A position regulator has signed final value $-60$ mm. Its specified band is the closed interval whose endpoints are 90 and 105 percent of that signed final value, sorted after multiplication. At indices 0 through 5 respectively the recorded positions in mm are $-64,-63,-60,-54,-53,-61$. Give the integer set of indices whose samples lie inside the band; both endpoints count.

GRADED ANSWER:
The indices are $\boxed{\{1,2,3,5\}}$. The sorted band is $[-63,-54]$ mm, so the samples at indices 1 and 3 count as endpoints.

=== Q2-144 ===
QUESTION:
A normalized servo actuator reports $u=2(r-y)+6\,d(r/2-y)/dt$. At a switch the reference jumps from $-2$ to $2$. The plant position is continuous, but the measured $y$ also includes a sensor reset and jumps from $1$ to $4$. All ordinary signals are bounded on each side. Give the signed area of the impulse in $u$ at that switch as one integer.

GRADED ANSWER:
-6

=== Q2-145 ===
QUESTION:
A normalized position actuator has $\dot x=u$ and feedback $u=-(x+1)(x-2)(x-8)$. Before feedback starts a fixture sets the initialization $x(0^+)=2-x(0^-)$. Which integer pre-reset positions from $-2$ through 6, inclusive, lead to convergence to $-1$ under the post-reset dynamics? Give the integer set in increasing order.

GRADED ANSWER:
$\boxed{\{1,2,3,4,5,6\}}$

The basin of attraction of $-1$ is $x(0^+)<2$: the dynamics move right for $x<-1$ and left for $-1<x<2$, while $x=2$ is an equilibrium that trajectories cannot cross. The reset therefore requires $2-x(0^-)<2$, or $x(0^-)>0$.

=== Q2-146 ===
QUESTION:
A normalized unity negative feedback servo has $L(s)=(s+2)/(s+6)$. An external multiplier $K$ scales this entire loop. The finite dial $d$ sets $K=1/d$; integer settings $-4\leq d\leq4$ are allowed except zero. Exclude settings at which the characteristic polynomial loses degree. For which settings is the finite pole on the root locus strictly to the left of $s=-6$? Give the integer set in increasing order.

GRADED ANSWER:
The settings are $\boxed{\{-4,-3,-2\}}$.

With $K=1/d$, the unity negative feedback characteristic equation becomes $d(s+6)+(s+2)=0$. The polynomial loses degree at $d=-1$; otherwise its pole satisfies

$$
s+6=\frac{4}{d+1}.
$$

Thus $s<-6$ exactly when $d<-1$, giving the three settings above.

=== Q2-147 ===
QUESTION:
A normalized servo has $1+K L(s)=0$ with strictly negative real $K$ and $L(s)=(s+6)/[s(s+12)]$. At the candidate pole $s=-6+6j$ an adjustable series network supplies phase. Its magnitude can be chosen freely. Give the required added phase in degrees, with clockwise rotation positive and the representative in $(-180,180]$. Give one signed integer.

GRADED ANSWER:
-90

=== Q2-148 ===
QUESTION:
At a test frequency a feedback analyzer reports the reciprocal loop value as two minus 6 times the imaginary unit. Its phasors use the opposite time convention to the controller, so the controller's reciprocal loop value is the complex conjugate of the report. Unity negative feedback reaches its critical point when the actual loop equals minus one. A complex gain error multiplies the nominal loop by one plus that error. Give the signed imaginary part of the critical gain error in the controller convention as one integer.

GRADED ANSWER:
-6

=== Q2-149 ===
QUESTION:
In normalized time a unity negative feedback delay loop has $L(s)=(-6+2e^{-s}+2e^{-2s})/m$. For integers $1\leq m\leq 10$, identify all settings for which the Nyquist curve passes exactly through $-1$ at some angular frequency $0<\omega\leq\pi$. Use only those positive frequencies. Give the integer set in increasing order.

GRADED ANSWER:
The integer set is $\boxed{\{6,8\}}$.

For $L(j\omega)=-1$, its imaginary part must vanish, so

$$
\sin\omega+\sin 2\omega=\sin\omega(1+2\cos\omega)=0.
$$

On $0<\omega\le\pi$, the only solutions are $\omega=\pi$ and $\omega=2\pi/3$. The loop values are $L(j\pi)=-6/m$ and $L(j\,2\pi/3)=-8/m$, giving $m=6$ and $m=8$, respectively.

=== Q2-150 ===
QUESTION:
A closed-loop regulator in normalized state coordinates has a simple mode with right eigenvector $(2,0)^T$ and left eigenvector $(3,-36)$; the other mode is distinct. A reset changes the state from $(1,2)^T$ to $(5,1)^T$. Give the signed change in the modal coefficient multiplying the displayed right eigenvector, after minus before, as one integer for this instance.

GRADED ANSWER:
8

=== Q2-151 ===
QUESTION:
A sampled observer has normalized estimation error $e[k+1]=F e[k]$ and reported residual $r[k]=c e[k]$. The rows of $F$ are $(0,1,0),(0,0,6),(0,0,0)$ and $c=(0,1,-6)$. A logger stamps $r[k]$ with integer time $j=k+1$. For which stamps $1\leq j\leq5$ is the logged residual guaranteed zero for every initial error? Give the integer set in increasing order.

GRADED ANSWER:
$\{3,4,5\}$

=== Q2-152 ===
QUESTION:
A normalized plant follows $\dot x=-x+u$, $y=x+6u$, with known command $u=1$. Its observer obeys $\dot h=-h+u+2(y-h)$ and starts with $h(0)=x(0)$. True or false: because the autonomous error pole is minus three and the command is known, $h(t)-x(t)$ tends to zero. Answer true or false.

GRADED ANSWER:
False.

=== Q2-153 ===
QUESTION:
A normalized flywheel obeys $\dot v=u$ and starts at $v(0)=2$. Design a velocity regulator $u=-k v$ with integer $0\leq k\leq 6$. It must bring speed asymptotically to zero and satisfy the inclusive energy limit $\int_0^\infty u(t)^2\,dt\leq 10$. Give all admissible integer gains in increasing order.

GRADED ANSWER:
The admissible gains are $\boxed{1,\,2,\,3,\,4,\,5}$.

The speed $v(t)=2e^{-kt}$ tends to zero only for $k>0$. For those gains, the control energy is

$$
\int_0^\infty u(t)^2\,dt
=4k^2\int_0^\infty e^{-2kt}\,dt
=2k.
$$

Thus $2k\le 10$ requires $k\le 5$, with $k=5$ included because it meets the limit exactly.

=== Q2-154 ===
QUESTION:
At initial rest the normalized disturbance and command channels to a regulated output are $Y=e^{-3s}U/(s+1)+D/(s+1)$. A preview sensor gives $M=e^{6s}D$, where preview time is measured in seconds. Retain the stabilizing feedback path $U=-Y/2+F(s)M$. Derive the unique compensator that makes $Y/D$ identically zero. Give $F(s)$ as one exact expression.

GRADED ANSWER:
Substituting $U=-Y/2+F(s)e^{6s}D$ into the output equation gives

$$
\left(s+1+\tfrac12 e^{-3s}\right)Y
=\left(1+e^{3s}F(s)\right)D.
$$

Thus $Y/D$ is identically zero exactly when $1+e^{3s}F(s)\equiv 0$, which uniquely gives

$$
\boxed{F(s)=-e^{-3s}}.
$$

=== Q2-155 ===
QUESTION:
A plant with a pure transport delay is controlled with a proportional gain $K>0$ in unity negative feedback, so the loop transfer function is $L(s)=\dfrac{K e^{-0.5 s}}{s(s+1)}$ with time in seconds. The closed loop is stable for all sufficiently small $K>0$. Find the supremum of the gains $K$ for which the closed loop is stable. Give $K$ to 4 significant figures.

GRADED ANSWER:
The supremum is $\boxed{K=2.150}$ to four significant figures. The loop is not stable at the supremum itself.

The characteristic equation is $s(s+1)+Ke^{-s/2}=0$. Setting $s=i\omega$ with $\omega>0$ and equating real and imaginary parts gives

$$
K\cos(\omega/2)=\omega^2,\qquad K\sin(\omega/2)=\omega.
$$

Thus the crossing frequencies and gains satisfy

$$
\frac{\omega}{2}+\arctan\omega=\frac{\pi}{2}+2\pi n,\qquad
K=\omega\sqrt{1+\omega^2},\qquad n=0,1,\ldots
$$

Both the phase on the left and the gain increase with $\omega$, so the first crossing occurs at $n=0$. Numerically, $\omega\approx1.306542$, giving $K\approx2.14967$.

To rule out stability returning at a higher gain, differentiate $K=-e^{s/2}s(s+1)$ along a root branch:

$$
\frac{ds}{dK}=\frac{1}{K\left(\tfrac12+\tfrac1s+\tfrac1{s+1}\right)}.
$$

At $s=i\omega$, the parenthesized term has real part $\tfrac12+1/(1+\omega^2)>0$, so $\operatorname{Re}(ds/dK)>0$. Every crossing therefore moves roots into the right half-plane as $K$ increases. Since the loop starts stable and $s=0$ is not a root for $K>0$, the first crossing is the stability limit.

=== Q2-156 ===
QUESTION:
A continuous plant $P(s)=\dfrac{1}{s(s+1)}$ (time in seconds) is driven through a zero-order hold and its output is sampled every $T=0.5$ s. A discrete proportional controller $u[k]=K\,e[k]$ closes a unity negative feedback loop at the sampling instants. The sampled closed loop is stable for all sufficiently small $K>0$. Find the supremum of the gains $K>0$ for which it is stable. Give $K$ to 4 significant figures.

GRADED ANSWER:
The supremum is $\boxed{K=4.362}$ (4 significant figures). The stability bound is strict.

Let $a=e^{-T}$. The plant’s unit-step response is $t-1+e^{-t}$, so taking the first difference of its sampled step response gives the zero-order-hold transfer function

$$
G(z)=\frac{T}{z-1}-\frac{1-a}{z-a}
=\frac{b_0z+b_1}{(z-1)(z-a)},
\qquad b_0=T-1+a,\quad b_1=1-(1+T)a.
$$

The closed-loop characteristic polynomial is therefore

$$
p(z)=z^2+\bigl(Kb_0-1-a\bigr)z+(a+Kb_1).
$$

For a real monic quadratic, the Jury stability conditions are $p(1)>0$, $p(-1)>0$, and $p(0)<1$. Here $p(1)=KT(1-a)>0$ for every $K>0$. With $T=0.5$, the other two conditions give

$$
p(-1)>0 \iff K<\frac{2(1+a)}{b_0-b_1}\approx196.8,
\qquad
p(0)<1 \iff K<\frac{1-a}{b_1}
=\frac{1-e^{-0.5}}{1-1.5e^{-0.5}}\approx4.362.
$$

The smaller bound determines the supremum.

=== Q2-157 ===
QUESTION:
A plant $P(s)=\dfrac{s+2}{s(s-1)(s+6)}$ is controlled by a proportional gain $K>0$ in unity negative feedback (error $e=r-y$). Let $K^*$ be the gain such that the closed loop is asymptotically stable exactly when $K>K^*$. Report the ordered triple $(a,b,c)$ where $a=K^*$, $b>0$ is the frequency in rad/s of the closed-loop poles on the imaginary axis when $K=K^*$, and $c$ is the signed steady-state value of $e(t)$ for a unit ramp reference when $K=20$. Give exact values.

GRADED ANSWER:
$$
\boxed{(a,b,c)=\left(10,\;2,\;-\frac{3}{20}\right)}
$$

The closed-loop characteristic polynomial is

$$
D_K(s)=s(s-1)(s+6)+K(s+2)=s^3+5s^2+(K-6)s+2K.
$$

Its Routh first column is $1,\,5,\,(3K-30)/5,\,2K$. For $K>0$, all entries are positive exactly when $K>10$, so $K^*=10$. At the threshold, $D_{10}(s)=(s+5)(s^2+4)$, giving poles at $\pm 2i$ and frequency $2\ \mathrm{rad/s}$.

For a unit ramp, $E(s)=1/[s^2(1+20P(s))]$. Since $K=20$ gives a stable closed loop, the final-value theorem yields

$$
e(\infty)=\lim_{s\to0}sE(s)
=\lim_{s\to0}\frac{(s-1)(s+6)}{D_{20}(s)}
=\frac{-6}{40}=-\frac{3}{20}.
$$

=== Q2-158 ===
QUESTION:
A sampled plant has state update $x[k+1]=Ax[k]+Bu[k]$ with $A$ having rows $(1,2)$ and $(0,1/2)$ and $B=(0,1)^T$. Design state feedback $u[k]=-k_1x_1[k]-k_2x_2[k]$ that is deadbeat (both closed-loop eigenvalues at $z=0$). Report the ordered triple $(k_1,k_2,N)$, where $N$ is the smallest number of steps after which $x[N]=0$ for every initial state. Give exact values as an ordered triple.

GRADED ANSWER:
$\displaystyle \left(\frac12,\frac32,2\right)$

=== Q2-159 ===
QUESTION:
A plant $P(s)=\dfrac{1}{s(s+2)}$ is controlled by $C(s)=\dfrac{K(s+1)}{s+p}$ in unity negative feedback. Choose real $K$ and $p$ so that two of the three closed-loop poles are exactly $-2\pm 2j$. Report the ordered triple $(K,p,s_3)$ where $s_3$ is the remaining closed-loop pole. Give exact values.

GRADED ANSWER:
$$
\boxed{(K,p,s_3)=\left(\frac{16}{3},\,\frac{8}{3},\,-\frac{2}{3}\right)}
$$

The poles $-2\pm 2j$ give the factor $(s+2)^2+4=s^2+4s+8$. Writing $s_3=-a$, the closed-loop characteristic polynomial must satisfy

$$
s(s+2)(s+p)+K(s+1)=(s^2+4s+8)(s+a).
$$

Matching the $s^2$, $s$, and constant coefficients gives

$$
p+2=4+a,\qquad 2p+K=8+4a,\qquad K=8a.
$$

Substituting $p=2+a$ and $K=8a$ into the middle equation yields $6a=4$, so $a=2/3$.

=== Q2-160 ===
QUESTION:
A closed-loop system has characteristic polynomial $p(s)=s^6+4s^4+5s^3-6s^2+20s-24$. Counting multiplicity, report the ordered triple $(a,b,c)$ where $a$ is the number of roots with positive real part, $b$ the number on the imaginary axis, and $c$ the number with negative real part. Give three integers.

GRADED ANSWER:
$(3,\,2,\,1)$
