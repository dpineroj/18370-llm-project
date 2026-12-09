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

=== Q2-161 ===
QUESTION:
With zero initial conditions, the output of a feedback system has Laplace transform $Y(s)=\dfrac{s+3}{(s+1)^2(s^2+2s+5)}$, with time in seconds. Find $y(2)$, the output at $t=2$ s. Give it to 4 significant figures.

GRADED ANSWER:
$$
\boxed{y(2)=0.2169}\qquad\text{(4 significant figures)}
$$

Let $u=s+1$, so $s^2+2s+5=u^2+4$. Partial fractions give

$$
Y(s)=\frac{u+2}{u^2(u^2+4)}
=\frac14\left(\frac1u-\frac{u}{u^2+4}\right)
+\frac12\left(\frac1{u^2}-\frac1{u^2+4}\right).
$$

Taking the inverse Laplace transform, the shift $u=s+1$ gives

$$
y(t)=\frac{e^{-t}}4\bigl(1-\cos(2t)+2t-\sin(2t)\bigr).
$$

Thus $y(2)=\tfrac{e^{-2}}4(5-\cos 4-\sin 4)$, which rounds to the value above.

=== Q2-162 ===
QUESTION:
A servo has closed-loop transfer function $T(s)=\dfrac{26}{(s+2)(s^2+2s+13)}$ with time in seconds, zero initial conditions and a unit step reference. Define the 2% settling time as the smallest $t_s$ such that $|y(t)-y_\infty|\leq 0.02\,|y_\infty|$ for all $t\geq t_s$, where $y_\infty$ is the final value. Compute this exact definition (not an envelope approximation). Give $t_s$ in seconds to 3 significant figures.

GRADED ANSWER:
The 2% settling time is $\boxed{t_s=3.25\ \mathrm{s}}$ to 3 significant figures.

The final value is $y_\infty=T(0)=1$. For the unit step, the error $e(t)=1-y(t)$ has transform

$$
E(s)=\frac{1-T(s)}{s}
=\frac{1}{s+2}+\frac{2}{(s+1)^2+12},
$$

so

$$
e(t)=e^{-2t}+\frac{e^{-t}}{\sqrt3}\sin(2\sqrt3\,t).
$$

Solving $e(t)=-0.02$ numerically on $[3.25,3.50]$ gives $t\approx 3.253\ \mathrm{s}$.

This is the **last** band crossing: on that interval, $\sin(2\sqrt3\,t)<0$ and $\cos(2\sqrt3\,t)>e^{-t}$, so $e'(t)>0$. For all $t\ge 3.50$, the decreasing bound

$$
|e(t)|\le e^{-2t}+\frac{e^{-t}}{\sqrt3}
\le e^{-7}+\frac{e^{-3.5}}{\sqrt3}<0.02
$$

rules out any later exit.

=== Q2-163 ===
QUESTION:
A small satellite carries a reaction wheel of inertia $2\times10^{-3}$ kg m$^2$ and a star tracker accurate to $5$ arcseconds that updates at $10$ Hz; the attitude controller itself was designed separately and is not part of this question. In normalized units one attitude axis is modeled as $\dot x=Ax+Bu$, $y=Cx$ with $A$ having rows $(0,1)$ and $(0,0)$, $B=(0,1)^T$ and $C=(1,0)$. A full-order observer $\dot{\hat x}=A\hat x+Bu+L(y-C\hat x)$ with $L=(l_1,l_2)^T$ must place both estimation-error eigenvalues at $-4$ and $-5$. Report the ordered pair $(l_1,l_2)$. Give exact values.

GRADED ANSWER:
$\boxed{(l_1,l_2)=(9,20)}$. The estimation-error matrix $A-LC$ has characteristic polynomial $s^2+l_1s+l_2$. Matching it to $(s+4)(s+5)=s^2+9s+20$ gives the stated gains.

=== Q2-164 ===
QUESTION:
A quadcopter weighs $1.2$ kg, has four rotors, and runs on a $14.8$ V battery; its design brief asked for an overshoot below $10\%$, and an extra filter pole at $s=-20$ was considered during design but was not installed. After tuning, the altitude loop from commanded to actual altitude has closed-loop transfer function exactly $T(s)=\dfrac{13}{s^2+4s+13}$, with time in seconds and zero initial conditions. For a unit step command, compute the percent overshoot, defined as $100\,(y_{\max}-y_\infty)/y_\infty$. Give it to 4 significant figures.

GRADED ANSWER:
The percent overshoot is $\boxed{12.31\%}$ (4 significant figures), which exceeds the $10\%$ design target.

