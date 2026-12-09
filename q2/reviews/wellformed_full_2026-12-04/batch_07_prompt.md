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

=== Q2-241 ===
QUESTION:
A scalar sampled system obeys $x[k+1]=\frac{1}{2}x[k]$. Its quadratic Lyapunov function $V=Px^2$ satisfies the discrete Lyapunov equation $aPa-P=-1$ with $a=\frac{1}{2}$. Give the exact value of $P$.

GRADED ANSWER:
With $a=\frac{1}{2}$, the discrete Lyapunov equation $aPa-P=-1$ becomes

$$
a^2P-P=-1 \;\Rightarrow\; \left(\tfrac{1}{4}-1\right)P=-1 \;\Rightarrow\; -\tfrac{3}{4}P=-1 .
$$

Solving for $P$:

$$
P=\frac{4}{3}
$$

Check: $V[k+1]-V[k]=P\left(\tfrac14-1\right)x^2=-x^2$, as required, and $P>0$.

=== Q2-242 ===
QUESTION:
Block $G_1=\dfrac{1}{s+1}$ has its own negative feedback loop with gain $H_1=2$, and block $G_2=\dfrac{1}{s}$ has its own negative feedback loop with gain $H_2=3$. The two closed inner loops are connected in cascade with no outer loop. Give the overall transfer function as a single reduced fraction in $s$.

GRADED ANSWER:
Each inner loop has negative feedback, so its closed-loop transfer function is $G/(1+GH)$.

Loop 1:

$$
T_1=\frac{\frac{1}{s+1}}{1+\frac{2}{s+1}}=\frac{1}{s+1+2}=\frac{1}{s+3}
$$

Loop 2:

$$
T_2=\frac{\frac{1}{s}}{1+\frac{3}{s}}=\frac{1}{s+3}
$$

The loops are in cascade with no outer loop, so the overall transfer function is the product:

$$
T=T_1T_2=\frac{1}{(s+3)^2}
$$

Final answer:

$$
T(s)=\frac{1}{s^2+6s+9}
$$

=== Q2-243 ===
QUESTION:
A closed loop has characteristic polynomial $s^3+a s^2+4s+2$ with real parameter $a>0$. Find the infimum of the values of $a$ for which the closed loop is asymptotically stable. Give the exact value.

GRADED ANSWER:
For the cubic $s^3+a_2 s^2+a_1 s+a_0$ with $a_2=a$, $a_1=4$, $a_0=2$, the Routh-Hurwitz conditions for asymptotic stability are $a_2>0$, $a_0>0$ and $a_2 a_1 > a_0$.

The first two hold for $a>0$. The third gives $4a>2$, so $a>\tfrac12$.

Routh array check:

- Row $s^3$: $1,\ 4$
- Row $s^2$: $a,\ 2$
- Row $s^1$: $(4a-2)/a$
- Row $s^0$: $2$

The first column is positive exactly when $a>\tfrac12$.

At $a=\tfrac12$ the polynomial is $s^3+\tfrac12 s^2+4s+2=(s+\tfrac12)(s^2+4)$. It has roots $\pm 2j$ on the imaginary axis, so it is not asymptotically stable. The stable set is therefore $a>\tfrac12$, and its infimum is not attained.

Final Answer

$$
\inf a = \frac{1}{2}
$$

=== Q2-244 ===
QUESTION:
A pure integrator has transfer function $G(s)=1/s$ and impulse response $h(t)=1$ for $t\geq 0$. True or false: the integrator is BIBO stable because its impulse response is bounded. Answer true or false.

GRADED ANSWER:
BIBO stability requires the impulse response to be absolutely integrable:

$$
\int_0^\infty |h(t)|\,dt < \infty .
$$

Boundedness of $h(t)$ alone is not sufficient. For the integrator, $h(t)=1$ for $t\ge 0$, so

$$
\int_0^\infty |h(t)|\,dt = \int_0^\infty 1\,dt = \infty .
$$

The integral diverges, so the integrator is not BIBO stable. A concrete counterexample is the bounded input $u(t)=1$ (a unit step). It produces the output

$$
y(t)=\int_0^t u(\tau)\,d\tau = t ,
$$

which grows without bound. Equivalently, the pole at $s=0$ lies on the imaginary axis, not in the open left half-plane.

