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

=== Q2-001 ===
QUESTION:
A spring has restoring force magnitude $F(x)=5x+5x^3$ N for extension $x\geq0$ in metres. A constant load of 50 N holds it at static equilibrium. Find the incremental stiffness, defined as the derivative of force magnitude with respect to extension at this load. Give the exact value in N/m.

GRADED ANSWER:
At equilibrium, $5x+5x^3=50$, so $x^3+x=10$. The equilibrium extension is $x=2$ m, since $2^3+2=10$.

The incremental stiffness is $F'(x)=5+15x^2$, giving $F'(2)=5+15(2)^2=\boxed{65\ \mathrm{N/m}}$.

=== Q2-002 ===
QUESTION:
With zero initial states, a continuous-time system satisfies $\dot x_1=-2x_1+u$, $\dot x_2=x_1-8x_2$. Its measured output is $y=x_1+2x_2$. Using Laplace variable $s$, find the transfer from $u$ to $y$. Give $Y(s)/U(s)$ as one exact rational function.

GRADED ANSWER:
$$
\boxed{\frac{Y(s)}{U(s)}=\frac{s+10}{s^2+10s+16}}
$$

=== Q2-003 ===
QUESTION:
A continuous-time unity negative feedback loop has $L(s)=K/[s(s+5)(s+p)]$, where $p$ is constant but unknown in $[5,7]$. Find the range of real gains for which every characteristic root has strictly negative real part for every allowed $p$. The range has the form $0<K<U$, excluding both endpoints. Give the exact upper endpoint $U$.

GRADED ANSWER:
The exact upper endpoint is $\boxed{U=250}$.

The characteristic equation $1+L(s)=0$ gives

$$
s^3+(5+p)s^2+5ps+K=0.
$$

Since $5+p$ and $5p$ are positive, the cubic Routh–Hurwitz criterion gives strict stability exactly when $0<K<5p(5+p)$. This upper bound increases with $p$ on $[5,7]$, so its minimum is $5\cdot5\cdot10=250$ at $p=5$. Thus the range valid for every allowed $p$ is $0<K<250$.

=== Q2-004 ===
QUESTION:
In a continuous-time unity negative feedback loop, $L(s)=K(s+11)/[(s+7)(s+10)]$. Starting at $K=0$, increase the real gain. Where do the closed-loop poles first meet between the two open-loop poles and leave the real axis? Give the exact pole location in inverse seconds.

GRADED ANSWER:
The poles first meet at $\boxed{s=-9\ \mathrm{s}^{-1}}$, when $K=1$.

The unity negative-feedback characteristic equation is

$$
(s+7)(s+10)+K(s+11)=s^2+(17+K)s+70+11K=0.
$$

Its discriminant is $(K-1)(K-9)$. As $K$ increases from zero, the discriminant first vanishes at $K=1$, where the polynomial becomes $(s+9)^2$. For $1<K<9$, the discriminant is negative, so the poles leave the real axis as a complex-conjugate pair.

=== Q2-005 ===
QUESTION:
A continuous-time unity negative feedback loop has $L(s)=5/[s(s+4)(s+16)]$. At positive angular frequency $\omega$ in rad/s, find the gain margin as a ratio, defined as $1/|L(j\omega)|$ where the loop response is negative real. Give the exact dimensionless ratio.

GRADED ANSWER:
The gain margin is $\boxed{256}$. The denominator at $s=j\omega$ is

$$
-20\omega^2+j\omega(64-\omega^2).
$$

For $\omega>0$, its imaginary part vanishes only at $\omega=8\ \mathrm{rad/s}$, where the denominator is $-1280$. Thus $L(j8)=5/(-1280)=-1/256$, so $1/|L(j8)|=256$.

=== Q2-006 ===
QUESTION:
A continuous-time system with one real input $u$ obeys $\dot x_1=5x_1+u$, $\dot x_2=7x_1-2x_2+u$. Can static state feedback $u=-k_1x_1-k_2x_2$ with real gains make the state converge to zero from every initial state? Answer true or false.

GRADED ANSWER:
**True.** Choose $k_1=6$ and $k_2=0$. The closed-loop matrix is $\begin{pmatrix}-1&0\\1&-2\end{pmatrix}$, with eigenvalues $-1$ and $-2$, so every trajectory converges to zero.