The denominator is $(s+2)^2+3^2$, so the decay rate is $2\,\mathrm{s}^{-1}$ and the damped angular frequency is $3\,\mathrm{rad/s}$. For this underdamped second-order step response, the first peak occurs at $t_p=\pi/3$ seconds, giving a percent overshoot of $100e^{-2t_p}=100e^{-2\pi/3}$.

=== Q2-165 ===
QUESTION:
A packaging conveyor uses a belt of mass $40$ kg on rollers of radius $5$ cm; an earlier PI tuning gave $12\%$ overshoot and was replaced, and the position sensor has a bandwidth of $200$ Hz, far above the loop bandwidth. In normalized units the belt position obeys $Y(s)=\dfrac{4}{s(s+5)}\,(U(s)+D(s))$, where $D$ is a load at the plant input, and the current controller is the pure gain $U=10\,E$ with unity negative feedback, $E=R-Y$. Starting at time zero the reference is the ramp $r(t)=3t$ and a constant load $d(t)=0.5$ acts from the same instant. Find the steady-state value of $e(t)$, signed, to 3 significant figures.

GRADED ANSWER:
The signed steady-state error is $\boxed{+0.325}$.

Let $G(s)=4/[s(s+5)]$. Substituting $Y=G(10E+D)$ into $E=R-Y$ gives

$$
E(s)=\frac{s(s+5)R(s)-4D(s)}{s^2+5s+40}.
$$

The closed-loop poles have negative real parts, so with $R(s)=3/s^2$ and $D(s)=0.5/s$, the final-value theorem gives

$$
e_{\mathrm{ss}}=\lim_{s\to0}sE(s)
=\lim_{s\to0}\frac{3(s+5)-2}{s^2+5s+40}
=\frac{13}{40}=+0.325.
$$

The positive load adds to the plant input, reducing the error needed to sustain the ramp.

=== Q2-166 ===
QUESTION:
A municipal water tank is monitored by a level sensor with $1$ mm resolution that reports every $2$ s, its inlet valve has a $2$ s stroke time, and the site logs show the pump was replaced last year. In dimensionless units (level and time both normalized, with all tank constants absorbed so the equation already includes them) the level obeys $\dot h=-2\sqrt{h}+u$ with $h>0$. The tank is to be held at the equilibrium level $h=4$. Report the ordered pair $(a,b)$ where $a$ is the constant inflow $u$ that holds this equilibrium and $b$ is the pole of the linearized model $\delta\dot h=b\,\delta h+\delta u$ about it. Give exact values.

GRADED ANSWER:
$\boxed{(a,b)=\left(4,-\tfrac12\right)}$.

At equilibrium, $0=-2\sqrt{4}+a$, so $a=4$. The linearized pole is the derivative of $-2\sqrt h$ with respect to $h$, evaluated at $h=4$: $b=-1/\sqrt{4}=-\tfrac12$.

=== Q2-167 ===
QUESTION:
A pump-speed loop was first designed with a lead compensator that gave $45^\circ$ phase margin at $3$ rad/s; that compensator was removed, and the plant's actuator also has a speed rate limit of $50$ rpm per second that is never reached in small-signal operation. With only a positive gain $K$ in unity negative feedback, the root locus is that of $1+K\,L(s)=0$ with $L(s)=\dfrac{1}{s(s+3)(s+6)}$. As $K$ increases from zero, two branches cross into the right half-plane. Report the ordered pair $(a,b)$ with $a$ the gain at which they cross the imaginary axis and $b>0$ the crossing frequency in rad/s. Give exact values.

GRADED ANSWER:
$$
\boxed{(a,b)=(162,\;3\sqrt{2})}
$$

The gain-only characteristic equation is $s(s+3)(s+6)+K=0$. At a crossing, $s=j b$ with $b>0$. Separating real and imaginary parts gives

$$
K-9b^2=0,\qquad b(18-b^2)=0.
$$

Thus the crossing frequency is $b=3\sqrt{2}\,\mathrm{rad/s}$, and the gain is $a=9b^2=162$.

=== Q2-168 ===
QUESTION:
A unity negative feedback loop has loop transfer function $L(s)=\dfrac{4}{s(s+2)}$. The sensitivity function is $S(s)=1/(1+L(s))$. Find the peak sensitivity $M_s=\max_{\omega\geq 0}|S(j\omega)|$. Give $M_s$ to 4 significant figures.

GRADED ANSWER:
The peak sensitivity is $\boxed{M_s=1.468}$ to four significant figures.

Since $S(s)=\dfrac{s(s+2)}{s^2+2s+4}$, setting $x=\omega^2$ gives

$$
|S(j\omega)|^2=\frac{x^2+4x}{(4-x)^2+4x}
=\frac{x^2+4x}{x^2-4x+16}.
$$

Its derivative with respect to $x$ is

