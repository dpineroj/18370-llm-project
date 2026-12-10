You are auditing questions written for an undergraduate control-systems course project. Each question below is malformed in at least one way under these criteria; find the defect:
(a) it is control-systems content from such a course;
(b) it is completely self-contained, with every parameter, transfer function and convention given;
(c) it has exactly one mathematically correct answer up to stated rounding (no competing readings);
(d) it states clearly what is asked and in what form;
(e) it is answerable purely in text, with no figure, image, link or file.
Each question is followed by the answer the authors give as correct. Solve the question yourself and also say if that answer is wrong.

Reply with exactly one line per question, in order, in this form:
<ID>: NONE
or
<ID>: <criterion letter(s) or WRONG-ANSWER> - <the concrete defect in one sentence>
If after checking you find no real defect, write NONE; do not invent one. No other text.

=== Q3-064 ===
QUESTION:
A solid steel ball rolls without slipping along a beam that pivots about a fixed horizontal axis. The model is planar: everything moves in one vertical plane.

**Geometry and parameters**

- The ball is a uniform solid sphere of radius $R = 0.02$ m and mass $m = 0.05$ kg. Its moment of inertia about its centre is $J = \tfrac{2}{5} m R^2$.
- The ball sits on two parallel rails. The rails are separated by $w = 0.024$ m, measured perpendicular to the plane of motion.
- The ball touches each rail at one point. It rolls about the line joining the two contact points. This gives an effective rolling radius $\rho$, which is the distance from the ball centre to that line.
- The rails are recessed so that the ball centre always lies on a straight line through the pivot axis, fixed in the beam. Ignore any offset of the centre from this line.
- Gravity is $g = 9.81\ \text{m/s}^2$ and acts vertically downward.
- Neglect rolling resistance and air drag.

**Coordinates and sign conventions**

- $\theta(t)$ is the beam angle from the horizontal. $\theta$ is positive counterclockwise, which means the right-hand end of the beam rises.
- $r(t)$ is the position of the ball centre along the beam, measured from the pivot axis. $r$ is positive toward the right-hand end of the beam.

**Actuation**

- The beam angle is set kinematically by a motor. The beam's own dynamics do not matter: treat $\theta(t)$ as a prescribed input.
- The motor shaft angle $\alpha(t)$ drives a crank of length $d = 0.015$ m. The crank is linked to the beam at distance $L = 0.5$ m from the pivot.
- For small angles this gives $\theta = (d/L)\,\alpha$, with $\alpha > 0$ producing $\theta > 0$.

**Tasks**

(a) Derive the equation of motion for $r$. Include the rotational inertia of the ball, and note that the ball's absolute angular velocity also depends on the beam's rotation.

(b) Linearize about the equilibrium $r = 0$, $\theta = 0$, $\alpha = 0$. Find the transfer function $G(s) = R(s)/A(s)$ from the motor angle $\alpha$ to the ball position $r$, with zero initial conditions. Give $G(s)$ **exactly**, as a ratio of polynomials in $s$ with exact rational coefficients.

(c) Give **all** finite zeros of $G(s)$, each to 4 significant figures.

(d) Give the constant $K = \lim_{s\to 0} s^2 G(s)$ to 4 significant figures.

GIVEN ANSWER:
**Rolling radius.** Each contact point is at distance $R$ from the ball centre and at lateral offset $w/2$ from the plane of motion. So

$$
\rho = \sqrt{R^2 - (w/2)^2} = \sqrt{0.0004 - 0.000144} = 0.016\ \text{m}.
$$

**Rolling constraint.** Use beam-fixed unit vectors: $e_1 = (\cos\theta, \sin\theta)$ along the beam and $e_2 = (-\sin\theta, \cos\theta)$ normal to it. Let $\omega$ be the ball's absolute angular velocity, counterclockwise positive.

The contact line is at $-\rho e_2$ from the centre. The contact point must have zero velocity relative to the beam:

$$
\dot r\, e_1 + (\omega - \dot\theta)\,\hat k \times(-\rho e_2) = \big(\dot r + (\omega - \dot\theta)\rho\big)e_1 = 0.
$$

Therefore $\omega = \dot\theta - \dot r/\rho$.

**Energies.** The ball centre is at $r e_1$.

- Kinetic energy: $T = \tfrac12 m(\dot r^2 + r^2\dot\theta^2) + \tfrac12 J(\dot\theta - \dot r/\rho)^2$.
- Potential energy: $V = m g r \sin\theta$.

**(a) Equation of motion.** Apply Lagrange's equation in $r$:

$$
\Big(m + \frac{J}{\rho^2}\Big)\ddot r - \frac{J}{\rho}\ddot\theta - m r\dot\theta^2 + m g\sin\theta = 0.
$$

**(b) Linearization.** Near the equilibrium, $r\dot\theta^2$ is second order and $\sin\theta \approx \theta$. Dividing by $m$:

$$
\Big(1 + \frac{J}{m\rho^2}\Big)\ddot r = \frac{J}{m\rho}\ddot\theta - g\theta.
$$

The numerical coefficients are:

