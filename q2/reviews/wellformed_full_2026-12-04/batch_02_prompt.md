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

=== Q2-041 ===
QUESTION:
An unforced unit mass obeys $\ddot x+5\dot x+7x=0$ in normalized units. Its mechanical energy satisfies $\dot E=-5\dot x^2$. Explain why examining instants with zero energy derivative alone is insufficient. For the derivative to remain zero for all future time, what must the initial displacement be? Justify using the equation of motion and end with its exact value.

GRADED ANSWER:
An instant with $\dot E=0$ tells us only that $\dot x=0$ at that instant. It may be a turning point: if $x\ne 0$, the equation of motion gives $\ddot x=-7x\ne 0$, so the mass starts moving again and $\dot E$ becomes negative.

For $\dot E$ to remain zero for all future time, $\dot x$ must remain zero, so $\ddot x$ must also remain zero. The equation of motion then reduces to $7x=0$. Thus, together with zero initial velocity, the required initial displacement is $\boxed{x(0)=0}$.

=== Q2-042 ===
QUESTION:
A real two-state unforced continuous-time linear system has simple eigenvalues plus and minus 5 times the imaginary unit, in inverse seconds. Is the origin Lyapunov stable, meaning sufficiently small initial states remain uniformly small for all future time? Answer true or false.

GRADED ANSWER:
True.

=== Q2-043 ===
QUESTION:
For a continuous-time closed-loop transfer with constant nonzero numerator the denominator is $s^3+2s^2+25s+50$, with time in seconds. Its Routh array has a zero row. Use the preceding row to find the sustained sinusoidal mode. Give the positive frequency in rad/s exactly.

GRADED ANSWER:
The row preceding the zero row is the $s^2$ row, $(2,50)$, so its auxiliary polynomial is $2s^2+50$. Setting it to zero gives $s=\pm 5i$, corresponding to a sustained sinusoidal mode with positive angular frequency $\boxed{5\ \mathrm{rad/s}}$.

=== Q2-044 ===
QUESTION:
A normalized unity negative feedback loop has $L(s)=K/[(s+7)((s+5)^2+1)]$. As positive gain increases from zero, does the pole initially at $-5+j$ move toward larger real part? Answer true or false.

GRADED ANSWER:
True.

=== Q2-045 ===
QUESTION:
For normalized unity negative feedback let $L(s)=K/[s(s+5)(s+10)]$. At positive gain $K_0=750$ there is a simple conjugate pair on the imaginary axis. Explain which way it crosses as gain increases: does the pair enter the right half-plane just above $K_0$? Justify with a local derivative or a stability test and end with true or false.

GRADED ANSWER:
The closed-loop characteristic equation is $s^3+15s^2+50s+K=0$. At $K=750$, it factors as $(s+15)(s^2+50)=0$, so the conjugate poles are $s=\pm i\sqrt{50}$.

Implicit differentiation gives $\frac{ds}{dK}=-1/(3s^2+30s+50)$. At either conjugate pole,

$$
\operatorname{Re}\frac{ds}{dK}
=\frac{100}{100^2+30^2\cdot 50}
=\frac{1}{550}>0.
$$

Thus both poles cross into the right half-plane as $K$ increases through $750$. **True.**

=== Q2-046 ===
QUESTION:
At 2 rad/s a stable real LTI device has an in-phase gain of 5 and a quadrature gain of minus 2, i.e. the imaginary part of its frequency response is $-2$ using a cosine reference. In steady state with dimensionless input $u(t)=3\cos(2t)$, give the exact real output in sine and cosine terms for time in seconds.

GRADED ANSWER:
The steady-state output is

$$
\boxed{y_{\mathrm{ss}}(t)=15\cos(2t)+6\sin(2t)},\qquad t\text{ in seconds}.
$$

With a cosine reference, $y_{\mathrm{ss}}(t)=\operatorname{Re}\{3(5-2i)e^{i2t}\}$, so the negative imaginary gain gives a positive sine coefficient.

=== Q2-047 ===
QUESTION:
A real stable causal device has positive DC gain, one pole at $-7$ and one real zero of unknown sign with absolute value 5 in inverse seconds. Only its magnitude at every angular frequency and its positive DC gain are measured. Can those data determine the sign of the zero? Justify by comparing the two candidate numerator magnitudes and end with true or false.

GRADED ANSWER:
Let $G_0>0$ be the measured DC gain. The two candidates are

