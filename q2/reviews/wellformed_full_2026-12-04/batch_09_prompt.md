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

=== Q2-321 ===
QUESTION:
A square rational two-input two-output plant $G(s)$ has full normal rank. Swapping the two sensor channels gives $G_m=JG$ with $J=[0,1;1,0]$. At any finite $s_0$ where $G$ has no pole, explain whether this rewiring can create or remove a transmission zero defined by rank loss.

GRADED ANSWER:
Swapping the sensor channels can neither create nor remove a transmission zero defined by rank loss. At every finite $s_0$ where $G$ has no pole, $J$ is invertible ($J^{-1}=J$), so

$$
\operatorname{rank}G_m(s_0)=\operatorname{rank}\bigl(JG(s_0)\bigr)=\operatorname{rank}G(s_0).
$$

Both plants have normal rank $2$, so $G_m$ loses rank at $s_0$ exactly when $G$ does.

=== Q2-322 ===
QUESTION:
A digital tracking compensator uses an internal model with a monic polynomial in the forward shift $E$, where $(Er)[k]=r[k+1]$. Design the lowest-degree monic polynomial $p(E)$ that annihilates every quadratic reference sequence $r[k]=a+bk+ck^2$ identically.

GRADED ANSWER:
The lowest-degree monic polynomial is

$$
\boxed{p(E)=(E-1)^3=E^3-3E^2+3E-1.}
$$

Each application of $E-1$ takes a forward difference, so three applications annihilate every quadratic sequence.

To see why degree three is necessary, write $p(E)=\sum_j p_j E^j$. Applying it to $1$, $k$, and $k^2$ and evaluating at $k=0$ gives

$$
\sum_j p_j=0,\qquad \sum_j j p_j=0,\qquad \sum_j j^2 p_j=0.
$$

These conditions imply $p(1)=p'(1)=p''(1)=0$, so any such polynomial must contain $(E-1)^3$.

=== Q2-323 ===
QUESTION:
A periodic switched linear system spends $t_1>0$ in mode $A_1$, then $t_2>0$ in mode $A_2$, without resets. Assume the matrices commute. Give a necessary and sufficient eigenvalue condition on $t_1A_1+t_2A_2$ for exponential stability, and justify using the one-period transition matrix.

GRADED ANSWER:
The system is exponentially stable if and only if every eigenvalue $\lambda$ of $t_1A_1+t_2A_2$ satisfies $\operatorname{Re}\lambda<0$.

The one-period transition matrix is

$$
M=e^{t_2A_2}e^{t_1A_1}=e^{t_1A_1+t_2A_2},
$$

where the second equality follows from commutativity. At period boundaries the state evolves by powers $M^k$, which decay exponentially exactly when $\rho(M)<1$. The transition within each period is uniformly bounded, so this decay extends to all times. By spectral mapping, the eigenvalues of $M$ are $e^\lambda$, and $|e^\lambda|<1$ exactly when $\operatorname{Re}\lambda<0$.

=== Q2-324 ===
QUESTION:
A nonlinear servo equilibrates where $x^3+b x=u$ with $b>0$. Let $x_*$ be its equilibrium at a fixed command $u$. Derive the local sensitivity $\partial x_*/\partial b$ at fixed $u$, expressed using $x_*,b$.

GRADED ANSWER:
At fixed $u$, implicitly differentiate $x_*^3+b x_*=u$ with respect to $b$:

$$
(3x_*^2+b)\frac{\partial x_*}{\partial b}+x_*=0.
$$

Since $3x_*^2+b>0$, the local sensitivity is

$$
\boxed{\left.\frac{\partial x_*}{\partial b}\right|_u=-\frac{x_*}{3x_*^2+b}}.
$$

=== Q2-325 ===
QUESTION:
A complex-conjugate closed-loop pole pair has negative real part. All pole coordinates are multiplied by the same positive scalar $c$ through a change of time scale. Explain algebraically whether the damping ratio of the pair changes.

GRADED ANSWER:
The damping ratio is unchanged. For poles $s=-\sigma\pm j\omega_d$, with $\sigma>0$, the damping ratio is

$$
\zeta=\frac{\sigma}{\sqrt{\sigma^2+\omega_d^2}}.
$$

After scaling both coordinates by $c>0$, it becomes

$$
\zeta'=\frac{c\sigma}{\sqrt{c^2\sigma^2+c^2\omega_d^2}}
=\frac{c\sigma}{c\sqrt{\sigma^2+\omega_d^2}}
=\zeta.
$$

The real-part magnitude and the pole magnitude scale by the same factor, so their ratio stays constant.

=== Q2-326 ===
QUESTION:
A nonlinear process obeys $\dot x=f(x)+g(x)u$, $y=h(x)$ on an interval where $h'(x)g(x)\ne0$. Design the unique static state feedback $u(x,v)$ that yields $\dot y=v$ for every virtual input $v$.

GRADED ANSWER:
By the chain rule, $\dot y=h'(x)f(x)+h'(x)g(x)u$. Setting $\dot y=v$ and solving gives

$$
\boxed{u(x,v)=\frac{v-h'(x)f(x)}{h'(x)g(x)}}.
$$

Since $h'(x)g(x)\ne 0$ throughout the interval, this is the unique solution for each $x$ and $v$.

=== Q2-327 ===
QUESTION:
Let $\dot x=Ax$ with a finite constant real matrix $A$ and nonzero initial state. Can the full state become exactly zero at a finite positive time? Justify using the state transition matrix, even when $A$ is Hurwitz.

GRADED ANSWER:
No. The state transition matrix is $\Phi(t)=e^{At}$, which is invertible at every finite time with inverse $e^{-At}$. If $x(T)=e^{AT}x(0)=0$ for some finite $T>0$, then

$$
x(0)=e^{-AT}x(T)=0,
$$

contradicting the nonzero initial state.

When $A$ is Hurwitz, $e^{At}\to 0$ as $t\to\infty$, so the state approaches zero asymptotically and remains nonzero at every finite time.

=== Q2-328 ===
QUESTION:
A discrete plant with a constant actuator bias has $x[k+1]=a x[k]+u[k]+b$, $b[k+1]=b[k]$, and only $y[k]=x[k]$ is measured without noise. The scalar $a$ and applied commands are known. Prove that any two consecutive outputs determine the unknown bias uniquely and give the reconstruction formula.

GRADED ANSWER:
For any $k$ with both $y[k]$ and $y[k+1]$ available, substitute $x[j]=y[j]$ into the plant equation and solve for the bias:

$$
\boxed{b=y[k+1]-a\,y[k]-u[k].}
$$

Every term on the right is known. If two biases $b_1$ and $b_2$ produced the same two outputs under the same applied command, subtracting their plant equations would give $b_1-b_2=0$. Thus the bias is uniquely determined for every value of $a$, and its constancy makes the reconstructed value valid at every time step.