- $\dfrac{J}{m\rho^2} = \dfrac{0.4 \cdot 0.0004}{0.000256} = \dfrac58$, so $1 + \dfrac{J}{m\rho^2} = \dfrac{13}{8}$.
- $\dfrac{J}{m\rho} = \dfrac{0.4 \cdot 0.0004}{0.016} = 0.01 = \dfrac{1}{100}$ m.

This gives

$$
\frac{R(s)}{\Theta(s)} = \frac{8}{13}\cdot\frac{s^2/100 - 981/100}{s^2} = \frac{8\,(s^2 - 981)}{1300\,s^2}.
$$

With $\Theta = (d/L)A = \tfrac{3}{100}A$:

$$
G(s) = \frac{R(s)}{A(s)} = \frac{24\,(s^2 - 981)}{130000\,s^2} = \frac{3\,(s^2 - 981)}{16250\,s^2} = \frac{3s^2 - 2943}{16250\,s^2}.
$$

**(c) Zeros.** The zeros are $s = \pm\sqrt{981}$, that is, $s \approx +31.32$ and $s \approx -31.32$. These are two real zeros, and one of them is in the right half-plane. The plant also has a double pole at $s = 0$.

**(d) Gain.** $K = \lim_{s\to0} s^2 G(s) = -2943/16250 \approx -0.1811$ m/rad. The gain is negative because with the stated conventions, raising the right end of the beam rolls the ball toward negative $r$.

Final result:

$$
G(s) = \frac{3s^2 - 2943}{16250\,s^2}, \qquad \text{zeros } \{-31.32,\ +31.32\}, \qquad K = -0.1811\ \text{m/rad}.
$$

=== Q3-065 ===
QUESTION:
A horizontal, single-acting hydraulic cylinder drives a load mass. Use these coordinates and sign conventions:

- $x(t)$ [m] is the piston/load position, measured from the operating point. Positive $x$ means the cylinder extends, which enlarges the pressurized chamber.
- $p(t)$ [Pa] is the gauge pressure in the chamber, measured from the operating point. The opposite side of the piston is vented to atmosphere.
- $q(t)$ [m$^3$/s] is the valve flow. Positive $q$ means flow into the chamber.

The physical assumptions are:

1. **Mechanics.** The load mass $m$ moves on a horizontal guide, so gravity plays no role. It experiences viscous friction $b\dot x$ opposing motion. The hydraulic force on it is $A p$ in the $+x$ direction, where $A$ is the piston area.
2. **Fluid compressibility.** The chamber contains a fluid volume that is treated as constant, $V$, for the linearized model. The fluid has bulk modulus $\beta$, so the rate of change of chamber pressure is $\dot p = \frac{\beta}{V}\,(\text{net volumetric inflow})$.
3. **Leakage.** Fluid leaks out of the chamber to tank at the rate $C_L\,p$.
4. **Flow balance.** The net inflow equals the valve flow minus the flow absorbed by piston motion ($A\dot x$) minus the leakage.

The parameter values are:

| Parameter | Value |
|---|---|
| $m$ | 150 kg |
| $b$ | 1200 N·s/m |
| $A$ | $1.5\times10^{-3}$ m$^2$ |
| $V$ | $8\times10^{-4}$ m$^3$ |
| $\beta$ | $1.2\times10^{9}$ Pa |
| $C_L$ | $2.5\times10^{-11}$ m$^3$/(s·Pa) |

**(a)** Derive the open-loop transfer function $G(s)=X(s)/Q(s)$ from valve flow to position, assuming zero initial conditions. It is third order.

**(b)** Position is controlled by the proportional law $q(t)=K\,\big(r(t)-x(t)\big)$, where $r$ is the position reference and $K$ is a real constant in m$^2$/s. This is a negative-feedback convention. Determine the set of all real $K$ for which the closed-loop system is asymptotically stable. Give the answer as an interval, with any finite endpoints expressed as decimals to 4 significant figures.

GIVEN ANSWER:
**Model equations**

Newton's law in the $+x$ direction:
$$
m\ddot x = A p - b\dot x.
$$

The pressure dynamics follow from the flow balance:
$$
\frac{V}{\beta}\dot p = q - A\dot x - C_L p.
$$

Define $c = V/\beta = 8\times10^{-4}/1.2\times10^{9} = \tfrac{2}{3}\times10^{-12}$ m$^3$/Pa.

**Laplace transform (zero initial conditions)**

The mechanical equation gives
$$
(ms^2+bs)X = A P.
$$

The pressure equation gives
$$
(cs+C_L)P = Q - A s X.
$$

Eliminate $P$ using $P = (ms^2+bs)X/A$:
$$
\big[(ms^2+bs)(cs+C_L) + A^2 s\big]X = A\,Q.
$$

**(a) Open-loop transfer function**

$$
G(s) = \frac{A}{m c\, s^3 + (mC_L + bc)\, s^2 + (bC_L + A^2)\, s}.
$$

The coefficients evaluate to:

- $mc = 150\cdot\tfrac{2}{3}\times10^{-12} = 1.0\times10^{-10}$
- $mC_L + bc = 3.75\times10^{-9} + 8\times10^{-10} = 4.55\times10^{-9}$
- $bC_L + A^2 = 3\times10^{-8} + 2.25\times10^{-6} = 2.28\times10^{-6}$