The statement is false.

**Final Answer**

$$
\text{False}
$$

=== Q2-245 ===
QUESTION:
For $\dot x=Ax$ with $A$ having rows $(0,1)$ and $(-2,-3)$, let $P$ be the symmetric solution of the Lyapunov equation $A^TP+PA=-I$. Give the exact value of the entry $P_{11}$ (first row, first column).

GRADED ANSWER:
Let $P=\begin{pmatrix}a&b\\b&c\end{pmatrix}$ and $A=\begin{pmatrix}0&1\\-2&-3\end{pmatrix}$.

Compute $PA=\begin{pmatrix}-2b & a-3b\\ -2c & b-3c\end{pmatrix}$, and $A^TP=(PA)^T$.

So $A^TP+PA$ has entries:
- (1,1): $-4b=-1$, so $b=\tfrac14$.
- (1,2): $a-3b-2c=0$.
- (2,2): $2b-6c=-1$, so $c=\tfrac14$.

Then $a=3b+2c=\tfrac34+\tfrac12=\tfrac54$.

Check: $A$ has eigenvalues $-1,-2$ (stable), so the solution is unique. Also $P\succ0$, since $\det P=\tfrac{5}{16}-\tfrac1{16}=\tfrac14>0$.

Final Answer

$$
P_{11}=\frac{5}{4}
$$

=== Q2-246 ===
QUESTION:
A DC motor has armature resistance $2\ \Omega$, armature inductance $0.5$ H and torque constant $0.1$ N m/A, and is driven by a constant $12$ V supply. Its armature equation is $L\,di/dt=V-Ri-K\omega$ and its torque is $\tau=Ki$. With the shaft held at stall ($\omega=0$), give the steady torque in N m exactly.

GRADED ANSWER:
At stall, $\omega = 0$, so the armature equation becomes

$$
L\frac{di}{dt} = V - Ri.
$$

This is a first-order linear equation with time constant $L/R = 0.5/2 = 0.25$ s. It is stable, so the current settles to a steady value. In steady state $di/dt = 0$, which gives

$$
i_{ss} = \frac{V}{R} = \frac{12}{2} = 6\ \text{A}.
$$

The steady torque is then

$$
\tau = K i_{ss} = 0.1 \times 6 = \frac{3}{5}\ \text{N m}.
$$

Final answer:

$$
\tau = \frac{3}{5}\ \text{N m} = 0.6\ \text{N m}
$$

=== Q2-247 ===
QUESTION:
A first-order system starting at rest receives a step input. Its output settles at $8$ and passes through $4$ at $t=2$ s. Assuming the first-order form $y(t)=y_\infty(1-e^{-t/\tau})$, give the exact time constant $\tau$ in seconds.

GRADED ANSWER:
Given $y_\infty = 8$ and $y(2)=4$:

$$
4 = 8\left(1-e^{-2/\tau}\right) \;\Rightarrow\; e^{-2/\tau} = \tfrac{1}{2} \;\Rightarrow\; \frac{2}{\tau} = \ln 2 .
$$

Therefore

$$
\tau = \frac{2}{\ln 2}\ \text{s} \approx 2.885\ \text{s}
$$

=== Q2-248 ===
QUESTION:
A stable minimum phase first-order system with positive DC gain has an asymptotic Bode magnitude plot that is flat at $20$ dB below $2$ rad/s and falls at $-20$ dB/decade above $2$ rad/s. Give its transfer function $G(s)$ exactly.

GRADED ANSWER:
A stable, minimum phase, first-order system with positive DC gain has the form

$$
G(s) = \frac{K}{\tau s + 1}, \qquad K > 0,\ \tau > 0.
$$

The low-frequency asymptote is flat at $20\log_{10}K$ dB. Setting this equal to $20$ dB gives $K = 10$.

The magnitude starts falling at $-20$ dB/decade at the corner frequency $1/\tau$. The corner is at $2$ rad/s, so $\tau = 1/2$.

Therefore

$$
G(s) = \frac{10}{\frac{s}{2} + 1} = \frac{20}{s + 2}.
$$

Check: $G(0) = 10$, which is $20$ dB. The pole is at $s=-2$, so the system is stable. There are no zeros, so it is minimum phase. Above $2$ rad/s, $|G| \approx 20/\omega$, which falls at $-20$ dB/decade.