=== Q2-329 ===
QUESTION:
For an asymptotically stable unforced continuous-time plant $\dot x=Ax$, $y=Cx$, suppose $A^TW+WA=-C^TC$. Prove the identity between $\int_0^\infty y^Ty\,dt$ and a quadratic form in $x(0)$, by differentiating the stored quadratic form.

GRADED ANSWER:
Let $V(x)=x^TWx$. Along a trajectory of $\dot x=Ax$,

$$
\frac{d}{dt}V(x(t))
=x(t)^T(A^TW+WA)x(t)
=-x(t)^TC^TCx(t)
=-y(t)^Ty(t).
$$

Integrating from $0$ to $T$ gives

$$
\int_0^T y(t)^Ty(t)\,dt
=x(0)^TWx(0)-x(T)^TWx(T).
$$

Asymptotic stability implies $x(T)\to 0$, so the terminal quadratic form tends to zero. Taking $T\to\infty$ yields

$$
\boxed{\int_0^\infty y(t)^Ty(t)\,dt=x(0)^TWx(0).}
$$

=== Q2-330 ===
QUESTION:
In $u=k(br-y)$, $y=P(s)(u+d)$, $k>0$, $b$ is a scalar command weight and $d$ a plant-input disturbance. At initial rest, explain algebraically whether changing only $b$ can alter the transfer from $d$ to $y$. Assume the closed loop is well posed.

GRADED ANSWER:
Changing only $b$ cannot alter the transfer from $d$ to $y$. At initial rest, substituting $U=k(bR-Y)$ into the plant equation gives

$$
(1+kP(s))Y=kbP(s)R+P(s)D.
$$

Setting $R=0$ to isolate the disturbance response yields

$$
\frac{Y(s)}{D(s)}\bigg|_{R=0}=\frac{P(s)}{1+kP(s)}.
$$

The command weight $b$ multiplies only the reference term.

=== Q2-331 ===
QUESTION:
A stable plant has $P(s)=1/(s+a)^m$, $a>0$, where $m$ is a positive integer. The desired reference map is $M(s)=1/(s+b)^n$, $b>0$, with positive integer $n$. For which $n$, in terms of $m$, can a causal proper rational feedforward $F$ achieve $PF=M$ identically from rest? Permit direct feedthrough.

GRADED ANSWER:
Exactly when $n\ge m$. The identity $PF=M$ uniquely determines

$$
F(s)=\frac{M(s)}{P(s)}=\frac{(s+a)^m}{(s+b)^n}.
$$

Its relative degree is $n-m$, so it is proper precisely when $n\ge m$. At $n=m$, it has direct feedthrough of gain $1$. For $n>m$, it is strictly proper.

=== Q2-332 ===
QUESTION:
A unit mass obeys $\ddot y=u$ with locally bounded actuator force. At a switching instant a continuous reference position has a nonzero jump in its first derivative. Can the output track that reference exactly on open intervals immediately before and after the switch as well as at the switch itself? Give yes or no and justify using the integral of force.

GRADED ANSWER:
No. If the switch occurs at $t_s$, then

$$
\dot y(t_s+\varepsilon)-\dot y(t_s-\varepsilon)
=\int_{t_s-\varepsilon}^{t_s+\varepsilon}u(t)\,dt.
$$

Local boundedness gives $|u(t)|\le M$ near the switch, so the integral has magnitude at most $2M\varepsilon$ and tends to zero. Exact tracking on both open intervals would make the left-hand side tend to the reference’s nonzero velocity jump. Matching the position at the switch cannot resolve that contradiction.

=== Q2-333 ===
QUESTION:
In a digital controller the optimization variable is $v[k]=u[k]-u[k-1]$. Given $x[k+1]=Ax[k]+Bu[k]$, derive both block matrices of the augmented update for $z[k]=(x[k]^T,u[k-1]^T)^T$ with input $v[k]$.

GRADED ANSWER:
Since $u[k]=u[k-1]+v[k]$, the next augmented state is

$$
z[k+1]
=\begin{bmatrix}x[k+1]\\u[k]\end{bmatrix}
=\begin{bmatrix}
Ax[k]+Bu[k-1]+Bv[k]\\
u[k-1]+v[k]
\end{bmatrix}.
$$

Collecting the coefficients of $z[k]$ and $v[k]$ gives

$$
\boxed{
z[k+1]
=\underbrace{\begin{bmatrix}A&B\\0&I_m\end{bmatrix}}_{A_{\mathrm{aug}}}z[k]
+\underbrace{\begin{bmatrix}B\\I_m\end{bmatrix}}_{B_{\mathrm{aug}}}v[k]
}
$$

where $m=\dim u$ and $I_m$ is the $m\times m$ identity.

=== Q2-334 ===
QUESTION:
Two parallel controller states obey $\dot z_1=e$, $\dot z_2=e$ and influence the plant only through $u=z_1+z_2$. At constant reference the closed loop has an equilibrium. Explain why no individual equilibrium of the full state can be asymptotically stable, by constructing neighboring equilibria.

GRADED ANSWER:
Let $(x^*,z_1^*,z_2^*)$ be an equilibrium, with $x^*$ the plant state. For any small $\delta\ne 0$, consider

$$
(x^*,\,z_1^*+\delta,\,z_2^*-\delta).
$$

The shifts cancel in $u=z_1+z_2$, so the plant sees the same input and stays at $x^*$. At the same constant reference, the error remains zero, so both controller derivatives are zero. The shifted state is therefore also an equilibrium.

These distinct equilibria lie arbitrarily close to the original one. A trajectory initialized at any of them stays there forever, so the original equilibrium cannot attract a whole neighborhood. The same argument applies to every equilibrium, ruling out asymptotic stability of any individual full-state equilibrium.

=== Q2-335 ===
QUESTION:
A scalar plant obeys $\dot x=u$. At sample times a controller applies held input $u=-kx$ until the next sample. The interval can vary independently in $[h_-,h_+]$ with $0<h_-<h_+$. Find all real gains $k$ guaranteeing a single constant $q<1$ with $|x_{j+1}|\le q|x_j|$ for every interval and state.

GRADED ANSWER:
Exactly the gains $\boxed{0<k<2/h_+}$ guarantee uniform contraction.

Over an interval of length $h$, the held input is $u=-kx_j$, so $x_{j+1}=(1-kh)x_j$. Since $h\mapsto |1-kh|$ is convex, its maximum on $[h_-,h_+]$ is

$$
q=\max\{|1-kh_-|,\ |1-kh_+|\}.
$$

Necessity follows from the longest interval alone: $|1-kh_+|<1$ requires $0<kh_+<2$. Conversely, if $0<k<2/h_+$, then $0<kh_-\le kh_+<2$, so both terms in the maximum are strictly below $1$.