Therefore
$$
G(s) = \frac{1.5\times10^{-3}}{10^{-10}s^3 + 4.55\times10^{-9}s^2 + 2.28\times10^{-6}s} = \frac{1.5\times10^{7}}{s\,(s^2 + 45.5\,s + 22800)}.
$$

**(b) Closed-loop stability**

With $Q = K(R-X)$, the closed-loop characteristic polynomial is $s(s^2+45.5s+22800) + 1.5\times10^{7}K$, that is
$$
s^3 + 45.5\,s^2 + 22800\,s + 1.5\times10^{7}K = 0.
$$

For a cubic $s^3+a_2s^2+a_1s+a_0$, the Routh–Hurwitz conditions for asymptotic stability are $a_2>0$, $a_0>0$, and $a_2a_1>a_0$. Applying them:

- $a_2 = 45.5 > 0$ holds.
- $a_0 > 0$ requires $K > 0$.
- $a_2 a_1 > a_0$ requires $45.5\cdot 22800 = 1\,037\,400 > 1.5\times10^{7}K$, so $K < 0.06916$.

In general form the upper bound is
$$
K_{\max} = \frac{(mC_L+bc)(bC_L+A^2)}{m c A},
$$
which evaluates to exactly $0.06916$ m$^2$/s.

At $K=0$ there is a pole at the origin, and at $K=K_{\max}$ there is an imaginary-axis pole pair. Neither endpoint is asymptotically stable, so both are excluded.

**Final result:** $G(s)=\dfrac{1.5\times10^{7}}{s(s^2+45.5s+22800)}$, and the closed loop is asymptotically stable exactly for
$$
0 < K < 0.06916\ \text{m}^2/\text{s}.
$$

=== Q3-066 ===
QUESTION:
Consider the stable system

$$
G(s)=\frac{s+b}{s^2+2s+5},
$$

where $b$ is a real parameter. Let $y(t)$ be its unit-step response: input $u(t)=1$ for $t\geq 0$, zero initial conditions. Let $y_{ss}=\lim_{t\to\infty}y(t)$.

Definition: the step response **has undershoot** if there is some $t>0$ with $y(t)\,y_{ss}<0$, that is, $y(t)$ is strictly of the opposite sign to the final value. If $y_{ss}=0$, the response has no undershoot by this definition. Touching zero without crossing it does not count.

Find **all** real $b$ for which the step response has undershoot.

- Give your answer as a set of real numbers written as a union of intervals.
- State clearly whether each endpoint and each isolated point is included.
- Any finite endpoint that is not an integer should be given as a decimal to 4 significant figures.

GIVEN ANSWER:
**Step response.** The poles are $-1\pm 2j$ and $y_{ss}=G(0)=b/5$. Partial fractions of $G(s)/s$ give

$$
y(t)=\frac{b}{5}-e^{-t}\Big[\frac{b}{5}\cos 2t-\frac{5-b}{10}\sin 2t\Big].
$$

The initial slope is $y'(0^+)=\lim_{s\to\infty}sG(s)=1$. The derivative of the step response is the impulse response:

$$
y'(t)=e^{-t}\Big(\cos 2t+\tfrac{b-1}{2}\sin 2t\Big).
$$

**Splitting the response.** Since $y$ is linear in $b$, write $y=\frac{b}{5}p(t)+q(t)$, where:

- $p(t)=1-e^{-t}(\cos2t+\tfrac12\sin2t)$ is the step response of $5/(s^2+2s+5)$.
- $q(t)=\tfrac12 e^{-t}\sin 2t$.

For all $t>0$, $p(t)>0$. Near $0$ this holds because $p'=\tfrac52e^{-t}\sin2t>0$ on $(0,\pi/2)$. Afterwards it holds because $e^{-t}\sqrt{1.25}<1$ for $t>0.112$.

**Case $b<0$.** Here $y_{ss}<0$, but $y'(0^+)=1>0$, so $y(t)>0$ for small $t>0$. There is undershoot for every $b<0$.

**Case $b=0$.** Here $y_{ss}=0$, so there is no undershoot by the definition. (The response $\tfrac12e^{-t}\sin2t$ does change sign, but the definition excludes this case.)

**Case $b>0$.** Here $y_{ss}>0$. Undershoot means $y(t)<0$ for some $t$, which is equivalent to
$$
b<b^*:=\sup_{t>0}\frac{-5q(t)}{p(t)}.
$$
So the undershoot set for $b>0$ is $(0,b^*)$.

- At $b=b^*$ the minimum of $y$ is exactly $0$: the response touches zero but does not cross it. So $b^*$ is excluded.
- For $b>b^*$, $y(t)\geq \frac{b-b^*}{5}p(t)>0$ for all $t>0$, so there is no undershoot.

**Finding $b^*$.** At $b=b^*$ the first negative lobe of $y$ has $y(t^*)=0$ and $y'(t^*)=0$ at the same time.

