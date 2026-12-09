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

=== Q2-201 ===
QUESTION:
An oscillator $\dot x=Ax$ with $A$ having rows $(0,1)$ and $(-1,0)$ is measured by $y=x_1$. An observer with gain $L=(4,3)^T$ gives estimation error dynamics $\dot e=(A-LC)e$ with $C=(1,0)$. The error matrix has a repeated eigenvalue. Give it exactly.

GRADED ANSWER:
With $A=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$, $L=(4,3)^T$ and $C=(1,0)$, the product is $LC=\begin{pmatrix}4&0\\3&0\end{pmatrix}$.

So
$$
A-LC=\begin{pmatrix}-4&1\\-4&0\end{pmatrix}.
$$

Its trace is $-4$ and its determinant is $(-4)(0)-(1)(-4)=4$.

The characteristic polynomial is therefore
$$
\det(sI-(A-LC))=s^2+4s+4=(s+2)^2.
$$

Final Answer

$$
\lambda_1=\lambda_2=-2
$$

=== Q2-202 ===
QUESTION:
A system has $\dot x_1=x_1+u$ and $\dot x_2=-x_2$, and uses the state feedback $u=-kx_1$ with real $k$. The closed loop is asymptotically stable exactly when $k$ exceeds a threshold. Give that threshold exactly.

GRADED ANSWER:
Substituting $u=-kx_1$ gives the closed loop

$$
\dot x_1=(1-k)x_1,\qquad \dot x_2=-x_2.
$$

The system is decoupled and the closed-loop matrix is $\mathrm{diag}(1-k,\,-1)$, so its eigenvalues are $1-k$ and $-1$.

The eigenvalue $-1$ is always stable. The eigenvalue $1-k$ is stable exactly when $1-k<0$, that is, when $k>1$. At $k=1$ the eigenvalue is $0$, which gives only marginal stability and not asymptotic stability.

Final answer:

$$
k>1,\ \text{so the threshold is } k^*=1.
$$

=== Q2-203 ===
QUESTION:
An ideal op-amp has its non-inverting input grounded. The input voltage $v_i$ drives the inverting input through a $10$ k$\Omega$ resistor, and a $1\ \mu$F capacitor connects the output to the inverting input. Give the transfer function $V_o(s)/V_i(s)$ exactly, with time in seconds.

GRADED ANSWER:
The op-amp is ideal with its non-inverting input grounded, so the inverting input is a virtual ground (0 V). The input current is

$$
I = \frac{V_i(s)}{R}
$$

An ideal op-amp draws no input current, so this current flows through the feedback capacitor, whose impedance is $1/(sC)$. The output voltage is then

$$
V_o(s) = 0 - I\cdot\frac{1}{sC} = -\frac{V_i(s)}{RCs}
$$

With $R = 10\ \text{k}\Omega = 10^4\ \Omega$ and $C = 1\ \mu\text{F} = 10^{-6}$ F, the product is $RC = 10^{-2}$ s.

$$
\frac{V_o(s)}{V_i(s)} = -\frac{1}{RCs} = -\frac{1}{0.01\,s}
$$

Final Answer

$$
\frac{V_o(s)}{V_i(s)} = -\frac{100}{s}
$$

This is an inverting integrator with gain $-100\ \text{s}^{-1}$.

=== Q2-204 ===
QUESTION:
An ideal PID controller $C(s)=K_p+K_i/s+K_d s$ has $K_p=5$, $K_i=6$ and $K_d=1$. Give the set of its finite zeros in increasing order.

GRADED ANSWER:
Combine terms over a common denominator:

$$
C(s)=\frac{K_d s^2+K_p s+K_i}{s}=\frac{s^2+5s+6}{s}=\frac{(s+2)(s+3)}{s}.
$$

The numerator is a degree-2 polynomial with roots $s=-2$ and $s=-3$. The pole at $s=0$ does not cancel with either root, so both roots are zeros of $C$. The only other zero would be at infinity, because the numerator degree exceeds the denominator degree. That zero is not finite, so it is excluded.

Check: $(-2)^2+5(-2)+6=0$ and $(-3)^2+5(-3)+6=0$.

Final answer:

$$
\{-3,\,-2\}
$$

=== Q2-205 ===
QUESTION:
A series RLC circuit with $R=2\ \Omega$, $L=1$ H and $C=0.25$ F is driven by a source voltage $v_s$, and the output is the capacitor voltage $v_C$. Writing $V_C/V_s=\dfrac{\omega_n^2}{s^2+2\zeta\omega_n s+\omega_n^2}$, report the ordered pair $(\omega_n,\zeta)$ with $\omega_n$ in rad/s. Give exact values.

GRADED ANSWER:
For a series RLC circuit with the output taken across the capacitor, KVL gives

$$
L C \ddot v_C + R C \dot v_C + v_C = v_s
$$

Taking the Laplace transform with zero initial conditions:

$$
\frac{V_C}{V_s} = \frac{1/(LC)}{s^2 + (R/L)s + 1/(LC)}
$$

With $R=2$, $L=1$, $C=0.25$, we have $LC = 0.25$, so $1/(LC)=4$ and $R/L=2$:

$$
\frac{V_C}{V_s} = \frac{4}{s^2 + 2s + 4}
$$

Matching to $\omega_n^2/(s^2+2\zeta\omega_n s+\omega_n^2)$:

$\omega_n^2 = 4$, so $\omega_n = 2$ rad/s.

$2\zeta\omega_n = 2$, so $\zeta = 1/2$.