$$
H_L(s)=\frac{7G_0}{5}\frac{5+s}{s+7},
\qquad
H_R(s)=\frac{7G_0}{5}\frac{5-s}{s+7},
$$

with zeros at $-5$ and $+5$, respectively. Both are stable and causal, and both have DC gain $G_0$.

At $s=j\omega$, the numerator factors have equal magnitudes:

$$
|5+j\omega|=|5-j\omega|=\sqrt{25+\omega^2}.
$$

Since the gain factor and denominator are also identical, the magnitude responses agree at every frequency. The claim that these data determine the zero’s sign is **false**.

=== Q2-048 ===
QUESTION:
A dimensionless state-space sensor has no feedthrough and reads $y=x_1+5x_2$. The new coordinates are $z_1=x_1+x_2$ and $z_2=x_1-x_2$. Give the exact expression for $y$ in terms of $z_1,z_2$.

GRADED ANSWER:
$$
\boxed{y=3z_1-2z_2}
$$

Adding and subtracting the coordinate equations gives $x_1=(z_1+z_2)/2$ and $x_2=(z_1-z_2)/2$. Substituting into $y=x_1+5x_2$ yields the result.

=== Q2-049 ===
QUESTION:
A dimensionless sampled system has zero initial state and updates $p[k+1]=p[k]+v[k]$, $v[k+1]=v[k]+u[k]$. Reach $p[3]=10$, $v[3]=0$ using three real commands. Minimize input energy $u[0]^2+u[1]^2+u[2]^2$. Give the exact optimal first command $u[0]$.

GRADED ANSWER:
The optimal first command is $\boxed{u[0]=5}$.

From the zero initial state, the terminal constraints are $2u[0]+u[1]=10$ and $u[0]+u[1]+u[2]=0$. Subtracting gives $u[0]-u[2]=10$, so

$$
u[0]^2+u[1]^2+u[2]^2\ge \tfrac12\bigl(u[0]-u[2]\bigr)^2=50.
$$

The feasible commands $(5,0,-5)$ attain this bound.

=== Q2-050 ===
QUESTION:
A continuous-time LTI plant has one unobservable mode, a simple pole at minus 5 per second. Every other mode is observable. With exact measurements and a known input, is the pair detectable, so an observer can asymptotically eliminate every initial estimation error? Answer true or false.

GRADED ANSWER:
True.

=== Q2-051 ===
QUESTION:
An unforced normalized system obeys $\dot x_1=x_2$, $\dot x_2=14x_1+5x_2$. For which positive slope $m$ is $x_2=m x_1$ an invariant line for all initial states on that line? Give the exact $m$.

GRADED ANSWER:
The positive slope is $\boxed{m=7}$. For the line to be invariant, $\dot x_2=m\dot x_1$ must hold at every point on it. Substituting $x_2=mx_1$ gives

$$
(14+5m)x_1=m^2x_1
$$

for all $x_1$. Thus $(m-7)(m+2)=0$, and only $m=7$ is positive.

=== Q2-052 ===
QUESTION:
A damped stage in SI units obeys $2\ddot x+3\dot x+5x=F+u$. A constant load $F=15$ N is applied from rest, and position feedback gives $u=-kx$ with $k\geq0$. Require final displacement at most 1 m, inclusive. Give the exact smallest admissible $k$ in N/m.

GRADED ANSWER:
The smallest admissible gain is $\boxed{k=10\ \mathrm{N/m}}$. With feedback, the stiffness is $5+k$, so the damped stage settles at $x_\infty=15/(5+k)$. Requiring $x_\infty\le 1$ gives $k\ge 10$, with equality yielding exactly $1\ \mathrm m$.

=== Q2-053 ===
QUESTION:
A PID loop uses a proportional path on error and an ideal differentiator of gain 5 on the negative measurement only. A reference step of amplitude 2 occurs while the measured position is continuous and has bounded derivative. Does the derivative path produce an impulse at the step instant? Answer true or false.

GRADED ANSWER:
False.

=== Q2-054 ===
QUESTION:
A normalized unity negative feedback servo has zero initial conditions. Near $s=0$ its loop gain is a finite positive constant times $s^{-m}$ to leading order, where $m$ is the nonnegative number of uncancelled integrators. Other dynamics may be designed to ensure strict closed-loop stability. To make tracking error tend to zero for $r(t)=5t^2$ applied from time zero, choose the smallest feasible $m$. Give one integer.

GRADED ANSWER:
3