1. From $y'=0$: $\cos2t=\frac{1-b}{2}\sin2t$. With the lobe in $2t\in(\pi,3\pi/2)$, this gives $\sin 2t=-2/\sqrt{b^2-2b+5}$ and $t^*=\frac{\pi}{2}+\frac12\arctan\frac{2}{1-b}$.
2. Substituting into $y=0$ gives $2b=-e^{-t}\sin2t\,(b^2-2b+5)$.
3. Combining the two gives the scalar equation
$$
b=\sqrt{b^2-2b+5}\;\exp\!\Big(-\frac{\pi}{2}-\frac12\arctan\frac{2}{1-b}\Big).
$$

Later lobes are smaller by a factor $e^{-\pi}$, so they cannot give a larger threshold.

Solving numerically:
- At $b=0.243$, the right-hand side is $0.242880$.
- The derivative of (RHS $-\,b$) is about $-1.093$.
- Hence $b^*\approx 0.24289$, with $t^*\approx 2.17$.

**Final result.** The step response has undershoot exactly for
$$
b\in(-\infty,0)\cup(0,\,0.2429),
$$
with both $b=0$ and $b=b^*\approx0.2429$ excluded. There is no undershoot for $b=0$ or for $b\geq 0.2429$.

=== Q3-067 ===
QUESTION:
Consider the open-loop (no feedback) single-input single-output plant

$$
G(s)=\frac{s-z}{(s+1)(s+2)(s+4)},
$$

where $z$ is a real parameter, so the plant has a single real zero at $s=z$. If $z$ coincides with a pole, the common factor is cancelled and $G(s)$ is taken in reduced form.

The input is a unit step: $u(t)=1$ for $t\geq 0$ and $u(t)=0$ for $t<0$. All initial conditions are zero. Let $y(t)$ be the resulting step response.

The step response is called **monotone** if one of the following holds:
- $y(t)$ is nondecreasing on $[0,\infty)$, or
- $y(t)$ is nonincreasing on $[0,\infty)$.

Find **all** real values of $z$ for which the step response is monotone. Give your answer as an exact set (for example, an interval or a union of intervals with exact endpoints).

GIVEN ANSWER:
**Setup.** With zero initial conditions, $\dot y(t)=h(t)$, where $h$ is the impulse response. So $y$ is monotone exactly when $h(t)$ does not change sign on $t\geq 0$.

**Partial fractions.** Expand $G(s)=\sum_i R_i/(s+p_i)$:
- $R_{-1}=\dfrac{-1-z}{(1)(3)}=-\dfrac{z+1}{3}$
- $R_{-2}=\dfrac{-2-z}{(-1)(2)}=\dfrac{z+2}{2}$
- $R_{-4}=\dfrac{-4-z}{(-3)(-2)}=-\dfrac{z+4}{6}$

Hence
$$
h(t)=\tfrac16\left[-2(z+1)e^{-t}+3(z+2)e^{-2t}-(z+4)e^{-4t}\right].
$$

**Change of variable.** Put $x=e^{-t}\in(0,1]$. Then $h=\tfrac16\,x\,p(x)$ with
$$
p(x)=-(z+4)x^3+3(z+2)x-2(z+1).
$$

We have $p(1)=0$, consistent with $h(0)=0$ for relative degree 2. Dividing out the factor $(1-x)$ gives
$$
h=\tfrac16\,x(1-x)\,r(x),\qquad r(x)=(z+4)\,x(x+1)-2(z+1).
$$

For $x\in(0,1)$ the factor $x(1-x)$ is positive. So $h$ has a constant sign on $t>0$ exactly when $r$ has a constant sign on $(0,1)$.

**Endpoint values.** $r(1)=2(z+4)-2(z+1)=6>0$ for every $z$. By continuity $r>0$ near $x=1$, which corresponds to small $t$. Therefore a monotone response must be nondecreasing, and we need $r(x)\geq 0$ on $(0,1)$. Also $r(0)=-2(z+1)$.

**Case analysis.**
- **$z>-1$:** $r(0)<0$, so $r<0$ for small $x$, i.e. large $t$. Then $h>0$ for small $t$ and $h<0$ for large $t$. The response is not monotone.
- **$-4\leq z\leq -1$:** $z+4\geq 0$, so $r$ is nondecreasing in $x$. Its minimum over $[0,1]$ is $r(0)=-2(z+1)\geq 0$. The response is monotone.
- **$z<-4$:** $z+4<0$ and $-2(z+1)>0$. Here $r$ is decreasing in $x$, and its minimum over $[0,1]$ is $r(1)=6>0$. The response is monotone.

In the monotone cases the response is nondecreasing, which agrees with the DC gain $G(0)=-z/8>0$.

**Cancellation cases.** At $z=-1$ the plant reduces to $1/((s+2)(s+4))$. At $z=-2$ it reduces to $1/((s+1)(s+4))$, and at $z=-4$ to $1/((s+1)(s+2))$. Each has a nonnegative impulse response, which is consistent with the result above.

**Cross-check by factorization.** For $z\leq -1$:
$$
\frac{s-z}{s+1}=1+\frac{-z-1}{s+1}
$$
has impulse response $\delta(t)+(-z-1)e^{-t}$, which is nonnegative. The remaining factor $1/((s+2)(s+4))$ has the positive impulse response $\tfrac12(e^{-2t}-e^{-4t})$. Convolving two nonnegative impulse responses gives $h\geq 0$.