Check: $\zeta = \dfrac{R}{2}\sqrt{C/L} = 1\cdot\sqrt{0.25} = 0.5$. This agrees.

Final answer:

$$
(\omega_n,\zeta) = \left(2\ \text{rad/s},\ \tfrac{1}{2}\right)
$$

=== Q2-206 ===
QUESTION:
An unforced system obeys $\ddot y+4\dot y+4y=0$ with $y(0)=1$ and $\dot y(0)=0$, time in seconds. Give the exact value of $y(1)$.

GRADED ANSWER:
The characteristic equation is $s^2+4s+4=(s+2)^2=0$. It has a repeated root $s=-2$, so

$$
y(t)=(A+Bt)e^{-2t}.
$$

The initial condition $y(0)=1$ gives $A=1$.

Differentiating gives $\dot y=(B-2A-2Bt)e^{-2t}$. The condition $\dot y(0)=0$ then gives $B-2=0$, so $B=2$.

Therefore $y(t)=(1+2t)e^{-2t}$, and at $t=1$:

**Final Answer**

$$
y(1)=3e^{-2}\approx 0.406
$$

=== Q2-207 ===
QUESTION:
A plant $P(s)=\dfrac{1}{s(s+1)}$ is controlled by a proportional gain $K>0$ in unity negative feedback. Choose $K$ so that the phase margin is exactly $45^\circ$. Give $K$ exactly.

GRADED ANSWER:
The loop transfer function is $L(j\omega)=\dfrac{K}{j\omega(j\omega+1)}$.

Its phase is $\angle L(j\omega)=-90^\circ-\arctan\omega$.

A phase margin of $45^\circ$ requires $\angle L(j\omega_c)=-180^\circ+45^\circ=-135^\circ$ at the gain crossover frequency $\omega_c$.

So $\arctan\omega_c=45^\circ$, which gives $\omega_c=1$.

The gain crossover condition is $|L(j\omega_c)|=1$:

$$
\frac{K}{\omega_c\sqrt{1+\omega_c^2}}=\frac{K}{\sqrt2}=1
$$

This gives $K=\sqrt2$.

Final answer:

$$
K=\sqrt{2}
$$

=== Q2-208 ===
QUESTION:
A plant $P(s)=\dfrac{1}{s(s+2)}$ is controlled by $C(s)=K(s+3)$ in unity negative feedback. Choose $K$ so that $s=-4$ is a closed-loop pole. Give $K$ exactly.

GRADED ANSWER:
The closed-loop characteristic equation is $1+C(s)P(s)=0$:

$$
s(s+2)+K(s+3)=0 \;\Longrightarrow\; s^2+(2+K)s+3K=0.
$$

Requiring $s=-4$ to be a root:

$$
16-4(2+K)+3K = 8-K = 0 \;\Longrightarrow\; K=8.
$$

Check: with $K=8$ the polynomial is $s^2+10s+24=(s+4)(s+6)$, so the poles are $-4$ and $-6$. Both are in the left half-plane.

**Final Answer**

$$
K=8
$$

=== Q2-209 ===
QUESTION:
A system $G(s)=\dfrac{s+3}{s+1}$ with zero initial state receives a unit step. Report the ordered pair $(y(0^+),\,y(\infty))$. Give exact values.

GRADED ANSWER:
The step response has Laplace transform

$$
Y(s)=\frac{s+3}{s(s+1)}=\frac{3}{s}-\frac{2}{s+1}.
$$

So for $t\ge 0$

$$
y(t)=3-2e^{-t}.
$$

Initial value theorem: $y(0^+)=\lim_{s\to\infty} sY(s)=\lim_{s\to\infty}\frac{s+3}{s+1}=1$.

Final value theorem (the pole at $s=-1$ is stable): $y(\infty)=\lim_{s\to 0} sY(s)=\frac{3}{1}=3$.

Both values agree with $y(t)=3-2e^{-t}$, which gives $y(0)=1$ and $y(\infty)=3$.

Final Answer

$$
(y(0^+),\,y(\infty))=(1,\,3)
$$

=== Q2-210 ===
QUESTION:
An integrating plant $P(s)=1/s$ is controlled by $C(s)=4+K_i/s$ in unity negative feedback. Choose $K_i$ so the closed loop is critically damped (a repeated real pole). Give $K_i$ exactly.

GRADED ANSWER:
The loop transfer function is $L(s)=C(s)P(s)=\dfrac{4s+K_i}{s^2}$.

The closed-loop characteristic equation is $1+L(s)=0$, which gives
$$
s^2+4s+K_i=0.
$$

The poles are $s=-2\pm\sqrt{4-K_i}$. They are repeated and real exactly when the discriminant is zero: $16-4K_i=0$.

This gives $K_i=4$, with a double pole at $s=-2$. For $K_i<4$ the poles are distinct and real, and for $K_i>4$ they are complex, so $K_i=4$ is the critically damped case.

The closed-loop transfer function is $T(s)=\dfrac{4s+4}{(s+2)^2}$.

**Final Answer**

$$
K_i = 4
$$

=== Q2-211 ===
QUESTION:
A loop $L(s)=\dfrac{K}{(s+1)^3}$ with $K>0$ is closed in unity negative feedback. Define the gain margin as $1/|L(j\omega_{180})|$ at the frequency where the phase is $-180^\circ$. Choose $K$ so the gain margin is exactly $2$. Give $K$ exactly.