**Final Answer**

$$
G(s) = \frac{20}{s+2}
$$

=== Q2-249 ===
QUESTION:
An integrating plant $\dot y=w$ is driven through an actuator with a dead zone: $w=0$ when $|v|\leq 0.5$, $w=v-0.5$ when $v>0.5$, and $w=v+0.5$ when $v<-0.5$. The controller is $v=2(r-y)$ with a constant reference. The output can come to rest anywhere the actuator output is zero. Give the largest possible magnitude of the steady-state error $r-y$ exactly.

GRADED ANSWER:
At rest, $\dot y = w = 0$, which requires $|v| \leq 0.5$ (the dead zone).

With $v = 2(r-y) = 2e$, the condition is $|2e| \leq 0.5$, so $|e| \leq 0.25$.

Every error in this range is an equilibrium, because $w=0$ there and $y$ stays put. Outside the range, $w \neq 0$ and $y$ keeps moving toward $r$ (for $e>0.25$, $w = 2e - 0.5 > 0$ and $\dot y > 0$ reduces $e$). The error therefore converges to the edge of the dead zone at worst, and the largest possible steady-state error magnitude is the boundary value.

**Final Answer**

$$
\max |r-y|_{ss} = \frac{1}{4}
$$

=== Q2-250 ===
QUESTION:
An unforced nonlinear system obeys $\dot x=x-x^3$. How many equilibria does it have on the real line? Give one integer.

GRADED ANSWER:
Equilibria satisfy $f(x)=x-x^3=0$.

Factor:

$$
x - x^3 = x(1-x^2) = x(1-x)(1+x) = 0
$$

The real roots are $x=-1$, $x=0$ and $x=1$. Each is a simple root, and there are no other real roots.

**Final answer**

$$
3
$$

=== Q2-251 ===
QUESTION:
A static actuator has output $y=u^3$. At the operating point $u_0=2$ its local gain is $dy/du$. A scheduled controller gain $K_c$ in series must make the local loop gain $K_c\,dy/du$ equal to $6$. Give $K_c$ exactly.

GRADED ANSWER:
The local gain of the actuator is

$$
\frac{dy}{du} = 3u^2
$$

At $u_0 = 2$ this gives $3(2)^2 = 12$.

The loop gain condition is $K_c \cdot 12 = 6$, so $K_c = 6/12 = 1/2$.

Final answer:

$$
K_c = \frac{1}{2}
$$

=== Q2-252 ===
QUESTION:
A digital controller computes $y[k]=0.6\,y[k-1]+0.2\,u[k]+0.4\,u[k-1]$ with zero initial conditions. Give its transfer function $Y(z)/U(z)$ as a single ratio of polynomials in $z$.

GRADED ANSWER:
Take the z-transform of the difference equation with zero initial conditions, using the delay property that x[k-1] maps to z^{-1}X(z).

$$
Y(z) = 0.6\,z^{-1}Y(z) + 0.2\,U(z) + 0.4\,z^{-1}U(z)
$$

Collect the Y terms on the left.

$$
\left(1 - 0.6\,z^{-1}\right)Y(z) = \left(0.2 + 0.4\,z^{-1}\right)U(z)
$$

Divide, then multiply the numerator and denominator by z to clear the negative powers.

$$
\frac{Y(z)}{U(z)} = \frac{0.2 + 0.4\,z^{-1}}{1 - 0.6\,z^{-1}} = \frac{0.2z + 0.4}{z - 0.6}
$$

Check: the pole is at z = 0.6 and the zero is at z = -2. The DC gain is H(1) = 0.6/0.4 = 1.5. Setting y and u constant in the difference equation gives y = 0.6y + 0.6u, so y = 1.5u. The two agree.

**Final Answer**

$$
\frac{Y(z)}{U(z)} = \frac{0.2z + 0.4}{z - 0.6}
$$

=== Q2-253 ===
QUESTION:
A discrete system $H(z)=\dfrac{0.5}{z-0.5}$ with zero initial conditions is driven by a unit step applied at $k=0$. Give the output $y[3]$ exactly.

GRADED ANSWER:
Since $H(z)=\dfrac{0.5}{z-0.5}$, the difference equation is
$$
y[k+1]=0.5\,y[k]+0.5\,u[k],\qquad y[0]=0 .
$$