$$
\frac{-8(x^2-4x-8)}{(x^2-4x+16)^2}.
$$

For $x\ge 0$, the derivative changes from positive to negative at $x=2+2\sqrt3$, so this is the global maximum. Substituting and taking the square root yields $M_s=\sqrt{1+2\sqrt3/3}\approx 1.468$.

=== Q2-169 ===
QUESTION:
A servo has closed-loop transfer function $T(s)=\dfrac{16}{s^2+4\sqrt{2}\,s+16}$, time in seconds. Define the bandwidth as the lowest frequency $\omega_B>0$ at which $|T(j\omega_B)|=|T(0)|/\sqrt{2}$. Give the exact bandwidth in rad/s.

GRADED ANSWER:
The exact bandwidth is $\boxed{\omega_B=4\ \mathrm{rad/s}}$.

Since $T(0)=1$, the bandwidth condition is $|T(j\omega_B)|^2=1/2$. Substituting $s=j\omega$ gives

$$
|T(j\omega)|^2
=\frac{256}{(16-\omega^2)^2+32\omega^2}
=\frac{256}{256+\omega^4}.
$$

Setting this equal to $1/2$ yields $\omega_B^4=256$, whose unique positive root is $4$.

=== Q2-170 ===
QUESTION:
A unity negative feedback loop has $L(s)=\dfrac{10}{s+1}$, time in seconds. An output disturbance at $1$ rad/s is attenuated by the factor $|S(j1)|$, where $S=1/(1+L)$. Give $|S(j1)|$ exactly.

GRADED ANSWER:
Since $S(s)=\dfrac{s+1}{s+11}$, the exact attenuation factor is

$$
|S(j1)|=\frac{|1+j|}{|11+j|}
=\frac{\sqrt{2}}{\sqrt{122}}
=\boxed{\frac{1}{\sqrt{61}}}.
$$

=== Q2-171 ===
QUESTION:
A stable plant $G(s)=\dfrac{2}{s+1}$ is connected in feedback with an unknown stable linear block $\Delta$. By the small-gain theorem, the loop is stable for every such $\Delta$ whose H-infinity norm (peak gain over frequency) is strictly less than a bound $\gamma$. Give the largest bound $\gamma$ that this small-gain argument guarantees, exactly.

GRADED ANSWER:
The largest bound is $\boxed{\gamma=\tfrac12}$. The plant gain $\lvert G(j\omega)\rvert=2/\sqrt{1+\omega^2}$ peaks at $2$ when $\omega=0$. Thus the small-gain condition $\|G\|_\infty\|\Delta\|_\infty<1$ reduces to $\|\Delta\|_\infty<\tfrac12$.

=== Q2-172 ===
QUESTION:
A DC motor obeys $J\dot\omega=K i-b\omega$ and $L\dot i=V-Ri-K\omega$ with $J=0.01$, $b=0.1$, $K=0.01$, $R=1$ and $L=0.5$ in SI units. For a constant voltage $V$, the speed settles to $\omega_\infty=G_0 V$. Give the exact steady-state gain $G_0$ in rad/s per volt.

GRADED ANSWER:
$$
\boxed{G_0=\frac{K}{Rb+K^2}=\frac{0.01}{0.1+0.01^2}=\frac{100}{1001}\ \frac{\mathrm{rad/s}}{\mathrm V}}
$$

At steady state, both derivatives vanish, so $i=b\omega_\infty/K$. Substituting into $V=Ri+K\omega_\infty$ gives $V=(Rb/K+K)\omega_\infty$.

=== Q2-173 ===
QUESTION:
An input voltage $u$ drives a resistor $R$ into node 1, which has capacitor $C$ to ground; node 1 connects through a second resistor $R$ to node 2, which has a second capacitor $C$ to ground, and the output is the node 2 voltage with no load. In normalized units $R=C=1$. Give the exact slower (closer to zero) pole of the transfer function from $u$ to the output.

GRADED ANSWER:
The slower pole is $\boxed{s=\frac{-3+\sqrt5}{2}}$.

With $R=C=1$, the node equations are $(s+2)V_1-V_2=U$ and $V_1=(s+1)V_2$. Substitution gives

$$
\frac{V_2}{U}=\frac{1}{(s+2)(s+1)-1}=\frac{1}{s^2+3s+1}.
$$

The denominator roots are $(-3\pm\sqrt5)/2$, and the plus sign gives the root closer to zero.

=== Q2-174 ===
QUESTION:
A $2$ kg cart moving on a level track is pushed by a constant force of $3$ N and resisted by viscous friction $0.5\,v$ N, where $v$ is its velocity in m/s. Starting from rest, report the ordered pair $(a,b)$ where $a$ is the terminal velocity in m/s and $b$ is the time constant of the velocity response in seconds. Give exact values.