GRADED ANSWER:
The phase of $L(j\omega)$ is $-3\arctan\omega$. Setting it equal to $-180^\circ$ gives $\arctan\omega_{180}=60^\circ$, so $\omega_{180}=\sqrt{3}$.

The magnitude there is
$$
|L(j\sqrt{3})| = \frac{K}{(1+3)^{3/2}} = \frac{K}{8}.
$$

The gain margin is $1/|L(j\omega_{180})| = 8/K$. Setting $8/K = 2$ gives $K=4$.

Final answer:

$$
K = 4
$$

=== Q2-212 ===
QUESTION:
A system $G(s)=\dfrac{1-s}{(s+1)^2}$ with zero initial conditions receives a unit step. Its output first dips below zero before rising to $1$. Give the exact minimum value of the output.

GRADED ANSWER:
The step response has transform $Y(s)=\dfrac{1-s}{s(s+1)^2}$.

Partial fractions give
$$
Y(s)=\frac{1}{s}-\frac{1}{s+1}-\frac{2}{(s+1)^2}.
$$

The constants are found as follows. The residue at $s=0$ is $1$. The coefficient of $(s+1)^{-2}$ is $\left.\dfrac{1-s}{s}\right|_{s=-1}=-2$. Since $Y(s)\sim -1/s^2$ for large $s$, the $1/s$ coefficients must cancel, so the coefficient of $1/(s+1)$ is $-1$.

Inverting gives
$$
y(t)=1-e^{-t}-2te^{-t}=1-(1+2t)e^{-t}.
$$

Differentiating gives
$$
y'(t)=e^{-t}(2t-1).
$$

This is zero only at $t=\tfrac12$. It is negative for $t<\tfrac12$ and positive for $t>\tfrac12$, so $t=\tfrac12$ is the minimum.

Evaluating there,
$$
y\!\left(\tfrac12\right)=1-2e^{-1/2}\approx -0.2131.
$$

The minimum occurs at $t=\tfrac12$.

**Final Answer**

$$
y_{\min}=1-\frac{2}{\sqrt{e}}\approx -0.2131
$$

=== Q2-213 ===
QUESTION:
A stable, minimum phase, rational $G(s)$ with positive DC gain has squared magnitude $|G(j\omega)|^2=\dfrac{1}{\omega^2+4}$ for all real $\omega$. Give $G(s)$ exactly.

GRADED ANSWER:
Spectral factorization: with $s=j\omega$, $\omega^2=-s^2$, so
$$
G(s)G(-s)=\frac{1}{4-s^2}=\frac{1}{(2+s)(2-s)}.
$$
The factor with the pole in the open left half-plane is $\frac{1}{s+2}$, which is stable. It has no zeros, so it is minimum phase. Any other choice would be $\pm\frac{1}{s+2}$ times an all-pass factor, and an all-pass factor that is stable and rational must add poles and zeros that give non-minimum phase or extra dynamics. Minimality and positive DC gain fix the sign: $G(0)=\tfrac12>0$.

Check: $|G(j\omega)|^2=\dfrac{1}{|j\omega+2|^2}=\dfrac{1}{\omega^2+4}$.

**Final Answer**

$$
G(s)=\frac{1}{s+2}
$$

=== Q2-214 ===
QUESTION:
A PI controller is written $C(s)=K_p\left(1+\dfrac{1}{T_i s}\right)$ with gain $K_p=2$ and reset time $T_i=0.5$ s. Give the location of its zero in the $s$-plane exactly.

GRADED ANSWER:
Combine the terms over a common denominator:

$$
C(s)=K_p\left(1+\frac{1}{T_i s}\right)=K_p\,\frac{T_i s+1}{T_i s}=\frac{K_p}{T_i}\cdot\frac{s+1/T_i}{s}
$$

The numerator vanishes when $T_i s+1=0$, so $s=-1/T_i$. The zero does not depend on $K_p$ (it only scales the gain). With $T_i=0.5$ s:

$$
s=-\frac{1}{0.5}=-2
$$

The controller also has a pole at the origin, $s=0$, from the integrator.

Final Answer

The zero is at

$$
s=-2\ \text{rad/s}
$$

that is, on the negative real axis at $s=-1/T_i=-2$. This is independent of $K_p=2$.

=== Q2-215 ===
QUESTION:
A plant $P(s)=\dfrac{1}{s+1}$ is controlled by $C(s)=2+\dfrac{3}{s}$ in unity negative feedback with zero reference. A unit step disturbance enters at the plant input at $t=0$. The output returns to zero. Give the exact value of $\int_0^\infty y(t)\,dt$.

GRADED ANSWER:
With zero reference and a disturbance $d$ at the plant input, the output is

$$
Y(s)=\frac{P(s)}{1+P(s)C(s)}D(s),\qquad D(s)=\frac{1}{s}.
$$

Here $C(s)=\dfrac{2s+3}{s}$, so

$$
\frac{P}{1+PC}=\frac{\frac{1}{s+1}}{1+\frac{2s+3}{s(s+1)}}=\frac{s}{s(s+1)+2s+3}=\frac{s}{s^2+3s+3}.
$$

Therefore

$$
Y(s)=\frac{1}{s^2+3s+3}.
$$

The closed-loop poles are the roots of $s^2+3s+3$, which have real part $-3/2$. The system is stable, so $y(t)$ decays exponentially and $\int_0^\infty y\,dt$ converges. It equals $Y(0)$.