Recursion with $u[k]=1$ for $k\ge 0$:

- $y[1]=0.5\cdot 0+0.5=0.5$
- $y[2]=0.5\cdot 0.5+0.5=0.75$
- $y[3]=0.5\cdot 0.75+0.5=0.875$

Check with the z-transform. For a unit step, $U(z)=\dfrac{z}{z-1}$, so
$$
\frac{Y(z)}{z}=\frac{0.5}{(z-0.5)(z-1)}=\frac{1}{z-1}-\frac{1}{z-0.5}.
$$
This gives $y[k]=1-0.5^k$, and $y[3]=1-\tfrac18=\tfrac78$, which matches the recursion.

**Final Answer**

$$
y[3]=\frac{7}{8}
$$

=== Q2-254 ===
QUESTION:
A system matrix $A$ has rows $(1,2)$ and $(3,4)$. After a change of coordinates $z=T^{-1}x$ with an invertible $T$, the new system matrix is $T^{-1}AT$. Give $\det(T^{-1}AT)$ exactly.

GRADED ANSWER:
Determinant is multiplicative, so

$$
\det(T^{-1}AT)=\det(T^{-1})\det(A)\det(T)=\frac{1}{\det T}\det(A)\det T=\det A .
$$

For $A=\begin{pmatrix}1&2\\3&4\end{pmatrix}$, $\det A = 1\cdot 4 - 2\cdot 3 = -2$.

Final Answer

$$
\det(T^{-1}AT) = -2
$$

=== Q2-255 ===
QUESTION:
For $G(s)=\dfrac{100}{(s+1)(s+10)}$, give the low-frequency (DC) gain in dB, exactly.

GRADED ANSWER:
The DC gain is G(0) = 100/((0+1)(0+10)) = 100/10 = 10.

In dB: 20 log10(10) = 20 dB.

Both poles (s = -1 and s = -10) are in the open left half-plane, so the system is stable and G(0) is the true steady-state gain. There are no integrators, so the low-frequency asymptote is flat.

**Final Answer**

$$
20\log_{10}|G(0)| = 20\log_{10}(10) = 20\ \text{dB}
$$

=== Q2-256 ===
QUESTION:
For $G(s)=\dfrac{10(s+1)}{s^2(s+10)}$, give the slope of the asymptotic Bode magnitude plot at very high frequency, in dB/decade, as an exact integer.

GRADED ANSWER:
At very high frequency, $G(s)=\dfrac{10(s+1)}{s^2(s+10)}$ behaves like $\dfrac{10\,s}{s^3}=\dfrac{10}{s^2}$.

The relative degree is the denominator degree minus the numerator degree, which is $3-1=2$. Each pole in excess of the zeros contributes $-20$ dB/decade, so the high-frequency slope is $-40$ dB/decade.

Check with the asymptotes. Below $\omega=1$ the double integrator gives $-40$ dB/decade. The zero at $1$ adds $+20$, so the slope is $-20$ between $\omega=1$ and $\omega=10$. The pole at $10$ adds $-20$, so the slope is $-40$ for $\omega>10$.

$$
-40
$$

=== Q2-257 ===
QUESTION:
A compensator is $C(s)=\dfrac{10(s+1)}{s+10}$. Give its high-frequency gain, the limit of $|C(j\omega)|$ as $\omega\to\infty$, as an exact number.

GRADED ANSWER:
For $C(s)=\dfrac{10(s+1)}{s+10}$, the numerator and denominator have the same degree. As $s=j\omega$ with $\omega\to\infty$, the dominant terms are $10s$ over $s$, so

$$
\lim_{\omega\to\infty} C(j\omega) = 10.
$$

Check with the magnitude:

$$
|C(j\omega)| = \frac{10\sqrt{\omega^2+1}}{\sqrt{\omega^2+100}} \to 10 \quad (\omega\to\infty).
$$

(The DC gain is $C(0)=1$, so the compensator is a lead compensator whose gain rises from 1 to 10.)

**Final Answer**

$$
\lim_{\omega\to\infty}|C(j\omega)| = 10
$$