=== Q2-055 ===
QUESTION:
A cosine at 15 Hz is sampled at a uniform rate of 20 samples/s starting at time zero, with zero phase. Give the frequency in Hz of the identical sampled cosine in the closed baseband from zero to 10 Hz as one integer.

GRADED ANSWER:
5

=== Q2-056 ===
QUESTION:
A normalized tank level satisfies $\dot x=-5x+u$ with time in seconds. The command is held constant over each sampling interval of length $T>0$ seconds. For arbitrary initial level write the exact coefficient multiplying the current command in the one-step update as a function of $T$. Give a single expression; exponentials allowed.

GRADED ANSWER:
$\displaystyle \frac{1-e^{-5T}}{5}$

=== Q2-057 ===
QUESTION:
A sampled servo uses a causal moving average of consecutive samples with equal weights summing to one. Reject two additive sinusoidal sensor disturbances, of periods 5 and 6 samples, exactly for every phase. Give the smallest positive integer window length in samples.

GRADED ANSWER:
**30 samples.** For a sinusoid of period $P$, the moving average rejects it for every phase exactly when its window spans a whole number of cycles. Thus the window length must be divisible by both 5 and 6, and their least common multiple is 30.

=== Q2-058 ===
QUESTION:
With unity negative feedback around $G(s,a)=a/(s+a)$, let $T$ be the reference-to-output transfer. The scalar $a>0$ varies in both occurrences. Evaluate the normalized parameter sensitivity $(a/T)\partial T/\partial a$ at $a=5$. Give an exact rational function of $s$.

GRADED ANSWER:
Unity negative feedback gives $T=\frac{G}{1+G}=\frac{a}{s+2a}$. Differentiating both the numerator and denominator with respect to $a$ gives

$$
\frac{\partial T}{\partial a}=\frac{(s+2a)-2a}{(s+2a)^2}=\frac{s}{(s+2a)^2}.
$$

Since $a/T=s+2a$, the normalized sensitivity at $a=5$ is

$$
\left.\frac{a}{T}\frac{\partial T}{\partial a}\right|_{a=5}
=\boxed{\frac{s}{s+10}}.
$$

=== Q2-059 ===
QUESTION:
A position servo commands a valve with upper limit 5 V. Its unsaturated command is 6 V and instantaneous error is negative. Under conditional integration the integrator freezes only when the proposed integral increment drives the command farther beyond the active limit. Integral gain is positive and the proposed increment has the sign of the error. Is the integrator enabled at this instant? Answer true or false.

GRADED ANSWER:
True.

=== Q2-060 ===
QUESTION:
A normalized relay actuator has dead zone $d=5$ and describing function $N(A)=4\sqrt{1-(d/A)^2}/(\pi A)$ for sinusoid amplitude $A>d$. At the only eligible phase crossing the plant gain is $-k$, $k>0$. Under harmonic balance the amplitude equation is $kN(A)=1$. Give the exact least admissible $k$, allowing $\pi$ and including tangency.

GRADED ANSWER:
The least admissible gain is $\boxed{k_{\min}=\frac{5\pi}{2}}$, attained at tangency when $A=5\sqrt{2}$.

To see this, set $x=5/A\in(0,1)$. Then

$$
N(A)=\frac{4}{5\pi}x\sqrt{1-x^2}\le \frac{2}{5\pi},
$$

since $2x\sqrt{1-x^2}\le x^2+(1-x^2)=1$, with equality at $x=1/\sqrt{2}$. Thus $k=1/N(A)$ is minimized at that amplitude.

=== Q2-061 ===
QUESTION:
At one specified frequency the nominal open-loop Nyquist point is $-1+15j$. Additive uncertainty permits every complex perturbation in the closed disk of radius $r\geq0$ centered at zero. Justify whether every allowed perturbed point stays at least 5 units from the critical point $-1$ by finding the limiting perturbation direction. End with the largest admissible $r$ as one integer.

GRADED ANSWER:
The limiting perturbation direction is straight down ($-j$), from the nominal point toward $-1$. For any allowed perturbation $\delta$, the distance to $-1$ is $|15j+\delta|$. By the reverse triangle inequality, this is at least $\max(15-r,0)$, and the downward perturbation $\delta=-j\min(r,15)$ attains that bound.

Thus every allowed point stays at least 5 units away exactly when $r\le 10$, with equality permitted.

10