Check by direct integration: $y(t)=\frac{2}{\sqrt3}e^{-3t/2}\sin\!\big(\tfrac{\sqrt3}{2}t\big)$. Its integral is $\frac{2}{\sqrt3}\cdot\frac{\sqrt3/2}{(3/2)^2+3/4}=\frac{1}{3}$.

Final answer:

$$
\int_0^\infty y(t)\,dt=\frac{1}{3}
$$

=== Q2-216 ===
QUESTION:
A servo has closed-loop transfer function $T(s)=\dfrac{5}{s^2+2s+5}$ with time in seconds and zero initial conditions. For a unit step, give the exact time at which the output first reaches its final value.

GRADED ANSWER:
Here ω_n² = 5 and 2ζω_n = 2, so σ = ζω_n = 1 and ω_d = sqrt(5 − 1) = 2. The system is underdamped.

Unit step response (partial fractions):

Y(s) = 5/(s(s²+2s+5)) = 1/s − (s+2)/((s+1)²+4) = 1/s − (s+1)/((s+1)²+4) − (1/2)·2/((s+1)²+4)

y(t) = 1 − e^{−t}( cos 2t + (1/2) sin 2t ), t ≥ 0.

The output equals its final value 1 when e^{−t}(cos 2t + (1/2) sin 2t) = 0. Since e^{−t} > 0, this requires cos 2t + (1/2) sin 2t = 0, i.e. tan 2t = −2.

For 0 < t, y(t) < 1 until the first zero of this factor. The factor is 1 at t = 0 and stays positive until the first root. The smallest positive solution of tan 2t = −2 has 2t in (π/2, π), so 2t = π − arctan 2.

t = (π − arctan 2)/2 ≈ (3.14159 − 1.10715)/2 ≈ 1.0172 s.

Check: y'(t) = 5 e^{−t} sin(2t)/2 is zero first at t = π/2 ≈ 1.571 (the peak), so the output is still rising at t ≈ 1.017 and crosses 1 on the way up. Consistent.

$$
t = \frac{\pi - \arctan 2}{2} \approx 1.017\ \text{s}
$$

=== Q2-217 ===
QUESTION:
A plant $P(s)=\dfrac{10}{s+1}$ is driven by a unit gain controller acting on $r-2y$, because the sensor in the negative feedback path has gain $2$. For a unit step reference, give the exact steady-state value of $r-y$, the error measured against the true output.

GRADED ANSWER:
The controller output is $u = r - 2y$ (unit gain), and the plant is $Y(s) = \dfrac{10}{s+1}U(s)$.

Closed loop: $(s+1)Y = 10(R - 2Y)$, so $(s+21)Y = 10R$, giving

$$
\frac{Y(s)}{R(s)} = \frac{10}{s+21}.
$$

The only pole is at $s=-21$, so the loop is stable and the final value theorem applies. For a unit step, $R(s)=1/s$:

$$
y_{ss} = \lim_{s\to 0} s\cdot\frac{10}{s+21}\cdot\frac1s = \frac{10}{21}.
$$

The error against the true output is

$$
e_{ss} = r - y_{ss} = 1 - \frac{10}{21} = \frac{11}{21}.
$$

Check: $E = R - Y = \dfrac{s+11}{s+21}R$, and $\lim_{s\to0} s\cdot\dfrac{s+11}{s+21}\cdot\dfrac1s = \dfrac{11}{21}$.

**Final Answer**

$$
\lim_{t\to\infty}\bigl(r-y\bigr)=\frac{11}{21}\approx 0.524
$$

=== Q2-218 ===
QUESTION:
A continuous closed-loop pole at $s=-2$ is sampled with period $T$, so it maps to $z=e^{sT}$. Choose the sampling period so the discrete pole is $e^{-0.2}$. Give $T$ in seconds exactly.

GRADED ANSWER:
The pole at $s=-2$ maps to $z = e^{sT} = e^{-2T}$.

Set this equal to the target discrete pole:

$$
e^{-2T} = e^{-0.2}
$$

The exponential is one-to-one on the reals, so the exponents are equal:

$$
-2T = -0.2
$$

Solving for $T$:

$$
T = \frac{0.2}{2} = 0.1
$$

Check: $e^{-2(0.1)} = e^{-0.2}$, as required.

Final Answer

$$
T = 0.1\ \text{s} = \frac{1}{10}\ \text{s}
$$

=== Q2-219 ===
QUESTION:
A system $G(s)=\dfrac{2}{(s+1)(s+2)}$ with zero initial conditions receives a unit step at $t=0$, with time in seconds. Give the exact output at $t=\ln 2$ s.

GRADED ANSWER:
The step response has Laplace transform

$$
Y(s)=\frac{2}{s(s+1)(s+2)}.
$$

Partial fractions give residues $A=\frac{2}{(1)(2)}=1$ at $s=0$, $B=\frac{2}{(-1)(1)}=-2$ at $s=-1$, and $C=\frac{2}{(-2)(-1)}=1$ at $s=-2$. So

$$
y(t)=1-2e^{-t}+e^{-2t}=(1-e^{-t})^2,\quad t\ge 0.
$$

Check: $y(0)=0$ and $y(\infty)=G(0)=1$.

At $t=\ln 2$, $e^{-t}=\tfrac12$ and $e^{-2t}=\tfrac14$, so

$$
y(\ln 2)=1-1+\tfrac14=\tfrac14.
$$

**Final Answer**

$$
y(\ln 2)=\frac{1}{4}
$$