GRADED ANSWER:
$\boxed{(a,b)=(6,4)}$.

At terminal velocity, the forces balance: $3=0.5a$, so $a=6\,\mathrm{m/s}$. The time constant is the mass divided by the viscous friction coefficient: $b=2/0.5=4\,\mathrm{s}$.

=== Q2-175 ===
QUESTION:
A system with zero initial conditions has $G(s)=\dfrac{2-s}{(s+1)(s+3)}$. For a unit step input, give the exact initial slope $\dot y(0^+)$ of the output.

GRADED ANSWER:
$\boxed{\dot y(0^+)=-1}$. For a unit step, $Y(s)=G(s)/s$. Since $G(s)$ is strictly proper, $y(0^+)=\lim_{s\to\infty}sY(s)=0$. Applying the initial value theorem to $\dot y$ gives

$$
\dot y(0^+)=\lim_{s\to\infty}s^2Y(s)
=\lim_{s\to\infty}\frac{s(2-s)}{(s+1)(s+3)}=-1.
$$

=== Q2-176 ===
QUESTION:
A system with zero initial conditions has impulse response $h(t)=3e^{-2t}-e^{-5t}$ for $t\geq 0$. Its transfer function has exactly one finite zero. Give that zero exactly.

GRADED ANSWER:
Taking the Laplace transform gives

$$
H(s)=\frac{3}{s+2}-\frac{1}{s+5}
=\frac{2s+13}{(s+2)(s+5)}.
$$

Setting the numerator to zero gives the finite zero $\boxed{s=-\tfrac{13}{2}}$.

=== Q2-177 ===
QUESTION:
For the positive gain root locus of $1+K\,\dfrac{s+3}{s(s+1)(s+5)}=0$, consider the parts of the real axis that belong to the locus between finite poles and zeros (exclude any segment extending to minus infinity). Give their total length exactly.

GRADED ANSWER:
The total length is $\boxed{3}$. For positive gain, a real-axis point lies on the root locus when an odd number of real poles and zeros lie to its right. This holds on $(-5,-3)$, with three to the right, and on $(-1,0)$, with one. Their lengths are $2$ and $1$, respectively.

=== Q2-178 ===
QUESTION:
The plant $G(s)=\dfrac{3}{s+2}$ is discretized with a zero-order hold and sampling period $T=0.1$ s to obtain $G_d(z)$. Give the exact DC gain $G_d(1)$.

GRADED ANSWER:
$\boxed{G_d(1)=\tfrac{3}{2}}$. A zero-order hold preserves the steady-state response to a constant input, so the discrete DC gain equals $G(0)=\tfrac{3}{2}$.

=== Q2-179 ===
QUESTION:
A discrete-time plant $G(z)=\dfrac{1}{z-0.9}$ is controlled by the gain $K=0.25$ in unity negative feedback. For a unit step reference, give the exact final value of the output.

GRADED ANSWER:
The exact final value is $\boxed{\tfrac57}$. The closed-loop transfer function is $T(z)=\frac{KG(z)}{1+KG(z)}=\frac{0.25}{z-0.65}$. Its pole at $0.65$ is inside the unit circle, so the unit-step response converges to $T(1)=\frac{0.25}{1-0.65}=\frac57$.

=== Q2-180 ===
QUESTION:
A discrete-time closed loop has a complex pole pair $0.8\,e^{\pm j\pi/4}$. Its free response is a decaying sinusoid. Give the oscillation period measured in samples, exactly.

GRADED ANSWER:
The oscillation period is **8 samples**: the phase advances by $\pi/4$ radians per sample, so a full cycle takes $2\pi/(\pi/4)=8$ samples. The factor $0.8$ affects only the decay.

=== Q2-181 ===
QUESTION:
A system has $G(s)=\dfrac{1}{(s+1)(s+3)}$ with time in seconds and zero initial conditions. Its impulse response rises from zero, peaks once and decays. Give the exact time of the peak in seconds.

GRADED ANSWER:
The peak occurs at $\boxed{t=\frac{\ln 3}{2}\ \text{seconds}}$.

Taking the inverse Laplace transform gives the impulse response $g(t)=\tfrac12(e^{-t}-e^{-3t})$ for $t\ge 0$. Its derivative is $g'(t)=\tfrac12 e^{-3t}(3-e^{2t})$, which changes from positive to negative when $e^{2t}=3$.

=== Q2-182 ===
QUESTION:
A plant $P(s)=\dfrac{1}{s+1}$ is controlled by the gain $C=4$ in unity negative feedback. The reference is zero and a step output disturbance of size $2$ is added to the plant output, so the measured output is $y=Pu+d$. Give the exact steady-state value of $y$.