=== Q2-007 ===
QUESTION:
A carriage initially at rest at the origin obeys $\ddot x=u$ with $x$ in metres. A zero-order hold of period 3 seconds applies acceleration $+h$ for one interval, then $-h$ for one interval of equal duration. Choose $h$ so the carriage stops at $x=15$ m at the second interval's end. Give the exact acceleration amplitude in metres per second squared.

GRADED ANSWER:
$\boxed{h=\tfrac{5}{3}\ \mathrm{m/s^2}}$.

The velocity rises linearly from $0$ to $h(3\,\mathrm{s})$, then falls linearly back to $0$. The displacement is the triangular area under the velocity–time graph, so $\tfrac12(6\,\mathrm{s})h(3\,\mathrm{s})=15\,\mathrm{m}$, giving the stated amplitude.

=== Q2-008 ===
QUESTION:
A minimal continuous-time SISO transfer function is biproper, with one simple pole at -8 and one simple zero at 2 in inverse seconds. Its high-frequency gain is one. Is its exact causal inverse BIBO stable (all inverse poles strictly in the left half-plane)? Answer true or false.

GRADED ANSWER:
False.

=== Q2-009 ===
QUESTION:
A continuous-time autonomous system has $\dot x_1=-4x_1-5x_2$, $\dot x_2=5x_1-4x_2$. Use forward Euler: at each step add $T$ times the current derivative to the state. For which positive step sizes does every initial state converge to zero? Write the range as $0<T<U$, excluding both boundaries. Give only the exact $U$ in seconds.

GRADED ANSWER:
$\frac{8}{41}\,\mathrm{s}$

=== Q2-010 ===
QUESTION:
A continuous-time plant with zero initial state has $Y(s)/U(s)=1/(s+5)$. The sensor reports $2y$ and the controller uses $u=5(Nr-2y)$. For a unit step in reference $r$, choose the real prefilter gain $N$ so the physical output $y$ tends to one. Give the exact dimensionless gain.

GRADED ANSWER:
$\boxed{N=3}$ (dimensionless). The plant satisfies $\dot y+5y=u$, so substituting the controller gives $\dot y+15y=5Nr$. For a unit step, the stable steady-state physical output is $y(\infty)=5N/15=N/3$.

=== Q2-011 ===
QUESTION:
A mass-spring system with no external force other than the actuator force $u$ obeys $5\ddot x+2\dot x+125x=u$, with displacement $x$ in metres, force in newtons and time in seconds. The actuator opposes velocity: $u=-k\dot x$. Find the nonnegative gain $k$ for which the closed loop has a repeated negative pole. Give the exact $k$ in N s/m.

GRADED ANSWER:
$\boxed{k=48\ \mathrm{N\,s/m}}$. Substituting $u=-k\dot x$ gives the characteristic polynomial $5s^2+(2+k)s+125$. A repeated pole requires its discriminant to vanish:

$$
(2+k)^2=4(5)(125)=2500.
$$

Since $k\ge 0$, this gives $2+k=50$. The polynomial then factors as $5(s+5)^2$, confirming the repeated negative pole at $s=-5\ \mathrm{s}^{-1}$.

=== Q2-012 ===
QUESTION:
A continuous-time first-order sensor has a single real mode. Its unforced deviation from equilibrium, initially nonzero, has a time constant of 5 s (the deviation falls to its initial value divided by $e$). Give the exact pole in inverse seconds.

GRADED ANSWER:
The pole is $\boxed{-\tfrac{1}{5}\,\mathrm{s}^{-1}}$. For a real pole $p$, the deviation is $x(t)=x(0)e^{pt}$, so $x(5\,\mathrm{s})=x(0)/e$ gives $p(5\,\mathrm{s})=-1$.

=== Q2-013 ===
QUESTION:
A continuous-time unity negative feedback loop has $L(s)=K/[(s+5)(s+7)(s+9)]$, with $s$ in inverse seconds. Does the real point $s=-6$ belong to the root locus for a strictly positive real gain $K$? Answer true or false.

GRADED ANSWER:
True.

=== Q2-014 ===
QUESTION:
A continuous-time negative feedback loop has a unique unity-gain crossover at 10 rad/s. There the unwrapped open-loop phase is -130 degrees. What additional phase lag at that crossover would bring the phase to minus 180 degrees? Give the phase margin as a positive number of degrees.

GRADED ANSWER:
The phase margin is **50°**: at 10 rad/s, an additional 50° of lag takes the phase from −130° to −180°.

=== Q2-015 ===
QUESTION:
A continuous-time system initially at rest satisfies $\dot x=-5x+u$, $y=x-6u$ with time in seconds and dimensionless signals. At time zero $u$ jumps from zero to two and stays there. Give the exact right-hand output $y(0^+)$.