=== Q2-258 ===
QUESTION:
The type-1 loop $L(s)=\dfrac{20}{s(s+5)}$ has a low-frequency asymptote on its Bode magnitude plot that is a straight line of slope $-20$ dB/decade. At what frequency, in rad/s, does this low-frequency asymptote cross $0$ dB? Give the exact value.

GRADED ANSWER:
For $\omega \ll 5$, the factor $(s+5)$ is approximately $5$, so

$$
L(j\omega) \approx \frac{20}{5\, j\omega} = \frac{4}{j\omega}.
$$

The low-frequency asymptote therefore has magnitude

$$
|L|_{\text{asym}} = \frac{4}{\omega},
$$

which is a line of slope $-20$ dB/decade. It crosses $0$ dB when $4/\omega = 1$.

**Final Answer**

$$
\omega = 4\ \text{rad/s}
$$

=== Q2-259 ===
QUESTION:
A unity negative feedback loop has $L(s)=\dfrac{100}{(s+1)(s+2)(s+3)}$, which has no open-loop right half-plane poles. Give the net number of clockwise encirclements of the point $-1$ by the Nyquist plot of $L$ over the full Nyquist contour.

GRADED ANSWER:
**Setup.** The closed-loop characteristic polynomial is

$$
(s+1)(s+2)(s+3)+100 = s^3+6s^2+11s+106 .
$$

**Routh test.** For a cubic $s^3+a_2s^2+a_1s+a_0$, stability needs $a_2a_1>a_0$. Here $6\cdot 11=66<106$, so the closed loop is unstable. The first column of the Routh array is $1,\ 6,\ (66-106)/6<0,\ 106$. It has two sign changes, so there are $Z=2$ closed-loop poles in the right half-plane.

**Nyquist plot check.** The phase of $L(j\omega)$ reaches $-180^\circ$ when $\omega^2=11$. There $|L| = 100/\sqrt{(1+11)(4+11)(9+11)} = 100/60 \approx 1.667$, so the plot crosses the negative real axis at $-1.667$, to the left of $-1$. Also $L(0)=100/6\approx 16.7$. The plot therefore encircles $-1$.

**Nyquist criterion.** $N = Z - P$, with $N$ counted clockwise, $Z=2$ and $P=0$. This gives $N = 2$.

The Nyquist plot makes two net clockwise encirclements of $-1$, which matches the two unstable closed-loop poles.

**Final Answer**

$$
N = 2
$$

=== Q2-260 ===
QUESTION:
A standard second-order closed loop $T(s)=\dfrac{\omega_n^2}{s^2+2\zeta\omega_n s+\omega_n^2}$ has damping ratio $\zeta=0.3$. Give its resonant peak, the maximum of $|T(j\omega)|$ over $\omega$, as a plain ratio to 4 significant figures.

GRADED ANSWER:
1.747

=== Q2-261 ===
QUESTION:
For the positive gain root locus of $1+K\,\dfrac{s^2+4s+8}{s(s+4)}=0$, define the arrival angle at the zero $z_0=-2+2j$ as the angle of $s-z_0$, measured counterclockwise from the positive real axis in degrees in $(-180,180]$, for locus points $s$ approaching $z_0$ as $K\to\infty$. Give the exact arrival angle.

GRADED ANSWER:
The exact arrival angle is $\boxed{-90^\circ}$.

Since $s^2+4s+8=(s-z_0)(s-\overline{z_0})$, the characteristic equation gives

$$
K(s-z_0)=-\frac{s(s+4)}{s-\overline{z_0}}
\;\longrightarrow\;
\frac{8}{4j}=-2j.
$$

Because $K>0$, $s-z_0$ has the same angle as $K(s-z_0)$, which tends to the negative imaginary direction.

=== Q2-262 ===
QUESTION:
For the positive gain root locus of $1+\dfrac{K}{s(s+4)}=0$, the two branches meet on the real axis and break away. Give the exact value of $K$ at the breakaway point.

GRADED ANSWER:
The breakaway gain is $\boxed{K=4}$.

The characteristic equation is $s^2+4s+K=0$, or $(s+2)^2=4-K$. The two roots coincide at $s=-2$ when $K=4$.

=== Q2-263 ===
QUESTION:
A negative gain root locus ($K<0$) has three open-loop poles and no finite zeros. Give the smallest positive angle, in degrees measured from the positive real axis, of its asymptotes.