=== Q2-336 ===
QUESTION:
A pressure tank at a single measured steady point follows $0=u-a\sqrt h-bh$, with measured $h>0,u>0$ and unknown positive $a,b$. Can both leak coefficients be identified uniquely from that single operating point? Answer yes or no with a symbolic family of indistinguishable positive coefficients.

GRADED ANSWER:
No. For any $t\in(0,1)$, the positive coefficients

$$
a=\frac{tu}{\sqrt h},\qquad b=\frac{(1-t)u}{h}
$$

satisfy $a\sqrt h+bh=u$. Thus infinitely many distinct pairs fit the same measured operating point.

=== Q2-337 ===
QUESTION:
For a real-rational loop transfer $L$, suppose $L(j\omega)$ is finite and nonzero throughout $[-\Omega,\Omega]$, with $L(0)>0$. Explain why the continuous unwrapped phase anchored to zero at DC is odd on that interval, including the role of the anchor.

GRADED ANSWER:
Because $L$ is real-rational, $L(-j\omega)=\overline{L(j\omega)}$. The finite, nonzero frequency response therefore has a continuous unit phasor $u(\omega)=L(j\omega)/|L(j\omega)|$ satisfying $u(-\omega)=\overline{u(\omega)}$. Since $L(0)>0$, we have $u(0)=1$, so the unwrapped phase can be anchored at $\phi(0)=0$.

Writing $u(\omega)=e^{j\phi(\omega)}$, conjugate symmetry gives

$$
\phi(-\omega)+\phi(\omega)\in 2\pi\mathbb Z.
$$

This sum is continuous on a connected interval and takes values in a discrete set, so it is constant. At DC it equals $2\phi(0)=0$. Thus $\phi(-\omega)=-\phi(\omega)$ throughout the interval.

The anchor fixes which continuous phase lift is used. With $\phi(0)=2\pi k$, the same argument gives $\phi(-\omega)+\phi(\omega)=4\pi k$, so it is the phase **relative to its DC value** that is odd.

=== Q2-338 ===
QUESTION:
For $\dot e=-ae+d(t)$ with $a>0$ and arbitrary piecewise continuous disturbances $|d(t)|\le D$, $D>0$, find all $R\ge0$ such that the interval $[-R,R]$ is forward invariant for every allowed disturbance. Include equality.

GRADED ANSWER:
The interval $[-R,R]$ is forward invariant for every allowed disturbance **if and only if $R\ge D/a$**, including $R=D/a$.

For any $|e(0)|\le R$, the solution satisfies

$$
|e(t)|\le e^{-at}R+\frac Da(1-e^{-at}).
$$

If $R\ge D/a$, this bound is at most $R$ for every $t\ge0$.

If $R<D/a$, choose $e(0)=R$ and $d(t)\equiv D$. Then

$$
e(t)-R=\left(\frac Da-R\right)(1-e^{-at})>0
$$

for every $t>0$, so the trajectory leaves the interval immediately.

=== Q2-339 ===
QUESTION:
A closed-loop equation is $(s+a)^2+K=0$ with $a>0$ and $K\ge0$. Explain whether either root branch has a finite one-sided derivative $ds/dK$ at $K=0$; justify using a difference quotient.

GRADED ANSWER:
Neither root branch has a finite right-hand derivative at $K=0$. The roots are $s_\pm(K)=-a\pm i\sqrt K$, and both equal $-a$ at $K=0$. For $h>0$, the difference quotient is

$$
\frac{s_\pm(h)-s_\pm(0)}{h}
=\frac{\pm i\sqrt h}{h}
=\pm\frac{i}{\sqrt h}.
$$

Its magnitude tends to infinity as $h\to0^+$, so neither quotient has a finite limit.

=== Q2-340 ===
QUESTION:
A loop transfer function used in unity negative feedback is
$$
L(s)=\dfrac{30(s+1.5)e^{-\tau s}}{(s+0.5)(s+1)(s+10)}
$$
where time is in seconds and $\tau\geq 0$ is a transport delay in seconds. The closed loop is called stable when every root of $1+L(s)=0$ has negative real part; it is stable for $\tau=0$. Find the supremum $\tau_{\max}$ of the delays such that the closed loop is stable for every $\tau$ with $0\leq\tau<\tau_{\max}$. Give $\tau_{\max}$ in seconds as a single number to 4 significant figures.

GRADED ANSWER:
**τ_max ≈ 0.4332 s**

Approach: with τ = 0 the loop is stable, so a delay can destabilize it only when a closed-loop root crosses the imaginary axis, which requires |L(jω)| = 1. I find the gain-crossover frequency, then the delay at which the phase there reaches −180°.

**Gain crossover.** Setting |L(jω)|² = 1 and writing x = ω²:

900(x + 2.25) = (x + 0.25)(x + 1)(x + 100)

This reduces to x³ + 101.25x² − 774.75x − 2000 = 0. The product of the roots is +2000 and the sum is −101.25, so there is exactly one positive root. Newton's method gives x ≈ 9.0328, so ω_c ≈ 3.0055 rad/s. Because there is only one crossover frequency, the delay margin at this frequency is the first destabilizing delay.

**Phase at crossover (without delay).**

φ = arctan(ω/1.5) − arctan(ω/0.5) − arctan(ω) − arctan(ω/10)

φ ≈ 1.10788 − 1.40594 − 1.24959 − 0.29196 ≈ −1.83961 rad

**Critical delay.** The delay adds a phase of −ωτ, so instability onset requires φ − ω_cτ = −π:

τ_max = (π + φ)/ω_c = 1.30198 / 3.00547 ≈ 0.4332 s

**τ_max ≈ 0.4332 s**

=== Q2-341 ===
QUESTION:
A loop with unity negative feedback has the loop transfer function
$$
L(s)=\dfrac{80(s+5)(s+6)(s+8)}{(s-1)(s^{2}+0.8s+16)(s+0.5)(s+20)}
$$
The table lists $L(j\omega)$ at selected frequencies, including every frequency $\omega>0$ at which the locus crosses the negative real axis; entries are rounded to 4 decimal places, and $L(-j\omega)$ is the complex conjugate of $L(j\omega)$.

| $\omega$ (rad/s) | Re $L(j\omega)$ | Im $L(j\omega)$ |
|---|---|---|
| 0.0000 | -120.0000 | 0.0000 |
| 0.8648 | -49.0539 | 0.0000 |
| 2.4000 | -14.5152 | -10.4793 |
| 3.4000 | -17.8539 | -13.7573 |
| 3.9253 | -31.1237 | 0.0000 |
| 4.7000 | -6.5447 | 9.6073 |
| 6.7000 | -1.4045 | 1.7260 |
| 9.0000 | -0.7465 | 0.5314 |
| 15.0000 | -0.2857 | 0.0702 |
| 21.0000 | -0.1548 | 0.0154 |
| 30.0000 | -0.0805 | 0.0020 |
| 39.4880 | -0.0481 | 0.0000 |
| 42.0000 | -0.0428 | -0.0001 |
| 59.0000 | -0.0223 | -0.0003 |
| 80.0000 | -0.0123 | -0.0001 |
| 120.0000 | -0.0055 | -0.0001 |