GRADED ANSWER:
$\boxed{y_{\mathrm{ss}}=\tfrac{2}{5}}$. The closed loop is stable (its pole is $-5$), and $P(0)=1$. Thus at steady state, $y_{\mathrm{ss}}=u_{\mathrm{ss}}+2=-4y_{\mathrm{ss}}+2$, giving $5y_{\mathrm{ss}}=2$.

=== Q2-183 ===
QUESTION:
For $G(s)=\dfrac{100}{s+10}$ with time in seconds, give the exact magnitude $|G(j10)|$ of the frequency response at $10$ rad/s.

GRADED ANSWER:
$$
|G(j10)|=\frac{100}{|10+j10|}=\frac{100}{\sqrt{10^2+10^2}}=\boxed{5\sqrt{2}}.
$$

=== Q2-184 ===
QUESTION:
A closed loop has $T(s)=\dfrac{1}{s^2+0.4s+1}$, time in seconds. Give the exact frequency in rad/s at which $|T(j\omega)|$ is largest.

GRADED ANSWER:
The peak occurs at $\boxed{\omega=\frac{\sqrt{23}}{5}\ \mathrm{rad/s}}$. Maximizing the magnitude is equivalent to minimizing

$$
|T(j\omega)|^{-2}=(1-\omega^2)^2+(0.4\omega)^2
=\left(\omega^2-\frac{23}{25}\right)^2+\frac{96}{625},
$$

which is smallest when $\omega^2=23/25$.

=== Q2-185 ===
QUESTION:
A lead compensator is $C(s)=\dfrac{s+1}{s+9}$. Its phase lead is the phase of $C(j\omega)$ for $\omega>0$. Give the maximum phase lead in degrees to 4 significant figures.

GRADED ANSWER:
The maximum phase lead is $\boxed{53.13^\circ}$, attained at $\omega=3\ \mathrm{rad/s}$.

The phase is $\phi(\omega)=\arctan(\omega)-\arctan(\omega/9)$. Its derivative,

$$
\phi'(\omega)=\frac{1}{1+\omega^2}-\frac{9}{81+\omega^2},
$$

changes from positive to negative at $\omega=3$, so the maximum is $\arctan(3)-\arctan(1/3)=53.13^\circ$ to four significant figures.

=== Q2-186 ===
QUESTION:
A plant $P(s)=\dfrac{1}{s+3}$ is controlled by a PI controller $C(s)=K_p+\dfrac{K_i}{s}$ in unity negative feedback. Choose the gains so the controller zero cancels the plant pole and the closed loop is first order with time constant $0.2$ s. Report the ordered pair $(K_p,K_i)$. Give exact values.

GRADED ANSWER:
The ordered pair is $\boxed{(K_p,K_i)=(5,15)}$.

The controller zero is at $s=-K_i/K_p$, so canceling the plant pole at $s=-3$ requires $K_i=3K_p$. After cancellation, $C(s)P(s)=K_p/s$, giving the closed-loop transfer function $K_p/(s+K_p)$. Its time constant is $1/K_p=1/5$ s, so $K_p=5$ and $K_i=15$.

=== Q2-187 ===
QUESTION:
An ideal relay with output $\pm 1$ drives the plant $G(s)=\dfrac{6}{s(s+1)(s+2)}$, and the plant output is fed back through negative feedback to the relay input. Use the describing function $N(A)=\dfrac{4}{\pi A}$ of the relay for a sinusoidal input of amplitude $A$. Harmonic balance $1+N(A)G(j\omega)=0$ predicts a limit cycle. Give the predicted amplitude $A$ exactly.

GRADED ANSWER:
The predicted amplitude is $\boxed{A=\dfrac{4}{\pi}}$.

Since $N(A)>0$, harmonic balance requires $G(j\omega)$ to be negative real. Its denominator is $-3\omega^2+j\omega(2-\omega^2)$, whose imaginary part vanishes at the positive frequency $\omega=\sqrt{2}$. There $G(j\sqrt{2})=6/(-6)=-1$, so harmonic balance gives $N(A)=4/(\pi A)=1$.

=== Q2-188 ===
QUESTION:
A chemical dosing skid has two metering pumps, a stainless mixing chamber and a flow meter calibrated to $0.5\%$; the plant operators log the dosing rate every minute. None of this enters the model below. In normalized units with zero initial conditions the block diagram is: $V=G_1(s)\,(R-2Y)$ with $G_1(s)=\dfrac{2}{s+1}$, and an inner loop with positive feedback $Y=G_2(s)\,(V+Y)$ with $G_2(s)=\dfrac{1}{s+3}$. An earlier layout used negative feedback in the inner loop, giving $Y=G_2(s)\,(V-Y)$, but it was rewired last month; the outer sensor gain of $2$ was kept. For the current wiring described above, give $Y(s)/R(s)$ as a single reduced fraction in $s$.