=== Q2-220 ===
QUESTION:
A sampled loop with period $T=0.1$ s has $L(z)=\dfrac{0.5}{z-1}$ in unity negative feedback. The reference is the sampled unit ramp $r[k]=kT$ (one unit per second). Give the steady-state error exactly.

GRADED ANSWER:
The error transfer function is

$$
E(z)=\frac{R(z)}{1+L(z)}=R(z)\,\frac{z-1}{z-0.5}.
$$

The sampled unit ramp with $T=0.1$ has $R(z)=\dfrac{Tz}{(z-1)^2}$, so

$$
E(z)=\frac{Tz}{(z-1)(z-0.5)}.
$$

The closed-loop pole is at $z=0.5$, which is inside the unit circle, so the loop is stable and the final value theorem applies:

$$
e_{ss}=\lim_{z\to1}(z-1)E(z)=\lim_{z\to1}\frac{Tz}{z-0.5}=\frac{T}{0.5}=\frac{0.1}{0.5}.
$$

Check with $K_v$: $K_v=\lim_{z\to1}\frac{(z-1)L(z)}{T}=\frac{0.5}{0.1}=5$, so $e_{ss}=1/K_v=0.2$.

Final Answer

$$
e_{ss}=\frac{1}{5}=0.2
$$

=== Q2-221 ===
QUESTION:
A discrete closed loop has characteristic polynomial $z^2+az+0.5$ with real $a$. Both roots lie strictly inside the unit circle exactly when $|a|$ is below a bound. Give that bound exactly.

GRADED ANSWER:
Let $p(z)=z^2+az+0.5$. For a real monic quadratic $z^2+a_1z+a_0$, both roots lie strictly inside the unit circle exactly when the Jury conditions hold:

$$
p(1)=1+a+0.5>0,\qquad p(-1)=1-a+0.5>0,\qquad |a_0|=0.5<1 .
$$

The third condition holds. The first gives $a>-1.5$ and the second gives $a<1.5$.

Check at the boundary: for $a=\pm 1.5$ the roots are $\mp 0.5$ and $\mp 1$, so one root sits on the unit circle. For $|a|<1.5$ the roots are either complex with $|z|^2=0.5<1$, or real and inside the circle.

Check at the discriminant: when $a^2<2$ the roots are complex with modulus $\sqrt{0.5}$. For $\sqrt2\le |a|<1.5$ the roots are real. For $a=1.4$ the roots are $(-1.4\pm\sqrt{1.96-2})/2$, which are complex, so take $a=1.45$ instead. The discriminant is $2.1025-2=0.1025$, so the roots are $(-1.45\pm0.32)/2$, giving $-0.565$ and $-0.885$. Both lie inside the circle.

$$
|a|<\frac{3}{2}
$$

Final Answer

$$
\frac{3}{2}
$$

=== Q2-222 ===
QUESTION:
A cart obeys $\ddot x=u$ with state $(x,\dot x)$. It is discretized with a zero-order hold and period $T=0.2$ s, giving $x[k+1]=A_dx[k]+B_du[k]$. Give the first entry of $B_d$ exactly.

GRADED ANSWER:
With state $(x,\dot x)$: $A=\begin{bmatrix}0&1\\0&0\end{bmatrix}$, $B=\begin{bmatrix}0\\1\end{bmatrix}$.

Since $A^2=0$, $e^{A\tau}=I+A\tau=\begin{bmatrix}1&\tau\\0&1\end{bmatrix}$, so $e^{A\tau}B=\begin{bmatrix}\tau\\1\end{bmatrix}$.

Zero-order hold: 
$$
B_d=\int_0^T e^{A\tau}B\,d\tau=\begin{bmatrix}T^2/2\\ T\end{bmatrix}.
$$

With $T=0.2$: first entry $=0.04/2=0.02$.

**Final Answer**

$$
(B_d)_1=\frac{T^2}{2}=\frac{1}{50}=0.02
$$

=== Q2-223 ===
QUESTION:
For $G(s)=\dfrac{5(s+2)}{(s+1)(s+4)}$, give the DC gain $G(0)$ exactly.

GRADED ANSWER:
The DC gain is the transfer function evaluated at $s=0$. The pole at $s=-1$ and the pole at $s=-4$ are both in the open left half-plane, so $G(0)$ is finite and is the steady-state gain of the stable system.

$$
G(0)=\frac{5(0+2)}{(0+1)(0+4)}=\frac{10}{4}=\frac{5}{2}
$$

Final Answer

$$
G(0)=\frac{5}{2}
$$

=== Q2-224 ===
QUESTION:
A zero-order hold with period $T=0.02$ s is approximated as a pure half-sample delay $e^{-sT/2}$. Give the phase lag it adds at $10$ rad/s, in degrees, to 4 significant figures.

GRADED ANSWER:
The delay $e^{-sT/2}$ evaluated at $s=j\omega$ is $e^{-j\omega T/2}$. It has unit magnitude and phase $-\omega T/2$.

With $\omega = 10$ rad/s and $T = 0.02$ s, the delay is $T/2 = 0.01$ s, so the phase is $-10 \times 0.01 = -0.1$ rad.

In degrees: $0.1 \times 180/\pi = 5.72958^\circ$.

Final answer:

$$
\phi = -\frac{\omega T}{2}\cdot\frac{180}{\pi} \approx -5.730^\circ
$$

The phase lag is about $5.730^\circ$.