Use the Nyquist criterion $Z=N+P$, where $P$ is the number of poles of $L(s)$ in the open right half-plane and $N$ is the net number of clockwise encirclements of $-1$ by $L(j\omega)$ as $\omega$ increases from $-\infty$ to $+\infty$. Find $Z$, the number of closed-loop poles (roots of $1+L(s)=0$) in the open right half-plane. Give $Z$ as a single integer.

GRADED ANSWER:
**Z = 2**

**Open-loop poles in the RHP.** The only one is s = 1, so P = 1.

**Crossings of the negative real axis to the left of −1.** I use the part of the axis from −1 to −∞ as a reference ray. The table gives these crossings for ω ≥ 0:

- ω = 0: L = −120. Near ω = 0 the phase of L is about −180° − 0.608ω, so Im L is positive for small ω > 0. By conjugate symmetry, Im L is negative for small ω < 0. The full curve therefore passes through −120 going from the lower to the upper half-plane, which is a clockwise crossing (+1).
- ω = 0.8648: L = −49.05. Im L goes from positive to negative here, so the crossing is downward, which is counter-clockwise (−1). Its mirror at ω = −0.8648 is also downward once the traversal direction is accounted for, giving another −1.
- ω = 3.9253: L = −31.12. Im L goes from negative (at ω = 2.4 and 3.4) to positive (at ω = 4.7), so the crossing is upward, which is clockwise (+1). Its mirror at ω = −3.9253 is also upward, giving another +1.
- ω = 39.488: L = −0.048. This lies between −1 and 0, so it is not on the reference ray and does not count.

**Net clockwise encirclements of −1.**

N = (+1) + 2(−1) + 2(+1) = +1

**Closed-loop poles in the RHP.**

Z = N + P = 1 + 1 = **2**

=== Q2-342 ===
QUESTION:
A plant is a cascade of two blocks. The actuator block maps the plant input $u_p$ to an internal signal $v$ by
$$
V(s)=\dfrac{1}{s-0.25}U_p(s)
$$
and the output block maps $v$ to the measured output $y$ by
$$
Y(s)=\dfrac{2(s-0.25)}{(s+1)(s+5)}V(s)
$$
A proportional controller closes a unity negative feedback loop: $u=3(r-y)$, and an input disturbance $d$ enters at the plant input, so $u_p=u+d$. With $r(t)=0$ for all $t$, zero initial conditions in every block, and $d(t)$ a unit step applied at $t=0$, find the value of the internal signal $v(t)$ at $t=5$ s. Give $v(5)$ as a single number to 4 significant figures.

GRADED ANSWER:
**v(5) ≈ 5.475**

**Closed loop.** With r = 0, the plant input is u_p = d − 3y. The actuator block gives (s − 0.25)V = D − 3Y, and the output block gives Y = [2(s − 0.25)/((s+1)(s+5))]V.

Substituting Y into the first equation, the factor (s − 0.25) multiplies the whole left side:

(s − 0.25)·[(s+1)(s+5) + 6]/((s+1)(s+5)) · V = 1/s

Since (s+1)(s+5) + 6 = s² + 6s + 11, this gives

V(s) = (s+1)(s+5) / [ s (s − 0.25)(s² + 6s + 11) ]

The pole at s = 0.25 is cancelled in the transfer function to y, but it remains in v, so v grows.

**Partial fractions.** The residue at s = 0 is 5/(−0.25·11) = −20/11 ≈ −1.8182. The residue at s = 0.25 is 6.5625/3.140625 = 140/67 ≈ 2.0896. The remaining terms come from s² + 6s + 11, whose roots are −3 ± j√2, so they decay as e^(−3t).

**Time response.**

v(t) = −20/11 + (140/67)e^{0.25t} + e^{−3t}[C cos(√2 t) + E sin(√2 t)]

Evaluating at t = 5:

- The decaying term is of order e^{−15} ≈ 3×10⁻⁷, which is negligible at 4 significant figures.
- (140/67)·e^{1.25} = 2.089552 × 3.490343 ≈ 7.2933.
- v(5) ≈ 7.2933 − 1.8182 ≈ 5.475

**v(5) ≈ 5.475**

=== Q2-343 ===
QUESTION:
A proportional gain $K>0$ closes a unity negative feedback loop around a plant, giving the loop transfer function
$$
L(s)=\dfrac{K(s+1)}{(s+0.5)(s+1.5)(s+4)(s+5)(s^{2}+0.6s+4)}
$$
The closed loop is called stable when every closed-loop pole has negative real part; it is stable for all sufficiently small $K>0$. Let $K^{*}$ be the supremum of the gains such that the closed loop is stable for every $K$ with $0<K<K^{*}$. At $K=K^{*}$ the closed loop has a sustained sinusoidal mode. Find its angular frequency $\omega^{*}>0$ in rad/s. Give $\omega^{*}$ as a single number to 4 significant figures.

GRADED ANSWER:
**ω\* ≈ 1.890 rad/s**

I found this by hand with the phase condition, not by running code. The sustained mode appears where the root locus first crosses the imaginary axis, so I solved for the frequency where ∠L(jω) = −180°.

At s = jω the phase is

∠L(jω) = atan(ω) − atan(2ω) − atan(ω/1.5) − atan(ω/4) − atan(ω/5) − atan2(0.6ω, 4 − ω²).

I evaluated this at a few frequencies:

| ω (rad/s) | ∠L(jω) |
|---|---|
| 1.88 | ≈ −177.8° |
| 1.89 | ≈ −179.95° |
| 1.90 | ≈ −182.05° |

Near ω = 1.89 the phase falls at about 211° per rad/s. The remaining 0.05° to reach −180° puts the crossing at ω ≈ 1.8902.

I did not compute K\* or check that this is the first crossing. The phase is already about −204° at ω = 2 and only −125° at ω = 1.5, so the −180° crossing lies near 1.89. The 4-significant-figure value rests on hand-interpolated arctangents, so the last digit carries some uncertainty.

**ω\* ≈ 1.890 rad/s**

=== Q2-344 ===
QUESTION:
A signal flow graph has a source node $R$, internal nodes $X_{1}$, $X_{2}$, $X_{3}$, $X_{4}$ and an output node $Y$. It is given only by the following list of directed edges; there are no other edges.