Note that the pole-zero cancellation $z=-1$ is only one member of the set, so answering just $z=-1$ is incomplete.

**Final result:** the step response is monotone if and only if
$$
z\in(-\infty,\,-1],
$$
that is, $z\leq -1$.

=== Q3-068 ===
QUESTION:
A unity negative-feedback loop has loop transfer function

$$
L(s) = \frac{K\,(2-s)(s+3)}{s\,(s+1)(s+5)(s^2+2s+10)},
$$

with real gain $K > 0$. The closed-loop poles are the roots of $1 + L(s) = 0$. Consider the root locus, meaning the paths of all closed-loop poles as $K$ increases from $0$ to $+\infty$ (only $K > 0$).

As $K \to +\infty$, some closed-loop poles tend to infinity. Those branches approach straight-line asymptotes. Each asymptote is a ray $s = \sigma_a + r e^{j\theta}$, $r \geq 0$, that starts from a common real point $\sigma_a$ (the centroid). $\theta$ is measured counterclockwise from the positive real axis.

Determine:
(a) the number of asymptotes;
(b) the set of all asymptote angles $\theta$, in degrees, with each angle in $[0^\circ, 360^\circ)$;
(c) the centroid $\sigma_a$, as an exact rational number.

GIVEN ANSWER:
**Poles and zeros.**
- Open-loop poles: $0,\ -1,\ -5,\ -1 \pm 3j$, so $n = 5$.
- Open-loop zeros: $s = 2$ (right half plane) and $s = -3$, so $m = 2$.

**(a) Number of asymptotes.** $n - m = 5 - 2 = 3$.

**Sign bookkeeping.** Write $(2-s) = -(s-2)$. In monic form,

$$
L(s) = -K\,\frac{(s-2)(s+3)}{s(s+1)(s+5)(s^2+2s+10)} = -K\,G_0(s),
$$

where $G_0$ has monic numerator and denominator.

The characteristic equation becomes $1 - K G_0(s) = 0$, that is, $K G_0(s) = +1$. For $K > 0$ the phase condition is therefore $\angle G_0(s) = 0^\circ + k\cdot 360^\circ$. This is the complementary ($0^\circ$) locus, not the usual $180^\circ$ locus.

**(b) Angles.** On the $0^\circ$ locus, far from the poles and zeros, $\angle G_0 \approx -(n-m)\theta = -k\cdot 360^\circ$. This gives $\theta = k\cdot 360^\circ/3$:

$$
\theta \in \{0^\circ,\ 120^\circ,\ 240^\circ\}.
$$

The usual $180^\circ$-locus formula would give $\{60^\circ, 180^\circ, 300^\circ\}$, which is wrong here.

**(c) Centroid.**
- Sum of the poles: $0 + (-1) + (-5) + (-1+3j) + (-1-3j) = -8$.
- Sum of the zeros: $2 + (-3) = -1$.

$$
\sigma_a = \frac{\sum p_i - \sum z_j}{n-m} = \frac{-8 - (-1)}{3} = -\frac{7}{3}.
$$

The overall gain sign does not change the centroid.

**Final result:** 3 asymptotes; angles $\{0^\circ, 120^\circ, 240^\circ\}$; centroid $\sigma_a = -7/3$.

=== Q3-069 ===
QUESTION:
A unity negative-feedback loop has loop transfer function $L(s) = K\,G_0(s)$ with

$G_0(s) = \dfrac{s+1}{(s^2+4)(s+0.5)}$,

where $K$ is a real, nonzero gain (it may be negative). The closed-loop characteristic equation is $1 + K G_0(s) = 0$.

Nyquist contour $\Gamma$: go up the imaginary axis from $-jR$ to $+jR$, then close with a semicircle of radius $R$ in the right half-plane, so the contour runs clockwise. Let $R \to \infty$. At the open-loop poles $s = \pm 2j$, the contour leaves the axis on small semicircles of radius $\varepsilon \to 0$ that bulge into the right half-plane. These poles therefore lie outside $\Gamma$. Define:

- $P$: the number of open-loop poles enclosed by $\Gamma$.
- $N$: the net number of clockwise encirclements of the point $-1$ by the image of $\Gamma$ under $L$.
- $Z$: the number of closed-loop poles in the open right half-plane.

Use the Nyquist relation $Z = N + P$.

(a) Consider the small indentation around $s = +2j$, traversed in the direction of increasing $\omega$. Its image under $G_0$ is an arc of radius tending to infinity. Give:
- the arc's starting angle and ending angle, in degrees, measured from the positive real axis, taken in $(-180^\circ, 180^\circ]$, to 4 significant figures;
- whether the arc is traversed clockwise or counterclockwise.

(b) Give $N$ and $Z$ for $K = 1$ and for $K = -3$.

(c) Give, as an exact set, all real $K$ for which the closed loop is asymptotically stable. Also give the value of $Z$ on every open interval of the real $K$-axis into which the boundary values of that set (together with $K=0$) divide it.