GRADED ANSWER:
The finite step in $u$ leaves the state continuous, so $x(0^+)=x(0^-)=0$. The output depends directly on $u$, giving $y(0^+)=0-6(2)=\boxed{-12}$.

=== Q2-016 ===
QUESTION:
At initial rest a discrete-time filter has transfer $H(z)=z^{-5}$, using $z^{-1}$ for one sample of delay. The input is the unit sample at $k=0$, with integer sample index $k$. Give the exact impulse response $h[k]$ as a shifted Kronecker delta (the two indices must coincide).

GRADED ANSWER:
$h[k]=\delta_{k,5}=\delta[k-5]$, which is $1$ when $k=5$ and $0$ otherwise.

=== Q2-017 ===
QUESTION:
A massless spring of stiffness 10 N/m is in series with an ideal viscous dashpot of coefficient 5 N s/m. Both are initially unloaded with zero elongation. Total extension jumps to 1 m at time zero and is held fixed. Tensile force is positive. For time $t>0$ in seconds, give the exact tensile force $F(t)$ in newtons.

GRADED ANSWER:
$$
\boxed{F(t)=10e^{-2t}\ \mathrm{N},\qquad t>0.}
$$

The dashpot cannot elongate instantaneously under a finite force, so the spring initially takes the full $1\,\mathrm m$ extension, giving $F(0^+)=10\,\mathrm N$. After the jump, the total extension is fixed. Since the elements share the same force, their elongation rates sum to zero: $\dot F/10+F/5=0$. Thus $\dot F=-2F$, giving the force above.

=== Q2-018 ===
QUESTION:
A lead network has $C(s)=(s+z)/(s+20)$ with $0<z<20$ in inverse seconds. Choose $z$ so that the phase lead relative to DC is greatest at 10 rad/s. Give the exact positive zero parameter $z$ in inverse seconds.

GRADED ANSWER:
$\boxed{z=5\ \mathrm{s}^{-1}}$

The phase lead relative to DC is $\phi(\omega)=\arctan(\omega/z)-\arctan(\omega/20)$. Its derivative changes from positive to negative at $\omega=\sqrt{20z}$, so this is the peak frequency. Setting $\sqrt{20z}=10$ gives $z=10^2/20=5\ \mathrm{s}^{-1}$.

=== Q2-019 ===
QUESTION:
A stable real filter has $G(s)=(s+5)/(s+7)$ with time in seconds. In sinusoidal steady state at angular frequency $w$ in rad/s, find the square of the output-to-input amplitude ratio. Give an exact rational function of $w$.

GRADED ANSWER:
The squared amplitude ratio is

$$
|G(iw)|^2=\frac{|5+iw|^2}{|7+iw|^2}
=\boxed{\frac{w^2+25}{w^2+49}}.
$$

=== Q2-020 ===
QUESTION:
In normalized continuous time, $\dot x_1=-5x_1+x_2+u$ and $\dot x_2=-x_2+g u$. From the zero state, the same unconstrained real input $u$ drives both equations. For which positive real $g$ does the reachable subspace have dimension less than two? Give the exact exceptional value.

GRADED ANSWER:
The unique exceptional value is $\boxed{g=4}$. The reachable subspace has dimension $\operatorname{rank}[B\ AB]$, and

$$
[B\ AB]=\begin{pmatrix}1&g-5\\ g&-g\end{pmatrix},
\qquad \det[B\ AB]=g(4-g).
$$

For $g>0$, the determinant vanishes only at $g=4$. There $AB=-B$ and $B\ne 0$, so the reachable subspace has dimension one.

=== Q2-021 ===
QUESTION:
A standard underdamped second-order low-pass servo has unit DC gain, no zeros, natural frequency 5 rad/s and zero initial state. For a unit step, require fractional overshoot (peak excess divided by final value) at most $e^{-\pi/5}$. Within $0<\zeta<1$ the admissible range is $b\leq\zeta<1$. Give the exact lower endpoint $b$; radicals are allowed.

GRADED ANSWER:
$$
\boxed{b=\frac{1}{\sqrt{26}}}
$$

The fractional overshoot is $M_p=\exp\!\left(-\pi\zeta/\sqrt{1-\zeta^2}\right)$, independent of the natural frequency. Thus $M_p\le e^{-\pi/5}$ requires

$$
\frac{\zeta}{\sqrt{1-\zeta^2}}\ge\frac15.
$$