- $(X_{1}\rightarrow X_{4})$ with gain $0.5$
- $(X_{3}\rightarrow X_{4})$ with gain $\dfrac{2}{s+2}$
- $(X_{2}\rightarrow X_{3})$ with gain $2$
- $(Y\rightarrow X_{4})$ with gain $-0.5$
- $(X_{4}\rightarrow Y)$ with gain $1$
- $(X_{2}\rightarrow X_{1})$ with gain $-0.5$
- $(X_{3}\rightarrow X_{2})$ with gain $0.2$
- $(X_{1}\rightarrow X_{2})$ with gain $\dfrac{1}{s+1}$
- $(R\rightarrow X_{1})$ with gain $1$

Each node signal other than $R$ is the sum of the signals on its incoming edges, and an edge carries its gain times the signal at its tail node. Let $T(s)=Y(s)/R(s)$; the closed loop is stable. Find the DC gain $T(0)$. Give $T(0)$ as a single number to 4 significant figures.

GRADED ANSWER:
At s=0, the equations are:

X1 = R − 0.5·X2
X2 = 1·X1 + 0.2·X3
X3 = 2·X2
X4 = 0.5·X1 + 1·X3 − 0.5·Y
Y = X4

**Solve for X2 and X3:**
X3 = 2·X2, so X2 = X1 + 0.2·(2·X2) = X1 + 0.4·X2, giving 0.6·X2 = X1 and X2 = X1/0.6 = 5X1/3.

**Solve for X1:**
X1 = R − 0.5·(5X1/3) = R − (5/6)X1, so (11/6)X1 = R and X1 = 6R/11.

**Compute X2, X3:**
X2 = (5/3)(6/11)R = 10R/11
X3 = 20R/11

**Solve for Y:**
Y = 0.5·X1 + X3 − 0.5·Y, so 1.5·Y = 0.5·(6/11)R + 20R/11 = (3/11 + 20/11)R = 23R/11.

Y = (23/11)/1.5 · R = 46/33 R ≈ 1.3939 R

(The X3→X4 gain is 2/(s+2) = 1 at s=0, and the X1→X2 gain is 1/(s+1) = 1 at s=0, as used above.)

**T(0) ≈ 1.394**

=== Q2-345 ===
QUESTION:
A signal flow graph has a source node $R$, internal nodes $X_{1}$, $X_{2}$, $X_{3}$ and an output node $Y$. It is given only by the following list of directed edges; there are no other edges.

- $(X_{3}\rightarrow Y)$ with gain $\dfrac{1}{s}$
- $(X_{2}\rightarrow X_{3})$ with gain $2$
- $(R\rightarrow X_{3})$ with gain $0.7$
- $(X_{1}\rightarrow X_{2})$ with gain $\dfrac{1}{s+0.5}$
- $(X_{2}\rightarrow X_{1})$ with gain $-1$
- $(Y\rightarrow X_{3})$ with gain $-0.5$
- $(R\rightarrow X_{1})$ with gain $1$
- $(X_{3}\rightarrow X_{2})$ with gain $-0.2$

Each node signal other than $R$ is the sum of the signals on its incoming edges, and an edge carries its gain times the signal at its tail node. Written in lowest terms, $T(s)=Y(s)/R(s)$ has exactly one finite zero. Find that zero. Give it as a single real number to 4 significant figures.

GRADED ANSWER:
The finite zero is at **s ≈ -4.357**.

**Node equations** (let a = s + 0.5):

- X₁ = R − X₂
- X₂ = X₁/a − 0.2X₃
- X₃ = 0.7R + 2X₂ − 0.5Y
- Y = X₃/s

**Eliminate X₁.** Substituting X₁ = R − X₂ into the X₂ equation gives X₂(a + 1) = R − 0.2a·X₃, so X₂ = (R − 0.2a·X₃)/(a + 1).

**Solve for X₃.** Substituting X₂ and Y = X₃/s into the X₃ equation:

X₃(1 + 0.5/s) = 0.7R + 2(R − 0.2a·X₃)/(a + 1)

Collecting the X₃ terms and multiplying through by (a + 1):

X₃[(1 + 0.5/s)(a + 1) + 0.4a] = R[0.7(a + 1) + 2]

**Transfer function.** Since Y = X₃/s and (1 + 0.5/s) = (s + 0.5)/s = a/s:

T(s) = (0.7a + 2.7) / [a(a + 1) + 0.4a·s]

The numerator is 0.7a + 2.7 = 0.7s + 3.05, so the zero is at s = −3.05/0.7 ≈ −4.3571.

**Lowest terms.** At s = −4.3571, a = −3.857. The denominator is a(a + 1) + 0.4a·s ≈ 11.02 + 6.72 ≈ 17.7, which is nonzero. No pole cancels the zero, so it is a genuine zero of T(s) in lowest terms.

**s ≈ -4.357**

=== Q2-346 ===
QUESTION:
A plant with transfer function $G(s)=\dfrac{12}{s(s+2)}$ is placed in a negative feedback loop. The controller acts on $r-y_m$, where the measured output $y_m$ comes from a sensor with transfer function $H(s)=\dfrac{1}{0.1s+1}$ driven by the true output $y$, so $Y(s)=G(s)\left(R(s)-H(s)Y(s)\right)$. Time is in seconds. For the unit ramp reference $r(t)=t$ (for $t\geq 0$) and zero initial conditions, find the steady-state value of the true tracking error $e(t)=r(t)-y(t)$. Give it as a single number to 4 significant figures.

GRADED ANSWER:
Closed loop: Y = G/(1+GH) R, where GH = 12/(s(s+2)(0.1s+1)).

E = R − Y = R·(1 + GH − G)/(1 + GH).

Compute with G = 12/(s(s+2)), H = 1/(0.1s+1):

1 + GH − G = 1 + 12/(s(s+2)) · (1/(0.1s+1) − 1) = 1 + 12/(s(s+2)) · (−0.1s/(0.1s+1)) = 1 − 1.2/((s+2)(0.1s+1)).

1 + GH = [s(s+2)(0.1s+1) + 12] / [s(s+2)(0.1s+1)].

So E/R = [ (s+2)(0.1s+1) − 1.2 ] / [(s+2)(0.1s+1)] · [s(s+2)(0.1s+1)] / [s(s+2)(0.1s+1)+12]
= s[(s+2)(0.1s+1) − 1.2] / [s(s+2)(0.1s+1)+12].

For R = 1/s², E = [(s+2)(0.1s+1) − 1.2] / (s · D(s)), where D(s) = s(s+2)(0.1s+1)+12.

Final value: s·E → [(2)(1) − 1.2]/12 = 0.8/12 = 0.06667.

Stability check: D = 0.1s³ + 1.2s² + 2s + 12. Routh condition: 1.2·2 = 2.4 > 0.1·12 = 1.2, so it's stable. ✓.

**Steady-state error ≈ 0.06667**