GRADED ANSWER:
$$
\boxed{\frac{Y(s)}{R(s)}=\frac{2}{s^2+3s+6}}
$$

The current positive inner feedback gives $(s+3)Y=V+Y$, so $V=(s+2)Y$. Substituting into the outer equation $(s+1)V=2(R-2Y)$ yields $\bigl[(s+1)(s+2)+4\bigr]Y=2R$.

=== Q2-189 ===
QUESTION:
A magnetic levitation rig uses an electromagnet driven by a $48$ V amplifier and a Hall-effect position sensor, and the steel ball has a mass of $30$ g; none of these details enter the model below. In normalized units the linearized model is $\dot x_1=x_2$, $\dot x_2=x_3$, $\dot x_3=2x_1+x_2-2x_3+u$, with state feedback $u=-k_1x_1-k_2x_2-k_3x_3$. An earlier controller placed all three closed-loop eigenvalues at $-2$ and was abandoned because it saturated the amplifier, and an observer for this rig is designed separately. For closed-loop eigenvalues exactly $-1$, $-2$ and $-3$, report the ordered triple $(k_1,k_2,k_3)$. Give exact values.

GRADED ANSWER:
$$
\boxed{(k_1,k_2,k_3)=(8,12,4)}
$$

=== Q2-190 ===
QUESTION:
A remotely operated pan stage is controlled over a wireless link whose radio uses a $2.4$ GHz carrier, and the stage motor has a $100{:}1$ gearbox; none of these details enter the model below. With time in seconds, the loop transfer function including the network delay is $L(s)=\dfrac{8\,e^{-0.1s}}{(s+1)(s+2)}$, closed with unity negative feedback, and it has a single gain crossover. Over a wired link the same loop has no delay, and a slower radio mode adds $0.3$ s of delay instead, but neither of those configurations is the one asked about; the operators require a phase margin of at least $30^\circ$. For the loop with the $0.1$ s delay given above, compute the phase margin in degrees, $180^\circ+\angle L(j\omega_c)$ with the phase taken continuously from $0^\circ$ at zero frequency, to 4 significant figures.

GRADED ANSWER:
The delay has unit magnitude, so the gain crossover satisfies

$$
(1+\omega_c^2)(4+\omega_c^2)=8^2
\quad\Rightarrow\quad
\omega_c=\sqrt{\frac{\sqrt{265}-5}{2}}\approx 2.37474\ \mathrm{rad/s}.
$$

The two poles contribute phase lags of $\arctan(\omega_c)$ and $\arctan(\omega_c/2)$, and the delay adds a lag of $0.1\omega_c$ radians. Thus the phase margin is

$$
180^\circ-\frac{180^\circ}{\pi}
\left[\arctan(\omega_c)+\arctan(\omega_c/2)+0.1\omega_c\right]
=\boxed{49.33^\circ},
$$

which meets the $30^\circ$ requirement.

=== Q2-191 ===
QUESTION:
A winch for a research vessel is driven by a hydraulic motor rated at $15$ kW, with a drum of diameter $0.6$ m; none of these details enter the model below. In normalized units the loop is $1+K\,L(s)=0$ with $L(s)=\dfrac{1}{s(s+4)(s+8)}$ in unity negative feedback and $K>0$. The design places the complex pair of closed-loop poles on the branch leaving the real axis between $0$ and $-4$, at damping ratio exactly $0.5$. A second candidate with damping ratio $0.7$ was also evaluated and rejected as too slow, and for the chosen design the third closed-loop pole lies to the left of $-8$. For damping ratio exactly $0.5$, report the ordered pair $(K,\sigma)$, where $\sigma$ is the common real part of that complex pair. Give exact values.

GRADED ANSWER:
$$
\boxed{(K,\sigma)=\left(\frac{1792}{27},-\frac43\right)}
$$

At damping ratio $1/2$, the complex poles have real part $\sigma<0$ and magnitude $-2\sigma$, so their quadratic factor is $s^2-2\sigma s+4\sigma^2$. Writing $p$ for the third pole gives

$$
(s-p)(s^2-2\sigma s+4\sigma^2)=s^3+12s^2+32s+K.
$$

Matching the $s^2$ coefficient yields $p=-12-2\sigma$. The $s$ coefficient then gives

$$
32=4\sigma^2+2\sigma p=-24\sigma,
$$

so $\sigma=-4/3$ and $p=-28/3<-8$. The constant term is $K=-4p\sigma^2=1792/27$.