Both sides are positive, so squaring gives $25\zeta^2\ge 1-\zeta^2$, or $\zeta\ge 1/\sqrt{26}$.

=== Q2-022 ===
QUESTION:
From initial rest the normalized system $\dot x_1=-5x_1+u$, $\dot x_2=-5x_2+x_1$, $\dot x_3=-5x_3+x_2$ measures $y=-x_2+10x_3$. For a unit step, which argument correctly explains whether the output must take both signs? Use right derivatives at zero. A: the initial slope is negative and the final value positive. B: the slope is zero, the initial curvature negative and the final value positive. C: real negative poles force a nonnegative step response. Give only A, B, or C.

GRADED ANSWER:
B

=== Q2-023 ===
QUESTION:
In normalized continuous time, $G(s)=1/(s-5)$ starts at zero initial state. The input for $t\geq0$ is $u(t)=1-2e^{-5t}$. Which explanation correctly assesses this experiment and BIBO stability? A: bounded response to this input proves stability. B: an unstable pole forces divergence for this particular input. C: this input suppresses the growing mode, but another bounded input excites it. Give only A, B, or C.

GRADED ANSWER:
C

=== Q2-024 ===
QUESTION:
A vessel has nonnegative dimensionless level $x$ and constant inflow $q>0$. In normalized time its level satisfies $\dot x=q-5x/(1+x)^2$. For which inflows are there two distinct positive equilibrium levels? The interval is $0<q<U$ with both endpoints excluded. Give the exact upper endpoint.

GRADED ANSWER:
The upper endpoint is $\boxed{U=\tfrac54}$. At equilibrium, $q=5x/(1+x)^2$. This function rises from $0$ to its maximum $5/4$ at $x=1$, then decreases to $0$ as $x\to\infty$. Thus exactly $0<q<5/4$ gives two positive equilibria, one on each side of $x=1$.

=== Q2-025 ===
QUESTION:
A dimensionless sampled system obeys $x[k+1]=-5x[k]+u[k]$, one update per second. Only even ticks are measured. At each even tick set $u=-g x[k]$ and keep it held unchanged for that update and the next. For arbitrary initial $x[0]$, choose the real gain that makes $x[2]=0$. Give the exact signed gain.

GRADED ANSWER:
$\boxed{g=-\frac{25}{4}}$. Since $u[0]=u[1]=-g x[0]$, the first update gives $x[1]=(-5-g)x[0]$. The second gives

$$
x[2]=-5(-5-g)x[0]-g x[0]=(25+4g)x[0].
$$

For this to vanish for every $x[0]$, $25+4g$ must be zero.

=== Q2-026 ===
QUESTION:
In normalized units a unity negative feedback loop uses $P(s)=1/(s+5)$ and $C(s)=k_p+k_i/s$, with zero initial conditions. For a unit-slope ramp require steady tracking error $1/5$. Also require a closed-loop characteristic pole at $s=-10$. Select positive PI gains satisfying both requirements. Give only the exact proportional gain $k_p$.

GRADED ANSWER:
$\frac{15}{2}$

=== Q2-027 ===
QUESTION:
A continuous-time unity negative feedback loop has $L(s)=10e^{-sT}/(s+5)$, where $T\geq0$ is a pure delay in seconds. With frequencies in rad/s, determine the delay interval from zero to the first loss of strict characteristic-root stability. It has the form $0\leq T<U$. Give the exact endpoint $U$ in seconds; radicals and pi are allowed.

GRADED ANSWER:
The strict stability interval is $\displaystyle 0\le T<\boxed{\frac{2\pi}{15\sqrt3}}$ seconds.

The characteristic equation is $s+5+10e^{-sT}=0$. For an imaginary-axis root $s=i\omega$ with $\omega>0$, taking magnitudes gives $25+\omega^2=100$, so $\omega=5\sqrt3$. The real and imaginary parts then require

$$
\cos(\omega T)=-\tfrac12,\qquad \sin(\omega T)=\tfrac{\sqrt3}{2}.
$$

The first such phase is $\omega T=2\pi/3$, giving the stated endpoint.

At $T=0$ the only root is $-15$. Any root with $\Re s\ge0$ must satisfy $|s+5|=10e^{-T\Re s}\le10$, so no root can enter the right half-plane from infinity as $T$ increases. Thus stability persists until the first imaginary-axis roots occur, and their presence excludes the endpoint from strict stability.