=== Q2-347 ===
QUESTION:
The plant $G(s)=\dfrac{1}{(s+0.5)(s+5)}$ (time in seconds) is driven through a zero-order hold, and its output is sampled by an ideal sampler synchronized with the hold, with sampling period $T=0.1$ s. The resulting pulse transfer function $G(z)$ from the hold input sequence to the sampled output has exactly one finite zero. Find that zero. Give it as a single real number to 4 significant figures.

GRADED ANSWER:
The zero is at **z ≈ −0.8327**.

**Setup.** Let a = 0.5, b = 5, p = e^(−aT) = e^(−0.05), q = e^(−bT) = e^(−0.5). The ZOH-equivalent pulse transfer function is G(z) = (1 − z⁻¹) Z{G(s)/s}.

**Partial fractions.**

G(s)/s = 1/(ab·s) − 1/(a(b−a)) · 1/(s+a) + 1/(b(b−a)) · 1/(s+b)

**Pulse transfer function.** Taking the z-transform and multiplying by (z−1)/z gives:

G(z) = 1/(ab) − [1/(a(b−a))]·(z−1)/(z−p) + [1/(b(b−a))]·(z−1)/(z−q)

Over the common denominator (z−p)(z−q), the numerator times ab(b−a) is:

(b−a)(z−p)(z−q) − b(z−1)(z−q) + a(z−1)(z−p)

The z² terms cancel, leaving a first-order numerator. That is why there is exactly one finite zero.

**Numerator coefficients.**

- Coefficient of z: (b−a)(1−p−q) + bq − ap
- Constant term: (b−a)pq − bq + ap

**Zero location.**

z₀ = [bq − ap − (b−a)pq] / [(b−a)(1−p−q) + bq − ap]

**Numbers.**

- p = 0.9512294, q = 0.6065307, pq = 0.5769498
- Numerator: 2.5570386 − 2.5962741 = −0.0392356
- Denominator: −2.5099204 + 2.5570386 = 0.0471182
- z₀ = −0.0392356 / 0.0471182 ≈ −0.83270

**Zero at z ≈ −0.8327**

=== Q2-348 ===
QUESTION:
A first-order system with cubic damping has state $x$, input $u$ and output $y$:
$$
\dot x=-x^{3}-0.5x+1u,\qquad y=x^{2}
$$
It operates at the equilibrium produced by the constant input $u_0=4$. Linearize the system about this equilibrium and find the small-signal DC gain $\delta y/\delta u$ of the linearized model (the steady-state change in $y$ per unit small constant change in $u$). Give it as a single number to 4 significant figures.

GRADED ANSWER:
The small-signal DC gain is **δy/δu ≈ 0.4180**.

**Equilibrium:** Setting ẋ = 0 with u₀ = 4 gives x₀³ + 0.5x₀ = 4. Solving numerically gives x₀ ≈ 1.48254.

**Linearization:**
- A = ∂f/∂x = −(3x₀² + 0.5) ≈ −7.0938
- B = ∂f/∂u = 1
- C = ∂y/∂x = 2x₀ ≈ 2.96509
- D = 0

**DC gain:** Setting the linearized state derivative to zero gives δx = −A⁻¹B δu, so

δy/δu = −C A⁻¹ B = 2x₀ / (3x₀² + 0.5) ≈ 2.96509 / 7.0938 ≈ **0.4180**

=== Q2-349 ===
QUESTION:
A discrete-time loop with unity negative feedback has the loop transfer function
$$
L(z)=\dfrac{0.3z}{(z-1.2)(z^{2}-1.2z+0.64)}
$$
The table lists $L(e^{j\omega})$ for selected $\omega$ in $[0,\pi]$, including $\omega=0$, $\omega=\pi$ and every $\omega$ in $(0,\pi)$ at which the locus crosses the negative real axis; entries are rounded to 4 decimal places, and $L(e^{-j\omega})$ is the complex conjugate of $L(e^{j\omega})$.

| $\omega$ (rad/sample) | Re $L(e^{j\omega})$ | Im $L(e^{j\omega})$ |
|---|---|---|
| 0.0000 | -3.4091 | 0.0000 |
| 0.0500 | -3.2333 | -0.6634 |
| 0.3100 | -1.6731 | -1.1304 |
| 0.5400 | -1.6951 | -0.4382 |
| 0.6163 | -1.7303 | 0.0000 |
| 0.8700 | -0.4594 | 0.9161 |
| 1.1300 | 0.0550 | 0.4188 |
| 1.3600 | 0.0911 | 0.2141 |
| 1.6100 | 0.0827 | 0.1171 |
| 1.8700 | 0.0706 | 0.0685 |
| 2.1000 | 0.0622 | 0.0445 |
| 2.3600 | 0.0555 | 0.0275 |
| 2.6100 | 0.0513 | 0.0165 |
| 2.8400 | 0.0491 | 0.0087 |
| 3.1000 | 0.0480 | 0.0012 |
| 3.1416 | 0.0480 | 0.0000 |

Use the discrete-time Nyquist criterion $Z=N+P$, where $P$ is the number of poles of $L(z)$ with $|z|>1$ and $N$ is the net number of clockwise encirclements of $-1$ by $L(e^{j\omega})$ as $\omega$ increases from $-\pi$ to $\pi$. Find $Z$, the number of closed-loop poles (roots of $1+L(z)=0$) with $|z|>1$. Give $Z$ as a single integer.

GRADED ANSWER:
**Z = 2**

I checked this by locating the closed-loop poles directly from the characteristic polynomial rather than counting encirclements from the table.

**Open-loop poles (P).** The poles of L(z) are z = 1.2 and the roots of z² − 1.2z + 0.64. The quadratic's roots have product 0.64, so |z| = 0.8, which is inside the unit circle. Only z = 1.2 is outside, so P = 1.

**Closed-loop poles.** The characteristic equation 1 + L(z) = 0 becomes

(z − 1.2)(z² − 1.2z + 0.64) + 0.3z = z³ − 2.4z² + 2.38z − 0.768 = 0.

- The polynomial changes sign between z = 0.5 (value ≈ −0.053) and z = 0.6 (value ≈ +0.012), so there is a real root near z ≈ 0.58, inside the unit circle.
- Dividing out this root leaves z² − 1.82z + 1.324. Its discriminant is 1.82² − 4(1.324) ≈ −1.98, which is negative, so the roots are a complex pair.
- The product of this pair is 1.324, so each has |z| = √1.324 ≈ 1.15, outside the unit circle.

Two closed-loop poles lie outside the unit circle, so Z = 2.

**Consistency with Z = N + P.** This requires N = 1, meaning the locus encircles −1 once clockwise. The table is consistent with that. The locus crosses the negative real axis at about −1.73 (ω ≈ 0.6163), to the left of −1, and the starting point at ω = 0 is −3.41.

**2**