GIVEN ANSWER:
**Setup.** The open-loop poles are $\pm 2j$ and $-0.5$. The indentations exclude $\pm 2j$, so $P = 0$ and $Z = N$. Encirclements of $-1$ by $KG_0$ are the same as encirclements of $-1/K$ by $G_0$.

**Frequency response.** We have
$\dfrac{j\omega+1}{j\omega+0.5} = \dfrac{(0.5+\omega^2) - 0.5j\omega}{0.25+\omega^2}$.

Hence
$G_0(j\omega) = \dfrac{(0.5+\omega^2) - 0.5j\omega}{(4-\omega^2)(0.25+\omega^2)}$.

- For $0<\omega<2$, the curve lies in the 4th quadrant.
- As $\omega\to 2^-$, it goes to infinity along the direction $\arg = -\arctan\frac{0.5\cdot 2}{4.5} = -\arctan(2/9) = -12.53^\circ$.
- For $\omega>2$, it lies in the 2nd quadrant and tends to $0$.
- At $\omega=0$, $G_0(0)=0.5$.
- For finite $\omega \neq 0$, $\operatorname{Im}G_0 \neq 0$, so there are no other finite real-axis crossings.
- Negative frequencies give the mirror image.

**(a) Indentation at $+2j$.** Write $s = 2j+\varepsilon e^{j\theta}$ with $\theta$ going from $-90^\circ$ to $+90^\circ$. Near the pole, $G_0 \approx \rho/(s-2j)$, where the residue is
$\rho = \dfrac{1+2j}{4j(0.5+2j)} = \dfrac{-2-9j}{34}$, with $\arg\rho = -102.53^\circ$.

So $G_0 \approx (|\rho|/\varepsilon)\,e^{j(\arg\rho-\theta)}$:

- The angle runs from $-102.53^\circ+90^\circ = -12.53^\circ$ to $-102.53^\circ-90^\circ = -192.53^\circ \equiv 167.47^\circ$.
- The angle decreases by $180^\circ$, so the arc is traversed **clockwise**.
- On the way it passes through $-90^\circ$ and $-180^\circ$, so it crosses the negative real axis at infinity.

By symmetry, the arc at $-2j$ runs clockwise from $192.53^\circ$ to $12.53^\circ$. It also crosses the negative real axis at infinity, again clockwise.

Encirclement count for a point $a$ on the real axis:
- $a<0$: both infinite arcs pass clockwise around it, so $N=2$.
- $0<a<0.5$: the only crossing to the right of $a$ is at $0.5$ ($\omega=0$). There the curve passes from the 1st quadrant ($\omega<0$) to the 4th quadrant ($\omega>0$), which is a downward, i.e. clockwise, crossing. So $N=1$.
- $a>0.5$: $N=0$.

**(b) The two gains.**
- $K=1$: $a=-1/K=-1<0$, so $N=2$ and $Z=2$.
- $K=-3$: $a=1/3\in(0,0.5)$, so $N=1$ and $Z=1$.

**(c) Ranges of $K$.**
- $K>0$ gives $a<0$, so $Z=2$.
- $K<0$ gives $a=1/|K|$:
  - $|K|<2 \Rightarrow a>0.5$, so $Z=0$.
  - $|K|>2 \Rightarrow 0<a<0.5$, so $Z=1$.

**Routh check.** The characteristic polynomial is $s^3+0.5s^2+(4+K)s+(2+K)$. The first column of the Routh array is $1,\ 0.5,\ -K,\ 2+K$. Its sign changes give $Z=2$ for $K>0$, $0$ for $-2<K<0$, and $1$ for $K<-2$, which agrees with the Nyquist count. At $K=0$ the closed-loop poles are $\pm2j$; at $K=-2$ there is a closed-loop pole at $s=0$. Neither is asymptotically stable.

Final result:
- (a) The arc starts at $-12.53^\circ$, ends at $167.5^\circ$ (equivalently $-192.5^\circ$ unwrapped), and is traversed clockwise through $180^\circ$.
- (b) $K=1$: $N=2$, $Z=2$. $K=-3$: $N=1$, $Z=1$.
- (c) The closed loop is asymptotically stable exactly for $K\in(-2,\,0)$. On the other intervals, $Z=1$ for $K<-2$ and $Z=2$ for $K>0$.

=== Q3-070 ===
QUESTION:
A unity negative-feedback loop has the loop transfer function

$$
L(s)=\frac{(s+6)^2}{s\,(s+1)^2\,(s^2+0.5\,s+36)}.
$$

The quadratic factor is a lightly damped mode with $\omega_0=6$ rad/s and $\zeta=1/24$.

Define a phase crossover frequency as any $\omega>0$ (in rad/s) at which $L(j\omega)$ is real and strictly negative. Equivalently, $\angle L(j\omega)=-180^\circ$ modulo $360^\circ$. Frequencies at which $L(j\omega)$ is real and positive do not count.

Determine how many phase crossover frequencies this loop has. Give all of them as exact closed-form expressions, for example nested square roots of integers.

GIVEN ANSWER:
**Phase bookkeeping.** For $\omega>0$, write $Q(j\omega)=36-\omega^2+0.5j\omega$. Then