=== Q2-062 ===
QUESTION:
In normalized units a unity negative feedback system has open-loop transfer $L(s)=10(s+z)/[s(s+10)]$. The loop gain is fixed at exactly 10. Choose the positive zero parameter $z$ so that $s=-5$ is a pole of the closed-loop reference-to-output transfer $L(s)/(1+L(s))$. Give the exact value of $z$.

GRADED ANSWER:
$\boxed{z=\tfrac{15}{2}}$. The closed-loop denominator is

$$
s(s+10)+10(s+z)=s^2+20s+10z.
$$

Setting $s=-5$ gives $25-100+10z=0$, so $z=15/2$. The numerator at $s=-5$ is $10(-5+15/2)=25\ne 0$, so the pole is not canceled.

=== Q2-063 ===
QUESTION:
A causal sampled servo at initial rest has one-sided z-transform $Y(z)/U(z)=(2z-1)/(z-1/6)$ for dimensionless input and output. A unit step is applied at sample $k=0$ and held thereafter. Does the first output sample $y[0]$ strictly exceed the limiting output as $k$ tends to infinity? Answer true or false.

GRADED ANSWER:
True.

=== Q2-064 ===
QUESTION:
A normalized motor speed servo has negligible inductance. With speed $v$, current $i$ and command $r$, the balances are $2i+6v=r-v$ and $\dot v=i-2v$. Give the exact expression for $\dot v$ in terms of $r$ and $v$ only.

GRADED ANSWER:
From $2i+6v=r-v$, we get $i=(r-7v)/2$. Substituting into the speed balance gives

$$
\dot v=\frac{r-7v}{2}-2v=\boxed{\frac{r-11v}{2}}.
$$

=== Q2-065 ===
QUESTION:
A normalized angle servo obeys $\ddot q+2\dot q+6\sin q=u$ with torque limits $-2\leq u\leq2$, inclusive. At a constant commanded angle, zero tracking error requires a static equilibrium. Which integers $m=6\sin q$ permit such an equilibrium? Give the complete integer set in increasing order.

GRADED ANSWER:
$\boxed{\{-2,-1,0,1,2\}}$. At equilibrium, $\dot q=\ddot q=0$, so $u=6\sin q=m$. The inclusive torque limits require $-2\le m\le 2$, and each listed integer is attainable because $m/6\in[-1,1]$.

=== Q2-066 ===
QUESTION:
A reverse-acting valve lowers pressure when its command increases. At fixed reference, its controller increases the valve command when measured pressure rises. The positive pressure sensor gain is 6. True or false: this controller action opposes a small upward pressure perturbation because the valve drives pressure downward. Answer true or false.

GRADED ANSWER:
True.

=== Q2-067 ===
QUESTION:
A normalized cart obeys $6\ddot x=u+d$, where $d$ is an arbitrary smooth disturbance. An ideal acceleration feedback path sets $u=(6-2)\ddot x-x$. True or false: with this path connected, arbitrary initial position and velocity still define a unique second-order trajectory for every such disturbance. Answer true or false.

GRADED ANSWER:
True.

=== Q2-068 ===
QUESTION:
A unity negative feedback servo has a strictly proper coprime open-loop transfer with 6 finite zeros counting multiplicity. The reference enters only at the error summing junction. Give the number of finite zeros of the reference-to-output transfer, counting multiplicity, as one integer.

GRADED ANSWER:
6

=== Q2-069 ===
QUESTION:
At initial rest a normalized servo has $P(s)=1/(s+6)$, $C(s)=2/s$, $U=C(R-Y)$ and $Y=PU$. Give the exact reference-to-actuator transfer $U(s)/R(s)$ as a single rational function.

GRADED ANSWER:
$$
\boxed{\frac{U(s)}{R(s)}=\frac{2s+12}{s^2+6s+2}}
$$

=== Q2-070 ===
QUESTION:
The normalized reference-to-output transfer of a servo with a parallel reference path is $T(s)=1/(s+2)+k/(s+6)$. For which integer $k$ between $-2$ and $2$ inclusive is the mode $e^{-6t}$ absent from the zero-state unit-step output? Give the complete integer set.

GRADED ANSWER:
For a unit step, $Y(s)=T(s)/s$, so

$$
y(t)=\frac{1-e^{-2t}}{2}+\frac{k}{6}\bigl(1-e^{-6t}\bigr).
$$

The coefficient of $e^{-6t}$ is $-k/6$, which vanishes only when $k=0$. Thus the complete integer set is $\boxed{\{0\}}$.