=== Q2-350 ===
QUESTION:
A feedback system is built from the following blocks and summing junctions, with signs exactly as written. The outer error is $e=r-1\,y$. An inner loop forms $v=e+0.2\,y_{1}$ (positive feedback) and $Y_{1}(s)=\dfrac{5}{s+4}V(s)$. A disturbance is subtracted after the inner loop, $w=y_{1}-d$, and the plant gives $Y(s)=\dfrac{3}{s+1}W(s)$. Time is in seconds. With zero initial conditions, the inputs are steps applied at $t=0$: $r(t)=4$ and $d(t)=1.5$ for $t\geq 0$. The closed loop is stable. Find the steady-state value of $y(t)$ as $t\to\infty$. Give it as a single number to 4 significant figures.

GRADED ANSWER:
Steady state (DC gains):

Inner loop: y1 = 5/(4)·v = 1.25 v, with v = e + 0.2 y1.
y1 = 1.25(e + 0.2 y1) → y1(1 − 0.25) = 1.25 e → y1 = (1.25/0.75) e = (5/3) e.

Plant: y = 3·(y1 − d) (DC gain 3/1 = 3).

Error: e = r − y.

So y = 3((5/3)(r − y) − d) = 5(r − y) − 3d
6y = 5r − 3d = 20 − 4.5 = 15.5
y = 15.5/6 = 2.5833

**y(∞) ≈ 2.583**

=== Q2-351 ===
QUESTION:
A discrete-time system obeys the difference equation
$$
y[k]=-0.5\,y[k-1]+0.4\,y[k-2]+2\,u[k-1]-2\,u[k-2],\qquad k\geq 0
$$
with initial values $y[-1]=2$ and $y[-2]=-2$. The input is $u[k]=(-1)^{k}$ for $k\geq 0$, and $u[k]=0$ for $k<0$. Find $y[5]$. Give it as a single number to 4 significant figures.

GRADED ANSWER:
Compute step by step with u[k] = (-1)^k for k ≥ 0, u[-1] = 0.

k=0: y[0] = -0.5(2) + 0.4(-2) + 2u[-1] - 2u[-2] = -1 - 0.8 + 0 = -1.8

k=1: y[1] = -0.5(-1.8) + 0.4(2) + 2u[0] - 2u[-1] = 0.9 + 0.8 + 2 - 0 = 3.7

k=2: y[2] = -0.5(3.7) + 0.4(-1.8) + 2u[1] - 2u[0] = -1.85 - 0.72 - 2 - 2 = -6.57

k=3: y[3] = -0.5(-6.57) + 0.4(3.7) + 2u[2] - 2u[1] = 3.285 + 1.48 + 2 + 2 = 8.765

k=4: y[4] = -0.5(8.765) + 0.4(-6.57) + 2u[3] - 2u[2] = -4.3825 - 2.628 - 2 - 2 = -11.0105

k=5: y[5] = -0.5(-11.0105) + 0.4(8.765) + 2u[4] - 2u[3] = 5.50525 + 3.506 + 2 + 2 = 13.01125

**y[5] ≈ 13.01**

=== Q2-352 ===
QUESTION:
A two-state plant with state $x=(x_{1},x_{2})$ and input $u$ obeys
$$
\dot x_{1}=0.5x_{1}-3x_{2},\qquad \dot x_{2}=2x_{1}-3x_{2}+u
$$
so $\dot x=Ax+Bu$ with $B=(0,1)^{T}$. It is controlled by state feedback $u=-Kx$ with $K=(1,\alpha)$, that is $u=-x_{1}-\alpha x_{2}$, where $\alpha$ is real. The closed loop is stable when both eigenvalues of $A-BK$ have negative real part. The set of $\alpha$ giving a stable closed loop is an open interval $(\alpha_{1},\alpha_{2})$. Give the exact ordered pair $(\alpha_{1},\alpha_{2})$.

GRADED ANSWER:
$(\alpha_1,\alpha_2)=\left(-\tfrac52,\;3\right)$

**Closed-loop matrix.** With $u=-x_1-\alpha x_2$, the second row of $A-BK$ becomes $(2-1,\;-3-\alpha)$:

$$
A-BK=\begin{pmatrix}0.5 & -3\\ 1 & -3-\alpha\end{pmatrix}
$$

**Stability conditions.** For a 2×2 matrix, both eigenvalues have negative real part exactly when the trace is negative and the determinant is positive.

- Trace: $0.5-3-\alpha=-2.5-\alpha<0$, so $\alpha>-\tfrac52$.
- Determinant: $0.5(-3-\alpha)+3=1.5-0.5\alpha>0$, so $\alpha<3$.

Both conditions together give the open interval $\left(-\tfrac52,\,3\right)$.

=== Q2-353 ===
QUESTION:
A servo has $\dot x=-x+26u$, $\dot w=w+u$, $y=x$, and $u=r-y$. At zero initial state a unit step reference gives finite DC tracking gain. For the same unit step and zero initial state, does the unmeasured state $w(t)$ remain bounded? Answer yes or no.

GRADED ANSWER:
**No.** The state w(t) grows without bound.

With u = r − y = 1 − x, the x-loop becomes ẋ = −27x + 26, which is stable. So x(t) = (26/27)(1 − e^{−27t}), and the DC tracking gain is finite at 26/27.

The control signal is then u(t) = 1 − x(t) = 1/27 + (26/27)e^{−27t}. It is positive and tends to 1/27, not to zero.

The w-state is driven by this u through ẇ = w + u, which has an unstable pole at +1. At zero initial state,

w(t) = ∫₀ᵗ e^{t−s} u(s) ds,

and since u(s) > 0 and u(s) → 1/27, w(t) grows like e^t (roughly (1/27)(e^t − 1) plus a positive transient term).

The unstable mode w does not affect y, so it is hidden from the output. The output looks well behaved while w diverges.

=== Q2-354 ===
QUESTION:
Between updates a scalar tracking error decays exponentially, halving every 5 s. At $t=5k$ let $e_k$ denote the error just before the update. The update instantaneously subtracts $g e_{k-1}$ from that error, after which exponential decay resumes. Choose $g>0$ for a repeated real discrete-time closed-loop pole. Give $g$ exactly.

GRADED ANSWER:
**g = 1/8**

Between updates the error halves over 5 s, so the decay factor per step is 1/2. The update at t = 5k subtracts g·e_{k-1} from e_k, and the result then decays:

e_{k+1} = ½ (e_k − g e_{k-1})

The characteristic equation is

z² − ½ z + g/2 = 0.

A repeated real pole requires the discriminant to vanish:

(½)² − 4·(g/2) = ¼ − 2g = 0, so g = 1/8.

The double pole is then at z = 1/4.

=== Q2-355 ===
QUESTION:
A mass obeys $5\ddot x+\dot x+125x=u$, with no force other than the spring, passive damper, and actuator represented here. The actuator obeys $\dot u+u=-k\dot x$. Give all real $k$ for which every internal pole has strictly negative real part.