=== Q2-225 ===
QUESTION:
A plant $G(s)=\dfrac{1}{s+1}$ is in the forward path and a sensor $H(s)=\dfrac{s+5}{s+10}$ is in the negative feedback path. The closed-loop transfer function $G/(1+GH)$ has one finite zero. Give it exactly.

GRADED ANSWER:
Compute the closed-loop transfer function:

$$
\frac{G}{1+GH}=\frac{\frac{1}{s+1}}{1+\frac{1}{s+1}\cdot\frac{s+5}{s+10}}
$$

Multiply numerator and denominator by $(s+1)(s+10)$:

$$
\frac{G}{1+GH}=\frac{s+10}{(s+1)(s+10)+(s+5)}=\frac{s+10}{s^2+12s+15}
$$

The numerator has a single root at $s=-10$. This is not cancelled, because $s=-10$ gives $100-120+15=-5\neq 0$ in the denominator. The sensor's pole therefore becomes the closed-loop zero.

**Final Answer**

The finite closed-loop zero is

$$
s=-10
$$

=== Q2-226 ===
QUESTION:
A realization of the root-locus plant $1/[s(s+1)(s+5)]$ has state $(x,\dot x,\ddot x)$ and dynamics $\dddot x+6\ddot x+5\dot x=u$. An observer uses the known input $u$ and only the velocity output $y=\dot x$. Can a constant output injection make every state estimation error decay exponentially? Justify by identifying an indistinguishable error trajectory.

GRADED ANSWER:
No. Consider two plant trajectories driven by the same input whose initial positions differ by $c\ne 0$ and whose initial velocities and accelerations agree. Their state difference stays at $(c,0,0)^\top$ for all time, so they produce identical velocity measurements.

For this error trajectory, the output residual is identically zero. Any constant output injection therefore vanishes, leaving the position error fixed at $c$. The unobservable mode at $s=0$ prevents exponential convergence of the full state error.

=== Q2-227 ===
QUESTION:
Write $G(s)=\dfrac{8}{2s+4}$ in the form $\dfrac{K}{\tau s+1}$. Report the ordered pair $(K,\tau)$ with $\tau$ in seconds. Give exact values.

GRADED ANSWER:
Divide numerator and denominator by 4 so the constant term in the denominator becomes 1:

$$
G(s)=\frac{8}{2s+4}=\frac{8/4}{(2/4)s+1}=\frac{2}{0.5s+1}
$$

So the DC gain is $K=2$ and the time constant is $\tau=\tfrac12$ s.

Check: $G(0)=8/4=2$, and the pole is at $s=-2=-1/\tau$, so $\tau=1/2$. Both agree.

**Final answer**

$$
(K,\tau)=\left(2,\ \tfrac{1}{2}\ \text{s}\right)
$$

=== Q2-228 ===
QUESTION:
A control loop contains a pure time delay $e^{-0.1s}$ (time in seconds). Give the phase lag the delay adds at $5$ rad/s, in degrees, to 4 significant figures.

GRADED ANSWER:
The delay $e^{-0.1s}$ evaluated at $s=j\omega$ is $e^{-j0.1\omega}$. Its magnitude is 1 and its phase is $-0.1\omega$ radians.

At $\omega = 5$ rad/s the phase is $-0.1 \times 5 = -0.5$ rad.

Converting to degrees:

$$
0.5\ \text{rad} \times \frac{180^\circ}{\pi} = 28.6479^\circ
$$

The delay adds a phase lag of

$$
28.65^\circ
$$

=== Q2-229 ===
QUESTION:
A plant $P(s)=\dfrac{1}{s+2}$ is controlled by $C(s)=\dfrac{4}{s}$ in unity negative feedback, and a disturbance $d$ adds at the plant input. With the reference at zero, give $Y(s)/D(s)$ as a single reduced fraction in $s$.

GRADED ANSWER:
With the reference at zero and the disturbance $d$ entering at the plant input, the loop gives

$$
Y = P\,(d - C\,Y) \;\Rightarrow\; Y(1 + PC) = P\,D \;\Rightarrow\; \frac{Y}{D} = \frac{P}{1+PC}.
$$

Substitute $P = \dfrac{1}{s+2}$ and $C = \dfrac{4}{s}$:

$$
\frac{Y}{D} = \frac{\dfrac{1}{s+2}}{1 + \dfrac{4}{s(s+2)}} = \frac{\dfrac{1}{s+2}}{\dfrac{s(s+2)+4}{s(s+2)}} = \frac{s}{s^2+2s+4}.
$$

The numerator $s$ and the denominator $s^2+2s+4$ share no common factor, so the fraction is already reduced.

**Final Answer**

$$
\frac{Y(s)}{D(s)} = \frac{s}{s^2+2s+4}
$$

=== Q2-230 ===
QUESTION:
A delay $e^{-0.4s}$ is replaced by its first-order Pade approximation $\dfrac{1-s\tau/2}{1+s\tau/2}$ with $\tau=0.4$. Give the location of the zero of this approximation exactly.

GRADED ANSWER:
The approximation is

$$
\frac{1-s\tau/2}{1+s\tau/2}, \qquad \tau = 0.4,
$$

so $\tau/2 = 0.2$ and the approximation is $\dfrac{1-0.2s}{1+0.2s}$.

The zero is where the numerator vanishes, so $1 - 0.2s = 0$. This gives $s = 1/0.2 = 5$. This is a right-half-plane zero. The pole is at $s=-5$.

Final Answer

$$
s = \frac{2}{\tau} = 5
$$

The zero of the approximation is at $s = 5$ (in the right half-plane).