$$
\angle L(j\omega)=2\arctan\tfrac{\omega}{6}-\tfrac{\pi}{2}-2\arctan\omega-\arg Q(j\omega)=-\tfrac{\pi}{2}-\varphi(\omega),
$$

where $\varphi(\omega)=2\theta(\omega)+\arg Q(j\omega)$ and $\theta=\arctan\omega-\arctan(\omega/6)\in(0,\pi/2)$.

Since $\arg Q\in(0,\pi)$, we have $\varphi\in(0,2\pi)$. So $L(j\omega)$ is real exactly when $\varphi=\pi/2$ (negative real, which counts) or $\varphi=3\pi/2$ (positive real, which does not count).

**Reality condition.** $L$ is real if and only if $\operatorname{Im}[N(j\omega)\overline{D(j\omega)}]=0$. We have

$$
(6+j\omega)(1-j\omega)=6+\omega^2-5j\omega.
$$

Squaring gives $a+jb$ with $a=(6+\omega^2)^2-25\omega^2=(x-4)(x-9)$, where $x=\omega^2$, and $b=-10\omega(6+x)$.

Multiplying by $\overline{j\omega}=-j\omega$ and by $\overline{Q}=c-jd$, with $c=36-x$ and $d=0.5\omega$, gives

$$
N\overline{D}=\omega\,(bc-ad)-j\,\omega\,(bd+ac).
$$

The imaginary part vanishes when $ac+bd=0$:

$$
(x-4)(x-9)(36-x)-5x(x+6)=0 \;\Longleftrightarrow\; x^3-44x^2+534x-1296=0.
$$

This factors as

$$
(x-24)(x^2-20x+54)=0,
$$

so $x\in\{10-\sqrt{46},\ 24,\ 10+\sqrt{46}\}$, which is approximately $\{3.218,\ 24,\ 16.782\}$. All three roots are positive, giving three real-axis points.

**Sign check.** The sign of $\operatorname{Re}L$ equals the sign of $bc-ad=\omega[-10(6+x)(36-x)-0.5(x-4)(x-9)]$:

- At $x=24$: $\omega(-3600-150)<0$.
- At $x\approx3.218$: $\omega(-3021.6-2.3)<0$.
- At $x\approx16.782$: $\omega(-4378-50)<0$.

All three points are on the negative real axis.

The same result follows from the phase picture:

- Near $\omega\approx1.79$, the lead–lag term $2\theta$ rises through $\pi/2$, giving the first crossing.
- Near $\omega\approx4.10$, $2\theta$ decays faster than the resonance phase grows, so $\varphi$ falls back through $\pi/2$.
- At $\omega=\sqrt{24}$, just below $\omega_0=6$, the lightly damped mode's rapidly growing phase pushes $\varphi$ up through $\pi/2$ a third time. Then $\varphi\to\pi$ and never reaches $3\pi/2$.

**Final result:** There are **3** phase crossover frequencies:

$$
\omega=\sqrt{10-\sqrt{46}}\approx1.794,\qquad \omega=\sqrt{10+\sqrt{46}}\approx4.097,\qquad \omega=2\sqrt6\approx4.899\ \text{rad/s}.
$$

=== Q3-071 ===
QUESTION:
Consider the continuous-time linear system $\dot x = A x + B u$ with state $x \in \mathbb{R}^3$, scalar input $u$, and real parameter $a$:

$$
A = \begin{pmatrix} a & 1 & 0 \\ 1 & a & 0 \\ 0 & 0 & 1 \end{pmatrix}, \qquad B = \begin{pmatrix} 1 \\ 1 \\ 1 \end{pmatrix}.
$$

Use these definitions:

- The pair $(A,B)$ is **controllable** if the controllability matrix $W_c = [\,B \;\; AB \;\; A^2B\,]$ has rank 3.
- The pair $(A,B)$ is **stabilizable** if there exists a real $1\times 3$ gain $K$ such that every eigenvalue of $A - BK$ has strictly negative real part. Here the state feedback is $u = -Kx$.

Find the set of **all** real values of $a$ for which $(A,B)$ is stabilizable but not controllable. Give your answer as an exact set, written as a union of intervals. State explicitly whether each endpoint is included or excluded, and list any isolated excluded points.

GIVEN ANSWER:
**Step 1: Controllability.**

$$
B = \begin{pmatrix}1\\1\\1\end{pmatrix},\quad AB = \begin{pmatrix}a+1\\a+1\\1\end{pmatrix},\quad A^2B = \begin{pmatrix}(a+1)^2\\(a+1)^2\\1\end{pmatrix}.
$$

Rows 1 and 2 of $W_c$ are identical for every $a$, so $\operatorname{rank} W_c \leq 2$. The pair $(A,B)$ is therefore never controllable. The condition "not controllable" holds for all real $a$, and the question reduces to finding where the pair is stabilizable.

**Step 2: Find the uncontrollable modes.**

Let $d = x_1 - x_2$. Then
$$
\dot d = (a x_1 + x_2 + u) - (x_1 + a x_2 + u) = (a-1)\,d.
$$
The input cancels, so the eigenvalue $\lambda = a-1$ (eigenvector $(1,-1,0)^T$) is uncontrollable for every $a$.