=== Q2-028 ===
QUESTION:
With zero input the normalized system obeys $\dot x_1=-5x_1+15x_2$, $\dot x_2=-5x_2$. A claim says Euclidean energy $E=x_1^2+x_2^2$ can never increase for any initial states because the eigenvalues are negative. Which reasoning is valid? A: the negative eigenvalues prove monotone decay. B: energy initially grows at $(1,1)$ even though every trajectory decays. C: this matrix has a positive eigenvalue because energy initially grows. Give only A, B, or C.

GRADED ANSWER:
B

=== Q2-029 ===
QUESTION:
A lossless gear makes load speed equal motor speed divided by 5. The load inertia is 75 kg m squared and motor inertia is 2 kg m squared. Neglect other inertia. Using kinetic energy equivalence, give the exact total inertia referred to the motor in kg m squared.

GRADED ANSWER:
The total inertia referred to the motor is **$5\ \mathrm{kg\,m^2}$**. By kinetic energy equivalence, the load inertia is scaled by the square of the speed ratio:

$$
J_{\mathrm{eq}}=J_{\mathrm{motor}}+J_{\mathrm{load}}\left(\frac{\omega_{\mathrm{load}}}{\omega_{\mathrm{motor}}}\right)^2
=2+75\left(\frac15\right)^2=5\ \mathrm{kg\,m^2}.
$$

=== Q2-030 ===
QUESTION:
Two bodies are thermally isolated from their surroundings. Their heat capacities are 2 and 10 J/K. Heat flows from body 1 to body 2 at a rate of 3 W/K times their temperature difference. Justify the existence of a conserved mean by finding the linear invariant $aT_1+bT_2$ that equals the common temperature when $T_1=T_2$. Show the heat balance and end with the exact coefficient $b$.

GRADED ANSWER:
The heat balance is

$$
2\dot T_1=-3(T_1-T_2),\qquad 10\dot T_2=3(T_1-T_2).
$$

Adding the equations gives $\frac{d}{dt}(2T_1+10T_2)=0$: the heat lost by body 1 is exactly the heat gained by body 2.

When $T_1=T_2=T$, this conserved sum equals $12T$. Dividing by $12$ therefore gives the conserved mean

$$
aT_1+bT_2=\frac{2T_1+10T_2}{12}
=\frac16T_1+\frac56T_2.
$$

Thus $\boxed{b=\frac56}$.

=== Q2-031 ===
QUESTION:
A pendulum with angle $\theta$ measured from downward vertical obeys $2\ddot\theta+3\dot\theta+10\sin\theta=u$ in SI units, with positive torque as written. Choose the constant actuator torque to hold it at rest at $\theta=\pi/6$. Give the exact torque in N m.

GRADED ANSWER:
The required torque is $\boxed{+5\ \mathrm{N\,m}}$, since holding the pendulum at rest gives $\dot\theta=\ddot\theta=0$ and hence $u=10\sin(\pi/6)=5\ \mathrm{N\,m}$.

=== Q2-032 ===
QUESTION:
A moving mass obeys $5\dot v+10v=u$ in SI units, where $v$ is velocity and $u$ is input force. Define normalized time $\tau=t/5$ and retain the same velocity and force units. Give $dv/d\tau$ as an exact expression in $u$ and $v$.

GRADED ANSWER:
$$
\boxed{\frac{dv}{d\tau}=u-10v}
$$

Since $t=5\tau$, the chain rule gives $dv/d\tau=5\,dv/dt$, and the original equation gives $5\,dv/dt=u-10v$.

=== Q2-033 ===
QUESTION:
A minimal causal continuous-time rational SISO transfer has 7 finite poles and 5 finite zeros, counting multiplicities, and a nonzero numerator. Can it have a nonzero instantaneous feedthrough from input to output? Answer true or false.

GRADED ANSWER:
False.

=== Q2-034 ===
QUESTION:
At initial rest a continuous-time plant has $G(s)=(s+8)/[(s+5)(s+7)]$ in normalized units. For a unit impulse, what coefficient multiplies $e^{-5t}$ in the output for $t>0$? Give the exact signed coefficient.

GRADED ANSWER:
The coefficient is $\boxed{+\tfrac{3}{2}}$. For a unit impulse at initial rest, $Y(s)=G(s)$, so the coefficient of $e^{-5t}$ is the residue at $s=-5$:

$$
\left.(s+5)G(s)\right|_{s=-5}=\frac{-5+8}{-5+7}=\frac{3}{2}.
$$