GRADED ANSWER:
$\boxed{120^\circ}$

For a negative-gain root locus with three poles and no finite zeros, the asymptote angles are $0^\circ$, $120^\circ$, and $240^\circ$. The smallest strictly positive angle is $120^\circ$.

=== Q2-264 ===
QUESTION:
For the positive gain root locus of $1+\dfrac{K}{s(s^2+2s+2)}=0$, define the departure angle at the pole $p_0=-1+j$ as the angle of $s-p_0$, measured counterclockwise from the positive real axis in degrees in $(-180,180]$, for locus points $s$ leaving $p_0$ as $K$ increases from zero. Give the exact departure angle.

GRADED ANSWER:
The exact departure angle is $\boxed{-45^\circ}$.

Factoring the characteristic equation gives $s(s-p_0)(s-\overline{p_0})=-K$. Along the branch approaching $p_0=-1+j$,

$$
\lim_{K\to0^+}\frac{s-p_0}{K}
=-\frac{1}{p_0(p_0-\overline{p_0})}
=\frac{1-j}{4}.
$$

Since $K>0$, the departure direction is the argument of $1-j$, which is $-45^\circ$.

=== Q2-265 ===
QUESTION:
Consider $s(s+3)+K(s+1)=0$ with $K<0$. Prove that the two closed-loop poles are real and of opposite signs for every such $K$, without solving for the poles explicitly. Explain what this implies for asymptotic stability.

GRADED ANSWER:
Let $p(s)=s(s+3)+K(s+1)=s^2+(3+K)s+K$. Since $K<0$, we have $p(0)=K<0$. The leading coefficient is positive, so $p(s)\to+\infty$ as $s\to\pm\infty$.

By continuity, $p$ has a root in $(-\infty,0)$ and another in $(0,\infty)$. A quadratic has at most two roots, so these are the two closed-loop poles.

The positive pole produces an exponentially growing mode. Thus the closed-loop system is unstable for every $K<0$.

=== Q2-266 ===
QUESTION:
A unity negative feedback loop has $L(s)=\dfrac{K(s-1)}{(s+2)(s+3)}$ with positive gain $K$. Choose $K$ so that a closed-loop pole lies exactly at $s=0$. Give the exact $K$.

GRADED ANSWER:
The exact gain is $\boxed{K=6}$. A closed-loop pole at $s=0$ requires $1+L(0)=0$. Since $L(0)=-K/6$, this gives $1-K/6=0$.

=== Q2-267 ===
QUESTION:
A unity negative feedback loop has $L(s)=\dfrac{K}{s(s+2)(s+5)}$. With $K=10$, give the exact sum of the three closed-loop poles.

GRADED ANSWER:
The exact sum is $\boxed{-7}$.

The closed-loop characteristic equation is $s(s+2)(s+5)+10=0$, which expands to $s^3+7s^2+10s+10=0$. By Vieta’s formula, the sum of its three roots is $-7$.

=== Q2-268 ===
QUESTION:
Let $D(s),N(s)$ be real polynomials with $\deg D=5$, $\deg N=1$. The unique zero $z$ of $N$ satisfies $D(z)\ne0$. A root $s(K)$ of $D(s)+KN(s)=0$ tends to $z$ as $K\to+\infty$. Derive $\lim_{K\to\infty} K[s(K)-z]$ in terms of the polynomial data. Give the signed expression.

GRADED ANSWER:
Since $N$ is linear and $N(z)=0$, we have $N(s)=N'(z)(s-z)$, with $N'(z)\ne 0$. The root equation therefore gives