Now let $s = x_1 + x_2$. The rest of the system is
$$
\dot s = (a+1)s + 2u, \qquad \dot x_3 = x_3 + u.
$$
This is a diagonal system with both input gains nonzero. It is controllable if and only if its two eigenvalues are distinct, i.e. $a + 1 \neq 1$, i.e. $a \neq 0$.

At $a = 0$, take $w = (1,1,-2)$. Then $wA = (1,1,-2) = 1\cdot w$ and $wB = 0$. By the PBH test, the eigenvalue $\lambda = 1$ is also uncontrollable at $a = 0$.

**Step 3: Stabilizability.**

The pair is stabilizable if and only if every uncontrollable eigenvalue has strictly negative real part.

- **Mode $a-1$:** we need $a - 1 < 0$, i.e. $a < 1$.
  - At $a = 1$ this eigenvalue is $0$. No feedback can move it, so $a = 1$ is **excluded**.
- **Point $a = 0$:** the uncontrollable eigenvalue $+1$ is unstable, so $a = 0$ is **excluded**.
- **Other values with $a < 1$, $a \neq 0$:** the only uncontrollable eigenvalue is $a - 1 < 0$, so the pair is stabilizable.
  - At $a = -2$, the eigenvalue $a+1 = -1$ coincides with $a - 1$? No: $a-1=-3$ and $a+1=-1$, so nothing coincides. No other eigenvalue coincidences occur for $a < 1$, $a \neq 0$.

Final result:
$$
a \in (-\infty,\,0)\,\cup\,(0,\,1).
$$
Both $a = 0$ and $a = 1$ are excluded. There is no lower bound.

=== Q3-072 ===
QUESTION:
A continuous-time plant with input $u(t)$ and output $y(t)$ is

$$
G(s) = \frac{2\,e^{-1.2 s}}{s+1}.
$$

The time constant and the delay are in seconds. The plant is driven by a zero-order hold (ZOH) with sample period $h = 0.5$ s, so $u(t) = u_k$ for $kh \leq t < (k+1)h$. The output is sampled synchronously, $y_k = y(kh)$. The delay $1.2$ s is not an integer multiple of $h$.

Let $H(z)$ be the exact pulse transfer function from the sequence $\{u_k\}$ to the sequence $\{y_k\}$, where $z$ is the forward-shift operator ($z\,y_k = y_{k+1}$). Write $H(z)$ as a ratio of polynomials in $z$ with all common factors cancelled.

Find all finite zeros of $H(z)$, meaning all finite complex $z$ where the numerator polynomial is zero. This does not mean the poles of $H(z)$, the zeros at infinity, or the factor $z^{-d}$ that accounts for the delay. Also state how many such finite zeros there are.

Give each zero as an exact closed-form expression and also as a decimal to 4 significant figures.

GIVEN ANSWER:
**Split the delay.** Write $\tau = 1.2 = d\,h + \tau'$ with $d = 2$ and $\tau' = 0.2$, so $0 < \tau' < h$. Then $h - \tau' = 0.3$.

**Integrate over one sample interval.** Take $a = 1$ and $K = 2$. Over $[kh, kh+h)$, the delayed input $u(t-\tau)$ equals $u_{k-d-1}$ on $[kh, kh+\tau')$ and $u_{k-d}$ on $[kh+\tau', kh+h)$. Integrating $\dot x = -a x + K\,u(t-\tau)$ over the interval gives

$$
x_{k+1} = \Phi x_k + b_1 u_{k-d} + b_2 u_{k-d-1},
$$

where

- $\Phi = e^{-ah} = e^{-0.5}$,
- $b_1 = \frac{K}{a}\left(1 - e^{-a(h-\tau')}\right) = 2\left(1 - e^{-0.3}\right)$,
- $b_2 = \frac{K}{a}\left(e^{-a(h-\tau')} - e^{-ah}\right) = 2\left(e^{-0.3} - e^{-0.5}\right)$.

**Form the pulse transfer function.** Since $y_k = x_k$,

$$
H(z) = \frac{b_1 z + b_2}{z^{d+1}(z - \Phi)} = \frac{b_1 z + b_2}{z^{3}\,(z - e^{-0.5})}.
$$

No factors cancel, because $-b_2/b_1 \neq 0$ and $-b_2/b_1 \neq \Phi$.

**Find the zeros.** The numerator $b_1 z + b_2$ is first-order, so there is exactly one finite zero:

$$
z_0 = -\frac{b_2}{b_1} = -\frac{e^{-0.3} - e^{-0.5}}{1 - e^{-0.3}}.
$$

Numerically, $e^{-0.3} = 0.7408182$ and $e^{-0.5} = 0.6065307$. This gives $z_0 = -0.1342876 / 0.2591818 = -0.518121\ldots$

This zero comes only from the fractional part of the delay. A common mistake is to use $\tau'$ where $h - \tau'$ belongs (or the reverse). That gives $-(e^{-0.2} - e^{-0.5})/(1 - e^{-0.2}) \approx -1.155$, which is wrong.

**Final result:** there is exactly one finite zero,
$$
z_0 = -\dfrac{e^{-0.3}-e^{-0.5}}{1-e^{-0.3}} \approx -0.5181.
$$