=== Q2-071 ===
QUESTION:
At initial rest a stable inner servo has command-to-position transfer $T(s)=6/(s+6)$. Design a stable proper series command compensator $F(s)$ so that $T(s)F(s)=1/(s+1)$ identically. Give the reduced rational function $F(s)$.

GRADED ANSWER:
$$
\boxed{F(s)=\frac{1/(s+1)}{T(s)}=\frac{s+6}{6(s+1)}.}
$$

It is stable because its only pole is at $s=-1$, and proper because its numerator and denominator have equal degree.

=== Q2-072 ===
QUESTION:
A positioning loop includes a pure transport delay of 6 seconds on its command link. True or false: a finite-dimensional continuous-time LTI state-space block can realize that link exactly for all inputs because a sufficiently long finite chain of first-order lags is itself an exact delay. Answer true or false.

GRADED ANSWER:
False.

=== Q2-073 ===
QUESTION:
A stable unity-gain first-order position servo starts at rest and has closed-loop time constant 6 seconds. Its rise time for a positive reference step is measured from 10 to 90 percent of the final displacement. Give the exact rise time in seconds, allowing natural logarithms.

GRADED ANSWER:
The exact rise time is $\boxed{6\ln 9\ \text{seconds}}$.

For a first-order step response, the fraction of displacement remaining is $e^{-t/6}$. Between 10% and 90% completion, that fraction falls from $0.9$ to $0.1$, so $e^{-t_r/6}=0.1/0.9=1/9$. Taking natural logarithms gives the result.

=== Q2-074 ===
QUESTION:
A normalized closed-loop tracking error starts with zero initial error and obeys $\dot e+6e=e^{-6t}$ for $t\geq0$, where the right side is an injected load waveform. Give the exact expression for $e(t)$ in normalized time.

GRADED ANSWER:
$$
\boxed{e(t)=t e^{-6t},\qquad t\ge 0.}
$$

Multiplying the equation by $e^{6t}$ gives $\frac{d}{dt}(e^{6t}e(t))=1$. Integrating from $0$ to $t$ and using $e(0)=0$ yields $e^{6t}e(t)=t$.

=== Q2-075 ===
QUESTION:
A normalized position servo commands velocity directly, $\dot x=u$, with $|u|\leq2$. It starts at $x(0)=0$. For which integer deadlines $T$ from zero through 8, inclusive, can it reach $x=12$ by time $T$ using a piecewise constant command? Give the complete integer set in increasing order.

GRADED ANSWER:
$\boxed{\{6,7,8\}}$. The speed bound limits displacement by time $T$ to $2T$, so reaching $x=12$ requires $T\ge 6$. Setting $u=2$ for six time units reaches the target, and setting $u=0$ afterward holds it there.

=== Q2-076 ===
QUESTION:
A normalized flywheel speed servo follows $\dot v=u$. A controller applies $u=6(1-v)$ from rest until $t=1$, after which its commanded torque is zero forever. True or false: the speed still converges to the original unit reference as $t$ tends to infinity. Answer true or false.

GRADED ANSWER:
False.

=== Q2-077 ===
QUESTION:
A stable linear position servo starts from rest and has nonzero positive final gain. Its step response has a finite peak above its final value. True or false: multiplying a positive reference step by 6 preserves percent overshoot because both peak excess and final change scale by the same factor. Answer true or false.

GRADED ANSWER:
True.

=== Q2-078 ===
QUESTION:
The poles of a continuous-time closed-loop system are a real pole at minus 8 and a conjugate pair with real part minus 6 and imaginary parts plus and minus two, all in inverse seconds. Define the decay margin as minus the spectral abscissa. Give the decay margin in inverse seconds as one integer.

GRADED ANSWER:
6

=== Q2-079 ===
QUESTION:
An unforced normalized mass obeys $\ddot x=u$ and the servo applies $u=-6x-2\dot x$. Write $v=\dot x$ and use $V=(v^2+6x^2)/2$. Give the exact expression for $\dot V$ in terms of $x,v$.

GRADED ANSWER:
$$
\dot V=v\dot v+6x\dot x=v(-6x-2v)+6xv=\boxed{-2v^2}.
$$

=== Q2-080 ===
QUESTION:
A normalized positioning actuator obeys $\dot x=u$ and nonlinear feedback applies $u=-6x^3$. True or false: the Jacobian at the origin satisfies the sufficient test for local exponential stability that every eigenvalue have strictly negative real part. Answer true or false.

GRADED ANSWER:
False.