=== Q2-035 ===
QUESTION:
In normalized time $\dot x_1=x_2$, $\dot x_2=-10x_1-7x_2+u$, and $y=6x_1+x_2$. Seek a nonzero exponential motion $(x_1,x_2,u)=(1,b,c)e^{zt}$ with identically zero output. Give the exact input waveform $u(t)$, allowing exponentials.

GRADED ANSWER:
$$
\boxed{u(t)=4e^{-6t}}.
$$

Zero output requires $6+b=0$, so $b=-6$. Since $\dot x_1=x_2$, we have $z=b=-6$. Matching coefficients in the second state equation gives $bz=-10-7b+c$, hence $36=32+c$ and $c=4$.

=== Q2-036 ===
QUESTION:
A stable underdamped second-order low-pass servo has positive DC gain, no zeros, and damped angular frequency 5 rad/s. Starting from rest, apply a positive unit step. Give the first peak time in seconds in exact form; pi is allowed.

GRADED ANSWER:
$\boxed{\pi/5\text{ s}}$. The step-response slope is a positive decaying exponential times $\sin(5t)$, so it first changes from positive to negative at $5t=\pi$.

=== Q2-037 ===
QUESTION:
A continuous-time filter at initial rest has $G(s)=5/(s+5)$, with time in seconds. Its input is one from $t=0$ until the pulse ends at $t=2$ s, and zero thereafter. Give the exact output as a function of elapsed time $h=t-2>0$, allowing exponentials.

GRADED ANSWER:
$$
\boxed{y(2+h)=(1-e^{-10})e^{-5h},\qquad h>0.}
$$

During the pulse, the output follows the unit-step response $1-e^{-5t}$, reaching $1-e^{-10}$ at $t=2$. Once the input is zero, the output decays from that value by the factor $e^{-5h}$.

=== Q2-038 ===
QUESTION:
An unforced mass obeys $\ddot x+10\dot x+25x=0$ in normalized units. Initially $x=1$ and the velocity $v$ is an integer between $-10$ and $10$, inclusive. Find all $v$ for which $x(t)$ is nonnegative and never increasing for every $t\geq0$. Give the complete integer set in increasing order, including any admissible endpoints.

GRADED ANSWER:
The complete integer set is $\boxed{\{-5,-4,-3,-2,-1,0\}}$.

The characteristic equation has a repeated root $-5$, so the solution satisfying $x(0)=1$ and $\dot x(0)=v$ is

$$
x(t)=\bigl(1+(v+5)t\bigr)e^{-5t}.
$$

Since the exponential is positive, $x(t)\ge0$ for every $t\ge0$ exactly when $v+5\ge0$; otherwise the linear factor eventually becomes negative.

Differentiating gives

$$
\dot x(t)=\bigl(v-5(v+5)t\bigr)e^{-5t}.
$$

When $v+5\ge0$, the linear factor is largest at $t=0$, where it equals $v$. Thus $\dot x(t)\le0$ for all $t\ge0$ exactly when $v\le0$. Together these conditions give $-5\le v\le0$, including both endpoints.

=== Q2-039 ===
QUESTION:
A servo initially at rest has a pure delay of 5 seconds followed by a stable first-order lag of time constant 2 s and unit DC gain. A unit step is commanded at time zero. For dimensionless tracking error (command minus output), give the exact integral of absolute error from zero to infinity in seconds.

GRADED ANSWER:
The integral of absolute error is **$7\ \mathrm{s}$**. The error is $1$ during the $5$-second delay and decays as $e^{-(t-5)/2}$ afterward. Since it never becomes negative,

$$
\int_0^\infty |e(t)|\,dt
=\int_0^5 1\,dt+\int_5^\infty e^{-(t-5)/2}\,dt
=5+2=7\ \mathrm{s}.
$$

=== Q2-040 ===
QUESTION:
A dimensionless autonomous sampled system updates $(x,y)$ to $(g y,x/5)$, with real $g\geq0$. For every nonzero state require the Euclidean energy $x^2+y^2$ to decrease strictly on each tick. The admissible gains are $0\leq g<U$. Give the exact excluded upper endpoint $U$.

GRADED ANSWER:
$\boxed{U=1}$. The energy drop on each tick is

$$
(x^2+y^2)-\bigl((gy)^2+(x/5)^2\bigr)
=\frac{24}{25}x^2+(1-g^2)y^2.
$$

This is positive for every nonzero state exactly when $0\le g<1$. At $g=1$, the state $(0,1)$ has no energy drop, so the endpoint is excluded.