$$
K[s(K)-z]=-\frac{D(s(K))}{N'(z)}.
$$

As $s(K)\to z$, continuity of $D$ yields

$$
\boxed{\lim_{K\to+\infty}K[s(K)-z]=-\frac{D(z)}{N'(z)}}.
$$

=== Q2-269 ===
QUESTION:
A unity negative feedback loop has $L(s)=\dfrac{K(s+1)}{s(s+2)}$. True or false: the closed loop is asymptotically stable for every positive gain $K>0$. Answer true or false.

GRADED ANSWER:
True.

=== Q2-270 ===
QUESTION:
An undamped closed loop has characteristic polynomial $s^4+5s^2+4$. True or false: the closed loop is asymptotically stable. Answer true or false.

GRADED ANSWER:
False.

=== Q2-271 ===
QUESTION:
A closed-loop state matrix $A$ has rows $(-1,10)$ and $(0,-2)$. True or false: every eigenvalue of $A$ lies in the open left half-plane, so $\dot x=Ax$ is asymptotically stable. Answer true or false.

GRADED ANSWER:
True.

=== Q2-272 ===
QUESTION:
A loop $P(s)=\dfrac{4}{s(s+2)}$ is augmented with the lag compensator $C(s)=\dfrac{s+0.1}{s+0.01}$, so $L=CP$. Give the velocity error constant $K_v=\lim_{s\to 0} sL(s)$ exactly.

GRADED ANSWER:
$$
K_v=\lim_{s\to 0}\frac{4(s+0.1)}{(s+0.01)(s+2)}
=\frac{4(0.1)}{(0.01)(2)}
=\boxed{20}.
$$

=== Q2-273 ===
QUESTION:
A stable unity negative feedback loop has $L(s)=\dfrac{10(s+1)}{s^2(s+5)}$. The reference is the parabolic input $r(t)=t^2/2$. Give the exact steady-state value of the error $e=r-y$.

GRADED ANSWER:
The steady-state error is $\boxed{\tfrac12}$.

For unity negative feedback, $E(s)=R(s)/(1+L(s))$. Since $R(s)=1/s^3$, the final value theorem gives

$$
e_{\mathrm{ss}}
=\lim_{s\to0}sE(s)
=\lim_{s\to0}\frac{s+5}{s^2(s+5)+10(s+1)}
=\frac{5}{10}
=\frac12.
$$

=== Q2-274 ===
QUESTION:
An integrator controller $K/s$ with $K>0$ must have magnitude $0$ dB at $10$ rad/s. Give the exact gain $K$.

GRADED ANSWER:
$K=10$. A magnitude of $0$ dB is unity, so at $\omega=10$ rad/s, $\left|K/(j10)\right|=K/10=1$.

=== Q2-275 ===
QUESTION:
A signal-flow graph has nodes n1 to n6. The input R is applied at node n1 (n1 = R) and the output is Y = n6. Its directed branches, written from -> to: gain, are n1 -> n2: 1; n2 -> n3: $1/(s+1)$; n3 -> n4: $2/s$; n4 -> n5: $1/(s+2)$; n5 -> n6: 4; n6 -> n2: $-1$; n5 -> n3: $-2$; n2 -> n4: 1. Every node other than n1 takes the sum of the signals on its incoming branches. Give $Y(s)/R(s)$ as a single reduced fraction in $s$.

GRADED ANSWER:
$$
\boxed{\frac{Y(s)}{R(s)}=\frac{4(s^2+s+2)}{s^3+7s^2+10s+12}}
$$

The incoming branches give $n_2=R-Y$, $n_3=\frac{n_2}{s+1}-2n_5$, and $s(s+2)n_5=2n_3+sn_2$. Eliminating $n_3$ yields

$$
(s+1)(s^2+2s+4)n_5=(s^2+s+2)n_2.
$$

Substituting $n_5=Y/4$ and $n_2=R-Y$, then collecting the $Y$ terms, gives the fraction above.

=== Q2-276 ===
QUESTION:
A plant is known to have the form $G(s)=\dfrac{K}{s(s+a)}$ with positive constants $K$ and $a$. Two points read exactly off its Bode magnitude plot are $|G(j1)|=2\sqrt{5}$ and $|G(j2)|=5\sqrt{2}/4$, with frequencies in rad/s. Report the ordered pair $(K,a)$. Give exact values.

GRADED ANSWER:
$\boxed{(K,a)=(10,2)}$.

Since $|G(j\omega)|=\dfrac{K}{\omega\sqrt{\omega^2+a^2}}$, squaring the two given magnitudes gives

$$
K^2=20(1+a^2)=\frac{25}{2}(4+a^2).
$$

Solving yields $a^2=4$ and $K^2=100$. Both constants are positive, so $K=10$ and $a=2$.

=== Q2-277 ===
QUESTION:
Two parallel feedback paths have transfer functions $G_1=s/(s+a)$ and $G_2=a/(s+a)$, $a>0$. Each individual straight-line Bode magnitude has a corner at $a$. Explain, by adding complex transfer functions, whether the parallel sum must retain a corner there and why adding the two magnitudes in dB would give a different operation.

GRADED ANSWER:
The parallel sum has **no corner** at $\omega=a$. Parallel paths add as complex transfer functions, so

$$
G_1(j\omega)+G_2(j\omega)
=\frac{j\omega}{j\omega+a}+\frac{a}{j\omega+a}
=\frac{j\omega+a}{j\omega+a}=1.
$$

The numerator cancels the shared denominator, leaving a magnitude of $1$, or $0$ dB, at every frequency.

Adding the two dB magnitudes instead gives

$$
20\log_{10}|G_1|+20\log_{10}|G_2|
=20\log_{10}|G_1G_2|.
$$

That is the magnitude in dB of a **cascade**. In the parallel sum, the relative phase matters. At $\omega=a$, the two contributions are $(1+j)/2$ and $(1-j)/2$. Each is about $-3$ dB, but their imaginary parts cancel and their real parts add to $1$, giving $0$ dB.

=== Q2-278 ===
QUESTION:
For $L(s)=2(s+3)/[s(s-1)]$, indent the Nyquist contour around the origin by $s=\epsilon e^{j\theta}$, with $\theta$ increasing from $-\pi/2$ to $+\pi/2$. Derive the finite limiting curve $\lim_{\epsilon\downarrow0}\epsilon L(\epsilon e^{j\theta})$ as a function of $\theta$. State whether its continuously unwrapped argument increases or decreases.

GRADED ANSWER:
Substituting $s=\epsilon e^{j\theta}$ gives

$$
\epsilon L(\epsilon e^{j\theta})
=2e^{-j\theta}\frac{\epsilon e^{j\theta}+3}{\epsilon e^{j\theta}-1}
\;\longrightarrow\;-6e^{-j\theta}.
$$

The limiting curve is the left semicircle of radius $6$, running clockwise from $-6j$ through $-6$ to $+6j$. A continuous choice of argument is $\pi-\theta$, which **decreases** from $3\pi/2$ to $\pi/2$.

=== Q2-279 ===
QUESTION:
Consider the positive gain root locus of $1+K\,\dfrac{(s+1)^2}{s^3(s+10)}=0$, $K>0$. For small $K$ some closed-loop poles lie in the right half-plane, and the closed loop is asymptotically stable exactly when $K>K^*$. Report the ordered pair $(a,b)$ with $a=K^*$ and $b>0$ the frequency in rad/s at which branches cross the imaginary axis when $K=K^*$. Give exact values.

GRADED ANSWER:
$$
\boxed{(a,b)=\left(\frac{25}{4},\,\frac{\sqrt{5}}{2}\right)}
$$

The characteristic polynomial is $s^4+10s^3+Ks^2+2Ks+K$. The first column of its Routh array is

$$
1,\quad 10,\quad \frac{4K}{5},\quad 2K-\frac{25}{2},\quad K.
$$

For $K>0$, all entries are positive exactly when $K>25/4$.

At $K=25/4$, the imaginary part of the characteristic equation at $s=j\omega$ gives $2K\omega-10\omega^3=0$. The positive crossing frequency is therefore $\omega=\sqrt{K/5}=\sqrt{5}/2\ \mathrm{rad/s}$.

=== Q2-280 ===
QUESTION:
A thermal loop obeys $C\dot T=-h(T-T_a)+u$ with known positive $C,h$ and measured ambient temperature $T_a(t)$. For a differentiable reference $r(t)$ set $u=u_f-k(T-r)$, $k>0$. Design the unique $u_f(t)$ independent of $T$ for which $T=r$ is an exact trajectory whenever initialized on it.

GRADED ANSWER:
The unique feedforward input is

$$
\boxed{u_f(t)=C\dot r(t)+h\bigl(r(t)-T_a(t)\bigr).}
$$

On the desired trajectory $T=r$, the feedback term vanishes. Substituting $T=r$ and $\dot T=\dot r$ into the plant forces this value of $u_f$ at each time.

With this input, the tracking error $e=T-r$ obeys $C\dot e=-(h+k)e$. Thus $e(t_0)=0$ implies $e(t)=0$ for all $t\ge t_0$.