=== Q2-192 ===
QUESTION:
A double integrator $\dot x_1=x_2$, $\dot x_2=u$ is controlled by state feedback $u=-2x_1-3x_2$. Give the closed-loop characteristic polynomial in $s$, monic.

GRADED ANSWER:
Substitute the feedback into the plant: $\dot x_2 = u = -2x_1 - 3x_2$.

The closed-loop system is

$$
\dot x = \begin{bmatrix} 0 & 1 \\ -2 & -3 \end{bmatrix} x .
$$

The characteristic polynomial is $\det(sI - A_{cl})$:

$$
\det\begin{bmatrix} s & -1 \\ 2 & s+3 \end{bmatrix} = s(s+3) + 2 = s^2 + 3s + 2 .
$$

This is monic. It factors as $(s+1)(s+2)$, so the closed-loop poles are $-1$ and $-2$.

**Final Answer**

$$
s^2 + 3s + 2
$$

=== Q2-193 ===
QUESTION:
Realize $G(s)=\dfrac{2s+1}{s^2+4s+7}$ in controllable canonical form, with $A$ having rows $(0,1)$ and $(-a_0,-a_1)$, $B=(0,1)^T$ and $y=c_0x_1+c_1x_2$. Report the ordered pair $(c_0,c_1)$. Give exact values.

GRADED ANSWER:
The denominator is $s^2+4s+7$, so $a_1=4$ and $a_0=7$. Hence

$$
A=\begin{pmatrix}0&1\\-7&-4\end{pmatrix},\qquad B=\begin{pmatrix}0\\1\end{pmatrix}.
$$

For this form, $(sI-A)^{-1}B=\dfrac{1}{s^2+4s+7}\begin{pmatrix}1\\ s\end{pmatrix}$. Therefore

$$
C(sI-A)^{-1}B=\frac{c_0+c_1 s}{s^2+4s+7}.
$$

Matching this to the numerator $2s+1$ gives $c_0=1$ and $c_1=2$.

**Final Answer**

$$
(c_0,c_1)=(1,\,2)
$$

=== Q2-194 ===
QUESTION:
For $\dot x=Ax$ with $A$ having rows $(0,1)$ and $(-2,-3)$, give the (1,2) entry (row 1, column 2) of the state-transition matrix $e^{At}$ as an exact function of $t$.

GRADED ANSWER:
The characteristic polynomial is $s^2+3s+2=(s+1)(s+2)$, so the eigenvalues are $-1$ and $-2$.

Since $A$ is in companion form, $e^{At}=\alpha_0(t)I+\alpha_1(t)A$. Requiring $e^{\lambda t}=\alpha_0+\alpha_1\lambda$ at $\lambda=-1,-2$ gives:

$$
\alpha_0+\alpha_1(-1)=e^{-t},\qquad \alpha_0+\alpha_1(-2)=e^{-2t}
$$

Subtracting the second from the first gives $\alpha_1=e^{-t}-e^{-2t}$.

The (1,2) entry of $e^{At}$ is $\alpha_1\cdot A_{12}=\alpha_1\cdot 1$. (Check: $\Phi(0)$ has (1,2) entry $0$, and its derivative at $0$ equals $A_{12}=1$. Both hold.)

Final Answer

$$
[e^{At}]_{12}=e^{-t}-e^{-2t}
$$

=== Q2-195 ===
QUESTION:
A car of mass $1000$ kg obeys $m\dot v=F-50v-mg\sin\theta$ with $g=9.8$ m/s$^2$ and a road grade with $\sin\theta=0.02$. Give the exact steady drive force $F$ in N that holds a steady speed of $20$ m/s.

GRADED ANSWER:
At steady speed, $\dot v = 0$, so

$$
F = 50v + mg\sin\theta .
$$

Substituting $v = 20$ m/s, $m = 1000$ kg, $g = 9.8$ m/s$^2$ and $\sin\theta = 0.02$:

$$
50(20) = 1000 \text{ N}, \qquad mg\sin\theta = 1000(9.8)(0.02) = 196 \text{ N}.
$$

Adding the two terms gives the drive force.

**Final Answer**

$$
F = 1196 \text{ N}
$$

=== Q2-196 ===
QUESTION:
An oven with heat capacity $50$ J/K loses heat to the ambient through a thermal resistance of $0.2$ K/W, so $50\,\dot T=q-(T-T_a)/0.2$, where $q$ is the heater power in W and $T_a$ the constant ambient temperature. Choose the constant heater power that holds the oven exactly $30$ K above ambient in steady state. Give $q$ in W as an exact value.

GRADED ANSWER:
In steady state, $\dot T = 0$, so

$$
q = \frac{T - T_a}{R} = \frac{30}{0.2} = 150
$$

The heat capacity does not affect the steady state.