GRADED ANSWER:
Take Laplace transforms with zero initial conditions:

(5s² + s + 125)X = U, and (s+1)U = -k s X.

Substituting gives (s+1)(5s² + s + 125) + k s = 0.

Expanding:
(s+1)(5s² + s + 125) = 5s³ + s² + 125s + 5s² + s + 125 = 5s³ + 6s² + 126s + 125.

Adding ks gives the characteristic polynomial:

5s³ + 6s² + (126 + k)s + 125 = 0.

**Routh–Hurwitz conditions** for a₃s³ + a₂s² + a₁s + a₀ with a₃ = 5, a₂ = 6, a₁ = 126 + k, a₀ = 125:

- All coefficients must be positive: 126 + k > 0, so k > −126.
- a₂a₁ > a₃a₀: 6(126 + k) > 625, so 126 + k > 104.1667, which gives k > −21.8333.

The second condition is the binding one: k > −131/6.

Check: 625/6 = 104.1667, and 126 − 104.1667 = 21.8333 = 131/6. ✓.

At k = −131/6 the polynomial has a pair of roots on the imaginary axis, so the boundary is excluded.

**Answer: k > −131/6 ≈ −21.83**

=== Q2-356 ===
QUESTION:
Two stable, strictly proper causal servo elements have unit DC gains and finite first impulse-response moments of 5 s and 7 s. Cascade them in the forward path of an internally stable unity negative feedback loop. Assuming the closed-loop impulse response $h$ has an absolutely integrable first moment, give the exact normalized mean lag $\int_0^\infty t h(t)\,dt / \int_0^\infty h(t)\,dt$.

GRADED ANSWER:
**Mean lag = 6 s**

Let G₁ and G₂ be the two elements, with impulse responses g₁ and g₂. The unit DC gains give Gᵢ(0) = ∫gᵢ dt = 1. The first moments give Gᵢ′(0) = −∫t gᵢ dt, so G₁′(0) = −5 and G₂′(0) = −7.

**Loop transfer function.** Let L = G₁G₂. Then

- L(0) = 1
- L′(0) = G₁′(0)G₂(0) + G₁(0)G₂′(0) = −5 − 7 = −12

**Closed loop.** With unity negative feedback, T = L/(1+L), so

- T(0) = 1/(1+1) = 1/2
- T′(s) = L′/(1+L)², so T′(0) = −12/4 = −3

**Normalized mean lag.** Since H(s) = T(s), we have ∫h dt = T(0) and ∫t h dt = −T′(0). The ratio is

∫t h dt / ∫h dt = −T′(0)/T(0) = 3/(1/2) = **6 s**

The closed-loop DC gain is 1/2 rather than 1, which is why the lag is not simply 5 + 7 = 12.

=== Q2-357 ===
QUESTION:
For unity negative feedback with $L(s)=K(s+z)/[s(s+10)]$, find the ordered pair $(K,z)$ of positive real design parameters for which the closed-loop characteristic polynomial has a repeated root at $s=-8$. Give exact values.

GRADED ANSWER:
Characteristic polynomial: s(s+10) + K(s+z) = s² + (10+K)s + Kz.

A repeated root at s = −8 means the polynomial equals (s+8)² = s² + 16s + 64.

Matching coefficients:
- 10 + K = 16, so K = 6
- Kz = 64, so z = 64/6 = 32/3

**(K, z) = (6, 32/3)**

=== Q2-358 ===
QUESTION:
For an internally stable unity negative feedback loop, $T=L/(1+L)$. At $\omega=4$ rad/s, $L(j\omega)=j$, $d\log |L(j\omega)|/d\omega=3$ s (natural logarithm), and the derivative of its continuously unwrapped phase is $-5$ s. Give the exact group delay $-d\arg T(j\omega)/d\omega$ at this frequency.

GRADED ANSWER:
**Group delay = 4 s**

Write ln L = ln|L| + j·arg L. At ω = 4 the given derivatives give

d(ln L)/dω = 3 − 5j.

Since arg T = arg L − arg(1+L), we need the phase derivative of 1+L:

d ln(1+L)/dω = L′/(1+L) = [L/(1+L)]·(d ln L/dω).

With L = j, L/(1+L) = j/(1+j) = (1+j)/2. Then

(1+j)/2 · (3 − 5j) = (3 − 5j + 3j + 5)/2 = 4 − j.

The imaginary part is the phase derivative, so d arg(1+L)/dω = −1 rad/s.

Therefore

d arg T/dω = −5 − (−1) = −4 s,

and the group delay is −d arg T/dω = **4 s**.

=== Q2-359 ===
QUESTION:
Let $P(s)=p/(s+p)$ with $p>0$, $y=P u$, and $u=3(r-y-n)$ where $n$ is additive measurement noise. At $r=0$ require the squared magnitude of the noise-to-output transfer at 15 rad/s to be at most one tenth of its own squared DC magnitude. Give the full admissible range of $p$ in rad/s.

GRADED ANSWER:
Setup: y = P u, u = 3(r − y − n). With r = 0: y = −3P(y + n), so y(1+3P) = −3P n.

T_n(s) = −3P/(1+3P). With P = p/(s+p):

3P/(1+3P) = 3p/(s+p+3p) = 3p/(s+4p).

So |T_n(jω)|² = 9p²/(ω²+16p²).

DC: 9p²/(16p²) = 9/16.

Condition at ω = 15:
9p²/(225+16p²) ≤ (1/10)(9/16)
p²/(225+16p²) ≤ 1/160
160p² ≤ 225 + 16p²
144p² ≤ 225
p ≤ 15/12 = 1.25

Since p > 0, the admissible range is:

**0 < p ≤ 1.25 rad/s**

=== Q2-360 ===
QUESTION:
A primary mass and an auxiliary mass obey $2\ddot x=-3x-k(x-z)-\dot x+f$ and $\ddot z=k(x-z)-2\dot x$. The velocity feedback terms use the primary velocity only. At initial rest choose $k>0$ to give the reduced transfer $X/F$ a zero at $s=5j$. Give all such $k$ exactly.

GRADED ANSWER:
**k = 25** is the only value.

Take Laplace transforms with zero initial conditions:

- Auxiliary mass: (s² + k)Z = (k − 2s)X, so Z = (k − 2s)X/(s² + k).
- Primary mass: (2s² + s + 3 + k)X − kZ = F.

Substituting Z gives

X/F = (s² + k) / [(2s² + s + 3 + k)(s² + k) − k(k − 2s)].

The numerator is s² + k, so a zero at s = 5j requires k = 25.

To confirm the zero is not cancelled, evaluate the denominator at s = 5j with k = 25. The first product vanishes because s² + k = 0, leaving −25(25 − 10j) ≠ 0. The zero therefore survives in the reduced transfer function.

**k = 25**