=== Q2-231 ===
QUESTION:
Call a stable rational transfer function minimum phase when all its poles and zeros lie in the open left half-plane. True or false: $G(s)=\dfrac{s-2}{(s+1)(s+3)}$ is minimum phase because both of its poles are in the open left half-plane. Answer true or false.

GRADED ANSWER:
The definition given requires all poles AND all zeros to lie in the open left half-plane.

For $G(s)=\dfrac{s-2}{(s+1)(s+3)}$:

- Poles: $s=-1$ and $s=-3$. Both are in the open left half-plane, so $G$ is stable.
- Zero: $s=2$. This is in the right half-plane, so the zero condition fails.

Having both poles in the open left half-plane is necessary but not sufficient. The zero at $s=2$ makes $G$ non-minimum phase. The stated reason ("because both of its poles are in the open left half-plane") is therefore insufficient, and the claim is false.

**Final Answer**

False.

$$
\text{False: the zero at } s=2 \text{ lies in the right half-plane, so } G \text{ is not minimum phase.}
$$

=== Q2-232 ===
QUESTION:
A unity negative feedback loop has DC loop gain $L(0)=4$. Give the DC value of the complementary sensitivity $T=L/(1+L)$ exactly.

GRADED ANSWER:
At DC, $s=0$, so the loop gain is $L(0)=4$. Substitute it into the definition of the complementary sensitivity:

$$
T(0)=\frac{L(0)}{1+L(0)}=\frac{4}{1+4}
$$

$$
T(0)=\frac{4}{5}
$$

Check: the sensitivity is $S(0)=\frac{1}{1+L(0)}=\frac{1}{5}$, and $S+T=1$ gives $T(0)=1-\frac{1}{5}=\frac{4}{5}$, which agrees.

Final answer:

$$
T(0)=\frac{4}{5}
$$

=== Q2-233 ===
QUESTION:
A system with zero initial conditions obeys $\ddot y+3\dot y+2y=\dot u+4u$. Its transfer function $Y(s)/U(s)$ has one finite zero. Give it exactly.

GRADED ANSWER:
Take Laplace transforms with zero initial conditions:

$$
(s^2+3s+2)\,Y(s)=(s+4)\,U(s)
$$

so

$$
\frac{Y(s)}{U(s)}=\frac{s+4}{s^2+3s+2}=\frac{s+4}{(s+1)(s+2)}.
$$

The numerator $s+4$ vanishes at $s=-4$. The denominator factors have roots $-1$ and $-2$, so no pole-zero cancellation occurs. The only finite zero is at $s=-4$.

**Final answer:**

$$
s=-4
$$

=== Q2-234 ===
QUESTION:
A measured disturbance $d$ affects the output through $P_d(s)=\dfrac{1}{s+3}$ and the control input acts through $P(s)=\dfrac{2}{s+1}$, so $Y=Pu+P_dd$. The ideal feedforward $u=F(s)d$ with $F=-P_d/P$ cancels $d$. Give $F(0)$ exactly.

GRADED ANSWER:
Perfect cancellation requires $Pu + P_d d = 0$ with $u = Fd$, so $PF + P_d = 0$ and

$$
F(s) = -\frac{P_d(s)}{P(s)} = -\frac{1/(s+3)}{2/(s+1)} = -\frac{s+1}{2(s+3)}.
$$

Evaluating at $s=0$:

$$
F(0) = -\frac{1}{2\cdot 3} = -\frac{1}{6}.
$$

**Final Answer**

$$
F(0) = -\frac{1}{6}
$$

=== Q2-235 ===
QUESTION:
Blocks $G_1=\dfrac{1}{s+1}$ and $G_2=\dfrac{2}{s+3}$ are connected in parallel (their outputs add), and the sum drives $G_3=\dfrac{1}{s}$ in series. Give the overall transfer function as a single reduced fraction in $s$.

GRADED ANSWER:
The parallel connection adds the outputs, so the parallel sum is

$$
G_1+G_2=\frac{1}{s+1}+\frac{2}{s+3}=\frac{(s+3)+2(s+1)}{(s+1)(s+3)}=\frac{3s+5}{(s+1)(s+3)}.
$$

The series connection with $G_3=\frac{1}{s}$ multiplies by $\frac{1}{s}$:

$$
G(s)=\frac{3s+5}{s(s+1)(s+3)}.
$$

Reduction check: the numerator $3s+5$ has its root at $s=-5/3$. That is not a root of $s$, $s+1$ or $s+3$, so there is no common factor and the fraction is fully reduced.

Expanded denominator: $s(s+1)(s+3)=s(s^2+4s+3)=s^3+4s^2+3s$.

Final Answer

$$
G(s)=\frac{3s+5}{s^3+4s^2+3s}
$$

=== Q2-236 ===
QUESTION:
The scalar system $\dot x=-x+x^3$ has the equilibrium $x=0$. Find the largest $r>0$ such that every initial condition with $|x(0)|<r$ gives a solution that tends to zero. Give $r$ exactly.

GRADED ANSWER:
Factor the vector field: $\dot x = -x + x^3 = x(x^2-1) = x(x-1)(x+1)$.

Equilibria: $x=0$, $x=1$, $x=-1$.