Final answer: $q = 150$ W

=== Q2-197 ===
QUESTION:
A damped pendulum obeys $\ddot\theta+\dot\theta+\sin\theta=u$ in normalized units. A constant input holds it at rest at $\theta=\pi/6$. Linearize about this equilibrium and write the result as $\delta\ddot\theta+\delta\dot\theta+k\,\delta\theta=\delta u$. Give $k$ exactly.

GRADED ANSWER:
At rest, $\dot\theta=\ddot\theta=0$, so the constant input is $u_0=\sin(\pi/6)=\tfrac12$.

Let $\theta=\pi/6+\delta\theta$ and $u=u_0+\delta u$. Expanding $\sin\theta$ to first order about $\theta_0=\pi/6$ gives
$$
\sin\theta\approx\sin\theta_0+\cos\theta_0\,\delta\theta .
$$

Substituting into the equation of motion and cancelling the equilibrium terms $\sin\theta_0=u_0$ gives
$$
\delta\ddot\theta+\delta\dot\theta+\cos(\pi/6)\,\delta\theta=\delta u .
$$

Therefore $k=\cos(\pi/6)$.

**Final Answer**

$$
k=\cos\frac{\pi}{6}=\frac{\sqrt{3}}{2}
$$

=== Q2-198 ===
QUESTION:
A scalar plant $\dot x=x+u$ is regulated by the state feedback $u=-kx$ that minimizes the quadratic cost $J=\int_0^\infty (x^2+u^2)\,dt$. Give the optimal gain $k$ exactly.

GRADED ANSWER:
For the plant $\dot x = x + u$ we have $A=1$, $B=1$, $Q=1$, $R=1$.

The scalar algebraic Riccati equation is
$$
2AP - \frac{B^2P^2}{R} + Q = 0 \;\Rightarrow\; 2P - P^2 + 1 = 0 \;\Rightarrow\; P^2 - 2P - 1 = 0.
$$

The stabilizing solution must be positive, so $P = 1+\sqrt2$.

The optimal gain is $k = R^{-1}BP = P = 1+\sqrt2$.

Check: the closed-loop pole is $1-k = -\sqrt2$, which is stable.

**Final Answer**

$$
k = 1+\sqrt{2} \approx 2.414
$$

=== Q2-199 ===
QUESTION:
Two interacting tanks with unit cross-sections obey $\dot h_1=q-(h_1-h_2)$ and $\dot h_2=(h_1-h_2)-h_2$ in normalized units, where $q$ is the inflow to tank 1. The model has two real negative poles $-1/\tau_1$ and $-1/\tau_2$. Give the exact sum $\tau_1+\tau_2$ of the two time constants.

GRADED ANSWER:
**Setup.** In state form with $x=(h_1,h_2)^T$:

$$
\dot h_1=-h_1+h_2+q,\qquad \dot h_2=h_1-2h_2,
$$

so

$$
A=\begin{pmatrix}-1&1\\1&-2\end{pmatrix}.
$$

**Characteristic polynomial.** $\operatorname{tr}A=-3$ and $\det A=2-1=1$, so

$$
s^2+3s+1=0,\qquad s=\frac{-3\pm\sqrt5}{2}.
$$

Both roots are real and negative. They are $p_{1,2}=-1/\tau_{1,2}$, with $p_1+p_2=-3$ and $p_1p_2=1$.

**Sum of time constants.**

$$
\tau_1+\tau_2=-\frac1{p_1}-\frac1{p_2}=-\frac{p_1+p_2}{p_1p_2}=\frac{3}{1}=3.
$$

**Numeric check.** $\tau_1=2/(3-\sqrt5)\approx 2.618$ and $\tau_2=2/(3+\sqrt5)\approx 0.382$. Their sum is $3$.

**Final Answer**

$$
\tau_1+\tau_2=3
$$

=== Q2-200 ===
QUESTION:
An undamped pendulum obeys $\ddot\theta+4\sin\theta=0$ in normalized units, with $\theta$ measured from the hanging position. Linearize about the upright equilibrium $\theta=\pi$. Give the positive eigenvalue of the linearized model exactly.

GRADED ANSWER:
Let x = theta - pi. Then sin(theta) = sin(x + pi) = -sin x, so the dynamics become

$$
\ddot x - 4\sin x = 0 .
$$

For small x, sin x is approximately x, giving the linearized model $\ddot x = 4x$. In state form with $z=(x,\dot x)$:

$$
\dot z = \begin{pmatrix} 0 & 1 \\ 4 & 0 \end{pmatrix} z .
$$

The characteristic polynomial is $\lambda^2 - 4 = 0$, so $\lambda = \pm 2$.

Final answer:

$$
\lambda = 2
$$