Sign analysis:
- For $0<x<1$: $x>0$ and $x^2-1<0$, so $\dot x<0$. The solution decreases monotonically toward $0$.
- For $-1<x<0$: $x<0$ and $x^2-1<0$, so $\dot x>0$. The solution increases monotonically toward $0$.
- For $|x|>1$: $\dot x$ has the same sign as $x$, so the solution moves away from the origin, and it blows up in finite time. Explicitly, $x(t)^2 = \dfrac{x_0^2 e^{-2t}}{1 - x_0^2(1-e^{-2t})}$, whose denominator vanishes at a finite time when $x_0^2>1$.
- For $|x_0|=1$: the solution stays at the equilibrium $\pm1$ and does not tend to zero.

Solutions starting in $(-1,1)$ cannot cross the equilibria $\pm1$. They are bounded and monotone, so they converge to an equilibrium in $[-1,1]$. Since $\dot x \neq 0$ on $(-1,0)\cup(0,1)$, the limit must be $0$.

Hence every initial condition with $|x(0)|<1$ tends to zero. For any $r>1$, the initial condition $x(0)=1$ (with $|x(0)|<r$) does not tend to zero. So the largest such $r$ is $1$.

Final answer:

$$
r = 1
$$

=== Q2-237 ===
QUESTION:
A forward path $G(s)=\dfrac{10}{s(s+2)}$ is closed by negative feedback through a sensor $H(s)=\dfrac{1}{s+5}$. Give the closed-loop characteristic polynomial as a monic polynomial in $s$.

GRADED ANSWER:
With negative feedback through the sensor, the loop transfer function is $L(s)=G(s)H(s)=\dfrac{10}{s(s+2)(s+5)}$.

The closed-loop characteristic equation is $1+G(s)H(s)=0$. Clearing denominators gives $s(s+2)(s+5)+10=0$.

Expand the product: $s(s+2)(s+5)=s(s^2+7s+10)=s^3+7s^2+10s$.

Adding 10 gives the characteristic polynomial. It is already monic.

The closed-loop characteristic polynomial is

$$
s^3+7s^2+10s+10
$$

=== Q2-238 ===
QUESTION:
A system with zero initial conditions has transfer function $G(s)=\dfrac{1}{(s+1)^2}$. Every bounded input with $|u(t)|\leq 1$ for all $t$ produces an output with $|y(t)|\leq M$ for all $t$. Give the smallest such constant $M$ exactly.

GRADED ANSWER:
The impulse response is $h(t)=t e^{-t}$ for $t\ge 0$, which is nonnegative.

With zero initial conditions, $y(t)=\int_0^t h(\tau)u(t-\tau)\,d\tau$. So $|y(t)|\le \int_0^t h(\tau)\,d\tau \le \int_0^\infty h(\tau)\,d\tau=\|h\|_1$.

Because $h\ge 0$, the integral equals $G(0)$:

$$
\|h\|_1=\int_0^\infty t e^{-t}\,dt = 1 = G(0).
$$

The bound is sharp. Take $u(t)=1$ for $t\ge 0$. Then $y(t)=1-(1+t)e^{-t}$, which tends to 1 as $t\to\infty$. No finite $M<1$ works, since $y(t)$ gets arbitrarily close to 1. The supremum is not attained, because $y(t)<1$ for every $t$. The smallest valid constant is still $M=1$.

Final answer:

$$
M=1
$$

=== Q2-239 ===
QUESTION:
A stable system has $\dot x=Ax+Bu$, $y=Cx$ with $A$ having rows $(-1,0)$ and $(1,-2)$, $B=(1,0)^T$ and $C=(0,1)$. Give its DC gain exactly.

GRADED ANSWER:
The DC gain is $G(0) = -CA^{-1}B$, which exists because $A$ is stable (eigenvalues $-1$ and $-2$).

Steady state for a constant input $u$ means $\dot x = 0$:

- Row 1: $-x_1 + u = 0$, so $x_1 = u$.
- Row 2: $x_1 - 2x_2 = 0$, so $x_2 = u/2$.

The output is $y = x_2 = u/2$.

Check with the formula. $\det A = 2$ and
$$
A^{-1} = \begin{pmatrix} -1 & 0 \\ -\tfrac12 & -\tfrac12 \end{pmatrix}.
$$
Then $A^{-1}B = (-1, -\tfrac12)^T$, so $CA^{-1}B = -\tfrac12$ and $-CA^{-1}B = \tfrac12$.

Check with the transfer function: $G(s) = \dfrac{1}{(s+1)(s+2)}$, so $G(0) = \tfrac12$.

**Final Answer**

$$
G(0) = -CA^{-1}B = \frac{1}{2}
$$

=== Q2-240 ===
QUESTION:
A loop $L(s)=K/s$ with $K>0$ must satisfy the sensitivity specification $|S(j1)|\leq 0.1$ at $1$ rad/s, where $S=1/(1+L)$. Give the smallest admissible $K$ exactly.

GRADED ANSWER:
With $L(s)=K/s$, the sensitivity is
$$
S(s)=\frac{1}{1+K/s}=\frac{s}{s+K}.
$$

At $s=j1$:
$$
|S(j1)|=\frac{|j|}{|K+j|}=\frac{1}{\sqrt{K^2+1}}.
$$

The specification $|S(j1)|\le 0.1$ becomes
$$
\frac{1}{\sqrt{K^2+1}}\le \frac{1}{10}
\iff K^2+1\ge 100
\iff K^2\ge 99.
$$

Since $K>0$, this gives $K\ge\sqrt{99}$. The bound is attained at equality, so the smallest admissible gain exists.

Final answer:
$$
K_{\min}=\sqrt{99}=3\sqrt{11}\approx 9.95
$$
