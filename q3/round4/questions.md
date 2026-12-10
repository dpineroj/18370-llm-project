## Question 3

### R4-002

**Question:**
Consider the linear system

$\dot{x} = A x + B u, \quad y = C x$, with $A = \begin{pmatrix} 1 & 2 \\ 3 & 0 \end{pmatrix}$, $B = \begin{pmatrix} 2 \\ 1 \end{pmatrix}$, $C = \begin{pmatrix} 1 & 3 \end{pmatrix}$.

Transform it to modal (diagonal) form $\dot{z} = \Lambda z + \tilde{B} u$, $y = \tilde{C} z$, using these conventions:

1. The change of coordinates is $x = T z$. This gives $\Lambda = T^{-1} A T$, $\tilde{B} = T^{-1} B$ and $\tilde{C} = C T$.
2. The columns of $T$ are eigenvectors of $A$. They are ordered so that the eigenvalues on the diagonal of $\Lambda$ are in **increasing** order. The first column belongs to the smaller eigenvalue.
3. Each eigenvector is scaled so that its **first nonzero entry equals 1**.

Give $\Lambda$, $T$, $\tilde{B}$ and $\tilde{C}$ exactly, as fractions or integers.

**Correct Answer:**
**Eigenvalues.** The characteristic polynomial is $\det(\lambda I - A) = \lambda(\lambda - 1) - 6 = \lambda^2 - \lambda - 6 = (\lambda - 3)(\lambda + 2)$. In increasing order the eigenvalues are $\lambda_1 = -2$ and $\lambda_2 = 3$.

**Eigenvectors.**
- For $\lambda_1 = -2$: $(A + 2I)v = \begin{pmatrix} 3 & 2 \\ 3 & 2 \end{pmatrix} v = 0$, so $3v_1 + 2v_2 = 0$. With the first entry set to 1, $v^{(1)} = (1, -3/2)^T$.
- For $\lambda_2 = 3$: $(A - 3I)v = \begin{pmatrix} -2 & 2 \\ 3 & -3 \end{pmatrix} v = 0$, so $v_1 = v_2$. With the first entry set to 1, $v^{(2)} = (1, 1)^T$.

This gives $T = \begin{pmatrix} 1 & 1 \\ -3/2 & 1 \end{pmatrix}$ and $\Lambda = \mathrm{diag}(-2, 3)$.

**Inverse.** $\det T = 1 + 3/2 = 5/2$, so
$T^{-1} = \frac{2}{5}\begin{pmatrix} 1 & -1 \\ 3/2 & 1 \end{pmatrix} = \begin{pmatrix} 2/5 & -2/5 \\ 3/5 & 2/5 \end{pmatrix}$.

**Transformed input matrix.**
$\tilde{B} = T^{-1} B = \begin{pmatrix} 4/5 - 2/5 \\ 6/5 + 2/5 \end{pmatrix} = \begin{pmatrix} 2/5 \\ 8/5 \end{pmatrix}$.

**Transformed output matrix.**
$\tilde{C} = C T = \begin{pmatrix} 1 - 9/2 & 1 + 3 \end{pmatrix} = \begin{pmatrix} -7/2 & 4 \end{pmatrix}$.

**Consistency check.** The transfer function is $C(sI - A)^{-1}B = \frac{5s + 17}{(s + 2)(s - 3)}$. Its residues are $-7/5$ at $s = -2$ and $32/5$ at $s = 3$. These equal the products $\tilde{C}_1 \tilde{B}_1 = (-7/2)(2/5) = -7/5$ and $\tilde{C}_2 \tilde{B}_2 = 4 \cdot 8/5 = 32/5$.

Final result:
- $\Lambda = \mathrm{diag}(-2, 3)$
- $T = \begin{pmatrix} 1 & 1 \\ -3/2 & 1 \end{pmatrix}$
- $\tilde{B} = \begin{pmatrix} 2/5 \\ 8/5 \end{pmatrix}$
- $\tilde{C} = \begin{pmatrix} -7/2 & 4 \end{pmatrix}$

**Topic:**
Modal form with normalized eigenvectors

### R4-003

**Question:**
Consider the linear time-invariant system $\dot{x}(t) = A x(t)$ with

$$
A = \begin{pmatrix} 0 & -5 \\ 2 & -2 \end{pmatrix}.
$$

Let $\Phi(t) = e^{At}$ be the matrix exponential (state-transition matrix), so that $x(t) = e^{At}x(0)$. Write $[e^{At}]_{11}$ for the entry of $e^{At}$ in row 1, column 1.

First find the eigenvalues of $A$. Then compute $[e^{At}]_{11}$ at $t = \pi/4$. Give the answer as an exact closed-form expression, with no decimals.

**Correct Answer:**
**Eigenvalues.** $\operatorname{tr}A = -2$ and $\det A = 0\cdot(-2) - (-5)(2) = 10$. The characteristic polynomial is $\lambda^2 + 2\lambda + 10 = 0$, so $\lambda = -1 \pm 3i$. Write $\sigma = -1$ and $\omega = 3$.

**Closed form of $e^{At}$.** Let $M = A - \sigma I = A + I$. By Cayley–Hamilton, $(A+I)^2 = -9I$, so $M^2 = -\omega^2 I$. Since $\sigma I$ commutes with $M$,

$$
e^{At} = e^{\sigma t}e^{Mt} = e^{-t}\left[\cos(3t)\,I + \frac{\sin(3t)}{3}\,(A+I)\right].
$$

This follows from splitting the power series of $e^{Mt}$ into even and odd powers.

Here
$$
A + I = \begin{pmatrix} 1 & -5 \\ 2 & -1\end{pmatrix}.
$$

So the (1,1) entry is
$$
[e^{At}]_{11} = e^{-t}\left[\cos 3t + \tfrac{1}{3}\sin 3t\right].
$$

**Evaluate at $t=\pi/4$.** Here $3t = 3\pi/4$, so $\cos(3\pi/4) = -\tfrac{\sqrt2}{2}$ and $\sin(3\pi/4) = \tfrac{\sqrt2}{2}$. Then

$$
[e^{A\pi/4}]_{11} = e^{-\pi/4}\left(-\frac{\sqrt2}{2} + \frac{\sqrt2}{6}\right) = e^{-\pi/4}\left(-\frac{3\sqrt2 - \sqrt2}{6}\right) = -\frac{\sqrt2}{3}\,e^{-\pi/4}.
$$

**Final result:** The eigenvalues are $-1 \pm 3i$, and
$$
[e^{A\pi/4}]_{11} = -\dfrac{\sqrt{2}}{3}\,e^{-\pi/4} \approx -0.2149.
$$

**Topic:**
Matrix exponential entry, complex eigenvalues

### R4-004

**Question:**
A plant is given in state-space form:

$\dot{x} = A x + B u, \quad y = C x$, with $A = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$, $B = \begin{pmatrix} 0 \\ 1 \end{pmatrix}$, $C = \begin{pmatrix} 1 & 0 \end{pmatrix}$.

It is controlled by an observer-based output-feedback controller made of two parts.

- **State estimator:** $\dot{\hat{x}} = A\hat{x} + B u + L\,(y - C\hat{x})$, with $L = \begin{pmatrix} 5 \\ 6 \end{pmatrix}$.
- **Control law:** $u = -K\hat{x} + k_r r$, with $K = \begin{pmatrix} 2 & 3 \end{pmatrix}$.

Take the reference to be $r(t) \equiv 0$. The controller is the dynamic system whose input is the measured output $y$ and whose output is the control signal $u$. Define its transfer function as
$$
H(s) = \frac{U(s)}{Y(s)},
$$
computed with zero initial estimator state. Note that $H(s)$ is the ratio of $U$ to $Y$ exactly as written, including any sign. It is **not** the "negative-feedback controller" $C(s)$ defined by $u = -C(s)\,y$.

Give $H(s)$ as an exact ratio of polynomials in $s$ with integer coefficients and a monic denominator.

**Correct Answer:**
**Eliminate the control law.** With $r = 0$, substitute $u = -K\hat{x}$ into the estimator:
$$
\dot{\hat{x}} = (A - BK - LC)\,\hat{x} + L\,y, \qquad u = -K\hat{x}.
$$
This gives
$$
H(s) = -K\,(sI - A + BK + LC)^{-1} L.
$$

**Form the closed-loop estimator matrix.**
- $A - BK = \begin{pmatrix} 0 & 1 \\ -2 & -3 \end{pmatrix}$
- $LC = \begin{pmatrix} 5 & 0 \\ 6 & 0 \end{pmatrix}$
- $M = A - BK - LC = \begin{pmatrix} -5 & 1 \\ -8 & -3 \end{pmatrix}$

**Invert $sI - M$.**
$$
sI - M = \begin{pmatrix} s+5 & -1 \\ 8 & s+3 \end{pmatrix}, \qquad \det(sI - M) = (s+5)(s+3) + 8 = s^2 + 8s + 23.
$$
$$
(sI - M)^{-1} = \frac{1}{s^2 + 8s + 23}\begin{pmatrix} s+3 & 1 \\ -8 & s+5 \end{pmatrix}.
$$

**Multiply by $L$, then by $K$.**
$$
(sI - M)^{-1} L = \frac{1}{s^2 + 8s + 23}\begin{pmatrix} 5(s+3) + 6 \\ -40 + 6(s+5) \end{pmatrix} = \frac{1}{s^2 + 8s + 23}\begin{pmatrix} 5s + 21 \\ 6s - 10 \end{pmatrix}.
$$
$$
K(\cdot) = \frac{2(5s+21) + 3(6s-10)}{s^2 + 8s + 23} = \frac{28s + 12}{s^2 + 8s + 23}.
$$

**Sanity check.** The plant is $P(s) = 1/s^2$. Closing the loop with $u = H y$ gives the characteristic polynomial
$$
s^2(s^2 + 8s + 23) + 28s + 12 = s^4 + 8s^3 + 23s^2 + 28s + 12.
$$
This equals $(s^2 + 3s + 2)(s^2 + 5s + 6)$, the product of the controller and observer polynomials, as the separation principle requires.

Final result:
$$
H(s) = \frac{U(s)}{Y(s)} = -\,\frac{28s + 12}{s^2 + 8s + 23}.
$$
The commonly quoted negative-feedback controller $C(s) = (28s + 12)/(s^2 + 8s + 23)$ differs from $H(s)$ by the sign.

**Topic:**
Observer-based controller transfer function y to u

### R4-005

**Question:**
Two identical second-order subsystems are driven by the same scalar input $u$:

$$
\dot x_1 = A x_1 + B u,\qquad \dot x_2 = A x_2 + B u,\qquad A=\begin{pmatrix}0 & 1\\ -3 & -4\end{pmatrix},\quad B=\begin{pmatrix}1\\ -1\end{pmatrix},
$$

where $x_1, x_2 \in \mathbb{R}^2$. Stack them into the 4-state aggregate system $\dot x = \mathcal{A}x + \mathcal{B}u$ with $x = (x_1^T, x_2^T)^T$, $\mathcal{A} = \mathrm{diag}(A, A)$ and $\mathcal{B} = (B^T, B^T)^T$. There is no feedback.

Use these definitions:
- The **number of uncontrollable modes** of the aggregate is $4 - \operatorname{rank}\,\mathcal{W}_c$, where $\mathcal{W}_c = [\mathcal{B}\ \ \mathcal{A}\mathcal{B}\ \ \mathcal{A}^2\mathcal{B}\ \ \mathcal{A}^3\mathcal{B}]$.
- The **uncontrollable eigenvalues** are the eigenvalues of the block $\tilde A_{22}$ in a controllability (Kalman) decomposition
$$
T^{-1}\mathcal{A}T=\begin{pmatrix}\tilde A_{11} & \tilde A_{12}\\ 0 & \tilde A_{22}\end{pmatrix},
$$
where the first columns of $T$ form a basis of the controllable subspace (the range of $\mathcal{W}_c$). List them with algebraic multiplicity.

Give two things:
(a) the number of uncontrollable modes, as an integer;
(b) all uncontrollable eigenvalues, as a list of exact values with multiplicity.

**Correct Answer:**
**Single subsystem.** The characteristic polynomial of $A$ is $s^2+4s+3$, so the eigenvalues are $-1$ and $-3$.

Compute $AB = (-1,\ -3+4)^T = (-1,\ 1)^T = -B$. So $B$ is an eigenvector of $A$ for eigenvalue $-1$. The controllability matrix $[B\ \ AB]$ therefore has rank 1.

- The controllable subspace is $\mathrm{span}\{B\}$, which carries eigenvalue $-1$.
- The remaining eigenvalue, $-3$, is uncontrollable within a single subsystem.

As a check, the left eigenvector of $A$ for $-3$ is $w=(1,1)^T$. It satisfies $w^TA=-3w^T$ and $w^TB=0$.

**Aggregate system.** Change coordinates to $s = x_1 + x_2$ and $d = x_1 - x_2$. This gives

$$
\dot s = A s + 2Bu,\qquad \dot d = A d.
$$

There are three separate contributions to the uncontrollable part:

1. **Difference $d$.** It is not affected by $u$ at all. Both of its modes are uncontrollable, with eigenvalues $-1$ and $-3$.
2. **Sum $s$.** This is the pair $(A, 2B)$, which has the same rank deficiency as $(A,B)$. One more mode is uncontrollable, with eigenvalue $-3$.
3. **Controllable part.** Only one mode is controllable, with eigenvalue $-1$.

Directly: $\mathcal{A}^k\mathcal{B} = (-1)^k\mathcal{B}$, so $\operatorname{rank}\mathcal{W}_c = 1$. The controllable subspace is $\mathrm{span}\{(B^T,B^T)^T\}$ and carries eigenvalue $-1$.

The aggregate has eigenvalues $\{-1,-1,-3,-3\}$. Removing the single controllable eigenvalue $-1$ leaves the uncontrollable eigenvalues $\{-1,-3,-3\}$.

**PBH check.**
- At $\lambda=-1$, the left null space of $\lambda I-\mathcal{A}$ is 2-dimensional. One direction is killed by $\mathcal{B}$, so the deficiency is 1.
- At $\lambda=-3$, both left eigenvectors $(w^T,0)$ and $(0,w^T)$ annihilate $\mathcal{B}$, so the deficiency is 2.
- The total is $1 + 2 = 3$, which agrees.

Final result:
(a) 3 uncontrollable modes.
(b) The uncontrollable eigenvalues are $\{-1,\,-3,\,-3\}$.

**Topic:**
Uncontrollable modes of parallel identical subsystems

### R4-006

**Question:**
A unity negative-feedback loop has the plant

$$
P(s) = \frac{4}{s\,(s+2)^2}
$$

and a lead compensator

$$
C(s) = K\,\frac{T s + 1}{\alpha T s + 1}, \qquad K > 0,\; T > 0,\; 0 < \alpha < 1.
$$

The loop transfer function is $L(s) = C(s)P(s)$. The gain crossover frequency $\omega_c$ is the frequency at which $|L(j\omega_c)| = 1$. The phase margin is defined as $\varphi_{PM} = 180^\circ + \arg L(j\omega_c)$, where $\arg L(j\omega_c)$ is measured in degrees in the interval $(-360^\circ, 0^\circ]$.

All of the following specifications must hold:

- the gain crossover frequency is $\omega_c = 2$ rad/s;
- the phase margin is exactly $50^\circ$;
- the maximum phase lead of $C(s)$ occurs exactly at $\omega_c$, so it is entirely spent at crossover.

Proceed in three stages:

(a) Find the phase lead that $C(j\omega_c)$ must contribute, in degrees.

(b) Find $\alpha$ and $T$ as exact closed-form expressions. Trigonometric functions of exact angles in degrees are allowed.

(c) Find the gain $K$. Give it as an exact expression and also as a decimal to 4 significant figures.

**Correct Answer:**
**(a) Required phase lead.**

$$
\arg P(j2) = -90^\circ - 2\arctan(2/2) = -90^\circ - 90^\circ = -180^\circ.
$$

A $50^\circ$ phase margin requires $\arg L(j2) = -130^\circ$. The compensator must therefore supply

$$
\varphi_m = -130^\circ - (-180^\circ) = 50^\circ.
$$

**(b) $\alpha$ and $T$.**

The phase of the lead network is $\arctan(\omega T) - \arctan(\alpha\omega T)$.

- Its maximum occurs at $\omega_m = 1/(T\sqrt{\alpha})$.
- At that frequency $\sin\varphi_m = \dfrac{1-\alpha}{1+\alpha}$.

Solving for $\alpha$:

$$
\alpha = \frac{1-\sin 50^\circ}{1+\sin 50^\circ}.
$$

The identity $\dfrac{1-\sin\varphi}{1+\sin\varphi} = \tan^2\!\left(45^\circ - \dfrac{\varphi}{2}\right)$ simplifies this to

$$
\alpha = \tan^2 20^\circ \approx 0.13247.
$$

Setting $\omega_m = \omega_c = 2$ gives $T = \dfrac{1}{2\sqrt{\alpha}}$, so

$$
T = \frac{1}{2\tan 20^\circ} = \frac{\cot 20^\circ}{2} \approx 1.37374 \text{ s}.
$$

**(c) Gain $K$.**

At $\omega_m$ the lead network's magnitude is $|C(j\omega_m)| = K/\sqrt{\alpha}$.

The plant magnitude at crossover is

$$
|P(j2)| = \frac{4}{2\cdot|2j+2|^2} = \frac{4}{2\cdot 8} = \frac{1}{4}.
$$

Imposing $|L(j2)| = 1$:

$$
\frac{K}{\sqrt{\alpha}}\cdot\frac{1}{4} = 1 \;\Rightarrow\; K = 4\sqrt{\alpha} = 4\tan 20^\circ \approx 1.4559.
$$

**Uniqueness of the crossover.** The plant's log-magnitude slope is strictly below $-20$ dB/decade for all $\omega > 0$. The lead network's slope is strictly below $+20$ dB/decade. So $|L(j\omega)|$ is strictly decreasing, and $\omega = 2$ is the only crossover.

Final result:

- (a) $\varphi_m = 50^\circ$
- (b) $\alpha = \dfrac{1-\sin 50^\circ}{1+\sin 50^\circ} = \tan^2 20^\circ$ and $T = \dfrac{1}{2\tan 20^\circ}$ s
- (c) $K = 4\tan 20^\circ \approx 1.456$ (4 significant figures)

**Topic:**
Lead compensator design for phase margin

### R4-007

**Question:**
A unity negative-feedback loop has the plant

$$
G(s)=\frac{10}{s(s+1)(s+4)}
$$

and initially no compensator, so the open loop is $L_0(s)=G(s)$. Define the velocity constant as $K_v=\lim_{s\to 0} sL(s)$, and the gain crossover frequency $\omega_c>0$ as the frequency where $|L_0(j\omega_c)|=1$. For this $L_0$ there is exactly one such frequency.

To raise $K_v$ tenfold without moving the crossover much, a lag compensator is placed in series with the plant:

$$
C(s)=\frac{s+0.3}{s+0.03}.
$$

The new open loop is $L(s)=C(s)G(s)$. Since $C(0)=10$, $K_v$ increases from $2.5$ to $25$.

The phase lost at the original crossover is defined as $\angle L_0(j\omega_c)-\angle L(j\omega_c)=-\angle C(j\omega_c)$. It is a positive number of degrees.

Compute this phase lost, in degrees, to 4 significant figures.

**Correct Answer:**
**Step 1: original crossover.** The condition $|L_0(j\omega)|=1$ gives $\omega^2(\omega^2+1)(\omega^2+16)=100$.

Substitute $x=\omega^2>0$:

$$
x^3+17x^2+16x-100=0.
$$

The left side is increasing for $x>0$, so there is exactly one positive root.

Use Newton's method. From $x=1.9$, where $f=-1.371$ and $f'=91.43$, the next iterate is $x\approx1.9150$. A second step gives $x=1.914722$.

Therefore $\omega_c=\sqrt{1.914722}=1.383735$ rad/s.

**Step 2: phase of the lag compensator at $\omega_c$.**

$$
\angle C(j\omega)=\arctan\frac{\omega}{0.3}-\arctan\frac{\omega}{0.03}.
$$

The phase lost is therefore

$$
\Delta\phi=\arctan\frac{\omega_c}{0.03}-\arctan\frac{\omega_c}{0.3}=\arctan\frac{0.3}{\omega_c}-\arctan\frac{0.03}{\omega_c}.
$$

The second form uses $\arctan a=90^\circ-\arctan(1/a)$.

The two arguments are $0.3/\omega_c=0.2168045$ and $0.03/\omega_c=0.02168045$.

- $\arctan(0.2168045)=0.2135003$ rad $=12.23267^\circ$
- $\arctan(0.02168045)=0.0216771$ rad $=1.24200^\circ$

$$
\Delta\phi=12.23267^\circ-1.24200^\circ=10.9907^\circ.
$$

**Final result:** the phase lost at the original crossover is $\Delta\phi\approx 10.99^\circ$ (4 significant figures).

**Topic:**
Lag compensator phase loss at crossover

### R4-008

**Question:**
A unity-reference two-degree-of-freedom loop is built around the plant

$$
P(s) = \frac{4}{(s+1)(s+2)}.
$$

The plant output $y$ is not measured directly. A sensor with transfer function

$$
H(s) = \frac{0.8}{0.1s+1}
$$

produces the measured signal $y_m$, so $Y_m(s) = H(s)Y(s)$. The control law is proportional with a prefilter gain $k_r$ on the reference:

$$
u(t) = k_p\big(k_r\, r(t) - y_m(t)\big), \qquad k_p = 3,
$$

and $Y(s) = P(s)U(s)$. All signals are zero for $t<0$. Negative feedback is as written above; there are no other gains or disturbances.

Define the tracking error with respect to the **true plant output**:

$$
e(t) = r(t) - y(t),
$$

not the measured output $y_m$. Let $r(t)$ be a unit step.

First verify that the closed loop is asymptotically stable. Then find the prefilter gain $k_r$ for which $\lim_{t\to\infty} e(t) = 0$. Give $k_r$ as an exact rational number.

**Correct Answer:**
**Closed-loop transfer function.** From $U = k_p(k_r R - HY)$ and $Y = PU$:

$$
\frac{Y(s)}{R(s)} = \frac{k_p k_r P(s)}{1 + k_p P(s) H(s)}.
$$

**Stability.** The characteristic polynomial is

$$
(s+1)(s+2)(0.1s+1) + 3\cdot 4\cdot 0.8 = 0.1s^3 + 1.3s^2 + 3.2s + 11.6.
$$

All coefficients are positive. The third-order Routh condition also holds, because $1.3\cdot 3.2 = 4.16 > 0.1\cdot 11.6 = 1.16$. The loop is therefore asymptotically stable, and the final value theorem applies.

**Steady state.** We have $P(0) = 2$ and $H(0) = 0.8$, so $k_p P(0) = 6$ and $k_p P(0) H(0) = 4.8$. For a unit step,

$$
y(\infty) = \frac{k_p k_r P(0)}{1 + k_p P(0) H(0)} = \frac{6k_r}{5.8}.
$$

**Prefilter gain.** Setting $e(\infty) = 1 - y(\infty) = 0$ gives

$$
k_r = \frac{5.8}{6} = \frac{29}{30}.
$$

**A nearby quantity to avoid.** Driving the *measured* output to 1, i.e. $y_m(\infty) = 1$, would instead give $k_r = 5.8/4.8 = 29/24$. That is not what the question asks for.

**Final result:** $k_r = \dfrac{29}{30} \approx 0.9667$.

**Topic:**
Prefilter gain with non-unity sensor

### R4-009

**Question:**
A plant has the transfer function

$$
P(s) = \frac{4}{s+3}.
$$

It is controlled in a unity negative-feedback loop. The error is $e = r - y$, and the control signal is $U(s) = C(s)E(s)$. The controller is a PID controller whose derivative term has a first-order filter:

$$
C(s) = k_p + \frac{k_i}{s} + \frac{k_d\, s}{1 + T_f s}, \qquad T_f = \frac{1}{20}.
$$

Here $T_f$ is fixed. The three gains $k_p$, $k_i$, $k_d$ are free real parameters.

The closed-loop characteristic polynomial is defined as the numerator of $1 + P(s)C(s)$ after it is written as a single fraction with denominator $s(s+3)(1+T_f s)$, with no cancellation. This polynomial has degree 3.

Find all triples $(k_p, k_i, k_d)$ for which the closed-loop poles (the roots of this polynomial) are exactly at $s = -2$ (double) and $s = -30$. That is, the monic characteristic polynomial must equal $(s+2)^2(s+30)$.

Give each gain as an exact rational number, and state how many such triples exist.

**Correct Answer:**
**Characteristic polynomial.** Write $1 + PC = 0$ over the common denominator $s(s+3)(1+T_f s)$. The numerator is

$$
s(s+3)(1+T_f s) + 4\left[k_p s(1+T_f s) + k_i(1+T_f s) + k_d s^2\right].
$$

Expanding and collecting powers of $s$ gives

$$
T_f s^3 + \left(1 + 3T_f + 4k_pT_f + 4k_d\right)s^2 + \left(3 + 4k_p + 4k_iT_f\right)s + 4k_i.
$$

Dividing by $T_f = 1/20$ makes it monic:

$$
s^3 + 20\left(1 + \tfrac{3}{20} + \tfrac{k_p}{5} + 4k_d\right)s^2 + 20\left(3 + 4k_p + \tfrac{k_i}{5}\right)s + 80k_i.
$$

**Target polynomial.**

$$
(s+2)^2(s+30) = (s^2 + 4s + 4)(s + 30) = s^3 + 34s^2 + 124s + 120.
$$

**Match the coefficients.** The system is triangular, so it is solved from the constant term upward.

- Constant term: $80k_i = 120$, so $k_i = \tfrac{3}{2}$.
- Coefficient of $s$: $20\left(3 + 4k_p + \tfrac{3}{10}\right) = 124$. This gives $3.3 + 4k_p = 6.2$, so $k_p = \tfrac{2.9}{4} = \tfrac{29}{40}$.
- Coefficient of $s^2$: $20\left(1.15 + \tfrac{29}{200} + 4k_d\right) = 34$. This gives $1.295 + 4k_d = 1.7$, so $k_d = \tfrac{0.405}{4} = \tfrac{81}{800}$.

The equations are linear in $(k_p, k_i, k_d)$ and the system is triangular with nonzero pivots. Therefore the solution is unique.

**Final result.** Exactly one triple exists:

$$
(k_p, k_i, k_d) = \left(\tfrac{29}{40},\ \tfrac{3}{2},\ \tfrac{81}{800}\right) = (0.725,\ 1.5,\ 0.10125).
$$

**Topic:**
Filtered PID pole placement, first-order plant

### R4-010

**Question:**
A plant is a double integrator with gain 2, $G(s) = \dfrac{2}{s^2}$ (input $u$, output $y$). It is controlled by an ideal PD controller $C(s) = k_p + k_d s$ in a unity negative-feedback loop: $u = C(s)\,(r - y)$. The gains $k_p$ and $k_d$ are arbitrary real numbers, and either may be zero or negative.

The closed-loop characteristic polynomial is written in the monic form $s^2 + a_1 s + a_0$. Use these definitions:

- When $a_0 > 0$, the natural frequency is $\omega_n = \sqrt{a_0}$ and the damping ratio is $\zeta = \dfrac{a_1}{2\sqrt{a_0}}$. These definitions apply to both complex and real roots, so $\zeta > 1$ is allowed.
- When $a_0 \leq 0$, the pair $(k_p, k_d)$ does not meet the specification.

The specification is $\zeta \geq 0.7$ and $\omega_n \leq 4$ rad/s, with both inequalities non-strict.

Find the exact set $S$ of all real pairs $(k_p, k_d)$ that meet the specification. Give $S$ as explicit inequalities on $k_p$ and $k_d$, with exact constants. State clearly whether each boundary is included or excluded, specifically:
- the line $k_p = 0$,
- the line $k_p = 8$,
- the curve where $\zeta = 0.7$ exactly.

**Correct Answer:**
**Characteristic polynomial.** The loop transfer function is $L(s) = \dfrac{2(k_d s + k_p)}{s^2}$. The closed-loop characteristic polynomial is
$$
s^2 + 2k_d\, s + 2k_p,
$$
so $a_1 = 2k_d$ and $a_0 = 2k_p$.

**Requirement $a_0 > 0$.** This holds exactly when $k_p > 0$. The line $k_p = 0$ gives $a_0 = 0$, so it is excluded.

**Natural frequency.** $\omega_n = \sqrt{2k_p}$. The condition $\omega_n \leq 4$ means $2k_p \leq 16$, so $k_p \leq 8$. The line $k_p = 8$ is included.

**Damping ratio.** $\zeta = \dfrac{2k_d}{2\sqrt{2k_p}} = \dfrac{k_d}{\sqrt{2k_p}}$. The condition $\zeta \geq 0.7$ means $k_d \geq 0.7\sqrt{2k_p}$. This curve is included. It forces $k_d > 0$. An equivalent form is $k_d > 0$ and $k_d^2 \geq 0.98\,k_p$. There is no upper bound on $k_d$, because $\zeta > 1$ (overdamped) is permitted.

**Corner check.** At $(k_p, k_d) = (8, 2.8)$: $\omega_n = 4$ and $\zeta = 2.8/4 = 0.7$. This point belongs to $S$.

Final result:
$$
S = \left\{(k_p, k_d) \in \mathbb{R}^2 \;:\; 0 < k_p \leq 8,\;\; k_d \geq 0.7\sqrt{2k_p} = \tfrac{7}{10}\sqrt{2k_p}\right\}
$$

- The line $k_p = 0$ is **excluded**.
- The line $k_p = 8$ is **included**.
- The curve $k_d = 0.7\sqrt{2k_p}$ (where $\zeta = 0.7$) is **included**.
- $S$ is unbounded above in $k_d$.

**Topic:**
PD double-integrator damping/frequency region

### R4-011

**Question:**
A unity negative-feedback loop has plant and controller

$$
P(s)=\frac{2}{(s+1)(s+3)},\qquad C(s)=\frac{b_1 s+b_0}{s^2},
$$

where $b_0$ and $b_1$ are real constants. The tracking error is $e(t)=r(t)-y(t)$. The reference is the ramp-plus-step $r(t)=1+t$ for $t\geq 0$. There are no disturbances or noise.

The plant is type 0, so by the internal model principle the loop must contain a double integrator $1/s^2$ for $e(t)\to 0$. The controller above is the lowest-order proper controller with that property.

Find the complete set of all real pairs $(b_0,b_1)$ for which both of the following hold:

1. The closed loop is asymptotically stable, meaning all roots of $s^2(s+1)(s+3)+2(b_1 s+b_0)=0$ have strictly negative real part.
2. $\lim_{t\to\infty} e(t)=0$ for $r(t)=1+t$.

Give the answer as an exact set of inequalities in $b_0$ and $b_1$. A single stabilizing pair is not a sufficient answer.

**Correct Answer:**
**Characteristic polynomial.** From $1+P(s)C(s)=0$:

$$
s^2(s+1)(s+3)+2(b_1 s+b_0)=s^4+4s^3+3s^2+2b_1 s+2b_0=0.
$$

**Routh array.**

- $s^4$: $1,\; 3,\; 2b_0$
- $s^3$: $4,\; 2b_1$
- $s^2$: $3-\tfrac{b_1}{2},\; 2b_0$
- $s^1$: $\dfrac{(3-b_1/2)\,2b_1-8b_0}{3-b_1/2}=\dfrac{b_1(6-b_1)-8b_0}{6-b_1}\cdot 2$
- $s^0$: $2b_0$

Asymptotic stability requires every entry in the first column to be strictly positive:

- From the $s^0$ row: $b_0>0$.
- From the $s^2$ row: $b_1<6$.
- From the $s^1$ row, given $b_1<6$: $b_1(6-b_1)>8b_0$, i.e. $b_0<\dfrac{b_1(6-b_1)}{8}$.

Combining with $b_0>0$ gives $b_1(6-b_1)>0$, so $0<b_1<6$. On the boundary $b_0=0$ there is a closed-loop root at $s=0$, so that boundary is excluded.

**Steady-state error.** The error transfer function is

$$
\frac{E(s)}{R(s)}=\frac{s^2(s+1)(s+3)}{s^4+4s^3+3s^2+2b_1s+2b_0},\qquad R(s)=\frac1s+\frac1{s^2}.
$$

When the loop is stable, the final value theorem applies:

$$
e(\infty)=\lim_{s\to0}\frac{(s+1)(s+3)(s+1)}{\text{char}(s)}\cdot s=0.
$$

So condition 2 holds automatically whenever condition 1 holds. It also fails whenever the loop is unstable, because then $e(t)$ does not converge.

**Final result.**

$$
\{(b_0,b_1):\ 0<b_1<6,\ \ 0<b_0<\tfrac{1}{8}b_1(6-b_1)\}.
$$

**Topic:**
Internal model principle, ramp tracking stability set

### R4-013

**Question:**
A plant has transfer function

$$
P(s) = \frac{3\,e^{-0.4 s}}{(5s+1)(0.8s+1)},
$$

where time is in seconds and the time delay is $0.4$ s. It is controlled in a standard unity negative-feedback loop, $u = C(s)(r - y)$, by a PI controller

$$
C(s) = k_p\left(1 + \frac{1}{T_i s}\right), \qquad k_p > 0,\; T_i > 0.
$$

The controller is designed as follows:

1. Choose $T_i$ so that the controller zero exactly cancels the slowest plant pole (the pole at $s=-0.2$).
2. Choose $k_p$ so that the loop transfer function $L(s) = C(s)P(s)$, with the delay included, has its gain crossover frequency at $\omega_{gc} = 0.9$ rad/s. The gain crossover frequency is the frequency where $|L(j\omega_{gc})| = 1$.

Definitions: the phase margin is $\varphi_m = 180^\circ + \arg L(j\omega_{gc})$, where $\arg L$ is the continuous phase starting from $-90^\circ$ as $\omega \to 0^+$. The phase crossover frequency $\omega_{pc}$ is the lowest positive frequency where $\arg L(j\omega_{pc}) = -180^\circ$. The gain margin is the factor $g_m = 1/|L(j\omega_{pc})|$, which is a plain number and not in dB.

Give both the phase margin $\varphi_m$ in degrees and the gain margin $g_m$, each to 4 significant figures.

**Correct Answer:**
**Controller.** The PI controller is $C(s) = k_p\,\dfrac{T_i s+1}{T_i s}$. To cancel the pole at $s=-0.2$ we need $T_i = 5$ s. Then

$$
L(s) = \frac{3k_p}{5s\,(0.8s+1)}\,e^{-0.4s}.
$$

**Gain from the crossover condition.** The delay has unit magnitude, so

$$
|L(j\omega)| = \frac{3k_p}{5\omega\sqrt{1+0.64\omega^2}}.
$$

This is strictly decreasing in $\omega$, so the gain crossover is unique. Setting $|L(j0.9)|=1$:

$$
k_p = \frac{5(0.9)\sqrt{1+0.5184}}{3} = 1.5\sqrt{1.5184} \approx 1.8484.
$$

**Phase margin.** The phase is

$$
\arg L(j\omega) = -90^\circ - \arctan(0.8\omega) - 0.4\omega\ \text{(rad)}.
$$

At $\omega = 0.9$, $\arctan(0.72) = 0.624023$ rad and the delay contributes $0.36$ rad. Therefore

$$
\varphi_m = \frac{\pi}{2} - 0.624023 - 0.36 = 0.586773\text{ rad} = 33.6196^\circ.
$$

**Phase crossover.** We need $\arctan(0.8\omega) + 0.4\omega = \pi/2$. This is equivalent to $\tan(0.4\omega) = 1/(0.8\omega)$. Put $x = 0.4\omega$, so that $0.8\omega = 2x$. The condition becomes

$$
x\tan x = 0.5.
$$

The phase is monotonically decreasing, so the lowest root is the one we want. Newton iteration from $x_0 = 0.65$ gives $x = 0.653271$, so $\omega_{pc} = 2.5x = 1.633178$ rad/s.

**Gain margin.** Using $\omega = 2.5x$ and $0.8\omega = 2x$:

$$
g_m = \frac{5\omega_{pc}\sqrt{1+0.64\omega_{pc}^2}}{3k_p} = \frac{12.5\,x\sqrt{1+4x^2}}{4.5\sqrt{1.5184}}.
$$

With $\sqrt{1+4x^2} = \sqrt{2.707053} = 1.645312$ and $4.5\sqrt{1.5184} = 5.545052$:

$$
g_m = \frac{8.165890 \times 1.645312}{5.545052} \approx 2.42296.
$$

**Final result:** $\varphi_m \approx 33.62^\circ$ and $g_m \approx 2.423$.
These use $T_i = 5$ s, $k_p = 1.5\sqrt{1.5184} \approx 1.848$, and $\omega_{pc} \approx 1.633$ rad/s.

**Topic:**
PI pole cancellation with delay: margins

### R4-014

**Question:**
A unity negative-feedback loop has plant $P(s) = \dfrac{1}{s(s+a)}$ and controller $C(s) = k(s+1)$, with nominal values $a = 3$ and $k = 2$. The loop transfer function is $L(s) = P(s)C(s)$, and the complementary sensitivity function is $T(s) = \dfrac{L(s)}{1 + L(s)}$.

Define the frequency-dependent relative sensitivity of $T$ to the plant parameter $a$ as

$$
S_a^T(j\omega) = \frac{a}{T(j\omega)} \, \frac{\partial T(j\omega)}{\partial a},
$$

with $k$ held fixed and the expression evaluated at the nominal values. This quantity is not the sensitivity function $S(j\omega) = 1/(1+L(j\omega))$, and it is not a magnitude. It is a complex number.

Find $S_a^T(j\omega)$ at $\omega = 2$ rad/s. Give the exact answer in the form $x + jy$, where $x$ and $y$ are exact rational numbers.

**Correct Answer:**
Closed loop: $L(s) = \dfrac{k(s+1)}{s(s+a)}$, so
$$
T(s) = \frac{k(s+1)}{s^2 + (a+k)s + k}.
$$

The numerator does not depend on $a$. Therefore
$$\frac{\partial T}{\partial a} = -\frac{k(s+1)\, s}{\big(s^2+(a+k)s+k\big)^2},
\qquad
S_a^T = \frac{a}{T}\frac{\partial T}{\partial a} = \frac{-a s}{s^2 + (a+k)s + k}.$$

The chain rule gives the same result. $S_a^T = S \cdot S_a^P$, where $S = \dfrac{s(s+a)}{s^2+(a+k)s+k}$ and $S_a^P = \dfrac{a}{P}\dfrac{\partial P}{\partial a} = -\dfrac{a}{s+a}$.

Substitute $a=3$, $k=2$ and $s = 2j$:
- Denominator: $(2j)^2 + 5(2j) + 2 = -2 + 10j$.
- Numerator: $-3(2j) = -6j$.

$$
S_a^T(j2) = \frac{-6j}{-2+10j} = \frac{-3j}{-1+5j} = \frac{-3j(-1-5j)}{26} = \frac{3j - 15}{26}.
$$

For comparison, the sensitivity function at this frequency is $S(j2) = \dfrac{2j(3+2j)}{-2+10j}$, with magnitude about $0.707$. That is a different quantity.

Final result:
$$
S_a^T(j2) = -\frac{15}{26} + \frac{3}{26}\,j
$$
Its magnitude is $3/\sqrt{26} \approx 0.5883$.

**Topic:**
Parameter sensitivity of complementary sensitivity

### R4-015

**Question:**
A first-order plant has the scalar state equation

$$
\dot{x}(t) = x(t) + 2\,\big(u(t) + d(t)\big), \qquad y(t) = x(t),
$$

where $u$ is the control input and $d$ is a load disturbance that enters at the plant input. The reference is $r(t) = 0$ for all $t$. The tracking error is $e(t) = r(t) - y(t)$.

Integral action is added through the integrator state $z$, defined by $\dot{z}(t) = y(t) - r(t)$. The controller is the state feedback

$$
u(t) = -k_1\,x(t) - k_2\,z(t),
$$

with real constant gains $k_1, k_2$.

(a) Find the gains $k_1$ and $k_2$ that place both closed-loop eigenvalues of the augmented system (state $(x, z)$) at $-3 \pm 2j$.

(b) Use the gains from (a). Find the closed-loop transfer function $G_{ed}(s) = E(s)/D(s)$ from the load disturbance $d$ to the error $e$.

(c) The system starts at rest with $x(0) = 0$ and $z(0) = 0$. A unit step load disturbance $d(t) = 1$ for $t \geq 0$ is applied. Find the peak error magnitude $\max_{t \geq 0} |e(t)|$. Give an exact expression, and also give its value as a decimal to 4 significant figures.

**Correct Answer:**
**(a)** With $r = 0$ and $d = 0$, the augmented system is

$$
\dot{x} = x + 2u, \qquad \dot{z} = x, \qquad u = -k_1 x - k_2 z.
$$

This gives

$$
\begin{bmatrix}\dot{x}\\ \dot{z}\end{bmatrix} = \begin{bmatrix} 1 - 2k_1 & -2k_2 \\ 1 & 0\end{bmatrix}\begin{bmatrix}x\\ z\end{bmatrix}.
$$

The characteristic polynomial is $s^2 + (2k_1 - 1)s + 2k_2$.

The desired polynomial is $(s+3)^2 + 4 = s^2 + 6s + 13$.

Matching coefficients:
- $2k_1 - 1 = 6$, so $k_1 = 7/2 = 3.5$.
- $2k_2 = 13$, so $k_2 = 13/2 = 6.5$.

**(b)** In the Laplace domain with zero initial conditions:
- $sX = X + 2U + 2D$
- $sZ = X$, so $Z = X/s$
- $U = -k_1 X - k_2 X/s$

Substituting and multiplying through by $s$:

$$
X\,(s^2 + (2k_1 - 1)s + 2k_2) = 2sD,
$$

so

$$
\frac{X}{D} = \frac{2s}{s^2 + 6s + 13}.
$$

Since $e = -y = -x$,

$$
G_{ed}(s) = -\frac{2s}{s^2 + 6s + 13}.
$$

**(c)** For $D(s) = 1/s$, the error transform is

$$
E(s) = -\frac{2}{(s+3)^2 + 4},
$$

so

$$
e(t) = -e^{-3t}\sin(2t), \quad t \geq 0.
$$

The integrator returns the error to zero in steady state. The magnitude $|e(t)| = e^{-3t}|\sin 2t|$ has stationary points where

$$
\frac{d}{dt}\big(e^{-3t}\sin 2t\big) = e^{-3t}(2\cos 2t - 3\sin 2t) = 0,
$$

that is, where $\tan 2t = 2/3$.

The first such point is $t^* = \tfrac{1}{2}\arctan(2/3) \approx 0.2940$. Here $\sin 2t^* = 2/\sqrt{13}$.

Later extrema occur every $\pi/2$ in $t$. Each one is smaller than the one before by the factor $e^{-3\pi/2} \approx 0.009$, so the first extremum is the global maximum.

The peak error magnitude is

$$
\max_{t\geq 0}|e(t)| = \frac{2}{\sqrt{13}}\,e^{-\frac{3}{2}\arctan(2/3)}.
$$

Numerically, $e^{-0.882004} \approx 0.413952$ and $2/\sqrt{13} \approx 0.554700$, which gives $0.229620$.

Final results:
- $k_1 = 3.5$, $k_2 = 6.5$
- $G_{ed}(s) = -2s/(s^2 + 6s + 13)$
- $\max_{t \geq 0}|e(t)| = \dfrac{2}{\sqrt{13}}e^{-\frac{3}{2}\arctan(2/3)} \approx \mathbf{0.2296}$, reached at $t \approx 0.2940$, where $e \approx -0.2296$.

**Topic:**
Integral state feedback, load disturbance peak

### R4-016

**Question:**
A unity negative-feedback loop has a proportional controller $C(s) = K$, with $K \in \mathbb{R}$ (negative values allowed), in series with the plant

$$
P(s) = \frac{s-4}{(s-1)(s+2)(s+5)}.
$$

The plant has one right-half-plane pole at $p = 1$ and one right-half-plane zero at $z = 4$. The closed-loop transfer function from reference $r$ to output $y$ is $\dfrac{KP(s)}{1+KP(s)}$.

Call the closed loop **asymptotically stable** if every root of the closed-loop characteristic polynomial $(s-1)(s+2)(s+5) + K(s-4)$ has strictly negative real part. Under this definition, a root exactly on the imaginary axis, including $s=0$, counts as **not** stable.

Find the set of **all** real $K$ for which the closed loop is asymptotically stable. Give it as an exact interval or union of intervals with rational endpoints. State explicitly whether each endpoint is included and justify that decision.

**Correct Answer:**
**Characteristic polynomial.**
$(s-1)(s+2)(s+5) = (s^2+s-2)(s+5) = s^3 + 6s^2 + 3s - 10$.

Adding $K(s-4)$ gives
$$
a(s) = s^3 + 6s^2 + (3+K)s + (-10-4K).
$$

**Routh–Hurwitz for a cubic** $s^3 + a_2 s^2 + a_1 s + a_0$. All roots lie strictly in the open left half-plane if and only if $a_2>0$, $a_1>0$, $a_0>0$ and $a_2 a_1 > a_0$, with every inequality strict.

- $a_2 = 6 > 0$ always holds.
- $a_1 = 3+K > 0$ requires $K > -3$.
- $a_0 = -10-4K > 0$ requires $K < -5/2$.
- $a_2 a_1 > a_0$: $6(3+K) > -10-4K$, so $18 + 6K > -10 - 4K$, so $10K > -28$, which requires $K > -14/5$.

Combining these gives $-14/5 < K < -5/2$. Every $K \geq 0$ fails, so positive gain can never stabilize this plant. Only a narrow band of negative gains works.

**Endpoints.**
- At $K = -5/2$: $a_0 = 0$, so $a(s) = s(s^2+6s+1/2)$ and there is a closed-loop pole at $s=0$. This is not strictly in the left half-plane, so the endpoint is **excluded**.
- At $K = -14/5$: $a(s) = s^3 + 6s^2 + \tfrac15 s + \tfrac65 = (s+6)(s^2 + \tfrac15)$, giving poles at $s = \pm j/\sqrt5$ on the imaginary axis. This endpoint is also **excluded**.

No pole–zero cancellation occurs, because $z=4$ differs from every plant pole. The characteristic polynomial therefore captures all closed-loop modes.

Final result:
$$
K \in \left(-\tfrac{14}{5},\; -\tfrac{5}{2}\right) = (-2.8,\,-2.5),
$$
an open interval with both endpoints excluded.

**Topic:**
P-control stability range, RHP pole and zero

### R4-017

**Question:**
Consider a unity-feedback loop with a reference prefilter (two-degree-of-freedom structure). The plant and controller are

$P(s) = \dfrac{1}{(s+1)(s+4)}, \qquad C(s) = \dfrac{3(s+2)}{s}.$

The signals are related by

$u = C(s)\,\big(F(s)\,r - y\big), \qquad y = P(s)\,u,$

where $r$ is the reference, $y$ is the output, $u$ is the control signal and $F(s)$ is a feedforward prefilter applied to the reference. Negative feedback is used, as written. All initial conditions are zero.

The desired reference-to-output response is the model

$M(s) = \dfrac{9}{s^2 + 4s + 9}.$

(a) Determine $F(s)$ so that $\dfrac{Y(s)}{R(s)} = M(s)$ exactly. Give $F(s)$ as one ratio of expanded polynomials in $s$, with a monic denominator and exact integer coefficients.

(b) The relative degree of a rational transfer function is the degree of its denominator minus the degree of its numerator. For this $P$ and $C$, a proper $F(s)$ achieves $Y/R = M$ only when the relative degree of $M$ is at least some threshold. State the smallest such relative degree, as an integer.

**Correct Answer:**
**Closed-loop map.** From $u = C(Fr - y)$ and $y = Pu$:

$y = PCF\,r - PC\,y \;\Rightarrow\; \dfrac{Y}{R} = F\,T, \qquad T = \dfrac{PC}{1+PC}.$

**Loop transfer function.**

$PC = \dfrac{3(s+2)}{s(s+1)(s+4)} = \dfrac{3s+6}{s^3+5s^2+4s}.$

**Complementary sensitivity.**

$T = \dfrac{3s+6}{s^3+5s^2+4s+3s+6} = \dfrac{3(s+2)}{s^3+5s^2+7s+6}.$

**Prefilter.** Set $F\,T = M$:

$F = \dfrac{M}{T} = \dfrac{9}{s^2+4s+9}\cdot\dfrac{s^3+5s^2+7s+6}{3(s+2)} = \dfrac{3(s^3+5s^2+7s+6)}{(s+2)(s^2+4s+9)}.$

Expand the denominator: $(s+2)(s^2+4s+9) = s^3+6s^2+17s+18$.

**Checks.**
- The cubic $s^3+5s^2+7s+6$ has no root at $s=-2$ (its value there is $4$), so no cancellation occurs.
- The poles of $F$ ($-2$ and $-2\pm j\sqrt5$) are all stable.
- $F(0) = 18/18 = 1$. This agrees with $M(0) = T(0) = 1$.
- $F$ is biproper, with $F(\infty) = 3$.

**(b) Properness condition.** The relative degree of $F = M/T$ equals $\text{reldeg}(M) - \text{reldeg}(T)$. Here $\text{reldeg}(T) = 3 - 1 = 2$. So $F$ is proper if and only if $\text{reldeg}(M) \geq 2$. The given $M$ has relative degree exactly $2$, so it meets the condition.

Final result:

(a) $F(s) = \dfrac{3s^3+15s^2+21s+18}{s^3+6s^2+17s+18}$

(b) The minimum relative degree of $M$ is $2$.

**Topic:**
Prefilter design for exact model matching

### R4-018

**Question:**
A plant is described by the linear ODE

$\ddot y(t) + 3\,\dot y(t) + 10.25\,y(t) = 2\,u(t)$,

with state vector $x(t) = \begin{bmatrix} y(t) \\ \dot y(t) \end{bmatrix}$, so that $\dot x = A x + B u$ with $A = \begin{bmatrix} 0 & 1 \\ -10.25 & -3 \end{bmatrix}$ and $B = \begin{bmatrix} 0 \\ 2 \end{bmatrix}$. This plant is underdamped.

The input is generated by a zero-order hold with sampling period $h = 0.6$ s: $u(t) = u[k]$ for $kh \leq t < (k+1)h$. The state is sampled as $x[k] = x(kh)$. The exact discrete-time model is

$x[k+1] = \Phi\, x[k] + \Gamma\, u[k]$, with $\Phi = e^{Ah}$ and $\Gamma = \int_0^h e^{As} B\, ds$.

Compute all six entries $\Phi_{11}, \Phi_{12}, \Phi_{21}, \Phi_{22}, \Gamma_1, \Gamma_2$ (where $\Gamma = [\Gamma_1, \Gamma_2]^T$). Give each entry as a decimal to 4 significant figures.

**Correct Answer:**
**Modal parameters.** The characteristic polynomial is $s^2 + 3s + 10.25 = (s+1.5)^2 + 8$. The poles are $-\sigma \pm j\omega_d$ with $\sigma = 1.5$, $\omega_d = \sqrt{8} = 2.828427$, and $\omega_n^2 = 10.25$.

**State-transition matrix.** For $A = \begin{bmatrix} 0 & 1 \\ -\omega_n^2 & -2\sigma \end{bmatrix}$,

$e^{At} = e^{-\sigma t}\begin{bmatrix} \cos\omega_d t + \frac{\sigma}{\omega_d}\sin\omega_d t & \frac{1}{\omega_d}\sin\omega_d t \\ -\frac{\omega_n^2}{\omega_d}\sin\omega_d t & \cos\omega_d t - \frac{\sigma}{\omega_d}\sin\omega_d t \end{bmatrix}$.

At $t = h = 0.6$:
- $\theta = \omega_d h = 0.6\sqrt8 = 1.697056$ rad
- $\cos\theta = -0.1259248$ and $\sin\theta = 0.9920398$
- $e^{-\sigma h} = e^{-0.9} = 0.4065697$
- $\sin\theta/\omega_d = 0.3507390$, so $\sigma\sin\theta/\omega_d = 0.5261086$

The entries of $\Phi$ are:
- $\Phi_{11} = 0.4065697\,(-0.1259248 + 0.5261086) = 0.1627026$
- $\Phi_{12} = 0.4065697 \times 0.3507390 = 0.1425998$
- $\Phi_{21} = -10.25\,\Phi_{12} = -1.461648$
- $\Phi_{22} = 0.4065697\,(-0.1259248 - 0.5261086) = -0.2650970$

**Input matrix.** $\Gamma = \int_0^h e^{As}B\,ds$ with $B = [0, b]^T$ and $b = 2$, so $\Gamma_1 = b\int_0^h \Phi_{12}(s)\,ds$ and $\Gamma_2 = b\int_0^h \Phi_{22}(s)\,ds$.

From $\frac{d}{dt}e^{At} = A e^{At}$ we get $\dot\Phi_{12} = \Phi_{22}$ and $\dot\Phi_{11} = \Phi_{21} = -\omega_n^2\Phi_{12}$. With $\Phi(0) = I$ this gives:
- $\Gamma_1 = \frac{b}{\omega_n^2}\,(1 - \Phi_{11}(h)) = \frac{2}{10.25}\times 0.8372974 = 0.1633751$
- $\Gamma_2 = b\,\Phi_{12}(h) = 2 \times 0.1425998 = 0.2851997$

Final result (4 significant figures):

$\Phi = \begin{bmatrix} 0.1627 & 0.1426 \\ -1.462 & -0.2651 \end{bmatrix}$, $\Gamma = \begin{bmatrix} 0.1634 \\ 0.2852 \end{bmatrix}$

**Topic:**
ZOH discretization of underdamped second-order plant

### R4-019

**Question:**
A continuous-time plant has transfer function $G(s) = \dfrac{4}{s(s+1)}$. It is controlled by a computer with sampling period $T = 0.5$ s. A zero-order hold (ZOH) applies the control and an ideal sampler measures the output. The discrete-time proportional controller is $u[k] = K\,(r[k] - y[k])$ with $K > 0$. Negative unity feedback is used, and there are no other delays.

Work through the three stages in order.

(a) Find the ZOH-equivalent pulse transfer function $G_d(z) = (1 - z^{-1})\,\mathcal{Z}\{G(s)/s\}$. Write it as $G_d(z) = \dfrac{\beta_1 z + \beta_0}{(z-1)(z-e^{-T})}$ and give $\beta_1$ and $\beta_0$ numerically.

(b) Using your result from (a), write the closed-loop characteristic polynomial $z^2 + c_1(K)\,z + c_0(K)$.

(c) Define the equivalent continuous damping as follows. Take a closed-loop pole pair $z = \rho e^{\pm j\theta}$ with $0 < \theta < \pi$ and $0 < \rho < 1$. Map it with the principal logarithm, $s = \tfrac{1}{T}\ln z$. The damping is then $\zeta = -\operatorname{Re}(s)/|s|$. Find all gains $K > 0$ for which the closed loop has a complex-conjugate pole pair with equivalent continuous damping $\zeta = 0.5$. Give each such $K$ as a decimal to 4 significant figures.

**Correct Answer:**
**(a) ZOH discretization.**

The partial-fraction expansion is $G(s)/s = 4\left[\frac{1}{s^2} - \frac{1}{s} + \frac{1}{s+1}\right]$.

Take the z-transform of each term and multiply by $(1 - z^{-1})$. With $a = e^{-T}$ this gives
$$
G_d(z) = 4\,\frac{(T - 1 + a)\,z + (1 - a - Ta)}{(z-1)(z-a)}.
$$

With $T = 0.5$ we have $a = e^{-0.5} = 0.6065307$. Then:
- $\beta_1 = 4(0.1065307) = 0.4261226$
- $\beta_0 = 4(0.0902040) = 0.3608160$

**(b) Characteristic polynomial.**

The closed-loop characteristic equation is $(z-1)(z-a) + K(\beta_1 z + \beta_0) = 0$, which gives
$$
z^2 + (0.4261226K - 1.6065307)\,z + (0.6065307 + 0.3608160K) = 0.
$$

So $c_1 = 0.4261226K - 1.6065307$ and $c_0 = 0.6065307 + 0.3608160K$.

**(c) Damping condition.**

For a complex pair the poles satisfy:
- $\rho^2 = c_0$
- $\cos\theta = -c_1/(2\rho)$

The mapped pole is $s = (\ln\rho \pm j\theta)/T$, so $\zeta = -\ln\rho / \sqrt{\ln^2\rho + \theta^2}$.

Setting $\zeta = 0.5$ gives $\ln^2\rho = \tfrac13(\ln^2\rho + \theta^2)$, so $-\ln\rho = \theta/\sqrt3$. Therefore we must solve
$$
F(K) = \tfrac12\ln c_0(K) + \frac{1}{\sqrt3}\arccos\!\left(\frac{-c_1(K)}{2\sqrt{c_0(K)}}\right) = 0.
$$

Evaluate $F$ at a few gains:
- $K = 0.125$ (product $4K = 0.5$): $F \approx -0.0546$
- $K = 0.25$: $F \approx +0.0817$
- $K = 0.1685$: $F \approx -1.4\times10^{-4}$
- $K = 0.17$: $F \approx +1.6\times10^{-4}$

Refining gives $4K \approx 0.674501$, so $K \approx 0.168625$.

At this gain the poles are $z \approx 0.7673 \pm 0.2803j$. Here $\rho = 0.81693$ and $\theta = 0.35023$ rad, and indeed $-\ln\rho = 0.20220 = \theta/\sqrt3$.

**Uniqueness.** The root locus has open-loop poles at $1$ and $0.6065$ and a zero at $-0.8467$.
- The complex part of the locus is a circle centred at the zero with radius $\approx 1.638$. It breaks away from the real axis at $z \approx 0.791$.
- The distance $|z|$ along this circle increases monotonically with $\theta$.
- The $\zeta = 0.5$ curve $\rho = e^{-\theta/\sqrt3}$ decreases monotonically with $\theta$.
- So the two curves cross exactly once, before the locus leaves the unit circle at $K = 0.39347/0.36082 \approx 1.0905$.

**Final answer:** exactly one gain, $K \approx 0.1686$.

**Topic:**
Discrete P gain for equivalent damping

### R4-020

**Question:**
A continuous-time plant has transfer function

$$
G(s) = \frac{4(s+2)}{(s+1)(s+4)}.
$$

It is discretized with sampling period $T = 0.5$ s using the matched pole-zero method, defined here as follows:

1. Every finite pole $s = p$ of $G(s)$ is mapped to a discrete pole $z = e^{pT}$.
2. Every finite zero $s = q$ of $G(s)$ is mapped to a discrete zero $z = e^{qT}$.
3. $G(s)$ has exactly one zero at $s = \infty$, because its relative degree is 1. This zero is mapped to a discrete zero at $z = -1$.
4. A constant gain $K_d$ is chosen so that the DC gains match: $G_d(1) = G(0)$.

Write the result in the form

$$
G_d(z) = K_d \,\frac{(z - z_1)(z - z_2)}{(z - \pi_1)(z - \pi_2)},
$$

where every factor is monic in $z$. Thus $K_d = \lim_{z\to\infty} G_d(z)$, which is the first sample $h[0]$ of the discrete impulse response. Note that $K_d$ is **not** the DC gain of $G_d$ and is **not** the leading coefficient of $G(s)$.

(a) Give $G_d(z)$ exactly, with all poles, zeros and $K_d$ written in terms of exponentials.

(b) Give the numerical value of $K_d$ to 4 significant figures.

**Correct Answer:**
**Map the poles.** The poles of $G$ are $s=-1$ and $s=-4$.
- $\pi_1 = e^{-1\cdot 0.5} = e^{-0.5}$
- $\pi_2 = e^{-4\cdot 0.5} = e^{-2}$

**Map the zeros.** The finite zero $s=-2$ gives $z_1 = e^{-2\cdot0.5} = e^{-1}$. The zero at infinity gives $z_2 = -1$.

**Match the DC gains.** The continuous DC gain is

$$
G(0) = \frac{4\cdot 2}{1\cdot 4} = 2.
$$

Evaluating the discrete form at $z=1$ and setting it equal to 2:

$$
G_d(1) = K_d\,\frac{(1-e^{-1})\cdot 2}{(1-e^{-0.5})(1-e^{-2})} = 2.
$$

Solving for $K_d$:

$$
K_d = \frac{(1-e^{-0.5})(1-e^{-2})}{1-e^{-1}}.
$$

**Evaluate numerically.**
- $1-e^{-0.5} = 0.393469$
- $1-e^{-2} = 0.864665$
- $1-e^{-1} = 0.632121$

So $K_d = 0.340219/0.632121 = 0.538219\ldots$

The common mistakes would give $K_d = 2$ (the DC gain) or $K_d = 4$ (the continuous leading coefficient). Neither is correct.

**Final result.**

(a)
$$
G_d(z) = \frac{(1-e^{-0.5})(1-e^{-2})}{1-e^{-1}}\cdot\frac{(z+1)(z-e^{-1})}{(z-e^{-0.5})(z-e^{-2})}
$$

(b) $K_d \approx 0.5382$

**Topic:**
Matched pole-zero discretization gain

### R4-021

**Question:**
A plant is described by the transfer function

$$
G(s) = \frac{2}{s - 0.5},
$$

which is the system $\dot{x}(t) = 0.5\,x(t) + 2\,u(t)$, $y(t) = x(t)$. The plant is controlled digitally with sample period $T > 0$, as follows:

- The output is sampled at $t = kT$, $k = 0, 1, 2, \dots$
- The controller is pure proportional: $u[k] = k_p\,e[k]$, with $k_p = 1.5$ and $e[k] = r(kT) - y(kT)$. This is unity negative feedback.
- The control signal is applied through a zero-order hold, so $u(t) = u[k]$ for $kT \leq t < (k+1)T$.

The sampled-data closed loop is called stable if it is asymptotically stable. This means every closed-loop pole of the discrete-time system, in the $z$-domain, lies strictly inside the unit circle ($|z| < 1$). A pole on the unit circle does not count as stable.

Find the set of all sample periods $T > 0$ for which the closed loop is stable. Give your answer as an exact interval with closed-form endpoints, and state explicitly whether each endpoint is included.

**Correct Answer:**
**ZOH discretization.** For $\dot{x} = bx + Ku$ with $b = 0.5$ and $K = 2$, write $p = e^{bT}$. Over one sample period:

$$
x[k+1] = p\,x[k] + \frac{K}{b}(p - 1)\,u[k] = p\,x[k] + 4(p - 1)\,u[k],
$$

so the pulse transfer function is

$$
G(z) = \frac{4(p - 1)}{z - p}.
$$

**Closed loop.** Substitute $u[k] = k_p(r[k] - x[k])$ with $k_p = 1.5$:

$$
x[k+1] = \big(p - 6(p - 1)\big)\,x[k] + \dots
$$

The only closed-loop pole is

$$
z_{cl} = p - 6(p - 1) = 6 - 5p, \qquad p = e^{T/2} > 1 \text{ for } T > 0.
$$

**Stability conditions** ($-1 < z_{cl} < 1$):

- Upper bound: $z_{cl} < 1 \iff 6 - 5p < 1 \iff p > 1$. This holds for every $T > 0$, so it is not the binding condition. As $T \to 0^+$, $z_{cl} \to 1^-$, so small $T$ is stable. $T = 0$ is not an admissible sample period.
- Lower bound: $z_{cl} > -1 \iff 6 - 5p > -1 \iff p < \tfrac{7}{5} \iff T < 2\ln\tfrac{7}{5}$.

**Endpoints.**

- At $T = 2\ln(7/5)$ we get $p = 7/5$ and $z_{cl} = -1$. The pole is on the unit circle, so this $T$ is excluded.
- For $T > 2\ln(7/5)$ we get $z_{cl} < -1$, which is unstable.
- The lower end $T = 0$ is excluded by definition.

For reference, the continuous-time loop is stable because the closed-loop pole is $s = 0.5 - 3 = -2.5$. Sampling destabilizes it only when $T$ is too long.

Final result:

$$
0 < T < 2\ln\tfrac{7}{5} \approx 0.6729,
$$

that is, $T \in \big(0,\; 2\ln(7/5)\big)$, open at both ends.

**Topic:**
ZOH-sampled P control: stable sample-period range

### R4-022

**Question:**
The closed-loop characteristic polynomial of a discrete-time feedback system is

$$
P(z) = 2z^4 + 5z^3 - z^2 + 5z - 3.
$$

Use the bilinear map $z = \dfrac{1+w}{1-w}$, which sends the exterior of the unit circle $|z|>1$ to the open right half-plane $\mathrm{Re}\,w>0$, the unit circle $|z|=1$ (except $z=-1$) to the imaginary axis, and the interior $|z|<1$ to the open left half-plane.

(a) Form the polynomial $Q(w) = (1-w)^4\,P\!\left(\frac{1+w}{1-w}\right)$, expanded in powers of $w$. Also check whether $z=-1$ is a root of $P$.

(b) Apply the Routh array to $Q(w)$. Handle any row of zeros with the auxiliary-polynomial method.

(c) Combine all contributions and state the number of roots of $P(z)$, counted with multiplicity, in each region: strictly outside the unit circle, exactly on the unit circle, and strictly inside the unit circle.

Give the final answer as an ordered triple of integers $(n_{\text{out}}, n_{\text{on}}, n_{\text{in}})$.

**Correct Answer:**
**(a) Form $Q(w)$.**

Expand $Q(w)=\sum_k a_k (1+w)^k(1-w)^{4-k}$ with $a_4=2,\ a_3=5,\ a_2=-1,\ a_1=5,\ a_0=-3$:

- $(1+w)^4 = 1+4w+6w^2+4w^3+w^4$
- $(1+w)^3(1-w) = 1+2w-2w^3-w^4$
- $(1+w)^2(1-w)^2 = 1-2w^2+w^4$
- $(1+w)(1-w)^3 = 1-2w+2w^3-w^4$
- $(1-w)^4 = 1-4w+6w^2-4w^3+w^4$

Collect the coefficients:

- $w^4$: $2-5-1-5-3=-12$
- $w^3$: $8-10+0+10+12=20$
- $w^2$: $12+0+2+0-18=-4$
- $w^1$: $8+10+0-10+12=20$
- $w^0$: $2+5-1+5-3=8$

So $Q(w) = -12w^4+20w^3-4w^2+20w+8 = -4\,(3w^4-5w^3+w^2-5w-2)$.

The degree is preserved, which is consistent with $P(-1)=2-5-1-5-3=-12\neq 0$. So no root of $P$ maps to $w=\infty$.

**(b) Routh array** for $3w^4-5w^3+w^2-5w-2$. A nonzero constant factor does not change the roots.

```
w^4 :  3   1  -2
w^3 : -5  -5
w^2 : -2  -2        [(-5)(1)-(3)(-5)]/(-5) = -2 ; [(-5)(-2)-0]/(-5) = -2
w^1 :  0            [(-2)(-5)-(-5)(-2)]/(-2) = 0   -> row of zeros
```

The auxiliary polynomial comes from the $w^2$ row: $A(w) = -2w^2-2$. Its roots are $w=\pm j$, which lie on the imaginary axis. Its derivative is $A'(w) = -4w$, so the $w^1$ row is replaced by $-4$:

```
w^1 : -4
w^0 : -2
```

The first column is $3,\,-5,\,-2,\,-4,\,-2$.

**(c) Bookkeeping.**

- **Rows above the zero row** ($3\to-5\to-2$): one sign change. This gives one right-half-plane root of the non-symmetric factor.
- **Rows from the auxiliary polynomial down** ($-2\to-4\to-2$): no sign change. So the even factor $w^2+1$ has no right-half-plane roots. Its 2 roots are the imaginary-axis pair $\pm j$.
- **Total in $w$:** 1 root in the right half-plane, 2 on the imaginary axis, and $4-1-2=1$ in the left half-plane.
- **Point at infinity:** no root of $P$ maps there, since $P(-1)\neq0$.

Mapping back to $z$ gives 1 root outside the unit circle, 2 on it, and 1 inside.

**Consistency check.** $Q \propto (w-2)(3w+1)(w^2+1)$. These roots map back to:

- $w=2 \Rightarrow z=-3$, which is outside.
- $w=-1/3 \Rightarrow z=1/2$, which is inside.
- $w=\pm j \Rightarrow z=\pm j$, which are on the circle.

Indeed $P(z)=(z+3)(2z-1)(z^2+1)$.

**Final answer:** $(n_{\text{out}}, n_{\text{on}}, n_{\text{in}}) = (1,\,2,\,1)$.

**Topic:**
Unit-circle root count via bilinear Routh

### R4-023

**Question:**
A scalar plant is described by the ODE $\dot{x}(t) = 3x(t) + 2u(t)$. It is controlled by the static state feedback $u(t) = -k\,x(t)$ with $k = 5$. The sign convention is exactly as written: the minus sign is part of the control law, so a positive $k$ means negative feedback.

The closed-loop ODE (with $u$ substituted) is integrated numerically with a constant step size $h > 0$, writing $x_n \approx x(nh)$. Two methods are used:

- Forward Euler: $x_{n+1} = x_n + h\, f(x_n)$
- Backward Euler: $x_{n+1} = x_n + h\, f(x_{n+1})$

Here $\dot{x} = f(x)$ is the closed-loop dynamics. Each method gives a recursion $x_{n+1} = z\,x_n$, and $z$ is called the discrete-time pole. Call a recursion unstable if $|z| > 1$.

(a) Find the threshold step size $h^\*$ such that the forward Euler recursion is unstable exactly when $h > h^\*$. Give $h^\*$ as an exact fraction.

(b) Find the backward Euler discrete-time pole $z_{BE}$ at the step size $h = h^\*$. Give it as an exact fraction.

**Correct Answer:**
**Closed loop.** Substituting $u = -5x$ gives $\dot{x} = 3x + 2(-5x) = -7x$. So $f(x) = \lambda x$ with $\lambda = -7$, which is a stable continuous-time pole. Note that the sign convention matters here: with $u = +5x$ the pole would be $+13$, and the system would be unstable.

**(a) Forward Euler.** The recursion is $x_{n+1} = (1 + h\lambda)x_n$, so $z_{FE} = 1 - 7h$. For $h > 0$ we have $z_{FE} < 1$, so $|z_{FE}| > 1$ happens exactly when $1 - 7h < -1$, that is, when $h > 2/7$. At $h = 2/7$ the pole is $z_{FE} = -1$, which is marginal and not unstable under the stated definition. Therefore $h^\* = 2/7$.

**(b) Backward Euler.** The recursion is $x_{n+1} = x_n + h\lambda x_{n+1}$, so $z_{BE} = \dfrac{1}{1 - h\lambda} = \dfrac{1}{1 + 7h}$. At $h = 2/7$ this gives $z_{BE} = \dfrac{1}{1 + 2} = \dfrac{1}{3}$. This pole is stable; backward Euler is stable for every $h > 0$ when $\lambda < 0$.

**Final result:** $h^\* = \dfrac{2}{7}$ and $z_{BE}(h^\*) = \dfrac{1}{3}$.

**Topic:**
Forward vs backward Euler pole stability

### R4-024

**Question:**
A causal discrete-time signal $x[k]$, defined for integers $k \geq 0$ and with $x[k]=0$ for $k<0$, has the one-sided z-transform

$$
X(z)=\sum_{k=0}^{\infty} x[k]\,z^{-k}=\frac{z\,(2z+1)}{\left(z-\tfrac{1}{2}\right)^{2}\left(z+\tfrac{1}{4}\right)},\qquad |z|>\tfrac{1}{2}.
$$

(a) Find an exact closed-form expression for $x[k]$ that holds for all integers $k \geq 0$. Use only rational coefficients and powers of $\tfrac{1}{2}$ and $-\tfrac{1}{4}$, with no unevaluated sums.

(b) Give the exact value of $x[4]$ as a reduced fraction.

**Correct Answer:**
Expand $X(z)/z$ in partial fractions, keeping both terms for the double pole:

$$
\frac{X(z)}{z}=\frac{2z+1}{(z-\frac12)^2(z+\frac14)}=\frac{A}{z-\frac12}+\frac{B}{(z-\frac12)^2}+\frac{C}{z+\frac14}.
$$

- $C=\left.\dfrac{2z+1}{(z-\frac12)^2}\right|_{z=-1/4}=\dfrac{1/2}{9/16}=\dfrac{8}{9}$.
- $B=\left.\dfrac{2z+1}{z+\frac14}\right|_{z=1/2}=\dfrac{2}{3/4}=\dfrac{8}{3}$.
- $A=\left.\dfrac{d}{dz}\dfrac{2z+1}{z+\frac14}\right|_{z=1/2}=\left.\dfrac{2(z+\frac14)-(2z+1)}{(z+\frac14)^2}\right|_{z=1/2}=\dfrac{-1/2}{9/16}=-\dfrac{8}{9}$.

As a check, $A+C=0$. This is consistent with $X(z)/z \to 2/z^2$ as $z\to\infty$.

So
$$
X(z)=-\frac{8}{9}\frac{z}{z-\frac12}+\frac{8}{3}\frac{z}{(z-\frac12)^2}+\frac{8}{9}\frac{z}{z+\frac14}.
$$

For causal sequences with $|z|>\tfrac12$, we use $\dfrac{z}{z-a}\leftrightarrow a^k$ and $\dfrac{z}{(z-a)^2}\leftrightarrow k\,a^{k-1}$. Then $\tfrac{8}{3}\,k\,(\tfrac12)^{k-1}=\tfrac{16}{3}\,k\,(\tfrac12)^k$.

(a)
$$
x[k]=\left(\frac{16}{3}k-\frac{8}{9}\right)\left(\frac12\right)^{k}+\frac{8}{9}\left(-\frac14\right)^{k},\qquad k\geq 0.
$$

Checks:
- $x[0]=-\tfrac89+\tfrac89=0$, which matches $\lim_{z\to\infty}X(z)=0$.
- $x[1]=-\tfrac49+\tfrac83-\tfrac29=2$, which matches $\lim_{z\to\infty}z\,X(z)=2$.

(b)
$$
x[4]=\left(\frac{64}{3}-\frac{8}{9}\right)\frac{1}{16}+\frac{8}{9}\cdot\frac{1}{256}=\frac{-16+384+1}{288}=\frac{369}{288}=\frac{41}{32}.
$$

**Final result:** $x[k]=\left(\frac{16}{3}k-\frac{8}{9}\right)\left(\frac12\right)^{k}+\frac{8}{9}\left(-\frac14\right)^{k}$ for $k\geq 0$, and $x[4]=\dfrac{41}{32}$.

**Topic:**
Inverse z-transform with double pole

### R4-026

**Question:**
A discrete-time system has the transfer function

$$
G(z) = \frac{0.3\,(z+0.5)}{(z-0.6)(z-0.8)}.
$$

The input is the sampled sinusoid $u[k] = 2\sin(0.75\,k)$ for $k = 0, 1, 2, \dots$, where the argument $0.75$ is in radians per sample. The input is zero for $k<0$, and the system starts at rest.

As $k \to \infty$, the output approaches $y_{ss}[k] = A\sin(0.75\,k + \varphi)$, with $A>0$ and $-\pi < \varphi \leq \pi$.

Find $A$ and $\varphi$, with $\varphi$ in radians. Give each as a decimal to 4 significant figures.

**Correct Answer:**
Both poles ($0.6$ and $0.8$) lie inside the unit circle, so $G$ is stable and the transient decays. The steady-state response to $2\sin(\theta k)$ is $2|G(e^{j\theta})|\sin(\theta k + \arg G(e^{j\theta}))$, with $\theta = 0.75$.

Let $c=\cos 0.75 = 0.7316889$ and $s=\sin 0.75 = 0.6816388$. For a real $a$, $|e^{j\theta}+a|^2 = 1 + a^2 + 2ac$. This gives:

- $|e^{j\theta}+0.5|^2 = 1.25 + c = 1.9816889$
- $|e^{j\theta}-0.6|^2 = 1.36 - 1.2c = 0.4819734$
- $|e^{j\theta}-0.8|^2 = 1.64 - 1.6c = 0.4692978$

So

$$
|G|^2 = \frac{0.09 \times 1.9816889}{0.4819734 \times 0.4692978} = 0.7885086,
$$

which gives $|G| = 0.8879801$ and $A = 2|G| = 1.775960$.

For the phase, each factor contributes $\operatorname{atan2}(s,\ c+a)$:

- $\arg(e^{j\theta}+0.5) = \arctan(0.6816388/1.2316889) = 0.5054635$
- $\arg(e^{j\theta}-0.6) = \operatorname{atan2}(0.6816388,\ 0.1316889) = 1.3799530$
- $\arg(e^{j\theta}-0.8) = \operatorname{atan2}(0.6816388,\ -0.0683111) = 1.6706789$

Therefore

$$
\varphi = 0.5054635 - 1.3799530 - 1.6706789 = -2.545168 \text{ rad}.
$$

This already lies in $(-\pi, \pi]$, which is about $-145.83^\circ$.

**Final result:** $A = 1.776$ and $\varphi = -2.545$ rad, both to 4 significant figures.

**Topic:**
Discrete-time sinusoidal steady-state response

### R4-028

**Question:**
A unity negative-feedback loop has reference $r = 0$. The error $e = -y$ passes through a saturation and then drives the plant:

$$
u = \operatorname{sat}(e) = \begin{cases} e, & |e| \leq 2 \\ 2\,\operatorname{sign}(e), & |e| > 2 \end{cases}, \qquad Y(s) = G(s)\,U(s), \qquad G(s) = \frac{4\,e^{-0.4 s}}{s(s+1)}.
$$

Use the describing-function method. For a sinusoidal saturation input $e(t) = A\sin(\omega t)$ with $A \geq 2$, the describing function is the ratio of the fundamental (first-harmonic) component of $u$ to $e$. It is real:

$$
N(A) = \frac{2}{\pi}\left[\arcsin\frac{2}{A} + \frac{2}{A}\sqrt{1 - \frac{4}{A^2}}\right],
$$

and $N(A) = 1$ for $A \leq 2$. A predicted limit cycle is any pair $(A, \omega)$ with $A > 0$ and $\omega > 0$ that satisfies the harmonic-balance equation $1 + N(A)\,G(j\omega) = 0$.

Find all predicted limit cycles. For each one, give the amplitude $A$ of the sinusoid at the saturation input and the frequency $\omega$ in rad/s, each to 4 significant figures.

**Correct Answer:**
**Harmonic balance.** $N(A)$ is real with $0 < N(A) \leq 1$. So $1 + N G(j\omega) = 0$ needs two things:
- $\angle G(j\omega) = -\pi \pmod{2\pi}$
- $N(A) = 1/|G(j\omega)|$

**Phase condition.**
$\angle G(j\omega) = -\tfrac{\pi}{2} - \arctan\omega - 0.4\,\omega$. This is strictly decreasing in $\omega$.

The first crossing of $-\pi$ satisfies $\arctan\omega + 0.4\,\omega = \pi/2$. Newton's method from $\omega = 1.48$:
- $f(1.48) = 0.976583 + 0.592 - 1.570796 = -0.002214$
- $f'(\omega) = 1/(1+\omega^2) + 0.4 = 0.71344$

This gives $\omega \approx 1.483105$ rad/s.

**Magnitude condition.**
$$
|G(j\omega)| = \frac{4}{\omega\sqrt{1+\omega^2}} = \frac{4}{1.483105 \times 1.788743} = \frac{4}{2.652893} = 1.50779.
$$

So the required value is $N(A) = 0.663223$. This is less than 1, so the solution needs $A > 2$.

Set $2/A = \sin\theta$. The equation becomes
$$
\theta + \tfrac{1}{2}\sin 2\theta = \tfrac{\pi}{2}\times 0.663223 = 1.041789.
$$

The left side is increasing, with derivative $1 + \cos 2\theta$. Newton's method from $\theta = 0.58$ gives $\theta = 0.582425$. Then $\sin\theta = 0.550050$, so
$$
A = \frac{2}{0.550050} = 3.63603.
$$

Since $N$ is strictly decreasing for $A > 2$, this $A$ is unique.

**Other phase crossings.** The next crossing is at $\angle G = -3\pi$, near $\omega \approx 15.9$ rad/s. There $|G| \approx 0.016$, which would need $N \approx 63 > 1$. That is impossible, and the same holds for every later crossing. So there is exactly one predicted limit cycle.

**Final result:** exactly one predicted limit cycle, with amplitude at the saturation input $A \approx 3.636$ and frequency $\omega \approx 1.483$ rad/s.

**Topic:**
Saturation describing function limit cycle with delay

### R4-029

**Question:**
Consider the double integrator with state $x = [x_1,\ x_2]^T$:

$$
\dot x_1 = x_2, \qquad \dot x_2 = u,
$$

that is, $\dot x = Ax + Bu$ with $A = \begin{bmatrix}0 & 1\\ 0 & 0\end{bmatrix}$ and $B = \begin{bmatrix}0\\ 1\end{bmatrix}$. The infinite-horizon LQR cost is

$$
J = \int_0^\infty \left( x^T Q x + R\,u^2 \right) dt, \qquad Q = \begin{bmatrix} 8 & 0 \\ 0 & 10 \end{bmatrix}, \quad R = 2.
$$

The control law is state feedback $u = -Kx$ with $K = R^{-1}B^T P$. Here $P = P^T$ is the unique symmetric positive definite (stabilizing) solution of the algebraic Riccati equation

$$
A^T P + P A - P B R^{-1} B^T P + Q = 0.
$$

Work through the following three dependent stages.

(a) Write $P = \begin{bmatrix} p_{11} & p_{12} \\ p_{12} & p_{22} \end{bmatrix}$. Solve the Riccati equation exactly for $p_{11}$, $p_{12}$ and $p_{22}$. Give exact values.

(b) Using your $P$ from (a), compute the gain $K = [k_1,\ k_2]$ exactly.

(c) Using your $K$ from (b), find all closed-loop poles, meaning all eigenvalues of $A - BK$. Give them as an exact set.

**Correct Answer:**
**Stage (a): Riccati solution.**

Since $PB = [p_{12},\ p_{22}]^T$, we have

$$
PBR^{-1}B^TP = \frac{1}{2}\begin{bmatrix} p_{12}^2 & p_{12}p_{22} \\ p_{12}p_{22} & p_{22}^2\end{bmatrix}.
$$

We also have $A^TP + PA = \begin{bmatrix} 0 & p_{11} \\ p_{11} & 2p_{12}\end{bmatrix}$.

The Riccati equation then gives one scalar equation per entry:

- Entry (1,1): $-\tfrac{1}{2}p_{12}^2 + 8 = 0$, so $p_{12}^2 = 16$. Positive definiteness is needed, together with the (2,2) equation below. That equation requires $p_{22}^2 = 2(10 + 2p_{12}) > 0$, and $p_{12} = -4$ would give $p_{22}^2 = 4$, which leads to a destabilizing or indefinite solution. Taking $p_{12} = -4$, $p_{22} = 2$ gives $k_1 = -2$, and the closed loop is then unstable. So $p_{12} = 4$.
- Entry (2,2): $2p_{12} - \tfrac{1}{2}p_{22}^2 + 10 = 0$, so $p_{22}^2 = 2(10 + 8) = 36$. Then $p_{22} = 6$, taking the positive root as required by $P > 0$.
- Entry (1,2): $p_{11} - \tfrac{1}{2}p_{12}p_{22} = 0$, so $p_{11} = \tfrac{1}{2}(4)(6) = 12$.

$$
P = \begin{bmatrix} 12 & 4 \\ 4 & 6 \end{bmatrix}.
$$

Check that $P$ is positive definite: $p_{11} = 12 > 0$ and $\det P = 72 - 16 = 56 > 0$.

**Stage (b): Gain.**

$$
K = R^{-1}B^TP = \tfrac{1}{2}[p_{12},\ p_{22}] = \tfrac{1}{2}[4,\ 6] = [2,\ 3].
$$

**Stage (c): Closed-loop poles.**

$$
A - BK = \begin{bmatrix} 0 & 1 \\ -2 & -3\end{bmatrix}.
$$

Its characteristic polynomial is $s^2 + 3s + 2 = (s+1)(s+2)$. Both poles are in the open left half-plane, which confirms that the solution is stabilizing.

Final result:

- $P = \begin{bmatrix} 12 & 4 \\ 4 & 6\end{bmatrix}$
- $K = [2,\ 3]$
- Closed-loop poles: $\{-1,\ -2\}$

**Topic:**
LQR Riccati solution for double integrator

### R4-030

**Question:**
Consider a unity negative-feedback loop with nominal plant and static controller

$$
P(s)=\frac{1}{(s+1)^2},\qquad C(s)=2 .
$$

The true plant has additive uncertainty, $P_\Delta(s)=P(s)+\Delta(s)$, where $\Delta(s)$ is any proper, real-rational, asymptotically stable transfer function. The loop is $y=P_\Delta u$, $u=C(r-y)$. "Closed-loop stable" means internally asymptotically stable: every closed-loop pole lies in the open left half-plane, so poles on the imaginary axis count as unstable. $\|\Delta\|_\infty=\sup_{\omega\in\mathbb{R}}|\Delta(j\omega)|$.

For a number $\gamma>0$, say the loop is *$\gamma$-robust* if it is closed-loop stable for **every** admissible $\Delta$ with $\|\Delta\|_\infty<\gamma$. The inequality is strict.

Determine the set of **all** $\gamma>0$ for which the loop is $\gamma$-robust. Give it as an interval with exact endpoints, and state explicitly whether each endpoint is included. Justify both directions: why every $\gamma$ in your set works, and why every $\gamma$ outside it fails.

**Correct Answer:**
**Nominal stability.** The equation $1+PC=0$ gives $(s+1)^2+2=s^2+2s+3=0$. Both roots are in the open left half-plane, so the nominal loop is stable.

**Loop seen by $\Delta$.** Write $y=Pu+w$, where $w$ is the output of $\Delta$, and set $u=-Cy$ (with $r=0$). Then $u=-C(Pu+w)$, so

$$
u=M w,\qquad M=-\frac{C}{1+PC}=-\frac{2(s+1)^2}{s^2+2s+3}.
$$

$M$ is stable, so the uncertain loop is the feedback interconnection of the stable systems $M$ and $\Delta$.

**Peak of $|M|$.** Let $x=\omega^2$. Then

$$
|M(j\omega)|^2=\frac{4(x+1)^2}{(3-x)^2+4x}=\frac{4(x+1)^2}{x^2-2x+9}.
$$

Differentiate the ratio $(x+1)^2/(x^2-2x+9)$ with respect to $x$. The numerator of the derivative is proportional to

$$
(x+1)\big[2(x^2-2x+9)-(x+1)(2x-2)\big]=(x+1)(20-4x).
$$

This vanishes at $x=5$. Compare the candidates:

- At $x=5$: $|M|^2=4\cdot36/24=6$.
- At $x=0$: $|M|^2=4/9$.
- As $x\to\infty$: $|M|^2\to4$.

So $\|M\|_\infty=\sqrt6$, and the peak is attained at $\omega_0=\sqrt5$.

**Sufficiency (small gain).** Suppose $\|\Delta\|_\infty<\gamma\leq 1/\sqrt6$. Then $\|M\Delta\|_\infty\leq\|M\|_\infty\|\Delta\|_\infty<\sqrt6\cdot\frac{1}{\sqrt6}=1$. By the small-gain theorem the loop is stable. Because the condition on $\Delta$ is strict, this includes $\gamma=1/\sqrt6$: every $\Delta$ allowed there has norm strictly below $1/\sqrt6$.

**Necessity.** We need a stable $\Delta$ with $\|\Delta\|_\infty=1/\sqrt6$ that satisfies $1-M(j\omega_0)\Delta(j\omega_0)=0$. That is, $\Delta(j\omega_0)=1/M(j\omega_0)$, a complex number of modulus $1/\sqrt6$.

Take $\Delta(s)=\pm\frac{1}{\sqrt6}\frac{a-s}{a+s}$ with $a>0$. This all-pass has constant gain $1/\sqrt6$, and $a$ and the sign can be chosen to match any phase at $\omega_0$. With this $\Delta$ the closed loop has poles at $\pm j\sqrt5$, so it is unstable.

For any $\gamma>1/\sqrt6$, this $\Delta$ satisfies $\|\Delta\|_\infty<\gamma$. So the loop is not $\gamma$-robust for any such $\gamma$.

Result:
$$
\{\gamma:\ \text{loop is }\gamma\text{-robust}\}=\left(0,\ \tfrac{1}{\sqrt6}\right]=\left(0,\ \tfrac{\sqrt6}{6}\right]\approx(0,\,0.4082].
$$

The left endpoint $0$ is excluded because $\gamma>0$ is required. The right endpoint $1/\sqrt6$ is included.

**Topic:**
Small-gain bound, additive uncertainty, endpoint inclusion

### R4-031

**Question:**
A unity negative-feedback loop has loop transfer function

$$
L(s) = \frac{4}{s(s+0.8)},
$$

so the closed-loop transfer function from reference $r$ to output $y$ is $T(s) = \dfrac{L(s)}{1+L(s)}$.

In this question the $H_\infty$ norm of a stable transfer function $G(s)$ is defined as

$$
\|G\|_\infty = \sup_{\omega \in \mathbb{R}} |G(j\omega)|.
$$

This is the peak magnitude over all frequencies. It is not the magnitude at the undamped natural frequency.

(a) Give $\|T\|_\infty$ as an exact closed-form expression (simplified radicals, no decimals). Also give its value to 4 significant figures.

(b) Give all frequencies $\omega \geq 0$ (in rad/s) at which $|T(j\omega)| = \|T\|_\infty$. Give them as exact expressions.

**Correct Answer:**
**Closed-loop transfer function.**

$$
T(s) = \frac{4}{s(s+0.8)+4} = \frac{4}{s^2+0.8s+4}.
$$

This is a standard second-order system with $\omega_n^2 = 4$, so $\omega_n = 2$ rad/s. From $2\zeta\omega_n = 0.8$ we get $\zeta = 0.2$. The poles are in the open left half-plane, so $T$ is stable and the norm is finite. The DC gain is 1.

**Magnitude.** For $\omega \in \mathbb{R}$:

$$
|T(j\omega)|^2 = \frac{16}{(4-\omega^2)^2 + 0.64\,\omega^2}.
$$

The magnitude is even in $\omega$, so it is enough to consider $\omega \geq 0$. Let $x = \omega^2 \geq 0$. Maximizing $|T|$ is the same as minimizing

$$
D(x) = (4-x)^2 + 0.64x.
$$

**Minimizing $D$.**

- Set the derivative to zero: $D'(x) = -2(4-x) + 0.64 = 0$, which gives $x = 3.68$.
- This is a global minimum, because $D'' = 2 > 0$ and $x = 3.68 > 0$ is feasible.
- Equivalently, $\omega_r^2 = \omega_n^2(1-2\zeta^2) = 4(0.92)$, and $\zeta = 0.2 < 1/\sqrt{2}$ confirms that an interior peak exists.
- The minimum value is $D(3.68) = 0.32^2 + 0.64 \cdot 3.68 = 0.1024 + 2.3552 = 2.4576$.
- Note that $2.4576 = 0.0256 \cdot 96$, so $\sqrt{2.4576} = 0.16\sqrt{96} = 0.64\sqrt{6}$.

**Peak value.**

$$
\|T\|_\infty = \frac{4}{0.64\sqrt6} = \frac{6.25}{\sqrt6} = \frac{25\sqrt6}{24} \approx 2.552.
$$

This agrees with the standard formula $1/(2\zeta\sqrt{1-\zeta^2}) = 1/(0.4\sqrt{0.96})$.

The easily confused quantity is the magnitude at the natural frequency, $|T(j\omega_n)| = 1/(2\zeta) = 2.5$. It is smaller than the true peak, because the peak is not at $\omega_n$.

**Peak frequency.** $\omega_r = \sqrt{3.68} = \sqrt{92/25} = \dfrac{2\sqrt{23}}{5} \approx 1.918$ rad/s. This is the only maximizer with $\omega \geq 0$:

- At $\omega = 0$, $D = 16$, so $|T| = 1$.
- As $\omega \to \infty$, $|T| \to 0$.
- $D$ is a convex quadratic in $x$, so it has exactly one minimizer.

Final result:

(a) $\|T\|_\infty = \dfrac{25\sqrt6}{24} \approx 2.552$.

(b) The peak is attained only at $\omega = \dfrac{2\sqrt{23}}{5}$ rad/s (≈ 1.918 rad/s).

**Topic:**
H-infinity norm of lightly damped system

### R4-033

**Question:**
Consider the second-order nonlinear system

$\dot{x}_1 = x_2$

$\dot{x}_2 = -x_1^3 - x_1^2 + 6x_1 - x_1^2\,x_2$

with state $(x_1, x_2) \in \mathbb{R}^2$.

(a) Find all equilibrium points of this system. Give each one exactly, as an ordered pair $(x_1^*, x_2^*)$ with integer entries. The total number of equilibria is part of the answer.

(b) Linearize the system at each equilibrium. Classify each equilibrium by the eigenvalues of its Jacobian. Use exactly one of these labels: stable node, unstable node, saddle, stable focus, unstable focus, or center. Here a node has two distinct real eigenvalues of the same sign. A saddle has real eigenvalues of opposite sign. A focus has complex-conjugate eigenvalues with nonzero real part. A center has purely imaginary nonzero eigenvalues.

Give the final answer as a set of (equilibrium, eigenvalues, type) triples. Give the eigenvalues exactly.

**Correct Answer:**
**Equilibria.** Setting $\dot{x}_1 = 0$ gives $x_2 = 0$. Substituting into $\dot{x}_2 = 0$ gives

$-x_1^3 - x_1^2 + 6x_1 = -x_1(x_1^2 + x_1 - 6) = -x_1(x_1 - 2)(x_1 + 3) = 0.$

So $x_1 \in \{-3, 0, 2\}$. There are exactly three equilibria: $(-3,0)$, $(0,0)$ and $(2,0)$.

**Jacobian.** Let $h(x_1) = -x_1^3 - x_1^2 + 6x_1$, so $h'(x_1) = -3x_1^2 - 2x_1 + 6$. Then

$J(x_1, x_2) = \begin{pmatrix} 0 & 1 \\ h'(x_1) - 2x_1 x_2 & -x_1^2 \end{pmatrix}.$

At an equilibrium $(a, 0)$, the characteristic polynomial is $\lambda^2 + a^2\lambda - h'(a) = 0$.

- **$(0,0)$:** $h'(0) = 6$, so $\lambda^2 - 6 = 0$ and $\lambda = \pm\sqrt{6}$. The eigenvalues are real with opposite signs, so this is a **saddle**.
- **$(2,0)$:** $h'(2) = -12 - 4 + 6 = -10$, so $\lambda^2 + 4\lambda + 10 = 0$ and $\lambda = -2 \pm j\sqrt{6}$. The eigenvalues are complex with negative real part, so this is a **stable focus**.
- **$(-3,0)$:** $h'(-3) = -27 + 6 + 6 = -15$, so $\lambda^2 + 9\lambda + 15 = 0$ and $\lambda = \frac{-9 \pm \sqrt{21}}{2}$, which is approximately $-2.209$ and $-6.791$. The eigenvalues are real, distinct and both negative, so this is a **stable node**.

**Final result.** There are exactly three equilibria:

- $(0,0)$: $\lambda = \pm\sqrt{6}$, **saddle**
- $(2,0)$: $\lambda = -2 \pm j\sqrt{6}$, **stable focus**
- $(-3,0)$: $\lambda = (-9 \pm \sqrt{21})/2$, **stable node**

**Topic:**
Equilibria classification by linearization

### R4-034

**Question:**
A plant has transfer function

$$
G(s) = \frac{8s}{(s+1)^4}
$$

with input $u$ and output $y$. It is connected to an ideal relay of output level $d = 2$ in a loop with reference $r = 0$.

**Sign convention (read carefully).** The sensor and relay introduce no sign inversion anywhere in the loop. The relay acts directly on the plant output:

$$
u(t) = +d\,\operatorname{sgn}\big(y(t)\big),
$$

where $\operatorname{sgn}(y) = +1$ for $y > 0$ and $-1$ for $y < 0$. There is no summing junction with a minus sign. In other words, this is positive feedback through the relay.

Use the describing-function method:

- The ideal relay is replaced by its describing function $N(a) = \dfrac{4d}{\pi a}$, where $a > 0$ is the amplitude of the sinusoid $y(t) \approx a\sin(\omega t)$ at the relay input.
- A predicted limit cycle $(\omega_0, a_0)$ with $\omega_0 > 0$ must satisfy harmonic balance *for the loop exactly as stated above*.
- A predicted limit cycle is called **stable** if two conditions hold when the relay is replaced by the constant gain $N(a)$:
  - for $a$ slightly larger than $a_0$, the resulting linear closed loop is asymptotically stable;
  - for $a$ slightly smaller than $a_0$, the resulting linear closed loop is unstable.

(a) Find all frequencies $\omega_0 > 0$ in rad/s and the corresponding amplitudes $a_0$ at which the describing-function method predicts an oscillation. Give each as an exact closed-form expression.

(b) For each predicted oscillation, state whether it is a stable limit cycle according to the definition above.

**Correct Answer:**
**Harmonic balance for this loop.** With $y = a\sin\omega t$, the first harmonic of $u$ is $N(a)\,y$ with no sign change. Around the loop, $y = G(j\omega)\,N(a)\,y$, so

$$
1 - N(a)\,G(j\omega) = 0 \quad\Longleftrightarrow\quad G(j\omega) = \frac{1}{N(a)} = \frac{\pi a}{4d}.
$$

The right-hand side is real and positive. We therefore need crossings of the **positive** real axis by $G(j\omega)$. This is not the usual negative-real-axis crossing used for negative feedback.

**Phase condition.** The phase of $G$ is

$$
\arg G(j\omega) = 90^\circ - 4\arctan\omega.
$$

For $\omega > 0$ this decreases monotonically from $90^\circ$ to $-270^\circ$. It equals $0^\circ$ (mod $360^\circ$) only when $\arctan\omega = 22.5^\circ$. Hence there is exactly one crossing:

$$
\omega_0 = \tan 22.5^\circ = \sqrt2 - 1 \approx 0.4142 \text{ rad/s}.
$$

(For comparison, negative feedback would instead select the $-180^\circ$ crossing at $\omega = \sqrt2 + 1$.)

**Magnitude condition.** At $\omega_0$:

- $1 + \omega_0^2 = 1/\cos^2 22.5^\circ = \dfrac{4}{2+\sqrt2}$
- $(1+\omega_0^2)^2 = \dfrac{16}{6+4\sqrt2}$

So

$$
G(j\omega_0) = \frac{8(\sqrt2-1)(6+4\sqrt2)}{16} = \frac{8(2+2\sqrt2)}{16} = 1+\sqrt2.
$$

Setting $1+\sqrt2 = \dfrac{\pi a_0}{4d} = \dfrac{\pi a_0}{8}$ gives

$$
a_0 = \frac{8(1+\sqrt2)}{\pi} \approx 6.148.
$$

**Stability.** Replace the relay by the gain $N > 0$ and let $g = NK = 8N$. The closed-loop characteristic polynomial is

$$
(s+1)^4 - g\,s = s^4 + 4s^3 + 6s^2 + (4-g)s + 1.
$$

The Routh array has first-column entries $1,\ 4,\ \tfrac{20+g}{4},\ 4 - g - \tfrac{64}{20+g},\ 1$. With $g > 0$, all of these are positive if and only if

$$
(20+g)(4-g) > 64 \iff g^2 + 16g - 64 < 0 \iff g < 8(\sqrt2-1).
$$

The critical gain $g = 8(\sqrt2-1)$ corresponds to $N = \sqrt2-1 = 1/(1+\sqrt2)$, which is exactly $N(a_0)$. This is consistent with the harmonic-balance result.

- If $a > a_0$, then $N < N(a_0)$, so $g < 8(\sqrt2-1)$ and the loop is asymptotically stable.
- If $a < a_0$, then $N > N(a_0)$ and the loop is unstable.

The predicted limit cycle is therefore stable.

**Final result.**

(a) There is exactly one predicted oscillation: $\omega_0 = \sqrt2 - 1$ rad/s with amplitude $a_0 = \dfrac{8(1+\sqrt2)}{\pi}$ (≈ 0.4142 rad/s and ≈ 6.148).

(b) It is a stable limit cycle.

**Topic:**
Relay describing function, positive-feedback limit cycle

### R4-036

**Question:**
A motor drives two rigid disks that rotate about a common fixed horizontal axis. They are connected by a massless flexible shaft.

Physical description (SI units):
- Disk 1 is attached to the motor rotor. Its moment of inertia, including the rotor, is $J_1 = 0.5\ \mathrm{kg\,m^2}$.
- Disk 2 is at the far end of the shaft and carries no external load. Its moment of inertia is $J_2 = 1\ \mathrm{kg\,m^2}$.
- The shaft acts between the two disks. It behaves as a linear torsional spring of stiffness $k = 4\ \mathrm{N\,m/rad}$ in parallel with a linear torsional damper of coefficient $c = 0.2\ \mathrm{N\,m\,s/rad}$. Both act on the relative twist angle and the relative angular velocity of the two disks.
- Each disk has viscous bearing friction to the fixed frame. The coefficient is $b_1 = 0.1\ \mathrm{N\,m\,s/rad}$ for disk 1 and $b_2 = 0.3\ \mathrm{N\,m\,s/rad}$ for disk 2.
- Gravity has no effect on rotation, and there are no other torques.

**Coordinate and sign conventions:** All directions are as seen by an observer looking along the axis from the motor end toward disk 2.
- The angles $\theta_1(t)$ and $\theta_2(t)$ of disks 1 and 2 are measured from a common reference. Both are positive **counterclockwise**. At $\theta_1 = \theta_2$ the shaft is untwisted.
- The motor torque $\tau(t)$ acts on disk 1. It is positive when it acts **clockwise**.

Derive the equations of motion from this description. Assume zero initial conditions. Find the exact transfer function
$$
G(s) = \frac{\Theta_2(s)}{T(s)},
$$
where $\Theta_2$ and $T$ are the Laplace transforms of $\theta_2$ and $\tau$.

Give $G(s)$ as a ratio of two polynomials in $s$ with exact real (decimal) coefficients. The denominator must be **monic** (leading coefficient 1), and no common factors may be cancelled.

**Correct Answer:**
**Equations of motion.** Take counterclockwise as positive for all torques. The motor torque on disk 1 is then $-\tau$. The relative twist is $\theta_1-\theta_2$. The shaft applies $-k(\theta_1-\theta_2)-c(\dot\theta_1-\dot\theta_2)$ to disk 1 and the opposite torque to disk 2.

$$
J_1\ddot\theta_1 = -\tau - b_1\dot\theta_1 - k(\theta_1-\theta_2) - c(\dot\theta_1-\dot\theta_2)
$$
$$
J_2\ddot\theta_2 = - b_2\dot\theta_2 + k(\theta_1-\theta_2) + c(\dot\theta_1-\dot\theta_2)
$$

**Laplace transform** (zero initial conditions):
$$
\big(J_1s^2+(b_1+c)s+k\big)\Theta_1-(cs+k)\Theta_2=-T
$$
$$
-(cs+k)\Theta_1+\big(J_2s^2+(b_2+c)s+k\big)\Theta_2=0
$$

**Eliminate $\Theta_1$.** Write $A(s)=J_1s^2+(b_1+c)s+k$ and $B(s)=J_2s^2+(b_2+c)s+k$. Then
$$
G(s)=\frac{\Theta_2}{T}=\frac{-(cs+k)}{A(s)B(s)-(cs+k)^2}.
$$

**Substitute the numbers.** With the given values, $A = 0.5s^2+0.3s+4$ and $B = s^2+0.5s+4$.
- $AB = 0.5s^4+0.55s^3+6.15s^2+3.2s+16$
- $(cs+k)^2 = 0.04s^2+1.6s+16$
- Denominator: $0.5s^4+0.55s^3+6.11s^2+1.6s$
- Numerator: $-(0.2s+4)$

Multiplying numerator and denominator by 2 makes the denominator monic.

Final result:
$$
G(s)=\frac{-0.4s-8}{s^4+1.1s^3+12.22s^2+3.2s}
$$

The pole at $s=0$ comes from the rigid-body rotation. The negative sign comes from the opposite positive directions of $\tau$ and $\theta_2$.

**Topic:**
Two-inertia torsional shaft transfer function

### R4-037

**Question:**
A voltage source $u(t)$ (volts) drives a two-loop RLC ladder. All voltages are measured with respect to a common ground node.

- **Loop 1:** The source's positive terminal connects through a resistor $R_1 = 2\,\Omega$ to node 1. Capacitor $C_1 = 0.5\,\text{F}$ connects node 1 to ground. The source's negative terminal is ground.
- **Loop 2:** From node 1, an inductor $L = 1\,\text{H}$ in series with a resistor $R_2 = 1\,\Omega$ leads to node 2. Capacitor $C_2 = 0.25\,\text{F}$ connects node 2 to ground. Nothing else is connected to node 2.

Conventions:
- $v_1(t)$ is the voltage of node 1 relative to ground, which is the voltage across $C_1$.
- $v_2(t)$ is the voltage of node 2 relative to ground, which is the voltage across $C_2$.
- $i_L(t)$ is the inductor current. It is positive when it flows from node 1 through the inductor and $R_2$ toward node 2.

Take the state vector $x = \begin{bmatrix} v_1 & i_L & v_2 \end{bmatrix}^T$, in exactly this order, and the input $u$. Derive the state equation $\dot x = A x + B u$.

Give all entries of the $3\times 3$ matrix $A$ and the $3\times 1$ matrix $B$ as exact numbers.

**Correct Answer:**
**Node 1 (KCL).** The current arriving through $R_1$ is $(u - v_1)/R_1$. It splits into the capacitor current $C_1\dot v_1$ and the inductor current $i_L$:

$$
C_1 \dot v_1 = \frac{u - v_1}{R_1} - i_L \quad\Rightarrow\quad \dot v_1 = -\frac{1}{R_1C_1}v_1 - \frac{1}{C_1}i_L + \frac{1}{R_1C_1}u.
$$

**Loop 2 (KVL).** Going from node 1 to node 2 through $L$ and $R_2$:

$$
v_1 = L\dot i_L + R_2 i_L + v_2 \quad\Rightarrow\quad \dot i_L = \frac{1}{L}v_1 - \frac{R_2}{L}i_L - \frac{1}{L}v_2.
$$

**Node 2 (KCL).** All of $i_L$ flows into $C_2$:

$$
C_2\dot v_2 = i_L \quad\Rightarrow\quad \dot v_2 = \frac{1}{C_2}i_L.
$$

**Substituting the numbers.** With $R_1 = 2$, $C_1 = 0.5$, $L = 1$, $R_2 = 1$, $C_2 = 0.25$:

- $1/(R_1C_1) = 1$
- $1/C_1 = 2$
- $1/L = 1$
- $R_2/L = 1$
- $1/C_2 = 4$

Final result:

$$
A = \begin{bmatrix} -1 & -2 & 0 \\ 1 & -1 & -1 \\ 0 & 4 & 0 \end{bmatrix}, \qquad B = \begin{bmatrix} 1 \\ 0 \\ 0 \end{bmatrix}.
$$

As a sanity check, the characteristic polynomial is $s^3 + 2s^2 + 7s + 4$. All its roots are in the left half-plane, as expected for this passive circuit with resistive damping.

**Topic:**
RLC ladder state-space model derivation

### R4-038

**Question:**
A vertical cylindrical tank has a constant horizontal cross-sectional area $A = 1.5\ \text{m}^2$ and an inside height of $H = 4\ \text{m}$. The water depth above the tank bottom is $h(t)$ (in m). Three flows act on the tank:

- A pump delivers a controllable inflow $u(t) \geq 0$ (in $\text{m}^3/\text{s}$) into the tank.
- A constant uncontrolled supply line delivers an additional inflow $d = 0.2\ \text{m}^3/\text{s}$ into the tank at all times.
- A valve at the bottom drains water out of the tank at the rate $q_{\text{out}} = k\sqrt{h}$, with $k = 0.6\ \text{m}^{2.5}/\text{s}$.

Assume the water is incompressible and the tank never overflows or empties. Time is measured in seconds.

The level sensor is mounted on the tank lid. It measures the distance $y(t)$ (in m) from the lid down to the water surface, so $y$ is measured **positive downward** from the lid. The lid is at height $H$ above the bottom.

Consider the equilibrium at which the sensor reads $y = \bar y = 1.75\ \text{m}$, with constant pump flow $u = \bar u$. Define the deviation variables $\delta u = u - \bar u$ and $\delta y = y - \bar y$. Linearize the model about this equilibrium.

Find the exact transfer function $G(s) = \dfrac{\delta Y(s)}{\delta U(s)}$ from the pump-flow deviation to the sensor-reading deviation. Give it as a ratio of polynomials in $s$ with exact rational coefficients, for example in the form $\dfrac{b}{s + a}$ with $a$ and $b$ exact fractions.

**Correct Answer:**
**Model.** By mass (volume) balance,
$$
A\,\dot h = u + d - k\sqrt{h}.
$$
The sensor output is $y = H - h$, so $\dot y = -\dot h$ and $h = H - y$.

**Equilibrium.** $\bar y = 1.75$ gives $\bar h = 4 - 1.75 = 2.25\ \text{m}$, so $\sqrt{\bar h} = 1.5$. The outflow is $k\sqrt{\bar h} = 0.6 \cdot 1.5 = 0.9\ \text{m}^3/\text{s}$. The equilibrium condition $\bar u + d = 0.9$ gives $\bar u = 0.7\ \text{m}^3/\text{s}$, which is $\geq 0$ and therefore feasible.

**Linearization.** We need the slope of the outflow with respect to level:
$$
\frac{\partial}{\partial h}\big(k\sqrt h\big)\Big|_{\bar h} = \frac{k}{2\sqrt{\bar h}} = \frac{0.6}{3} = \frac{1}{5}.
$$
Since $d$ is constant, $\delta d = 0$. The linearized level dynamics are
$$
A\,\delta\dot h = \delta u - \tfrac15\,\delta h, \qquad \delta y = -\delta h.
$$
Substituting $\delta h = -\delta y$ gives
$$
-\tfrac32\,\delta\dot y = \delta u + \tfrac15\,\delta y \quad\Longrightarrow\quad \tfrac32\,\delta\dot y + \tfrac15\,\delta y = -\delta u.
$$

**Transfer function.** Taking Laplace transforms with zero initial conditions:
$$
G(s) = \frac{-1}{\tfrac32 s + \tfrac15} = -\frac{10}{15s + 2} = -\frac{2/3}{s + 2/15}.
$$

The sign is negative because more pump flow raises the water, which brings the surface closer to the lid and reduces $y$. The pole is at $s = -2/15$, which corresponds to a time constant of $7.5\ \text{s}$. The DC gain is $-5\ \text{m per m}^3/\text{s}$.

Final result:
$$
G(s) = -\frac{10}{15s+2} = \frac{-2/3}{s + 2/15}.
$$

**Topic:**
Linearized tank level with downward sensor

### R4-039

**Question:**
A bead of mass $m = 0.5$ kg slides along a straight rigid rod. The rod lies in a horizontal plane and passes through a vertical axis. It is driven to spin about that axis at a constant angular velocity $\omega = 4$ rad/s. Gravity acts perpendicular to the rod, so it has no component along the rod.

The bead's position along the rod is the signed coordinate $r$ (in m). $r = 0$ is the point on the axis, and $r$ may be positive or negative because the rod extends on both sides of the axis. Throughout, a force along the rod is counted as **positive when it points in the direction of increasing $r$**.

The following forces act on the bead along the rod:

- A nonlinear spring with force $F_s = -k_1 r - k_3 r^3$, where $k_1 = 3$ N/m and $k_3 = 10$ N/m$^3$.
- Viscous friction with force $F_f = -c\,\dot r$, where $c = 0.4$ N·s/m.
- An actuator force $F_a = K_p\, r + K_d\, \dot r$, using the sign convention above, with $K_p = -6$ N/m and $K_d = +0.6$ N·s/m.

The bead is constrained to the rod. All forces normal to the rod are supplied by the rod and do not affect the motion along it.

(a) Write the equation of motion for $r(t)$ as seen in the rotating frame of the rod. Linearize it about the equilibrium $r = 0$, $\dot r = 0$ using the state $x = (r, \dot r)$.

(b) Give **all** eigenvalues of the linearized system as exact numbers. State whether the equilibrium $r = 0$ of the nonlinear system is asymptotically stable, stable but not asymptotically stable, or unstable.

**Correct Answer:**
**Equation of motion.** In the frame rotating with the rod, the bead feels a centrifugal force $+m\omega^2 r$ along the rod. This force points away from the axis, which is the direction of increasing $|r|$. The Coriolis force is normal to the rod, so the rod absorbs it. Using the stated sign convention:

$$
m\ddot r = m\omega^2 r - k_1 r - k_3 r^3 - c\dot r + K_p r + K_d \dot r.
$$

**Numbers.** $m\omega^2 = 0.5\cdot 16 = 8$ N/m.

- Net linear stiffness term: $(8 - 3 - 6)\,r = -1\cdot r$.
- Net damping term: $(-0.4 + 0.6)\,\dot r = +0.2\,\dot r$.

This gives

$$
0.5\,\ddot r = -r - 10 r^3 + 0.2\,\dot r .
$$

**Linearization.** The cubic term has zero derivative at $r = 0$, so it drops out:

$$
\ddot r - 0.4\,\dot r + 2r = 0, \qquad A = \begin{pmatrix} 0 & 1 \\ -2 & 0.4 \end{pmatrix}.
$$

**Eigenvalues.** The characteristic polynomial is $\lambda^2 - 0.4\lambda + 2 = 0$, so

$$
\lambda = 0.2 \pm \sqrt{0.04 - 2} = 0.2 \pm 1.4j .
$$

**Stability.** The linear stiffness is restoring, because $k_1 - K_p - m\omega^2 = 3 + 6 - 8 = 1 > 0$. However, with the stated convention, $K_d = +0.6$ adds a force in the direction of motion. This is negative damping, and it outweighs the friction: the net damping coefficient is $c - K_d = -0.2 < 0$.

Both eigenvalues have real part $+0.2 > 0$. By Lyapunov's indirect method, the equilibrium of the nonlinear system is therefore unstable. If $K_d$ were wrongly read as opposing motion, the eigenvalues would be $-0.2 \pm 1.4j$, which is the wrong conclusion.

**Final result:** The eigenvalues are $\lambda = 0.2 + 1.4j$ and $\lambda = 0.2 - 1.4j$. The equilibrium $r = 0$ is **unstable**: oscillations grow, with growth rate $0.2$ s$^{-1}$ and frequency $1.4$ rad/s.

**Topic:**
Bead on spinning rod: radial stability

### R4-040

**Question:**
A quarter-car model has two masses moving vertically. The body (sprung mass) is $m_b = 250\ \text{kg}$ and the wheel (unsprung mass) is $m_w = 40\ \text{kg}$. The body and wheel are connected by a linear suspension spring $k_s = 16000\ \text{N/m}$ in parallel with a linear viscous damper $c = 1000\ \text{N·s/m}$. The wheel is connected to the road surface by a linear tire spring $k_t = 160000\ \text{N/m}$. The tire is modeled as massless and undamped, and it never loses contact with the road.

Coordinates and sign conventions:
- $z_b(t)$ is the vertical body displacement.
- $z_w(t)$ is the vertical wheel displacement.
- $z_r(t)$ is the road height under the tire.

All three are measured positive upward, from the static equilibrium configuration with $z_r = 0$, so gravity does not appear in the equations. Each spring force is proportional to the relative displacement of its two ends. The damper force is proportional to the relative velocity of its two ends. All initial conditions are zero.

Derive the equations of motion. Then find the exact transfer function $G(s) = Z_b(s)/Z_r(s)$ from road height to body height. Give your answer as a single ratio of polynomials in $s$ with exact integer coefficients and a monic denominator (leading coefficient 1).

**Correct Answer:**
**Equations of motion.** Use Newton's law with upward positive.

For the body, the suspension spring and damper act on the relative motion $z_b - z_w$:
$m_b \ddot z_b = -k_s(z_b - z_w) - c(\dot z_b - \dot z_w)$

For the wheel, the suspension reaction acts with the opposite sign. The tire spring is compressed by $z_w - z_r$:
$m_w \ddot z_w = k_s(z_b - z_w) + c(\dot z_b - \dot z_w) - k_t(z_w - z_r)$

**Laplace transform** with zero initial conditions:
$(m_b s^2 + cs + k_s)Z_b - (cs + k_s)Z_w = 0$
$-(cs + k_s)Z_b + (m_w s^2 + cs + k_s + k_t)Z_w = k_t Z_r$

**Solve.** By Cramer's rule:
$G(s) = \dfrac{k_t(cs + k_s)}{(m_b s^2 + cs + k_s)(m_w s^2 + cs + k_s + k_t) - (cs + k_s)^2}$

Expanding the denominator gives:
$m_b m_w s^4 + c(m_b + m_w)s^3 + \big(m_b(k_s + k_t) + m_w k_s\big)s^2 + c k_t s + k_s k_t$

**Substitute the numbers.**
- Numerator: $160000(1000s + 16000) = 1.6\times10^8 s + 2.56\times10^9$
- Denominator: $10^4 s^4 + 2.9\times10^5 s^3 + 4.464\times10^7 s^2 + 1.6\times10^8 s + 2.56\times10^9$

Divide the numerator and denominator by $10^4$ to make the denominator monic.

Final result:
$$
G(s) = \frac{Z_b(s)}{Z_r(s)} = \frac{16000\,s + 256000}{s^4 + 29 s^3 + 4464 s^2 + 16000 s + 256000}
$$

As a sanity check, $G(0) = 1$: a constant road height raises the body by the same amount in steady state.

**Topic:**
Quarter-car road-to-body transfer function

### R4-041

**Question:**
A well-mixed, constant-volume continuous stirred-tank reactor (CSTR) carries out a first-order, irreversible reaction $A \to B$. The rate constant is temperature-independent. The concentration of $A$ in the tank, $C(t)$ (mol/L), obeys

$$
\frac{dC}{dt} = \frac{q(t)}{V}\bigl(C_f - C(t)\bigr) - k\,C(t),
$$

where:

- $q(t)$ (L/min) is the volumetric feed flow rate and is the **control input**.
- $C(t)$ is the **output**.
- $V = 5$ L is the tank volume.
- $C_f = 4$ mol/L is the feed concentration of $A$, held constant.
- $k = 0.3\ \text{min}^{-1}$ is the rate constant.

The nominal operating flow is $q^* = 2$ L/min. Define deviation variables $\delta q = q - q^*$ and $\delta C = C - C^*$. There is no feedback; this is an open-loop analysis.

Answer the following three dependent parts. Give every answer as an **exact rational number**, as a fraction in lowest terms.

(a) Find the equilibrium concentration $C^*$ corresponding to $q = q^*$.

(b) Linearize the model about $(q^*, C^*)$ to obtain $\frac{d\,\delta C}{dt} = a\,\delta C + b\,\delta q$. Find $a$, $b$, and the pole $p$ of the transfer function $G(s) = \delta C(s)/\delta q(s)$.

(c) Find the static (DC) gain $K = G(0)$. This is the steady-state change in $\delta C$ per unit step in $\delta q$, as predicted by the linearized model.

**Correct Answer:**
**(a) Equilibrium concentration**

At equilibrium, $0 = \frac{q^*}{V}(C_f - C^*) - kC^*$. Solving for $C^*$:

$$
C^* = \frac{q^* C_f}{q^* + kV} = \frac{2\cdot 4}{2 + 0.3\cdot 5} = \frac{8}{3.5} = \frac{16}{7}\ \text{mol/L}.
$$

**(b) Linearization and pole**

Write the right-hand side as $f(C,q) = \frac{q}{V}(C_f - C) - kC$. Its partial derivatives at the operating point are:

- $a = \partial f/\partial C = -\left(\frac{q^*}{V} + k\right) = -(0.4 + 0.3) = -\frac{7}{10}\ \text{min}^{-1}$.
- $b = \partial f/\partial q = \frac{C_f - C^*}{V} = \frac{4 - 16/7}{5} = \frac{12/7}{5} = \frac{12}{35}$ (mol/L)/L.

The transfer function is $G(s) = \frac{b}{s - a}$. Its pole is $p = a = -\frac{7}{10}\ \text{min}^{-1}$, which is stable.

**(c) Static gain**

$$
K = G(0) = \frac{b}{-a} = \frac{12/35}{7/10} = \frac{120}{245} = \frac{24}{49}\ \frac{\text{mol}\cdot\text{min}}{\text{L}^2}\ \approx 0.4898.
$$

**Final result:** $C^* = \frac{16}{7}$ mol/L; $a = p = -\frac{7}{10}$ min$^{-1}$, $b = \frac{12}{35}$; $K = \frac{24}{49}$.

**Topic:**
CSTR equilibrium, linearization, and static gain

### R4-042

**Question:**
A gantry crane has a trolley of mass $M = 4$ kg that runs on a straight horizontal rail. A point load of mass $m = 1$ kg hangs from a frictionless pivot on the trolley by a rigid, massless rod of length $l = 0.5$ m. Gravity is $g = 9.8$ m/s$^2$, acting downward. A horizontal force $F(t)$ (in N) is applied to the trolley. The rail also exerts a viscous friction force $-b\,\dot x$ on the trolley, with $b = 2$ N·s/m. There is no other friction or damping. The load swings only in the vertical plane that contains the rail.

Use these coordinates and sign conventions:
- $x$ (m) is the horizontal position of the trolley, positive to the right. $F > 0$ pushes the trolley to the right.
- $\theta$ (rad) is the angle of the rod measured from the downward vertical. $\theta > 0$ when the load is to the right of the pivot. The load position is therefore $(x + l\sin\theta,\; -l\cos\theta)$, with the vertical axis pointing up.

Derive the equations of motion and linearize them about the equilibrium $\theta = 0$, $\dot\theta = 0$, $\dot x = 0$, $F = 0$ (small-angle approximation). All initial conditions are zero.

Find the transfer function $G(s) = \Theta(s)/F(s)$ from the applied force to the load swing angle. Give it as an exact expression: a ratio of polynomials in $s$ with exact numerical coefficients, after cancelling all common factors.

**Correct Answer:**
**Kinetic and potential energy**

$T = \tfrac12 M\dot x^2 + \tfrac12 m\left[(\dot x + l\cos\theta\,\dot\theta)^2 + (l\sin\theta\,\dot\theta)^2\right]$

$V = -mgl\cos\theta$

The generalized force on $x$ is $F - b\dot x$. The generalized force on $\theta$ is $0$.

**Lagrange equations**

$(M+m)\ddot x + ml\cos\theta\,\ddot\theta - ml\sin\theta\,\dot\theta^2 + b\dot x = F$

$ml\cos\theta\,\ddot x + ml^2\ddot\theta + mgl\sin\theta = 0$

**Linearization** (use $\cos\theta \approx 1$, $\sin\theta \approx \theta$, and drop the $\dot\theta^2$ term)

$(M+m)\ddot x + b\dot x + ml\ddot\theta = F$

$\ddot x + l\ddot\theta + g\theta = 0$

**Laplace transform** (zero initial conditions)

From the second equation:

$s^2 X = -(ls^2 + g)\Theta$

Substitute into the first equation, $((M+m)s + b)\,sX + mls^2\Theta = F$. Then multiply through by $s$:

$\Theta\left[-((M+m)s + b)(ls^2 + g) + mls^3\right] = sF$

This simplifies to:

$G(s) = \dfrac{\Theta(s)}{F(s)} = \dfrac{-s}{Ml\,s^3 + bl\,s^2 + (M+m)g\,s + bg}$

**Numbers**

- $Ml = 2$
- $bl = 1$
- $(M+m)g = 49$
- $bg = 19.6$

The numerator and denominator have no common factor, because the denominator is nonzero at $s = 0$.

Final result:

$$
G(s) = \frac{\Theta(s)}{F(s)} = \frac{-s}{2s^3 + s^2 + 49s + 19.6}
$$

An equivalent form is $\dfrac{-0.5\,s}{s^3 + 0.5s^2 + 24.5s + 9.8}$.

**Topic:**
Gantry crane force-to-swing transfer function

### R4-043

**Question:**
A single-input single-output control system is described below. All signals are Laplace transforms with zero initial conditions. Every summing junction has the signs stated.

Signals and blocks:
- Reference $R(s)$, plant output $Y(s)$, measured output $Y_m(s)$.
- Sensor: $Y_m(s) = H(s)\,Y(s)$ with $H(s) = \dfrac{2}{s+2}$.
- Outer summing junction: $E_1(s) = R(s) - Y_m(s)$.
- Outer controller: $V(s) = C_1 E_1(s)$ with $C_1 = 3$.
- Feedforward path: the reference passes through a static gain $F = 2$ and goes directly into the inner summing junction.
- Inner summing junction: $E_2(s) = V(s) + F\,R(s) - X(s)$, where $X(s)$ is the intermediate signal defined below. The inner feedback path has unity gain.
- Inner controller: $U(s) = C_2 E_2(s)$ with $C_2 = 4$.
- First plant stage: $X(s) = G_1(s)\,U(s)$ with $G_1(s) = \dfrac{1}{s+1}$.
- Second plant stage: $Y(s) = G_2(s)\,X(s)$ with $G_2(s) = \dfrac{1}{s}$.

The inner loop feeds back $X$. The outer loop feeds back $Y$ through the sensor $H$.

Find the closed-loop transfer function $T(s) = \dfrac{Y(s)}{R(s)}$ from the reference to the plant output $Y$. This is the actual plant output, not the measured output $Y_m$. Give $T(s)$ as an exact ratio of polynomials in $s$ with integer coefficients, with a monic denominator, and with no common factors between numerator and denominator.

**Correct Answer:**
**Inner loop.** The inner loop is $U = 4E_2$, $X = \frac{1}{s+1}U$, with $E_2 = V + 2R - X$. This gives
$$
X\left(1 + \frac{4}{s+1}\right) = \frac{4}{s+1}(V + 2R).
$$
Therefore
$$
X = \frac{4}{s+5}\,(V + 2R).
$$

**Outer loop.** We have $V = 3(R - Y_m)$ and $Y_m = \frac{2}{s+2}Y$. So
$$
V + 2R = 5R - \frac{6}{s+2}Y.
$$

**Plant output.** Using $Y = X/s$:
$$
Y = \frac{4}{s(s+5)}\left(5R - \frac{6}{s+2}Y\right).
$$
Collecting the $Y$ terms:
$$
Y\left(1 + \frac{24}{s(s+5)(s+2)}\right) = \frac{20}{s(s+5)}R.
$$

Multiply through by $s(s+5)(s+2)$. Note that $s(s+5)(s+2) = s^3 + 7s^2 + 10s$. Then
$$
Y\,(s^3 + 7s^2 + 10s + 24) = 20(s+2)\,R.
$$

**Coprimality check.** The denominator evaluated at $s = -2$ is $-8 + 28 - 20 + 24 = 24 \neq 0$. So there is no cancellation.

The transfer function $Y_m/R = \frac{40}{s^3 + 7s^2 + 10s + 24}$ is a different quantity. It is the one that is easy to confuse with the requested $T(s)$.

Final result:
$$
T(s) = \frac{Y(s)}{R(s)} = \frac{20s + 40}{s^3 + 7s^2 + 10s + 24}
$$

**Topic:**
Two-loop block diagram with feedforward

### R4-044

**Question:**
An armature-controlled DC motor drives a load inertia through a flexible shaft. The physical description and conventions are as follows.

- The motor rotor has inertia $J_1 = 0.01\ \mathrm{kg\,m^2}$ and angle $\theta_1(t)$ (rad).
- The load has inertia $J_2 = 0.04\ \mathrm{kg\,m^2}$ and angle $\theta_2(t)$ (rad).
- Both angles are measured from the same reference direction, and positive rotation is in the same direction for both. $\theta_1 = \theta_2 = 0$ corresponds to an untwisted shaft.
- The shaft is a pure torsional spring with stiffness $k = 0.04\ \mathrm{N\,m/rad}$. It exerts torque $-k(\theta_1-\theta_2)$ on the rotor and $+k(\theta_1-\theta_2)$ on the load.
- There is no viscous friction, no shaft damping, and no load torque.
- Armature circuit: applied voltage $v(t)$, resistance $R = 3\ \Omega$, and negligible inductance ($L = 0$). A positive $v$ drives a positive armature current $i$.
- The back-emf is $e = K\dot\theta_1$. It opposes $v$, so $v = R i + K\dot\theta_1$.
- The motor torque on the rotor is $\tau = K i$ in the positive direction.
- $K = 0.3$, in units of $\mathrm{V\,s/rad}$, which equals $\mathrm{N\,m/A}$.

Derive the transfer function $G(s) = \Theta_2(s)/V(s)$ from armature voltage to load angle, assuming zero initial conditions. Then give **all** poles of $G(s)$, including any repeated poles, as a set of exact expressions (for example, $a \pm j\sqrt{b}$ written exactly, not as decimals). Check that no pole–zero cancellation occurs.

**Correct Answer:**
**Equations of motion.**

The armature current is
$i = (v - K\dot\theta_1)/R$.

Rotor:
$J_1\ddot\theta_1 = K i - k(\theta_1-\theta_2) = \frac{K}{R}v - \frac{K^2}{R}\dot\theta_1 - k(\theta_1-\theta_2)$.

Load:
$J_2\ddot\theta_2 = k(\theta_1-\theta_2)$.

Define $b = K^2/R = 0.09/3 = 0.03\ \mathrm{N\,m\,s/rad}$.

**Laplace transform (zero initial conditions).**

The load equation gives
$\Theta_1 = \frac{J_2 s^2 + k}{k}\Theta_2$.

Substituting into the rotor equation, $(J_1 s^2 + b s + k)\Theta_1 - k\Theta_2 = \frac{K}{R}V$, gives
$\left[(J_1 s^2 + bs + k)(J_2 s^2 + k) - k^2\right]\Theta_2 = \frac{kK}{R}V$.

Expanding the bracket:
$J_1J_2 s^4 + bJ_2 s^3 + k(J_1+J_2)s^2 + bk\,s$.

Therefore
$$
G(s) = \frac{kK/R}{s\left[J_1J_2 s^3 + bJ_2 s^2 + k(J_1+J_2)s + bk\right]}.
$$

**Numbers.**

- $J_1J_2 = 4\times10^{-4}$
- $kK/R = 0.004$
- Dividing the cubic by $J_1J_2$ gives coefficients $b/J_1 = 3$, $k(J_1+J_2)/(J_1J_2) = 0.002/0.0004 = 5$, and $bk/(J_1J_2) = 0.0012/0.0004 = 3$.

So
$$
G(s) = \frac{10}{s(s^3+3s^2+5s+3)} = \frac{10}{s(s+1)(s^2+2s+3)}.
$$

The cubic factors because $s=-1$ is a root: $-1+3-5+3=0$.

**No cancellation.** The numerator is a nonzero constant, so $G$ has no finite zeros and no pole–zero cancellation can occur. The denominator has degree 4, which matches the 4 states $(\theta_1,\dot\theta_1,\theta_2,\dot\theta_2)$.

**Poles.**
The roots of $s^2+2s+3$ are $-1\pm j\sqrt{2}$.

**Final answer:** the poles of $G(s)$ are $\{0,\ -1,\ -1+j\sqrt{2},\ -1-j\sqrt{2}\}$. There are four poles, all distinct.

**Topic:**
DC motor with flexible load poles

### R4-045

**Question:**
A single-input single-output loop is drawn as the following block diagram. The reference $r$ enters a summing junction whose output is the error $e = r - y$, so the feedback is negative with unity gain. The error drives a controller block $C(s)$, whose output $u$ drives a plant block $P(s)$, whose output is $y$. The blocks are

$$
C(s) = \frac{5(s-1)}{s}, \qquad P(s) = \frac{1}{(s-1)(s+4)}.
$$

Each block is implemented exactly as written: a minimal realization of $C$ with one state and a minimal realization of $P$ with two states. No cancellation is performed in the hardware.

Use the following definitions.

- **Transfer-function poles**: the poles of the closed-loop transfer function $G_{yr}(s) = Y(s)/R(s)$ after it is reduced to lowest terms, meaning all common numerator and denominator factors are cancelled.
- **Internal (characteristic) poles**: the roots of the closed-loop characteristic polynomial $\lambda(s) = d_c(s)\,d_p(s) + n_c(s)\,n_p(s)$. Here $C = n_c/d_c$ and $P = n_p/d_p$ are taken exactly as written above, with $n_c(s) = 5(s-1)$, $d_c(s) = s$, $n_p(s) = 1$ and $d_p(s) = (s-1)(s+4)$. Equivalently, these are the eigenvalues of the closed-loop state matrix of the three-state interconnection.

(a) Give the set of all transfer-function poles of $G_{yr}$, as exact complex numbers.

(b) Give the set of all internal (characteristic) poles, as exact complex numbers.

(c) State whether the closed-loop system is internally stable, meaning all internal poles satisfy $\operatorname{Re}(p) < 0$.

**Correct Answer:**
**Loop transfer function.** The factor $(s-1)$ cancels between the two blocks:

$$
L(s) = C(s)P(s) = \frac{5(s-1)}{s(s-1)(s+4)} = \frac{5}{s(s+4)}.
$$

**(a) Transfer-function poles.**

$$
G_{yr} = \frac{L}{1+L} = \frac{5}{s^2+4s+5}.
$$

This is in lowest terms because the numerator is a constant. The poles are the roots of $s^2+4s+5$, which are $s = -2 \pm j$.

**(b) Internal poles.**

$$
\lambda(s) = s(s-1)(s+4) + 5(s-1) = (s-1)(s^2+4s+5) = s^3+3s^2+s-5.
$$

The roots are $s = 1$ and $s = -2 \pm j$.

The internal pole at $s = 1$ is the plant's unstable pole. The controller zero at $s = 1$ cancels it, so this pole is not visible in $G_{yr}$. It still appears in other closed-loop maps. For example, the response from a load disturbance to $y$ is

$$
G_{yd} = \frac{P}{1+L} = \frac{s}{(s-1)(s^2+4s+5)},
$$

which contains the pole at $s = 1$.

**(c) Internal stability.** There is an internal pole at $s = 1$ with $\operatorname{Re} > 0$, so the closed loop is **not** internally stable, even though $G_{yr}$ is stable.

Final result:
- (a) Transfer-function poles: $\{-2+j,\ -2-j\}$.
- (b) Internal poles: $\{1,\ -2+j,\ -2-j\}$.
- (c) The system is not internally stable.

**Topic:**
Pole-zero cancellation and internal stability

### R4-046

**Question:**
Consider the transfer function

$$
G(s) = \frac{s + a}{s^2 + 3s + 2},
$$

where $a$ is a real parameter. A pole-zero cancellation occurs when the numerator and denominator polynomials share a common root, which is the same as having a common factor.

Find **all** real values of $a$ for which $G(s)$ has a pole-zero cancellation. For **each** such value, give the reduced (minimal-order) transfer function obtained after cancelling the common factor. Write each reduced transfer function as an exact rational function of $s$. Present your answer as a set of pairs $\{(a, G_{\text{red}}(s))\}$.

**Correct Answer:**
Factor the denominator: $s^2 + 3s + 2 = (s+1)(s+2)$. The poles are $s = -1$ and $s = -2$.

The numerator $s + a$ has one zero, at $s = -a$. A cancellation occurs exactly when this zero equals one of the poles.

Equivalently, substitute $s = -a$ into the denominator and require it to vanish:
$$
a^2 - 3a + 2 = (a-1)(a-2) = 0.
$$
This gives $a = 1$ or $a = 2$. There are no other real values.

- For $a = 1$: $G(s) = \dfrac{s+1}{(s+1)(s+2)} = \dfrac{1}{s+2}$. The pole at $-1$ is cancelled.
- For $a = 2$: $G(s) = \dfrac{s+2}{(s+1)(s+2)} = \dfrac{1}{s+1}$. The pole at $-2$ is cancelled.

An answer that finds only one of these values is incomplete.

Final result:
$$
\left\{ \left(1,\ \frac{1}{s+2}\right),\ \left(2,\ \frac{1}{s+1}\right) \right\}
$$

**Topic:**
Pole-zero cancellation in parametric transfer function

### R4-047

**Question:**
Consider a unity-reference feedback loop with negative feedback through a sensor filter. The reference is $r$, the plant output is $y$, the error is $e = r - y_f$, and $y_f$ is the filtered measurement. The blocks are:

- Plant: $P(s) = \dfrac{3(s-1)}{(s+2)(s+4)}$
- Controller input/output: $u = C(s)\,e$
- Sensor filter: $y_f = F(s)\,y$, with $F(s) = \dfrac{1}{0.1s+1}$

The controller is an ideal PID law, $C_0(s) = 14 + \dfrac{20}{s} + 2s$, which is not proper. It is made proper by a second-order low-pass filter:
$$
C(s) = \frac{C_0(s)}{(0.05s+1)^2}.
$$

Let $G_{yr}(s)$ be the closed-loop transfer function from $r$ to $y$. Write it as $N(s)/D(s)$, where $N$ and $D$ are polynomials with no common factor, so that all pole–zero cancellations have been carried out. Use these definitions:

- The finite zeros of $G_{yr}$ are the roots of $N(s)$.
- The number of zeros at infinity is $\deg D - \deg N$.

Give:

(a) the number of zeros at infinity of $G_{yr}$, as an integer;

(b) the set of all finite zeros of $G_{yr}$, as exact numbers.

**Correct Answer:**
**Write each block as a ratio of polynomials.**

- Controller numerator: $2s^2 + 14s + 20 = 2(s+2)(s+5)$. So
$$
C(s) = \frac{2(s+2)(s+5)}{s\,(0.05s+1)^2}.
$$
- The plant is $P(s) = \dfrac{3(s-1)}{(s+2)(s+4)}$.
- The controller zero at $-2$ cancels the plant pole at $-2$. This gives
$$
L(s) = P(s)C(s) = \frac{6(s-1)(s+5)}{s(s+4)(0.05s+1)^2}.
$$

**Form the closed-loop transfer function.**

From $y = PC(r - Fy)$ we get $G_{yr} = \dfrac{PC}{1 + PCF}$. Substituting $F = 1/(0.1s+1)$:
$$
G_{yr}(s) = \frac{6(s-1)(s+5)(0.1s+1)}{s(s+4)(0.05s+1)^2(0.1s+1) + 6(s-1)(s+5)}.
$$

The pole of the feedback-path filter appears as a zero of $G_{yr}$.

**Check that no further cancellation occurs.** Evaluate the denominator $D$ at each candidate zero:

| Candidate zero | $D$ at that point | Nonzero? |
|---|---|---|
| $s = 1$ | $5 \cdot 1.1025 \cdot 1.1 = 6.064$ | yes |
| $s = -5$ | $(-5)(-1)(0.75)^2(0.5) = 1.406$ | yes |
| $s = -10$ | $0 + 6(-11)(-5) = 330$ | yes |

So $N$ and $D$ are coprime.

**Count the degrees.**

- $\deg N = 1 + 1 + 1 = 3$, contributed by the plant zero, the remaining PID zero, and the sensor-filter pole.
- $\deg D = 1 + 1 + 2 + 1 = 5$.
- The second term of $D$ has degree 2, so it does not change the leading degree.

The number of zeros at infinity is $5 - 3 = 2$. This equals the relative degree of $PC$: the plant contributes 1 and the filtered controller contributes 1. $F$ does not affect the high-frequency roll-off of $G_{yr}$.

Final result:

(a) 2 zeros at infinity.

(b) The finite zeros are $\{1,\,-5,\,-10\}$.

The PID zero at $-2$ does not appear because it cancels the plant pole at $-2$.

**Topic:**
Closed-loop zeros with filtered PID

### R4-048

**Question:**
A linear time-invariant system with input $u$ and output $y$, initially at rest, has the transfer function

$$
G(s) = \frac{Y(s)}{U(s)} = \frac{10\,(s+3)}{(s+1)^2\,(s^2+4s+13)}.
$$

This system is fourth order: it has a repeated real pole at $s=-1$ and a complex-conjugate pole pair. The impulse response $g(t)$ is the output $y(t)$ when $u(t)=\delta(t)$, the unit Dirac impulse at $t=0$. Equivalently, $g(t)$ is the inverse (one-sided) Laplace transform of $G(s)$.

Find the exact closed-form expression for $g(t)$ for $t \geq 0$. Write it as a real-valued function using only exponentials, powers of $t$, $\sin$ and $\cos$. Give every coefficient as an exact rational number, with no decimals and no complex numbers.

**Correct Answer:**
**Pole locations.** The quadratic factor is $s^2+4s+13=(s+2)^2+9$, so its poles are $-2\pm 3j$. The repeated real pole is at $-1$.

**Partial fractions.** Write

$$
G(s)=\frac{A}{s+1}+\frac{B}{(s+1)^2}+\frac{Cs+D}{s^2+4s+13}.
$$

- **$B$:** multiply by $(s+1)^2$ and set $s=-1$. Since $s^2+4s+13=10$ at $s=-1$,
$$
B=\frac{10(2)}{10}=2.
$$
- **$A$:** differentiate $h(s)=\dfrac{10(s+3)}{s^2+4s+13}$ and evaluate at $s=-1$:
$$
h'(s)=\frac{10\left[(s^2+4s+13)-(s+3)(2s+4)\right]}{(s^2+4s+13)^2},
$$
$$
h'(-1)=\frac{10\,(10-2\cdot 2)}{100}=\frac{3}{5}.
$$
  So $A=\tfrac35$.
- **$C$ and $D$:** use the identity
$$
10(s+3)=A(s+1)(s^2+4s+13)+B(s^2+4s+13)+(Cs+D)(s+1)^2.
$$
  - The $s^3$ coefficient gives $A+C=0$, so $C=-\tfrac35$.
  - Setting $s=0$ gives $30=13A+13B+D=\tfrac{39}{5}+26+D$, so $D=-\tfrac{19}{5}$.
- **Consistency checks.**
  - $s^2$ coefficient: $5A+B+2C+D=3+2-\tfrac65-\tfrac{19}{5}=0$. ✓
  - $s^1$ coefficient: $17A+4B+C+2D=\tfrac{51}{5}+8-\tfrac35-\tfrac{38}{5}=10$. ✓

**Complex-pair term.** Complete the square:

$$\frac{-\tfrac35 s-\tfrac{19}{5}}{(s+2)^2+9}
=-\frac35\,\frac{s+2}{(s+2)^2+9}-\frac{13}{5}\,\frac{1}{(s+2)^2+9}.$$

The second term equals $-\frac{13}{15}\,\dfrac{3}{(s+2)^2+9}$.

**Inverse transform.** Use these standard pairs:

- $\frac{1}{s+1}\to e^{-t}$
- $\frac{1}{(s+1)^2}\to te^{-t}$
- $\frac{s+2}{(s+2)^2+9}\to e^{-2t}\cos 3t$
- $\frac{3}{(s+2)^2+9}\to e^{-2t}\sin 3t$

**Sanity checks.** $G$ has relative degree 3, so $g(0)=0$ and $g'(0)=0$.

- $g(0)=\tfrac35-\tfrac35=0$. ✓
- $g'(0)=2-\tfrac35+\tfrac65-\tfrac{13}{15}\cdot 3=0$. ✓

**Final result** (for $t\geq 0$):

$$
g(t)=2t\,e^{-t}+\frac{3}{5}e^{-t}-\frac{3}{5}e^{-2t}\cos 3t-\frac{13}{15}e^{-2t}\sin 3t.
$$

**Topic:**
Impulse response with repeated and complex poles

### R4-049

**Question:**
A plant has a real parameter $k$ and is given by

$$
P(s) = \frac{s + k - 1}{s^2 + 2s + (k-1)(k-4)}.
$$

It is placed in a standard unity negative-feedback loop with controller $C(s) = 1$, so the closed-loop transfer function from reference $r$ to output $y$ is the rational function

$$
T(s) = \frac{P(s)}{1 + P(s)}.
$$

Any common factors of numerator and denominator are cancelled. The DC gain of $T$ is defined as $\lim_{s \to 0} T(s)$. It is called finite if this limit exists as a finite real number.

Closed-loop stability is **not** required here. Consider only the DC gain as defined.

Find **all** real values of $k$ for which the DC gain of $T$ is both finite and strictly positive ($>0$). Give your answer as an exact set of real numbers, written as a union of intervals and/or isolated points. State explicitly whether each boundary point is included.

**Correct Answer:**
**Closed-loop transfer function.** Write $N(s) = s + k - 1$ and $D(s) = s^2 + 2s + (k-1)(k-4)$. Then

$$
T(s) = \frac{N}{N + D} = \frac{s + (k-1)}{s^2 + 3s + (k-1) + (k-1)(k-4)} = \frac{s + (k-1)}{s^2 + 3s + (k-1)(k-3)}.
$$

**Generic case, $k \neq 1$.** The numerator at $s=0$ is $k-1 \neq 0$.

- If $k \neq 3$, the denominator at $s=0$ is $(k-1)(k-3) \neq 0$. Then
$$
T(0) = \frac{k-1}{(k-1)(k-3)} = \frac{1}{k-3}.
$$
This is finite, and it is positive exactly when $k > 3$.
- If $k = 3$, then $T(s) = \dfrac{s+2}{s(s+3)}$. The numerator does not vanish at $s=0$, so $|T(s)| \to \infty$ as $s \to 0$. The DC gain is not finite, so $k = 3$ is **excluded**.

**Edge case, $k = 1$.** Numerator and denominator both vanish at $s = 0$:

$$
T(s) = \frac{s}{s^2 + 3s} = \frac{1}{s+3}.
$$

After cancellation, $\lim_{s\to 0} T(s) = 1/3$, which is finite and positive. So $k = 1$ is **included**. This holds even though $1 < 3$ and the generic formula $1/(k-3)$ would give $-1/2$; that formula is invalid at $k=1$.

The case $k = 4$ needs no special treatment. There $P$ has a pole at the origin, and the generic formula gives $T(0) = 1 > 0$ (directly, $T = (s+3)/(s^2+3s+3)$).

Final result:

$$
\{\,k \in \mathbb{R} : \text{DC gain finite and } > 0\,\} = \{1\} \cup (3, \infty).
$$

The point $k=1$ is included as an isolated point, and $k = 3$ is excluded.

**Topic:**
Closed-loop DC gain sign and finiteness

### R4-050

**Question:**
A linear time-invariant system has the transfer function

$$
G(s) = \frac{4s^2 - 3s + 10}{2s^3 + 6s^2 + 9s + 5}.
$$

The system starts with all initial conditions zero for $t < 0$. A unit step input $u(t) = 1$ for $t \geq 0$ (and $u(t) = 0$ for $t < 0$) is applied, and $y(t)$ is the resulting output.

(a) State the relative degree of $G(s)$. Relative degree means the degree of the denominator minus the degree of the numerator.

(b) Find the exact value of
$$
\ddot y(0^+) := \lim_{t \to 0,\; t > 0} \frac{d^2 y}{dt^2}(t).
$$

This is the right-hand limit of the second derivative for $t > 0$. It is **not** the coefficient of any impulse that $\ddot y$ may contain at $t = 0$. It is also **not** $\dot y(0^+)$ and **not** the steady-state value of $y$.

Give the relative degree as an integer and $\ddot y(0^+)$ as an exact rational number.

**Correct Answer:**
**(a) Relative degree.** The denominator has degree 3 and the numerator has degree 2, so the relative degree is $3 - 2 = 1$.

**(b) Value of $\ddot y(0^+)$.**

First make the denominator monic by dividing the numerator and denominator by 2:
$$
G(s) = \frac{2s^2 - \tfrac{3}{2}s + 5}{s^3 + 3s^2 + \tfrac{9}{2}s + \tfrac{5}{2}}.
$$
The coefficients we need are $b_1 = 2$, $b_2 = -\tfrac{3}{2}$ and $a_1 = 3$.

Let $h(t)$ be the impulse response. For $t > 0$ the step response satisfies $\dot y(t) = h(t)$ and $\ddot y(t) = \dot h(t)$. The relative degree is 1, so $y$ is continuous at 0 with $y(0^+) = 0$. However, $\dot y$ jumps at $t = 0$, which means $\ddot y$ contains an impulse there. That impulse is excluded by the definition of $\ddot y(0^+)$.

**Initial value theorem.** With $Y(s) = G(s)/s$:

- $y(0^+) = \lim_{s\to\infty} sY(s) = \lim_{s\to\infty} G(s) = 0$.
- $\dot y(0^+) = \lim_{s\to\infty} s\,[sY(s) - y(0^+)] = \lim_{s\to\infty} sG(s) = b_1 = 2$.
- $\ddot y(0^+) = \lim_{s\to\infty} s\,[s^2Y(s) - s\,y(0^+) - \dot y(0^+)] = \lim_{s\to\infty} \left[s^2 G(s) - 2s\right]$.

Expand $G$ in powers of $1/s$:
$$
G(s) = \frac{b_1}{s} + \frac{b_2 - a_1 b_1}{s^2} + O(s^{-3}).
$$
Then
$$
s^2G(s) - 2s = (b_2 - a_1 b_1) + O(1/s) \;\to\; b_2 - a_1 b_1 = -\tfrac{3}{2} - 3\cdot 2 = -\tfrac{15}{2}.
$$

This value is the second Markov parameter $CAB$ of any state-space realization, as expected because $\ddot y = \dot h$ for $t > 0$.

Values that are easy to confuse with the answer:

- $\dot y(0^+) = 2$.
- The ratio of leading coefficients is also 2. That ratio would be $\ddot y(0^+)$ only if the relative degree were 2.
- The steady-state value is $G(0) = 10/5 = 2$.
- The impulse in $\ddot y$ at $t = 0$ has weight 2.

**Final result:** the relative degree is $1$, and $\ddot y(0^+) = -\dfrac{15}{2} = -7.5$.

**Topic:**
Relative degree and step-response initial curvature

### R4-052

**Question:**
Consider the characteristic polynomial

$$
p(s) = s^6 - s^5 + 8s^4 - 5s^3 + 19s^2 - 4s + 12.
$$

(a) Build the Routh array for $p(s)$. Show that an entire row becomes zero, and give the auxiliary polynomial that you use to continue the array.

(b) Find all roots of $p(s)$ that lie on the imaginary axis. Give them as an exact set of complex numbers. There may be more than one pair, so list every one.

(c) State how many roots of $p(s)$ lie in the open right half-plane, how many lie in the open left half-plane, and how many lie on the imaginary axis. Count multiplicity; the three counts must add to 6.

**Correct Answer:**
**Routh array.** The first two rows come from the coefficients:

- $s^6$: $1,\ 8,\ 19,\ 12$
- $s^5$: $-1,\ -5,\ -4$

$s^4$ row:
- $\frac{(-1)(8)-(1)(-5)}{-1} = 3$
- $\frac{(-1)(19)-(1)(-4)}{-1} = 15$
- $12$

So the $s^4$ row is $3,\ 15,\ 12$.

$s^3$ row:
- $\frac{3(-5)-(-1)(15)}{3} = 0$
- $\frac{3(-4)-(-1)(12)}{3} = 0$

The entire $s^3$ row is zero.

**Auxiliary polynomial.** It comes from the $s^4$ row:

$$
A(s) = 3s^4 + 15s^2 + 12 = 3(s^4 + 5s^2 + 4).
$$

Its derivative is $A'(s) = 12s^3 + 30s$. Replace the zero row with $12,\ 30$ and continue:

- $s^3$: $12,\ 30$
- $s^2$: $\frac{12\cdot 15 - 3\cdot 30}{12} = 7.5$, and $12$
- $s^1$: $\frac{7.5\cdot 30 - 12\cdot 12}{7.5} = 10.8$
- $s^0$: $12$

The first column is $1, -1, 3, 12, 7.5, 10.8, 12$.

**Imaginary-axis roots.** $A(s)$ divides $p(s)$, and its roots are symmetric about the origin. Write $u = s^2$. Then $u^2 + 5u + 4 = (u+1)(u+4) = 0$, so $s^2 = -1$ or $s^2 = -4$. All four roots of $A$ are purely imaginary and distinct: $\pm j$ and $\pm 2j$.

**Half-plane counts.**
- Above the zero row, the first column ($1 \to -1 \to 3$) has 2 sign changes. These are the roots of the quotient $p(s)/A(s)$, so 2 roots lie in the right half-plane.
- From the $s^4$ row downward, the first column has no sign changes. So $A(s)$ has no right-half-plane roots. By its symmetry it has no left-half-plane roots either, and all 4 of its roots are on the $j\omega$ axis.
- As a check, $p(s) = (s^2 - s + 3)(s^4 + 5s^2 + 4)$. The quadratic factor has roots $\tfrac12 \pm j\tfrac{\sqrt{11}}{2}$, which are in the right half-plane.

Final result:
- (a) The $s^3$ row is entirely zero. The auxiliary polynomial is $A(s) = 3s^4 + 15s^2 + 12$, or equivalently $s^4 + 5s^2 + 4$.
- (b) The imaginary-axis roots are $\{\,j,\ -j,\ 2j,\ -2j\,\}$.
- (c) There are 2 roots in the open right half-plane, 0 in the open left half-plane, and 4 on the imaginary axis.

**Topic:**
Routh array zero row, auxiliary polynomial

### R4-053

**Question:**
A plant with transfer function

$$
P(s) = \frac{s+2}{s^2(s+a)}
$$

is placed in a unity negative-feedback loop with a proportional controller $C(s) = K$. The loop gain is $L(s) = K P(s)$, and the closed-loop transfer function is $\dfrac{L(s)}{1+L(s)}$. Both $K$ and $a$ are real parameters and may be positive, negative or zero.

The closed-loop characteristic polynomial is

$$
p(s) = s^3 + a s^2 + K s + 2K.
$$

Call the closed loop **asymptotically stable** if every root of $p(s)$ has strictly negative real part. Under this definition, a root on the imaginary axis, including $s=0$, makes the closed loop not asymptotically stable.

Determine the set of all real pairs $(K, a)$ for which the closed loop is asymptotically stable. Give your answer as a set described by exact inequalities in $K$ and $a$. Make clear whether each inequality is strict ($<$, $>$) or non-strict ($\leq$, $\geq$). Your treatment of the boundary points must be exactly correct.

**Correct Answer:**
**Routh–Hurwitz for a monic cubic.** Take $p(s) = s^3 + a_2 s^2 + a_1 s + a_0$. All of its roots lie in the open left half-plane if and only if

$$
a_2 > 0,\quad a_1 > 0,\quad a_0 > 0,\quad a_2 a_1 > a_0.
$$

The Routh array confirms this:

| row | first entry | second entry |
|---|---|---|
| $s^3$ | $1$ | $a_1$ |
| $s^2$ | $a_2$ | $a_0$ |
| $s^1$ | $(a_2 a_1 - a_0)/a_2$ | |
| $s^0$ | $a_0$ | |

**Apply it with $a_2 = a$, $a_1 = K$, $a_0 = 2K$.**

- $a > 0$
- $K > 0$
- $2K > 0$, which means $K > 0$
- $aK > 2K$. Since $K > 0$, this is equivalent to $a > 2$.

The condition $a > 2$ already implies $a > 0$. The conditions therefore reduce to $K > 0$ and $a > 2$.

**Boundary checks.** These confirm that both inequalities are strict.

- **Line $a = 2$:** here $p(s) = s^3 + 2s^2 + Ks + 2K = (s+2)(s^2+K)$.
  - For $K > 0$ the roots are $-2$ and $\pm j\sqrt{K}$. Imaginary-axis roots mean the loop is not asymptotically stable.
  - For $K \leq 0$ there is a root at $s = \pm\sqrt{-K} \geq 0$. Again not asymptotically stable.
- **Line $K = 0$:** here $p(s) = s^2(s+a)$, which has a double root at $s = 0$. Not asymptotically stable for any $a$.
- **Corner $(K, a) = (0, 2)$:** this lies on both lines above and is excluded.

Final result:

$$
\{(K,a) \in \mathbb{R}^2 : K > 0 \text{ and } a > 2\}
$$

Both inequalities are strict, so no boundary point belongs to the set.

**Topic:**
Stability region of a two-parameter cubic

### R4-054

**Question:**
Consider the unity negative-feedback loop below. All signals are scalar.

- Plant: $P(s) = \dfrac{1}{(s-1)(s+2)}$
- Controller: $C(s) = \dfrac{K\,(s-1)}{s\,(s+3)}$, where $K$ is a real gain with $K > 0$.
- Interconnection: the error is $e = r - y$. The controller output is $u = C(s)\,e$. A load disturbance $d$ is added at the plant input, so the plant input is $v = u + d$. The plant output is $y = P(s)\,v$.

Definitions used in this question:

- A proper rational transfer function is BIBO stable if, after all common numerator/denominator factors have been cancelled, every pole lies in the open left half-plane $\{\mathrm{Re}\,s < 0\}$.
- The loop is internally stable if all four closed-loop transfer functions from the inputs $\{r, d\}$ to the outputs $\{y, u\}$ are BIBO stable. These are $G_{yr}$, $G_{ur}$, $G_{yd}$ and $G_{ud}$.

Note that BIBO stability of the single map $G_{yr}$ (reference to output) is a different property from internal stability.

(a) Find the set of all $K > 0$ for which $G_{yr}$ is BIBO stable. Give it as an exact interval.

(b) Decide whether there is any $K > 0$ for which the loop is internally stable. Answer yes or no.

(c) Assume $K$ lies in the set from (a). List all of the four maps $G_{yr}, G_{ur}, G_{yd}, G_{ud}$ that are not BIBO stable. For each map you list, give its transfer function in fully cancelled form as an exact expression in $s$ and $K$, and give all of its poles in the closed right half-plane.

**Correct Answer:**
**Loop transfer function.** The controller zero at $s=1$ cancels the unstable plant pole:
$L = PC = \dfrac{K(s-1)}{(s-1)(s+2)\,s\,(s+3)} = \dfrac{K}{s(s+2)(s+3)}$.

Define the cubic $\Delta(s) = s(s+2)(s+3) + K = s^3 + 5s^2 + 6s + K$.

**(a)** The reference-to-output map is
$G_{yr} = \dfrac{L}{1+L} = \dfrac{K}{s^3+5s^2+6s+K}$.
This is already fully cancelled because the numerator is a constant.

Apply the Routh array to $s^3+5s^2+6s+K$:

| Row | First column |
|---|---|
| $s^3$ | $1$ (row: $1,\ 6$) |
| $s^2$ | $5$ (row: $5,\ K$) |
| $s^1$ | $(30-K)/5$ |
| $s^0$ | $K$ |

All roots lie in the open left half-plane if and only if $0 < K < 30$. At $K = 30$ the polynomial has roots $\pm j\sqrt{6}$, so $G_{yr}$ is not BIBO stable there.

Set: $\{K : 0 < K < 30\}$, i.e. $K \in (0, 30)$.

**(b)** Compute the remaining maps. Here $u = C(r - y)$ and $y = P(u + d)$, with $1 + L = \Delta / [s(s+2)(s+3)]$.

- $G_{ur} = \dfrac{C}{1+L} = \dfrac{K(s-1)(s+2)}{\Delta(s)}$
- $G_{ud} = -\dfrac{PC}{1+L} = -\dfrac{K}{\Delta(s)}$
- $G_{yd} = \dfrac{P}{1+L} = \dfrac{1}{(s-1)(s+2)}\cdot\dfrac{s(s+2)(s+3)}{\Delta(s)} = \dfrac{s(s+3)}{(s-1)(s^3+5s^2+6s+K)}$

In $G_{yd}$ the pole at $s=1$ is not cancelled. The numerator $s(s+3)$ equals $4 \neq 0$ at $s=1$. The cubic equals $12 + K \neq 0$ at $s=1$ for every $K > 0$. So $G_{yd}$ is unstable for every $K > 0$.

Answer: no. There is no $K > 0$ that makes the loop internally stable.

**(c)** For $0 < K < 30$, the maps $G_{yr}$, $G_{ur}$ and $G_{ud}$ all have denominator $\Delta(s)$, which is Hurwitz, so they are BIBO stable. The only unstable map is the load-disturbance-to-output map:

$G_{yd}(s) = \dfrac{s(s+3)}{(s-1)(s^3+5s^2+6s+K)}$,

whose only closed right half-plane pole is $s = 1$.

Final result:
- (a) $G_{yr}$ is BIBO stable exactly for $0 < K < 30$.
- (b) No. The loop is not internally stable for any $K > 0$.
- (c) The only non-BIBO-stable map is $G_{yd} = \dfrac{s(s+3)}{(s-1)(s^3+5s^2+6s+K)}$, with unstable pole $\{1\}$.

**Topic:**
BIBO versus internal stability with cancellation

### R4-055

**Question:**
A plant and controller together give the loop transfer function

$$
L(s) = \frac{3(s+5)}{s(s+1)(s^2+2s+8)}
$$

The loop is closed with unity negative feedback, so the closed-loop poles are the roots of $1 + L(s) = 0$.

Use the substitution $s = z - 1$ and the Routh–Hurwitz test on the resulting polynomial in $z$. Find how many closed-loop poles, counted with multiplicity, have real part strictly greater than $-1$, that is $\mathrm{Re}(s) > -1$.

Give your answer as a single integer. Show the Routh array. Account for every one of the four closed-loop poles: those with $\mathrm{Re}(s) > -1$, those with $\mathrm{Re}(s) = -1$, and those with $\mathrm{Re}(s) < -1$.

**Correct Answer:**
**Characteristic polynomial.**

$s(s+1)(s^2+2s+8) = s^4 + 3s^3 + 10s^2 + 8s$.

Adding $3(s+5) = 3s + 15$ gives

$$
p(s) = s^4 + 3s^3 + 10s^2 + 11s + 15
$$

**Shift.** Put $s = z - 1$. The line $\mathrm{Re}(s) = -1$ maps to the imaginary axis of the $z$-plane.

- $(z-1)^4 = z^4 - 4z^3 + 6z^2 - 4z + 1$
- $3(z-1)^3 = 3z^3 - 9z^2 + 9z - 3$
- $10(z-1)^2 = 10z^2 - 20z + 10$
- $11(z-1) = 11z - 11$
- constant term $15$

Summing:

$$
q(z) = z^4 - z^3 + 7z^2 - 4z + 12
$$

**Routh array for $q(z)$.**

```
z^4 :  1    7   12
z^3 : -1   -4
z^2 :  3   12        [(-1)(7) - (1)(-4)]/(-1) = 3,  [(-1)(12) - 0]/(-1) = 12
z^1 :  0             [3(-4) - (-1)(12)]/3 = 0   -> entire row is zero
```

The $z^1$ row is entirely zero. The auxiliary polynomial comes from the $z^2$ row: $A(z) = 3z^2 + 12$.

Its roots are $z = \pm 2j$. These lie on the $z$ imaginary axis, so they correspond to $s = -1 \pm 2j$, which have $\mathrm{Re}(s) = -1$ exactly.

Replace the zero row with the coefficients of $A'(z) = 6z$:

```
z^1 :  6
z^0 : 12
```

The first column is $1, -1, 3, 6, 12$. Its signs are $+, -, +, +, +$, giving 2 sign changes.

**Bookkeeping.** The roots of $q$ split into three groups:

- **Open right half $z$-plane:** 2 roots, from the sign changes. These have $\mathrm{Re}(s) > -1$.
- **Imaginary axis of $z$:** 2 roots, $z = \pm 2j$ from $A(z)$. These have $\mathrm{Re}(s) = -1$ and are excluded.
- **Open left half $z$-plane:** $4 - 2 - 2 = 0$ roots. These would have $\mathrm{Re}(s) < -1$.

**Consistency check.** $q(z) = (z^2+4)(z^2 - z + 3)$. Equivalently, $p(s) = (s^2+2s+5)(s^2+s+3)$. The poles are $s = -1 \pm 2j$ and $s = -\tfrac12 \pm j\tfrac{\sqrt{11}}{2}$.

**Final answer: 2** closed-loop poles have $\mathrm{Re}(s) > -1$.

**Topic:**
Shifted Routh test, relative stability count

### R4-056

**Question:**
A plant with transfer function

$$
P(s) = \frac{s+1}{s^4 + 5s^3 + 10s^2 + 4s - 6}
$$

is controlled by a proportional controller $C(s) = K$, where $K$ is a real gain, in a standard unity negative-feedback loop. The closed-loop characteristic polynomial is the numerator of $1 + K P(s)$ after clearing denominators. A polynomial is Hurwitz if all of its roots have strictly negative real parts.

Consider only integer gains with $-20 \leq K \leq 40$. Find all such integers $K$ for which the closed-loop characteristic polynomial is Hurwitz. Give your answer as an explicit set of integers, for example as $\{m, m+1, \dots, n\}$.

**Correct Answer:**
**Characteristic polynomial.** The numerator of $1 + KP(s)$ is

$$
p(s) = s^4 + 5s^3 + 10s^2 + (K+4)s + (K-6).
$$

**Routh array.**

- $s^4$: $1,\ 10,\ K-6$
- $s^3$: $5,\ K+4$
- $s^2$: $b_1 = \dfrac{5\cdot 10 - (K+4)}{5} = \dfrac{46-K}{5}$, and $K-6$
- $s^1$: $c_1 = \dfrac{b_1(K+4) - 5(K-6)}{b_1} = \dfrac{(46-K)(K+4) - 25(K-6)}{46-K} = \dfrac{-K^2 + 17K + 334}{46-K}$
- $s^0$: $K-6$

**Conditions.** The polynomial is Hurwitz if and only if every entry in the first column is strictly positive.

1. $b_1 > 0$ requires $K < 46$.
2. $c_1 > 0$ requires $-K^2 + 17K + 334 > 0$, given that $46 - K > 0$. This is equivalent to $K^2 - 17K - 334 < 0$. The roots of $K^2 - 17K - 334 = 0$ are $K = \frac{17 \pm \sqrt{1625}}{2}$, which are approximately $-11.656$ and $28.656$. So this condition holds for $-11.656 < K < 28.656$.
3. The $s^0$ entry requires $K - 6 > 0$, so $K > 6$. At $K = 6$ there is a closed-loop root at $s = 0$, so $K = 6$ is excluded. This condition also makes all coefficients positive, since $K + 4 > 0$.

Intersecting the three conditions gives $6 < K < \frac{17 + \sqrt{1625}}{2} \approx 28.656$. Neither boundary is an integer.

**Spot checks.**

- At $K = 28$: $28^2 - 17\cdot 28 - 334 = -26 < 0$, so the polynomial is stable.
- At $K = 29$: $29^2 - 17\cdot 29 - 334 = 14 > 0$, so it is unstable.

**Final result.** The integers are

$$
K \in \{7, 8, 9, \dots, 28\},
$$

which is 22 integers in total.

**Topic:**
Routh–Hurwitz integer gain range, fourth order

### R4-057

**Question:**
A unity negative-feedback loop has plant $P(s) = \dfrac{2}{s+4}$, a proportional controller $C(s) = k$ (a real constant), and a pure time delay of $\tau \geq 0$ seconds in the loop. The loop transfer function is $L(s) = \dfrac{2k\,e^{-s\tau}}{s+4}$, so the closed-loop characteristic equation is
$$
s + 4 + 2k\,e^{-s\tau} = 0 .
$$
Call the closed loop asymptotically stable for a given $\tau$ if every root of this characteristic equation satisfies $\operatorname{Re}(s) < 0$. A root with $\operatorname{Re}(s) = 0$ therefore does not count as stable.

For each of the three gains $k = -2$, $k = 2$ and $k = 5$, find the set of all delays $\tau \geq 0$ for which the closed loop is asymptotically stable. Give each answer as an exact set, stating clearly whether each endpoint is included, and using $\emptyset$ if no delay works. For any finite endpoint, give an exact closed-form expression and also its decimal value to 4 significant figures.

**Correct Answer:**
Write the characteristic equation as $s + 4 + c\,e^{-s\tau} = 0$ with $c = 2k$.

**Imaginary-axis roots.** Roots can only move between the half-planes by crossing the imaginary axis. At $\tau = 0$ the single root is $s = -4 - c$. Substitute $s = j\omega$ with $\omega \geq 0$. Taking magnitudes gives $|j\omega + 4| = |c|$, so $\omega^2 + 16 = c^2$.

**$k = -2$ ($c = -4$).** The equation becomes $s + 4 - 4e^{-s\tau} = 0$. The point $s = 0$ satisfies it for every $\tau \geq 0$, because $4 - 4 = 0$. So for every delay there is a root with $\operatorname{Re}(s) = 0$, and this includes $\tau = 0$, where the only root is $s = 0$. The loop is never asymptotically stable.
Set: $\emptyset$.

**$k = 2$ ($c = 4$).** At $\tau = 0$ the root is $s = -8$, which is stable. An imaginary-axis root needs $\omega^2 + 16 = 16$, so $\omega = 0$. At $s = 0$, however, the equation gives $4 + 4 = 8 \neq 0$. No root ever reaches the imaginary axis. Since $|L(j\omega)| < 1$ for every $\omega > 0$, there is no gain-crossover frequency, and the loop stays stable for every delay.
Set: $[0, \infty)$.

**$k = 5$ ($c = 10$).** At $\tau = 0$ the root is $s = -14$, which is stable.

- *Crossover frequency.* $\omega_c^2 = 100 - 16 = 84$, so $\omega_c = 2\sqrt{21} \approx 9.165$ rad/s. The point $s = 0$ is not a root, because $4 + 10 \neq 0$.
- *Phase condition.* $\arg L(j\omega_c) = -\arctan(\omega_c/4) - \omega_c\tau = -\pi \pmod{2\pi}$. Note that $\omega_c/4 = \sqrt{21}/2$.
- *Critical delays.* The crossing delays are $\tau_n = \tau^* + 2\pi n/\omega_c$ for $n = 0, 1, 2, \ldots$, where
$$
\tau^* = \frac{\pi - \arctan(\sqrt{21}/2)}{2\sqrt{21}} \approx 0.2163\ \text{s}.
$$
- *Direction of crossing.* At a crossing, $\operatorname{sign}\,\operatorname{Re}(ds/d\tau) = \operatorname{sign}\big(\tfrac{d}{d\omega}(|j\omega+4|^2 - c^2)\big) = \operatorname{sign}(2\omega) > 0$. So every crossing moves a pair of roots into the right half-plane, and no root ever returns. The loop is therefore stable exactly for $0 \leq \tau < \tau^*$ and unstable for all $\tau > \tau^*$.
- *The endpoint.* At $\tau = \tau^*$ there are roots at $\pm j\omega_c$. These have zero real part, so $\tau^*$ is excluded.

Set: $[0, \tau^*)$.

**Final result.**
- $k = -2$: $\emptyset$.
- $k = 2$: $[0, \infty)$.
- $k = 5$: $\left[0,\ \dfrac{\pi - \arctan(\sqrt{21}/2)}{2\sqrt{21}}\right) \approx [0,\ 0.2163)$ s. The left endpoint $0$ is included and the right endpoint is excluded.

**Topic:**
Delay margin with edge-case gains

### R4-058

**Question:**
A unity negative-feedback loop has loop transfer function

$$
L(s) = \frac{K\,(s+1)(3-s)}{s\,(s+2)(s+4)},
$$

where $K$ is a real gain that may be positive or negative. The closed-loop system is the transfer function $L(s)/(1+L(s))$. Its characteristic polynomial is the numerator of $1+L(s)$ after clearing denominators, with no pole–zero cancellations. The closed loop is called asymptotically stable when every root of this polynomial has strictly negative real part.

Use the Routh–Hurwitz criterion with the Hurwitz determinants, or an equivalent exact test, to find the set of all real $K$ for which the closed loop is asymptotically stable. Give the answer as an exact interval whose endpoints are written in closed form, using square roots if needed. Also give each finite endpoint as a decimal to 4 significant figures.

**Correct Answer:**
**Characteristic polynomial**

$$
s(s+2)(s+4) + K(s+1)(3-s) = s^3+6s^2+8s + K(-s^2+2s+3)
$$

$$
p(s) = s^3 + (6-K)s^2 + (8+2K)s + 3K.
$$

Write $p(s) = s^3 + a_2 s^2 + a_1 s + a_0$, so that $a_2 = 6-K$, $a_1 = 8+2K$ and $a_0 = 3K$.

**Hurwitz conditions for a monic cubic**

The cubic is Hurwitz if and only if $a_2>0$, $a_0>0$ and $\Delta_2 = a_2a_1 - a_0 > 0$. Together these also force $a_1>0$.

1. $a_0 = 3K > 0 \Rightarrow K > 0$.
2. $a_2 = 6-K > 0 \Rightarrow K < 6$.
3. Expand the second Hurwitz determinant:
$$
\Delta_2 = (6-K)(8+2K) - 3K = 48 + 12K - 8K - 2K^2 - 3K = -2K^2 + K + 48.
$$
The condition $\Delta_2 > 0$ is equivalent to $2K^2 - K - 48 < 0$. The roots of $2K^2-K-48$ are $K = \dfrac{1 \pm \sqrt{1+384}}{4} = \dfrac{1\pm\sqrt{385}}{4}$, which are approximately $-4.655$ and $5.155$. So the condition holds exactly when $\dfrac{1-\sqrt{385}}{4} < K < \dfrac{1+\sqrt{385}}{4}$.
4. $a_1 = 8+2K > 0$ holds automatically once $K>0$.

**Intersecting the conditions**

The conditions are $K>0$, $K<6$ and $K<(1+\sqrt{385})/4 \approx 5.155$. The binding upper bound is $(1+\sqrt{385})/4$.

**Boundary behaviour**

- At $K=0$ there is a closed-loop root at $s=0$.
- At $K=(1+\sqrt{385})/4$ we have $\Delta_2=0$, so there is a pair of roots on the imaginary axis.
- Both endpoints are therefore excluded.

**Final result**

$$
0 < K < \frac{1+\sqrt{385}}{4}, \qquad \text{i.e. } K \in \left(0,\ \tfrac{1+\sqrt{385}}{4}\right) \approx (0,\ 5.155).
$$

**Topic:**
Hurwitz test: exact stabilizing gain interval

### R4-059

**Question:**
A plant has the biproper transfer function

$$
G(s) = \frac{2s^3 + 3s^2 + s + 4}{s^3 + 2s^2 + 3s + 1}.
$$

It is connected in a unity-gain loop with no controller dynamics, so the plant input is $u$, the plant output is $y$, and $r$ is the reference. The loop was meant to use negative feedback ($u = r - y$). A wiring error reverses the sensor sign, so the summing junction actually computes

$$
u = r + y \quad \text{(positive feedback).}
$$

Assume the loop with this wiring error is well-posed. Treat each closed-loop pole with multiplicity, and define the open right half-plane (RHP) as $\{s : \operatorname{Re}(s) > 0\}$.

(a) Derive the closed-loop characteristic polynomial for the loop with the wiring error. Write it with the coefficients exactly as they come out of the loop equation $d(s) - n(s) = 0$, where $G = n/d$.

(b) Using the Routh–Hurwitz criterion, find the number of closed-loop poles in the open RHP. Also state whether any closed-loop poles lie on the imaginary axis.

Give the final answer to (b) as a single non-negative integer.

**Correct Answer:**
**Part (a): characteristic polynomial**

Write $G = n/d$ with $n(s) = 2s^3+3s^2+s+4$ and $d(s) = s^3+2s^2+3s+1$.

The loop has $u = r + y$ and $y = G u$. Substituting gives $y = G r + G y$, so $(1 - G)\,y = G\,r$.

The closed-loop poles are therefore the roots of

$$
d(s) - n(s) = (1-2)s^3 + (2-3)s^2 + (3-1)s + (1-4) = -s^3 - s^2 + 2s - 3.
$$

The leading coefficient is $-1 \neq 0$, so the loop is well-posed and has 3 closed-loop poles. It is negative because the plant's high-frequency gain is 2 and the feedback is positive, so $1 - 2 < 0$.

**Part (b): Routh–Hurwitz**

Multiplying the polynomial by $-1$ does not change its roots. This gives $p(s) = s^3 + s^2 - 2s + 3$. The array is the same up to sign if you work with the unflipped polynomial directly.

Routh array:

```
s^3 :  1    -2
s^2 :  1     3
s^1 :  (1*(-2) - 1*3)/1 = -5
s^0 :  3
```

The first column is $1, 1, -5, 3$. It has two sign changes, so there are 2 roots in the open RHP.

No first-column entry is zero and no row vanishes, so there are no poles on the imaginary axis.

Check: there is one real root near $s \approx -2.37$. The other two roots sum to about $+1.37$, so they form a complex pair with positive real part of about $0.68$.

For comparison, with the intended negative feedback the polynomial would be $d + n = 3s^3+5s^2+4s+5$. Its Routh first column is $3, 5, 1, 5$, which is stable. The sign convention is what decides the answer.

**Final answer:** 2 closed-loop poles in the open RHP, and none on the imaginary axis.

**Topic:**
Routh count after feedback sign flip

### R4-060

**Question:**
A plant and controller are connected in a unity negative-feedback loop. The loop transfer function is

$$
L(s) = K\,\frac{(s+1)(s+2)}{(s-2)(s-3)},
$$

where the gain $K$ is a real constant that may be **positive or negative**. The closed-loop poles are the roots of $(s-2)(s-3) + K(s+1)(s+2) = 0$. When this polynomial loses degree, the closed-loop poles are the roots of the remaining lower-degree polynomial. "Asymptotically stable" means every closed-loop pole has strictly negative real part.

(a) Find the complete set of all real $K$ for which the closed loop is asymptotically stable. Give it as an exact union of intervals.

(b) Find all real $K$ for which at least one closed-loop pole lies on the imaginary axis $s = j\omega$ with $\omega \geq 0$. For each such $K$, give the corresponding frequencies $\omega \geq 0$. Give exact values.

**Correct Answer:**
**Characteristic polynomial.** Expanding gives
$(s^2-5s+6) + K(s^2+3s+2) = (1+K)s^2 + (3K-5)s + (6+2K)$.

**(a) Stability.** A second-order polynomial (with $K \neq -1$) has both roots in the open left half-plane exactly when all three coefficients are nonzero and have the same sign.

- All coefficients positive requires $K > -1$, $K > 5/3$ and $K > -3$. Together these give $K > 5/3$.
- All coefficients negative requires $K < -1$, $K < 5/3$ and $K < -3$. Together these give $K < -3$.
- At $K = -1$ the polynomial drops to first order: $-8s + 4$. Its root is $s = 1/2$, which is unstable.

So the stable set is
$$
K \in (-\infty,\,-3) \;\cup\; (5/3,\,\infty).
$$

A quick answer that considers only $K>0$ finds $K>5/3$ and misses the stable interval at negative gain.

**(b) Imaginary-axis crossings.** Substitute $s = j\omega$:
- Real part: $6 + 2K - (1+K)\omega^2 = 0$
- Imaginary part: $(3K-5)\,\omega = 0$

The imaginary-part equation gives two cases.
- $\omega = 0$: the real-part equation gives $6 + 2K = 0$, so $K = -3$. The polynomial becomes $-2s^2 - 14s$, with roots $s = 0$ and $s = -7$.
- $K = 5/3$: the real-part equation gives $\omega^2 = (6 + 10/3)/(8/3) = 7/2$, so $\omega = \sqrt{14}/2 \approx 1.871$. The roots are $s = \pm j\sqrt{14}/2$.

At $K = -1$ a root passes through infinity, not through the imaginary axis, so it is not a crossing.

**Final result.**
(a) The closed loop is stable for $K \in (-\infty,-3) \cup (5/3,\infty)$.
(b) There are exactly two crossing gains. At $K = -3$ the crossing is at $\omega = 0$ (a real pole at $s=0$). At $K = 5/3$ the crossing is at $\omega = \sqrt{14}/2$ (poles at $s = \pm j\sqrt{14}/2$).

**Topic:**
Root locus stability range, both gain signs

### R4-061

**Question:**
A unity-feedback loop has plant $G(s) = \dfrac{s-2}{(s+1)(s+3)(s+4)}$ and a static controller of real gain $K$. The loop transfer function is $L(s) = K\,G(s)$ and the feedback is negative, so the closed-loop poles are the roots of $1 + K\,G(s) = 0$, that is, of

$$
(s+1)(s+3)(s+4) + K(s-2) = 0.
$$

Consider only **negative** gains, $K < 0$ (the complementary, or $0^\circ$, root locus). For this question, the real-axis part of the locus is the set of all real numbers $\sigma$ such that $\sigma$ is a closed-loop pole for at least one gain $K < 0$. $K=0$ itself is not a negative gain, and $K \to -\infty$ is not attained.

(a) Find the exact set of real $\sigma$ that lie on the real-axis part of the $K<0$ locus. Give it as a union of intervals, and state for every finite endpoint whether it is included (closed bracket) or excluded (open bracket).

(b) Find the set of all $K < 0$ for which the closed-loop system is asymptotically stable, meaning every closed-loop pole has strictly negative real part. Give it as an exact interval, and state whether each endpoint is included.

**Correct Answer:**
Let $D(s) = (s+1)(s+3)(s+4) = s^3 + 8s^2 + 19s + 12$ and $N(s) = s - 2$. The characteristic polynomial is $D(s) + K N(s)$.

**(a) Real-axis segments.**

A real $\sigma$ with $N(\sigma) \neq 0$ is a closed-loop pole for exactly one gain, $K = -D(\sigma)/N(\sigma)$. It belongs to the $K<0$ locus if and only if this gain is strictly negative, which means $D(\sigma)/N(\sigma) > 0$.

This is the same as the $0^\circ$-locus rule: a real point is on the locus when the number of real open-loop poles plus zeros to its right is even.

The critical points are the poles $-4, -3, -1$ and the zero $2$. The sign of $D/N$ on each interval is:

| Interval | $D$ | $N$ | $D/N$ |
|---|---|---|---|
| $\sigma > 2$ | $+$ | $+$ | $+$ |
| $-1 < \sigma < 2$ | $+$ | $-$ | $-$ |
| $-3 < \sigma < -1$ | $-$ | $-$ | $+$ |
| $-4 < \sigma < -3$ | $+$ | $-$ | $-$ |
| $\sigma < -4$ | $-$ | $-$ | $+$ |

Endpoints:
- At the poles $\sigma = -4, -3, -1$, we have $D(\sigma) = 0$, so the only gain placing a pole there is $K = 0$. That is not a negative gain, so these points are excluded.
- At the zero $\sigma = 2$, we have $N = 0$ and $D(2) = 90 \neq 0$, so no finite $K$ places a pole there. It is excluded.
- Every interior point gives a finite, strictly negative $K$, so it is included.

The real-axis part of the locus is $(-\infty,-4) \cup (-3,-1) \cup (2,\infty)$.

**(b) Stability range for $K<0$.**

The characteristic polynomial is $s^3 + 8s^2 + (19+K)s + (12-2K)$. For a cubic $s^3 + a_2 s^2 + a_1 s + a_0$, the Routh–Hurwitz conditions are $a_2 > 0$, $a_1 > 0$, $a_0 > 0$ and $a_2 a_1 > a_0$:
- $a_2 = 8 > 0$ always holds.
- $a_1 > 0$ requires $K > -19$.
- $a_0 > 0$ requires $K < 6$.
- $8(19+K) > 12 - 2K$ gives $152 + 8K > 12 - 2K$, so $10K > -140$ and $K > -14$.

Combined with $K<0$, the closed loop is stable for $-14 < K < 0$.

At $K = -14$ the polynomial is $s^3 + 8s^2 + 5s + 40 = (s^2+5)(s+8)$. This has poles at $\pm j\sqrt{5}$, which is not asymptotically stable, so $-14$ is excluded. $K = 0$ is excluded because $K<0$ is required.

Final result:

(a) $(-\infty,-4) \cup (-3,-1) \cup (2,\infty)$, with all finite endpoints excluded.

(b) $-14 < K < 0$, that is, $K \in (-14, 0)$, with both endpoints excluded.

**Topic:**
Complementary root locus: segments and stability

### R4-062

**Question:**
A unity negative-feedback loop has open-loop transfer function

$$
L(s) = \frac{K\,(s+3)}{s\,(s+1)\,(s^2+4s+13)},
$$

with gain $K \geq 0$. The closed-loop poles are the roots of $1 + L(s) = 0$. As $K$ increases from $0$, a root-locus branch leaves the open-loop pole at $s = -2 + 3j$.

The angle of departure is the angle of the direction in which this branch leaves the pole. Measure it counterclockwise from the positive real axis, in degrees, and express it in the interval $(-180^\circ, 180^\circ]$.

Give:
(a) the angle of departure as an exact expression of the form $\pm \arctan(q)$ in degrees, where $q$ is a positive rational number in lowest terms;
(b) its decimal value in degrees to 4 significant figures.

**Correct Answer:**
Open-loop poles: $0,\ -1,\ -2 \pm 3j$. Open-loop zero: $-3$. Let $p = -2 + 3j$.

For $K > 0$ with negative feedback, the angle condition is $\angle L(s) = 180^\circ \pmod{360^\circ}$. Near $p$ the departure angle $\theta_d$ therefore satisfies

$$
\theta_d = 180^\circ + \sum \angle(p - z_i) - \sum_{p_j \neq p} \angle(p - p_j).
$$

Angles of the vectors to $p$:

- From the zero $-3$: $p + 3 = 1 + 3j$, so the angle is $\arctan 3$.
- From the pole $0$: $p = -2 + 3j$, so the angle is $180^\circ - \arctan(3/2)$.
- From the pole $-1$: $p + 1 = -1 + 3j$, so the angle is $180^\circ - \arctan 3$.
- From the pole $-2 - 3j$: $6j$, so the angle is $90^\circ$.

Substituting:

$$
\theta_d = 180^\circ + \arctan 3 - \left(180^\circ - \arctan\tfrac{3}{2}\right) - \left(180^\circ - \arctan 3\right) - 90^\circ = -270^\circ + 2\arctan 3 + \arctan\tfrac{3}{2}.
$$

Simplify step by step:

1. Since $\tan(2\arctan 3) = \frac{6}{1-9} = -\frac{3}{4}$ and $2\arctan 3$ lies in $(90^\circ, 180^\circ)$, we have $2\arctan 3 = 180^\circ - \arctan\frac{3}{4}$.
2. So $\theta_d = -90^\circ + \arctan\frac{3}{2} - \arctan\frac{3}{4}$.
3. Using the arctan difference formula: $\arctan\frac{3}{2} - \arctan\frac{3}{4} = \arctan\dfrac{\frac{3}{2} - \frac{3}{4}}{1 + \frac{9}{8}} = \arctan\frac{6}{17}$.
4. Hence $\theta_d = -90^\circ + \arctan\frac{6}{17} = -\left(90^\circ - \arctan\frac{6}{17}\right) = -\arctan\frac{17}{6}$.

This value lies in $(-180^\circ, 180^\circ]$. Numerically, $\arctan(17/6) = 70.5599^\circ$.

Final result:
(a) $\theta_d = -\arctan(17/6)$ degrees.
(b) $\theta_d \approx -70.56^\circ$.

**Topic:**
Root locus departure angle, complex pole

### R4-064

**Question:**
A unity negative-feedback loop has plant and controller

$$
P(s)=\frac{1}{s^{2}(s+p)},\qquad C(s)=7s+3,
$$

where the plant pole location $p$ is a real parameter. The controller gain is fixed. The closed-loop poles are the roots of $1+C(s)P(s)=0$, after clearing denominators to get a polynomial.

Treat $p$ as the root-locus parameter, ranging over all real numbers, both positive and negative. Find **all** real values of $p$ for which the closed-loop characteristic polynomial has a repeated root, meaning a closed-loop pole of multiplicity at least 2. For each such $p$, also state the repeated pole location.

Give the values of $p$ as exact rational numbers, presented as a set.

**Correct Answer:**
**Characteristic polynomial.** Clearing denominators in $1+C(s)P(s)=0$ gives

$$
\chi(s,p)=s^{2}(s+p)+7s+3=s^{3}+p\,s^{2}+7s+3 .
$$

This is affine in $p$: $\chi = A(s)+p\,B(s)$ with $A(s)=s^{3}+7s+3$ and $B(s)=s^{2}$. Equivalently, the root locus in $p$ is that of $1+p\,\dfrac{s^{2}}{s^{3}+7s+3}=0$.

**Repeated-root condition.** A repeated root $s=r$ requires $\chi(r,p)=0$ and $\partial\chi/\partial s(r,p)=0$.

Since $B(r)=r^{2}$, the case $r=0$ would require $A(0)=3=0$, which is impossible. So $r\neq 0$, and the first condition gives

$$
p=-\frac{A(r)}{B(r)}=-\frac{r^{3}+7r+3}{r^{2}} .
$$

The double-root (breakaway/break-in) points are where $dp/ds=0$, that is, where $A'B-AB'=0$:

$$
(3s^{2}+7)s^{2}-(s^{3}+7s+3)(2s)=s^{4}-7s^{2}-6s=s\,(s^{3}-7s-6)=0 .
$$

We discard $s=0$, since there $B=0$ and no finite $p$ works. The remaining equation factors as

$$
s^{3}-7s-6=(s+1)(s+2)(s-3)=0 .
$$

A repeated root of a real cubic must be real, because a complex double root would force its conjugate to be a double root too, giving degree 4. So these three candidates are all of them.

Corresponding values of $p$:

| $r$ | $p=-(r^3+7r+3)/r^2$ | factorization of $\chi$ |
|---|---|---|
| $-1$ | $5$ | $(s+1)^2(s+3)$ |
| $-2$ | $19/4$ | $(s+2)^2(s+3/4)$ |
| $3$ | $-17/3$ | $(s-3)^2(s+1/3)$ |

Each factorization can be checked by expansion. For example, $(s+2)^2(s+\tfrac34)=s^3+\tfrac{19}{4}s^2+7s+3$.

**Cross-check with the discriminant.** The discriminant of $\chi$ in $s$ is

$$
-12p^{3}+49p^{2}+378p-1615=-(p-5)(4p-19)(3p+17).
$$

It has exactly these three real roots, all simple.

**Final result:** $p\in\{\,5,\ \tfrac{19}{4},\ -\tfrac{17}{3}\,\}$. The repeated closed-loop pole is at $s=-1$, $s=-2$ and $s=3$ respectively.

**Topic:**
Root locus in pole parameter

### R4-065

**Question:**
Consider a unity negative-feedback loop with loop transfer function

$$
L(s) = K\,\frac{s+1}{s^2\,(s+10)},
$$

so the closed-loop characteristic equation is $s^2(s+10) + K(s+1) = 0$. The gain $K$ ranges over $K \geq 0$. Here $K = 0$ is included, so the root-locus branches start at the open-loop poles.

**Definition.** A *real-axis breakaway point* is any point $s = \sigma$ on the real axis that satisfies both of the following:

- For some $K \geq 0$, $\sigma$ is a repeated (multiplicity $\geq 2$) root of the closed-loop characteristic equation.
- Two or more locus branches meet there.

This definition covers break-in points as well as breakaway points. It also covers points where this happens at $K = 0$.

Determine all real-axis breakaway points of this root locus.

1. State how many distinct points there are.
2. For each point, give the exact location $\sigma$ and the exact gain $K \geq 0$ at which the repeated root occurs there.
3. Give your answer as a set of exact pairs $(\sigma, K)$.

**Correct Answer:**
**Gain along the real axis.** On the real axis the locus satisfies

$$
K(\sigma) = -\frac{\sigma^2(\sigma+10)}{\sigma+1}.
$$

**Real-axis segments.** A real point lies on the locus for $K > 0$ when the number of poles plus zeros to its right is odd. The poles are $0, 0, -10$ and the zero is $-1$.

- On $(-1, 0)$ there are 2 poles to the right, so it is not on the locus.
- On $(-10, -1)$ there are 3, so it is on the locus.
- On $(-\infty, -10)$ there are 4, so it is not on the locus.

The double pole at $s = 0$ is a repeated root at $K = 0$.

**Candidate points.** Set $dK/d\sigma = 0$, which is equivalent to $N'D - ND' = 0$ with $N = s+1$ and $D = s^3 + 10s^2$:

$$
(s^3 + 10s^2) - (s+1)(3s^2 + 20s) = -2s^3 - 13s^2 - 20s = -s\,(2s^2 + 13s + 20) = 0.
$$

This gives three candidates:

- $s = 0$.
- $s = \dfrac{-13 \pm \sqrt{169 - 160}}{4}$, which is $s = -\tfrac{5}{2}$ or $s = -4$.

**Checking each candidate.** All three are valid, for separate reasons:

- **$s = 0$:** this is the double open-loop pole, so $K = 0$. Two branches leave it into the complex plane, at angles $\pm 90^\circ$. It counts by the definition, since it is a repeated root at $K = 0$ where two branches meet.
- **$s = -\tfrac{5}{2}$:** this lies in $(-10, -1)$, so it is on the locus. The gain is
$$
K = -\frac{(25/4)(15/2)}{-3/2} = \frac{125}{4}.
$$
  It is a local minimum of $K(\sigma)$ on the segment. The complex pair from the origin breaks in here.
- **$s = -4$:** this lies in $(-10, -1)$, so it is on the locus. The gain is
$$
K = -\frac{16 \cdot 6}{-3} = 32.
$$
  It is a local maximum of $K(\sigma)$ on the segment. One branch from the break-in point and the branch from $-10$ meet here and break away again. They then follow the $\pm 90^\circ$ asymptotes centred at $-4.5$.

**Consistency check.** The closed-loop polynomial is $s^3 + 10s^2 + Ks + K$. Its discriminant is $-K(4K - 125)(K - 32)$, which vanishes exactly at $K = 0$, $K = \tfrac{125}{4}$ and $K = 32$.

**Final result.** There are 3 distinct real-axis breakaway points:

$$
\{(\sigma, K)\} = \left\{(0,\ 0),\ \left(-\tfrac{5}{2},\ \tfrac{125}{4}\right),\ (-4,\ 32)\right\}.
$$

**Topic:**
Root-locus breakaway and break-in points

### R4-066

**Question:**
Consider the continuous-time, single-output system $\dot x = A x$, $y = C x$, with state $x \in \mathbb{R}^3$ and

$$
A = \begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ -6 & -11 & -6 \end{pmatrix}, \qquad C = \begin{pmatrix} k & 4 & 1 \end{pmatrix},
$$

where $k$ is a real parameter. The pair $(A, C)$ is called observable if the observability matrix

$$
W_o = \begin{pmatrix} C \\ CA \\ CA^2 \end{pmatrix}
$$

has rank 3.

Find **all** real values of $k$ for which $(A, C)$ is **not** observable. Give your answer as an exact set of numbers.

**Correct Answer:**
**Eigenvalues and eigenvectors of $A$.** $A$ is in companion form, so its characteristic polynomial is $\lambda^3 + 6\lambda^2 + 11\lambda + 6 = (\lambda+1)(\lambda+2)(\lambda+3)$. The eigenvalues are $-1, -2, -3$. They are distinct, so each eigenspace is one-dimensional.

For this companion structure, the first two rows of $Av = \lambda v$ give $v_2 = \lambda v_1$ and $v_3 = \lambda v_2$. So the eigenvector for $\lambda$ is $v_\lambda = (1, \lambda, \lambda^2)^T$.

**PBH (eigenvector) test.** $(A, C)$ is unobservable if and only if $C v_\lambda = 0$ for some eigenvector $v_\lambda$. Here

$$
C v_\lambda = k + 4\lambda + \lambda^2 =: n(\lambda).
$$

Check each eigenvalue:
- $\lambda = -1$: $n = k + 1 - 4 = k - 3$, which is zero for $k = 3$.
- $\lambda = -2$: $n = k + 4 - 8 = k - 4$, which is zero for $k = 4$.
- $\lambda = -3$: $n = k + 9 - 12 = k - 3$, which is zero for $k = 3$.

For $k = 3$, the modes at $-1$ and $-3$ are both unobservable. For $k = 4$, the mode at $-2$ is unobservable.

**Cross-check with the determinant.** Compute the rows of $W_o$:
- $C = (k,\ 4,\ 1)$
- $CA = (-6,\ k-11,\ -2)$
- $CA^2 = (12,\ 16,\ k+1)$

Then

$$
\det W_o = k\big[(k-11)(k+1) + 32\big] - 4\big[-6(k+1) + 24\big] + \big[-96 - 12(k-11)\big] = k^3 - 10k^2 + 33k - 36 = (k-3)^2(k-4).
$$

This vanishes exactly at $k = 3$ (a double root) and $k = 4$, which agrees with the PBH test.

In transfer-function terms, $C(sI-A)^{-1}B$ with $B = (0,0,1)^T$ has numerator $s^2 + 4s + k$ and denominator $(s+1)(s+2)(s+3)$. A pole-zero cancellation occurs exactly at these values of $k$.

**Final answer:** $(A, C)$ is unobservable exactly for $k \in \{3, 4\}$.

**Topic:**
Observability loss in companion-form system

### R4-067

**Question:**
Consider the $2\times 2$ strictly proper transfer matrix

$$
G(s)=\begin{bmatrix} \dfrac{1}{s+1} & \dfrac{1}{s+1} \\[2mm] \dfrac{1}{s+2} & \dfrac{s+3}{(s+1)(s+2)} \end{bmatrix}.
$$

In this question, a *state-space realization* of $G$ is a quadruple $(A,B,C,D)$ with $A\in\mathbb{R}^{n\times n}$, $B\in\mathbb{R}^{n\times 2}$, $C\in\mathbb{R}^{2\times n}$, $D\in\mathbb{R}^{2\times 2}$ such that $C(sI-A)^{-1}B+D=G(s)$ for all $s$. The *McMillan degree* of $G$ is defined as the smallest state dimension $n$ for which such a realization exists. This is a minimal realization of the whole matrix. It is not the sum of the orders of realizations of the individual entries, and it is not the degree of the least common denominator of the four entries.

Determine the McMillan degree of $G(s)$. Give your answer as an exact integer.

**Correct Answer:**
All poles of $G$ are simple, so we can use the residue (Gilbert) method. For a strictly proper $G$ with distinct simple poles $p_i$ and residue matrices $R_i$, the minimal state dimension is $\sum_i \operatorname{rank} R_i$.

First, write the (2,2) entry in partial fractions:
$$
\frac{s+3}{(s+1)(s+2)}=\frac{2}{s+1}-\frac{1}{s+2}.
$$

Hence
$$
G(s)=\frac{1}{s+1}\begin{bmatrix}1&1\\0&2\end{bmatrix}+\frac{1}{s+2}\begin{bmatrix}0&0\\1&-1\end{bmatrix}.
$$

- Residue at $s=-1$: $R_1=\begin{bmatrix}1&1\\0&2\end{bmatrix}$. Its determinant is $2\neq 0$, so $\operatorname{rank}R_1=2$.
- Residue at $s=-2$: $R_2=\begin{bmatrix}0&0\\1&-1\end{bmatrix}$, so $\operatorname{rank}R_2=1$.

The McMillan degree is therefore $2+1=3$.

**Cross-check with minors.** The McMillan degree equals the degree of the least common denominator of all minors of $G$. The $1\times1$ minors have denominators $(s+1)$, $(s+2)$ and $(s+1)(s+2)$. The single $2\times 2$ minor is
$$
\det G=\frac{s+3}{(s+1)^2(s+2)}-\frac{1}{(s+1)(s+2)}=\frac{2}{(s+1)^2(s+2)}.
$$
The least common denominator of all minors is $(s+1)^2(s+2)$, which has degree 3.

**Nearby quantities that are not the answer.**
- The least common denominator of the entries alone is $(s+1)(s+2)$, which has degree 2.
- Realizing each entry separately gives $1+1+1+2=5$ states.

**Explicit minimal realization (Gilbert).** Factor the residues as $R_1=I\cdot R_1$ and $R_2=\begin{bmatrix}0\\1\end{bmatrix}\begin{bmatrix}1&-1\end{bmatrix}$. Then take
$$
A=\operatorname{diag}(-1,-1,-2),\quad B=\begin{bmatrix}1&1\\0&2\\1&-1\end{bmatrix},\quad C=\begin{bmatrix}1&0&0\\0&1&1\end{bmatrix},\quad D=0.
$$

**Final result:** the McMillan degree (minimal state dimension) of $G$ is $\boxed{3}$.

**Topic:**
McMillan degree of a 2x2 transfer matrix

### R4-068

**Question:**
Consider the single-input linear system $\dot{x} = A x + B u$ with

$A = \begin{pmatrix} 1 & 2 \\ 3 & 0 \end{pmatrix}, \qquad B = \begin{pmatrix} 1 \\ 2 \end{pmatrix}.$

Let the characteristic polynomial of $A$ be written as $\det(sI - A) = s^2 + a_1 s + a_2$. The **controllable canonical form** is defined here as the system $\dot{z} = \tilde{A} z + \tilde{B} u$ with

$\tilde{A} = \begin{pmatrix} -a_1 & -a_2 \\ 1 & 0 \end{pmatrix}, \qquad \tilde{B} = \begin{pmatrix} 1 \\ 0 \end{pmatrix},$

obtained by the change of coordinates $z = T x$, where $T$ is an invertible constant $2 \times 2$ matrix. With this convention, $\tilde{A} = T A T^{-1}$ and $\tilde{B} = T B$.

(a) Find the transformed matrix $\tilde{A}$, giving all of its entries as exact integers.

(b) Find the transformation matrix $T$ that satisfies both $\tilde{A} = T A T^{-1}$ and $\tilde{B} = T B$. Give every entry as an exact fraction. For the given system, exactly one such $T$ exists.

**Correct Answer:**
**Characteristic polynomial.** $\det(sI - A) = s^2 - (\operatorname{tr} A)\, s + \det A$. Here $\operatorname{tr} A = 1$ and $\det A = 0 - 6 = -6$, so the characteristic polynomial is $s^2 - s - 6$. This gives $a_1 = -1$ and $a_2 = -6$.

The transformed matrix is therefore

$\tilde{A} = \begin{pmatrix} 1 & 6 \\ 1 & 0 \end{pmatrix}.$

**Reachability matrices.** Compute $AB = \begin{pmatrix} 1 + 4 \\ 3 + 0 \end{pmatrix} = \begin{pmatrix} 5 \\ 3 \end{pmatrix}$. Then

$W_r = [B \;\; AB] = \begin{pmatrix} 1 & 5 \\ 2 & 3 \end{pmatrix}.$

Its determinant is $3 - 10 = -7 \neq 0$, so the system is reachable and $T$ is unique.

For the canonical form, $\tilde{A}\tilde{B} = \begin{pmatrix} -a_1 \\ 1 \end{pmatrix} = \begin{pmatrix} 1 \\ 1 \end{pmatrix}$, so

$\tilde{W}_r = [\tilde{B} \;\; \tilde{A}\tilde{B}] = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}.$

**Transformation.** Since $\tilde{W}_r = T W_r$, we have $T = \tilde{W}_r W_r^{-1}$. The inverse is

$W_r^{-1} = \frac{1}{-7}\begin{pmatrix} 3 & -5 \\ -2 & 1 \end{pmatrix} = \begin{pmatrix} -3/7 & 5/7 \\ 2/7 & -1/7 \end{pmatrix}.$

Multiplying out gives

$T = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}\begin{pmatrix} -3/7 & 5/7 \\ 2/7 & -1/7 \end{pmatrix} = \begin{pmatrix} -1/7 & 4/7 \\ 2/7 & -1/7 \end{pmatrix}.$

**Checks.**
- $TB = \begin{pmatrix} -1/7 + 8/7 \\ 2/7 - 2/7 \end{pmatrix} = \begin{pmatrix} 1 \\ 0 \end{pmatrix}$, which equals $\tilde{B}$.
- $TA = \begin{pmatrix} 11/7 & -2/7 \\ -1/7 & 4/7 \end{pmatrix}$, and $\tilde{A}T$ gives the same matrix, so $\tilde{A} = T A T^{-1}$ holds.

Final result:

$\tilde{A} = \begin{pmatrix} 1 & 6 \\ 1 & 0 \end{pmatrix}, \qquad T = \begin{pmatrix} -1/7 & 4/7 \\ 2/7 & -1/7 \end{pmatrix}.$

**Topic:**
Controllable canonical form transformation matrix

### R4-069

**Question:**
Consider the linear system

$$
\dot{x} = A x + B u, \qquad A = \begin{pmatrix} 1 & 2 \\ 0 & -1 \end{pmatrix}, \qquad B = \begin{pmatrix} 1 \\ 1 \end{pmatrix},
$$

with state $x \in \mathbb{R}^2$ and scalar input $u$. A state-feedback law $u = -Kx$ is applied, where $K = \begin{pmatrix} k_1 & k_2 \end{pmatrix}$ has real entries. The closed-loop system is therefore $\dot{x} = (A - BK)x$.

Find the set of all real gain pairs $(k_1, k_2)$ for which both eigenvalues of $A - BK$, counted with multiplicity, satisfy $\operatorname{Re}(s) \leq -2$. Boundary points count as long as they meet this condition: an eigenvalue with real part exactly $-2$ is allowed.

Give your answer as an exact system of linear inequalities in $k_1$ and $k_2$. For each inequality, state whether it is strict or non-strict. Also give the corner point of the region and the closed-loop eigenvalues at that point.

**Correct Answer:**
**Closed-loop matrix.**

$$
A - BK = \begin{pmatrix} 1 - k_1 & 2 - k_2 \\ -k_1 & -1 - k_2 \end{pmatrix}.
$$

- Trace: $-(k_1 + k_2)$.
- Determinant: $(1-k_1)(-1-k_2) + k_1(2 - k_2) = 3k_1 - k_2 - 1$.

So the characteristic polynomial is

$$
s^2 + a_1 s + a_0, \qquad a_1 = k_1 + k_2, \quad a_0 = 3k_1 - k_2 - 1.
$$

The controllability matrix $[B \;\; AB] = \begin{pmatrix} 1 & 3 \\ 1 & -1 \end{pmatrix}$ has determinant $-4 \neq 0$. The map $(k_1, k_2) \mapsto (a_1, a_0)$ is therefore affine and one-to-one, so any characteristic polynomial can be reached.

**Shift the imaginary axis to $\operatorname{Re}(s) = -2$.** Substitute $s = z - 2$:

$$
(z-2)^2 + a_1(z-2) + a_0 = z^2 + (a_1 - 4)z + (a_0 - 2a_1 + 4).
$$

The condition $\operatorname{Re}(s) \leq -2$ is the same as $\operatorname{Re}(z) \leq 0$.

**Exact condition for a real monic quadratic $z^2 + pz + q$.** Both roots have $\operatorname{Re}(z) \leq 0$ if and only if $p \geq 0$ and $q \geq 0$. Both inequalities are non-strict.

- **Necessity.** $p = -(z_1 + z_2) \geq 0$. For $q = z_1 z_2$:
  - if the roots are complex, $q = |z_1|^2 \geq 0$;
  - if the roots are real and both $\leq 0$, then $q \geq 0$.
- **Sufficiency.**
  - If the roots are complex, their real part is $-p/2 \leq 0$.
  - If the roots are real, then $q \geq 0$ means they have the same sign (or one is zero), and $p \geq 0$ means their sum is $\leq 0$.
- **Edge cases are included.**
  - $p = 0,\ q > 0$ gives $z = \pm j\sqrt{q}$, i.e. $s = -2 \pm j\sqrt{q}$.
  - $q = 0$ gives $z = 0$, i.e. $s = -2$.

**Translate back to the gains.**

- $p = a_1 - 4 = k_1 + k_2 - 4 \geq 0$.
- $q = a_0 - 2a_1 + 4 = 3k_1 - k_2 - 1 - 2k_1 - 2k_2 + 4 = k_1 - 3k_2 + 3 \geq 0$.

**Corner point.** Both inequalities hold with equality when $k_1 + k_2 = 4$ and $k_1 - 3k_2 = -3$. This gives $k_2 = 7/4$, $k_1 = 9/4$. At that point the characteristic polynomial is $(s+2)^2$, so there is a double eigenvalue at $s = -2$. This point is included.

**Final result.** The required set is the closed, unbounded wedge

$$
\{(k_1, k_2) \in \mathbb{R}^2 : \; k_1 + k_2 \geq 4 \;\text{ and }\; k_1 - 3k_2 \geq -3\}.
$$

- Both inequalities are non-strict, so the whole boundary is included.
- The corner point is $(k_1, k_2) = (9/4, 7/4)$, where both closed-loop eigenvalues equal $-2$.

**Topic:**
Pole region via state feedback gains

### R4-070

**Question:**
A linear time-invariant system has state $x = (x_1, x_2)^T$ and

$$
\dot x = A x + B u, \qquad y = C x, \qquad A = \begin{pmatrix} -1 & 2 \\ -3 & -4 \end{pmatrix},\quad B = \begin{pmatrix} 1 \\ 2 \end{pmatrix},\quad C = \begin{pmatrix} 3 & -1 \end{pmatrix},\quad D = 0.
$$

New state coordinates $z = (z_1, z_2)^T$ are defined by

$$
z_1 = x_2, \qquad z_2 = -x_1.
$$

That is, $z = T x$, where $T$ maps old coordinates to new coordinates. With this convention, the transformed system is $\dot z = \tilde A z + \tilde B u$, $y = \tilde C z$.

(a) Give the exact matrices $\tilde A$, $\tilde B$ and $\tilde C$. Use integer entries.

(b) Give the transfer function $G(s) = Y(s)/U(s)$ of the transformed system as an exact ratio of polynomials in $s$. Use a monic denominator. Also state whether it differs from the transfer function of the original $(A, B, C)$.

**Correct Answer:**
**Transformation matrix.** The definition $z = Tx$ with $z_1 = x_2$ and $z_2 = -x_1$ gives

$$
T = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}, \qquad T^{-1} = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}.
$$

As a check on the inverse, $x_1 = -z_2$ and $x_2 = z_1$.

Substituting $x = T^{-1} z$ into the state equations gives

$$
\tilde A = T A T^{-1}, \qquad \tilde B = T B, \qquad \tilde C = C T^{-1}.
$$

**(a)** First compute $TA$:

$$
TA = \begin{pmatrix} -3 & -4 \\ 1 & -2 \end{pmatrix}.
$$

Multiplying on the right by $T^{-1}$:

$$
\tilde A = TA\,T^{-1} = \begin{pmatrix} -4 & 3 \\ -2 & -1 \end{pmatrix}.
$$

The input and output matrices are

$$
\tilde B = TB = \begin{pmatrix} 2 \\ -1 \end{pmatrix}, \qquad \tilde C = C T^{-1} = \begin{pmatrix} -1 & -3 \end{pmatrix}.
$$

Sanity check: the trace is $-5$ and the determinant is $10$, the same as for $A$.

The convention decides the result. If $T$ were wrongly used as $x = Tz$, the result would be $T^{-1} A T = \begin{pmatrix} -4 & 3 \\ -2 & -1 \end{pmatrix}^{T}$-type differences. Concretely, it gives $T^{-1}AT = \begin{pmatrix} -4 & 3 \\ -2 & -1 \end{pmatrix}$ only by coincidence in $A$. However, $B$ and $C$ would then come out as $(-2,\ 1)^T$ and $(1,\ 3)$, so the realization is different.

**(b)** Compute the transfer function from the transformed system:

$$
\det(sI - \tilde A) = (s+4)(s+1) + 6 = s^2 + 5s + 10.
$$

$$
\operatorname{adj}(sI - \tilde A) = \begin{pmatrix} s+1 & 3 \\ -2 & s+4 \end{pmatrix}.
$$

Applying the adjugate to $\tilde B$:

$$
\operatorname{adj}(sI - \tilde A)\,\tilde B = \begin{pmatrix} 2s - 1 \\ -s - 8 \end{pmatrix}.
$$

Then applying $\tilde C$:

$$
\tilde C \cdot \begin{pmatrix} 2s - 1 \\ -s - 8 \end{pmatrix} = -(2s-1) - 3(-s-8) = s + 25.
$$

Repeating the calculation with the original $(A, B, C)$ gives the same numerator $s + 25$ and the same denominator. This is expected, because a similarity transformation leaves the transfer function unchanged: $\tilde C (sI - \tilde A)^{-1} \tilde B = C T^{-1} T (sI - A)^{-1} T^{-1} T B$.

Final result:

$$
\tilde A = \begin{pmatrix} -4 & 3 \\ -2 & -1 \end{pmatrix}, \quad \tilde B = \begin{pmatrix} 2 \\ -1 \end{pmatrix}, \quad \tilde C = \begin{pmatrix} -1 & -3 \end{pmatrix},
$$

$$
G(s) = \frac{s + 25}{s^2 + 5s + 10}.
$$

This is identical to the transfer function of the original system.

**Topic:**
Coordinate swap-negate similarity transform

### R4-071

**Question:**
Consider the single-input linear system $\dot x = Ax + Bu$ with $x \in \mathbb{R}^3$, $u \in \mathbb{R}$, and

$$
A = \begin{pmatrix} -1 & 2 & 0 \\ 2 & -1 & 0 \\ 1 & 1 & 0 \end{pmatrix}, \qquad B = \begin{pmatrix} 1 \\ 0 \\ 1 \end{pmatrix}.
$$

Definitions:
- A **mode** is an eigenvalue of $A$, counted with algebraic multiplicity.
- A mode $\lambda$ is **asymptotically stable** if $\mathrm{Re}(\lambda) < 0$. It is **not asymptotically stable** if $\mathrm{Re}(\lambda) \geq 0$. This includes eigenvalues on the imaginary axis.
- A mode $\lambda$ is **uncontrollable** if $\mathrm{rank}\,[\lambda I - A \;\; B] < 3$.
- The system is **stabilizable** if there is a real $1\times 3$ gain $K$ such that every eigenvalue of $A - BK$ has strictly negative real part. Here the state feedback is $u = -Kx$.

Determine:
1. $n_s$, the number of asymptotically stable modes.
2. $n_u$, the number of modes that are not asymptotically stable.
3. $n_{uc}$, the number of uncontrollable modes.
4. Whether the system is stabilizable (Yes/No).

Give your answer as the 4-tuple $(n_s, n_u, n_{uc}, \text{Yes/No})$ with exact integers.

**Correct Answer:**
**Eigenvalues.** The third column of $A$ is zero, so $A$ is block lower-triangular. Its blocks are $A_{11} = \begin{pmatrix} -1 & 2\\ 2 & -1\end{pmatrix}$ and $A_{22} = 0$. The eigenvalues of $A_{11}$ are $-1 \pm 2$, which gives $1$ and $-3$. The remaining block contributes $0$. So the spectrum is $\{-3, 0, 1\}$, and all three eigenvalues are simple.

- The asymptotically stable mode is $-3$, so $n_s = 1$.
- The modes that are not asymptotically stable are $0$ and $1$, so $n_u = 2$. The mode $0$ has $\mathrm{Re} = 0$ and therefore counts here.

**PBH test using left eigenvectors.** A simple eigenvalue $\lambda$ is uncontrollable exactly when its left eigenvector $w$ (with $w^T A = \lambda w^T$) satisfies $w^T B = 0$.

- $\lambda = 1$: The equations $w^T(A - I) = 0$ are as follows. Column 3 gives $-w_3 = 0$. Column 1 gives $-2w_1 + 2w_2 + w_3 = 0$. So $w = (1,1,0)$, and $w^T B = 1 \neq 0$. This mode is controllable.
- $\lambda = -3$: The equations $w^T(A + 3I) = 0$ are as follows. Column 3 gives $3w_3 = 0$. Column 1 gives $2w_1 + 2w_2 = 0$. So $w = (1,-1,0)$, and $w^T B = 1 \neq 0$. This mode is controllable.
- $\lambda = 0$: The equations $w^T A = 0$ are as follows. Column 1 gives $-w_1 + 2w_2 + w_3 = 0$. Column 2 gives $2w_1 - w_2 + w_3 = 0$. Subtracting the two gives $w_1 = w_2$, and then $w_3 = -w_1$. So $w = (1,1,-1)$, and $w^T B = 1 - 1 = 0$. This mode is **uncontrollable**.

Hence $n_{uc} = 1$.

**Consistency check.** The controllability matrix is $[B\;AB\;A^2B]$, with $AB = (-1,2,1)^T$ and $A^2B = (5,-4,1)^T$. Its determinant is $1\cdot 6 + 1\cdot 4 + 5\cdot(-2) = 0$. The rank is 2, so exactly one mode is uncontrollable, which agrees with the PBH result.

**Stabilizability.** The uncontrollable mode $\lambda = 0$ stays an eigenvalue of $A - BK$ for every $K$. Since $\mathrm{Re}(0) = 0$ is not $< 0$, no feedback can make the closed loop asymptotically stable. The unstable mode $1$ is controllable, but that does not change this conclusion. The system is **not stabilizable**.

**Final answer:** $(n_s, n_u, n_{uc}, \text{stabilizable}) = (1,\ 2,\ 1,\ \text{No})$.

**Topic:**
Uncontrollable modes and stabilizability

### R4-072

**Question:**
Consider the linear time-invariant system

$\dot{x} = A x + B u, \quad y = C x$

with state $x \in \mathbb{R}^2$, scalar input $u$, scalar output $y$, and

$A = \begin{pmatrix} 1 & 2 \\ 3 & -4 \end{pmatrix}, \quad B = \begin{pmatrix} 1 \\ 1 \end{pmatrix}, \quad C = \begin{pmatrix} 2 & -3 \end{pmatrix}.$

The loop is closed with static output feedback $u = -k\,y$, where $k$ is a real constant gain (negative values of $k$ are allowed). The closed loop is called asymptotically stable if every eigenvalue of the closed-loop matrix has strictly negative real part.

Find the set of all real $k$ for which the closed loop is asymptotically stable. Give the answer as an exact set, for example as an interval or a union of intervals with exact rational endpoints. If the set is empty, say so.

**Correct Answer:**
**Closed-loop matrix.** With $u = -kCx$:

$A - kBC = \begin{pmatrix} 1-2k & 2+3k \\ 3-2k & -4+3k \end{pmatrix}.$

**Trace and determinant.**

$\operatorname{tr}(A-kBC) = (1-2k) + (-4+3k) = k - 3.$

$\det(A-kBC) = (1-2k)(-4+3k) - (2+3k)(3-2k)$
$= (-4 + 11k - 6k^2) - (6 + 5k - 6k^2) = 6k - 10.$

**Characteristic polynomial.**

$\lambda^2 - \operatorname{tr}\,\lambda + \det = \lambda^2 + (3-k)\lambda + (6k-10).$

**Stability test.** A real second-order polynomial $\lambda^2 + a_1\lambda + a_0$ has both roots in the open left half-plane if and only if $a_1 > 0$ and $a_0 > 0$. This gives two conditions:

- $3 - k > 0$, so $k < 3$;
- $6k - 10 > 0$, so $k > 5/3$.

**Behaviour at the boundaries.**

- At $k = 5/3$ there is an eigenvalue at $\lambda = 0$.
- At $k = 3$ the eigenvalues are $\lambda = \pm j\sqrt{8}$.

Neither endpoint is asymptotically stable, so both are excluded. For $k = 0$ the determinant is $-10 < 0$, so the open loop is unstable. A one-sided answer such as "$k > 5/3$" or "$k < 3$" is therefore wrong: both conditions must hold together.

Final result:

$\{k \in \mathbb{R} : 5/3 < k < 3\} = (5/3,\ 3).$

**Topic:**
Stabilizing static output feedback gain range

### R4-073

**Question:**
Consider the single-input linear system $\dot{x} = A x + B u$, $x \in \mathbb{R}^3$, $u \in \mathbb{R}$, with

$A = \begin{pmatrix} 0 & 1 & 0 \\ 1 & 0 & 2 \\ 0 & 1 & -1 \end{pmatrix}, \qquad B = \begin{pmatrix} 0 \\ 0 \\ 1 \end{pmatrix}.$

The system is not in reachable canonical form. State feedback $u = -Kx$ is applied, where $K = \begin{pmatrix} k_1 & k_2 & k_3 \end{pmatrix}$ is a constant row vector. The closed-loop system is $\dot{x} = (A - BK)x$.

Use Ackermann's formula,

$K = \begin{pmatrix} 0 & 0 & 1 \end{pmatrix} W_r^{-1} \, p_d(A), \qquad W_r = \begin{pmatrix} B & AB & A^2 B \end{pmatrix},$

where $p_d(s)$ is the desired monic closed-loop characteristic polynomial. The goal is to place the closed-loop eigenvalues at $-2$, $-1 + j$ and $-1 - j$.

Find the gain vector $K$ that achieves this. Give $k_1$, $k_2$, $k_3$ as exact rational numbers.

**Correct Answer:**
**1. Desired polynomial.**
$p_d(s) = (s+2)(s^2+2s+2) = s^3 + 4s^2 + 6s + 4$.

**2. Reachability matrix.**
- $AB$ is the third column of $A$: $(0, 2, -1)^T$.
- $A^2B = A(0,2,-1)^T = (2, -2, 3)^T$.

$W_r = \begin{pmatrix} 0 & 0 & 2 \\ 0 & 2 & -2 \\ 1 & -1 & 3 \end{pmatrix}$, and $\det W_r = -4 \neq 0$, so the system is reachable.

**3. Last row of $W_r^{-1}$.**
Find the row $q = (q_1, q_2, q_3)$ with $q W_r = (0, 0, 1)$:
- Column 1: $q_3 = 0$.
- Column 2: $2q_2 - q_3 = 0$, so $q_2 = 0$.
- Column 3: $2q_1 - 2q_2 + 3q_3 = 1$, so $q_1 = 1/2$.

Hence $q = (1/2, 0, 0)$.

**4. Powers of $A$.**

$A^2 = \begin{pmatrix} 1 & 0 & 2 \\ 0 & 3 & -2 \\ 1 & -1 & 3 \end{pmatrix}, \qquad A^3 = \begin{pmatrix} 0 & 3 & -2 \\ 3 & -2 & 8 \\ -1 & 4 & -5 \end{pmatrix}.$

The open-loop characteristic polynomial is $\det(sI - A) = s^3 + s^2 - 3s - 1$. As a check, $A^3 + A^2 - 3A - I = 0$, as Cayley–Hamilton requires.

**5. Evaluate $p_d(A)$.**
By Cayley–Hamilton, $A^3 = -A^2 + 3A + I$. Therefore

$p_d(A) = A^3 + 4A^2 + 6A + 4I = 3A^2 + 9A + 5I = \begin{pmatrix} 8 & 9 & 6 \\ 9 & 14 & 12 \\ 3 & 6 & 5 \end{pmatrix}.$

**6. Gain.**
$K = q\, p_d(A) = \tfrac12 (8, 9, 6) = (4, \tfrac92, 3)$.

**Verification.**
$A - BK$ has rows $(0, 1, 0)$, $(1, 0, 2)$ and $(-4, -\tfrac72, -4)$. Then

$\det(sI - A + BK) = s\,(s^2 + 4s + 7) + (-(s+4) + 8) = s^3 + 4s^2 + 6s + 4$, as required.

**Final result:** $K = \begin{pmatrix} 4 & \tfrac{9}{2} & 3 \end{pmatrix}$, that is, $k_1 = 4$, $k_2 = 9/2$, $k_3 = 3$.

**Topic:**
Ackermann pole placement, non-canonical 3-state

### R4-074

**Question:**
A plant consists of a first-order lag in series with a pure time delay:
$$
P_{\text{true}}(s) = \frac{2}{3s+1}\,e^{-2s}.
$$
For the analysis, replace the delay with its first-order Padé approximation $e^{-2s} \approx \dfrac{1-s}{1+s}$. This gives the rational model
$$
P(s) = \frac{2(1-s)}{(3s+1)(s+1)}.
$$

The plant is controlled by a PI controller $C(s) = k_p + \dfrac{k_i}{s}$, where $k_p$ and $k_i$ are real numbers with no sign restriction. The loop is a standard unity negative-feedback loop: $u = C(s)\,(r - y)$ and $y = P(s)\,u$.

Call the closed loop stable when every root of the closed-loop characteristic polynomial $s(3s+1)(s+1) + 2(k_p s + k_i)(1-s)$ has strictly negative real part.

Find the set of all pairs $(k_p, k_i) \in \mathbb{R}^2$ for which the closed loop, using the Padé model $P(s)$, is stable.

Give the answer as an exact set, written as:
- an exact interval of $k_p$, together with
- for each such $k_p$, exact lower and upper bounds on $k_i$ as closed-form expressions in $k_p$.

State whether each inequality is strict or non-strict.

**Correct Answer:**
**Characteristic polynomial.** Expand each part:
$$
s(3s+1)(s+1) = 3s^3 + 4s^2 + s,
$$
$$
2(k_p s + k_i)(1-s) = -2k_p s^2 + (2k_p - 2k_i)s + 2k_i.
$$
Adding them gives
$$
\chi(s) = 3s^3 + (4-2k_p)s^2 + (1+2k_p-2k_i)s + 2k_i.
$$

**Routh–Hurwitz conditions.** The cubic $a_3 s^3 + a_2 s^2 + a_1 s + a_0$ with $a_3 = 3 > 0$ has all roots in the open left half-plane if and only if
$$
a_2 > 0, \quad a_1 > 0, \quad a_0 > 0, \quad a_2 a_1 > a_3 a_0.
$$
Apply each condition in turn:

- $a_2 = 4 - 2k_p > 0$ gives $k_p < 2$.
- $a_0 = 2k_i > 0$ gives $k_i > 0$.
- The product condition is $(4-2k_p)(1+2k_p-2k_i) > 6k_i$. This rearranges to
$$
(4-2k_p)(1+2k_p) > k_i\,(14-4k_p).
$$
  Because $k_p < 2$, the factor $14 - 4k_p$ is positive. Dividing by it gives
$$
k_i < \frac{(2-k_p)(1+2k_p)}{7-2k_p}.
$$
- The condition $a_1 > 0$ is redundant. If $a_2 > 0$ and $a_2 a_1 > 3a_0 > 0$, then $a_1 > 0$ automatically.

**Range of $k_p$.** The interval for $k_i$ is non-empty only if its upper bound is positive. That requires $(2-k_p)(1+2k_p) > 0$. Combined with $k_p < 2$, this gives $-\tfrac12 < k_p < 2$.

Every boundary point is excluded:
- At $k_i = 0$, there is a root at $s = 0$.
- At $k_p = 2$, the $s^2$ coefficient is zero, so the polynomial is not Hurwitz.
- On the curve $k_i = \frac{(2-k_p)(1+2k_p)}{7-2k_p}$, there is a pair of roots on the imaginary axis.

So every inequality is strict.

Final result:
$$
\left\{(k_p,k_i) :\; -\tfrac12 < k_p < 2,\;\; 0 < k_i < \frac{(2-k_p)(1+2k_p)}{7-2k_p}\right\}
$$
All inequalities are strict. The set is open.

**Topic:**
PI stability region with Padé delay

### R4-076

**Question:**
A plant has transfer function

$$
G(s) = \frac{20}{s(s+2)(s+4)}.
$$

It is controlled by a proportional controller $C(s) = K$, where $K$ is a real constant (positive, zero or negative), in a unity negative-feedback loop. The reference is $r(t)$, the output is $y(t)$, and the tracking error is $e(t) = r(t) - y(t)$. The closed loop is therefore $Y(s)/R(s) = KG(s)/(1+KG(s))$.

Definitions:
- The closed loop is **stable** if and only if every closed-loop pole has strictly negative real part. Poles on the imaginary axis count as not stable.
- For the unit ramp reference $r(t) = t$ for $t \geq 0$, the **steady-state ramp error** is $e_{ss} = \lim_{t\to\infty} e(t)$. It is only considered when the closed loop is stable.

Find the set of **all** real values of $K$ for which the closed loop is stable **and** $e_{ss} \leq 0.25$.

Give your answer as an interval with exact endpoints. State explicitly whether each endpoint is included or excluded.

**Correct Answer:**
**Characteristic equation.** Setting $1 + KG(s) = 0$ gives

$$
s(s+2)(s+4) + 20K = s^3 + 6s^2 + 8s + 20K = 0.
$$

**Stability (Routh–Hurwitz).** For a cubic $s^3 + a_2 s^2 + a_1 s + a_0$, all roots lie in the open left half-plane if and only if $a_2 > 0$, $a_1 > 0$, $a_0 > 0$ and $a_2 a_1 > a_0$.

- From $a_0 = 20K > 0$ we need $K > 0$. At $K = 0$ there is a pole at $s = 0$.
- From $6 \cdot 8 > 20K$ we need $K < 2.4$.

At $K = 2.4$ the polynomial is $s^3 + 6s^2 + 8s + 48 = (s+6)(s^2+8)$. It has poles at $s = \pm j2\sqrt{2}$ on the imaginary axis, so the loop is not stable and $K = 2.4$ is excluded. The stability set is therefore $0 < K < 2.4$.

**Ramp error.** For stable $K$, the final value theorem gives

$$
e_{ss} = \lim_{s\to 0} s\cdot\frac{1}{s^2}\cdot\frac{1}{1+KG(s)} = \lim_{s\to 0}\frac{(s+2)(s+4)}{s(s+2)(s+4)+20K} = \frac{8}{20K} = \frac{2}{5K}.
$$

Equivalently, the velocity constant is $K_v = \lim_{s\to0} sKG(s) = 20K/8 = 2.5K$, and $e_{ss} = 1/K_v$.

The condition $\frac{2}{5K} \leq \frac14$ with $K > 0$ gives $K \geq 1.6$. Equality holds at $K = 1.6$, where the loop is stable since $48 > 32$. That endpoint is therefore included.

**Result.**

$$
K \in [1.6,\ 2.4) = \left[\tfrac{8}{5},\ \tfrac{12}{5}\right).
$$

The lower endpoint $K = 8/5$ is included, because there $e_{ss} = 0.25$ exactly and the loop is stable. The upper endpoint $K = 12/5$ is excluded, because there the closed loop has poles at $\pm j2\sqrt2$.

**Topic:**
P-gain range for ramp error and stability

### R4-077

**Question:**
A process consists of two first-order stages in series. Their dynamics are

$$
\frac{dy_1}{dt} = -2\,y_1 + 4\,u, \qquad \frac{dy_2}{dt} = -y_2 + 3\,y_1,
$$

where $u$ is the actuator input, $y_1$ is the measured intermediate variable and $y_2$ is the measured output. All variables are deviations from an equilibrium, and all initial conditions are zero.

A cascade control structure is used. Both loops use negative feedback.

- **Inner loop:** a proportional controller $u = k_1\,(v - y_1)$, where $v$ is the inner-loop setpoint.
- **Outer loop:** a PI controller generates $v$:
$$
v(t) = k_p\,e(t) + k_i \int_0^t e(\tau)\,d\tau, \qquad e = r - y_2,
$$
where $r$ is the outer reference.

Design the controller in two steps.

1. Choose $k_1$ so that the inner closed loop (from $v$ to $y_1$) has its single pole at three times the magnitude of the open-loop pole of the first stage. The pole stays on the negative real axis.
2. With the inner loop closed, choose $k_p$ and $k_i$ so that the complete closed-loop system (from $r$ to $y_2$) has exactly the three poles $s = -3$, $s = -2 + j$ and $s = -2 - j$.

Give $k_1$, $k_p$ and $k_i$ as exact rational numbers.

**Correct Answer:**
**Inner loop.** The first stage is $P_1(s) = \dfrac{4}{s+2}$, which has its open-loop pole at $-2$. With $u = k_1(v - y_1)$ the inner closed loop is

$$
G_1(s) = \frac{Y_1}{V} = \frac{4k_1}{s + 2 + 4k_1}.
$$

Its pole lies at $-(2 + 4k_1)$. Requiring $2 + 4k_1 = 3 \cdot 2 = 6$ gives $k_1 = 1$. Then $G_1(s) = \dfrac{4}{s+6}$.

**Outer loop.** The second stage is $P_2(s) = \dfrac{3}{s+1}$. The PI controller is $C(s) = \dfrac{k_p s + k_i}{s}$. The outer loop transfer function is

$$
L(s) = \frac{k_p s + k_i}{s}\cdot\frac{4}{s+6}\cdot\frac{3}{s+1} = \frac{12(k_p s + k_i)}{s(s+1)(s+6)}.
$$

The closed-loop characteristic polynomial is

$$
s(s+1)(s+6) + 12k_p s + 12k_i = s^3 + 7s^2 + (6 + 12k_p)s + 12k_i.
$$

**Desired polynomial.**

$$
(s+3)\big((s+2)^2 + 1\big) = (s+3)(s^2 + 4s + 5) = s^3 + 7s^2 + 17s + 15.
$$

The $s^2$ coefficients agree, both being $7$, so the specified poles are achievable. Matching the remaining coefficients:

- $6 + 12k_p = 17$, so $k_p = \dfrac{11}{12}$.
- $12k_i = 15$, so $k_i = \dfrac{5}{4}$.

**Final result:** $k_1 = 1$, $k_p = \dfrac{11}{12}$, $k_i = \dfrac{5}{4}$.

**Topic:**
Cascade control: inner P, outer PI placement

### R4-078

**Question:**
Consider the continuous-time system

$\dot x = A x + B u,\quad y = C x,\quad A = \begin{pmatrix} 0 & 1 \\ -6 & 1 \end{pmatrix},\quad B = \begin{pmatrix} 0 \\ 1 \end{pmatrix},\quad C = \begin{pmatrix} 1 & 1 \end{pmatrix},$

so the measured output is $y = x_1 + x_2$. A full-order (Luenberger) observer is used:

$\dot{\hat x} = A\hat x + B u + L\,(y - C\hat x),\qquad L = \begin{pmatrix} l_1 \\ l_2 \end{pmatrix}.$

The estimation error $e = x - \hat x$ therefore obeys $\dot e = (A - LC)\,e$.

Find the observer gain $L$ for which the eigenvalues of $A - LC$ are exactly $-4 + 2j$ and $-4 - 2j$. Give $l_1$ and $l_2$ as exact rational numbers.

**Correct Answer:**
**Observability.** $CA = \begin{pmatrix} -6 & 2 \end{pmatrix}$, so $\det\begin{pmatrix} 1 & 1 \\ -6 & 2 \end{pmatrix} = 2 + 6 = 8 \neq 0$. The system is observable. Because there is a single output, the gain $L$ that places the observer poles is unique.

**Error matrix.**

$A - LC = \begin{pmatrix} -l_1 & 1 - l_1 \\ -6 - l_2 & 1 - l_2 \end{pmatrix}.$

**Characteristic polynomial.** For a $2\times2$ matrix it is $s^2 - (\mathrm{tr})\,s + \det$.

- The trace is $\mathrm{tr} = -l_1 + 1 - l_2 = 1 - l_1 - l_2$.
- The determinant is $\det = (-l_1)(1-l_2) - (1-l_1)(-6-l_2)$.
  - Expanding the products gives $\det = -l_1 + l_1 l_2 + 6 + l_2 - 6l_1 - l_1 l_2$.
  - Collecting terms gives $\det = 6 + l_2 - 7 l_1$.

**Desired polynomial.** $(s+4-2j)(s+4+2j) = s^2 + 8s + 20$.

**Match coefficients.**

1. $-(1 - l_1 - l_2) = 8 \Rightarrow l_1 + l_2 = 9$.
2. $6 + l_2 - 7l_1 = 20 \Rightarrow l_2 - 7 l_1 = 14$.

Subtract (1) from (2): $-8 l_1 = 5$, so $l_1 = -5/8$. Then $l_2 = 9 + 5/8 = 77/8$.

**Check.** With these values,

$A - LC = \begin{pmatrix} 5/8 & 13/8 \\ -125/8 & -69/8 \end{pmatrix}.$

- The trace is $-64/8 = -8$.
- The determinant is $(5/8)(-69/8) - (13/8)(-125/8) = (-345 + 1625)/64 = 20$.

Both match the desired polynomial.

**Final result:** $L = \begin{pmatrix} -5/8 \\ 77/8 \end{pmatrix}$, that is, $l_1 = -\tfrac{5}{8}$ and $l_2 = \tfrac{77}{8}$.

**Topic:**
Observer gain via pole placement

### R4-079

**Question:**
A plant has control input $u$, measurable disturbance $d$ and output $y$. In the Laplace domain,

$$
Y(s) = P(s)\,U(s) + P_d(s)\,D(s),\qquad P(s) = \frac{s-a}{(s+1)^2},\qquad P_d(s) = \frac{(s-3)(s-4)}{(s+1)(s+5)(s+6)},
$$

where $a$ is a real parameter. The disturbance is measured and fed forward through a filter $F(s)$, so the control signal is $U(s) = F(s)\,D(s)$ (any feedback part of the controller is ignored here).

The **exact ideal feedforward** is the transfer function $F(s)$ that makes the transfer function from $d$ to $y$ identically zero.

When you test this $F(s)$, first cancel all common factors between its numerator and denominator. Then use these definitions:
- $F$ is **proper** if, after cancellation, the degree of its numerator is $\leq$ the degree of its denominator.
- $F$ is **stable** if, after cancellation, all of its poles lie in the open left half-plane $\operatorname{Re}(s) < 0$.

Find the complete set of all real values of $a$ for which the exact ideal feedforward $F(s)$ is both proper and stable. Give your answer as an exact set, for example a union of intervals and/or isolated points.

**Correct Answer:**
**Ideal feedforward.** The transfer function from $d$ to $y$ is $P F + P_d$. Setting it to zero gives $F = -P_d/P$:

$$
F(s) = -\frac{(s-3)(s-4)}{(s+1)(s+5)(s+6)}\cdot\frac{(s+1)^2}{s-a} = -\frac{(s-3)(s-4)(s+1)}{(s+5)(s+6)(s-a)}.
$$

**Properness.** In the generic case the numerator and denominator both have degree 3, so $F$ is proper.

Common factors can only occur in three cases:
- $a=3$ or $a=4$: one numerator factor cancels, leaving degree 2 over degree 2.
- $a=-1$: the factor $(s+1)$ cancels, leaving degree 2 over degree 2.

So $F$ is proper for every real $a$.

**Stability.** The poles are $-5$, $-6$ and $a$, unless $(s-a)$ cancels.

- **No cancellation** ($a\notin\{-1,3,4\}$): the pole at $s=a$ requires $a<0$. The value $a=0$ gives a pole at the origin, which is not in the open left half-plane, so it is excluded.
- **$a=-1$:** $F=-\dfrac{(s-3)(s-4)}{(s+5)(s+6)}$, which is stable. This value already lies in $a<0$.
- **$a=3$:** $F=-\dfrac{(s-4)(s+1)}{(s+5)(s+6)}$, which is stable.
- **$a=4$:** $F=-\dfrac{(s-3)(s+1)}{(s+5)(s+6)}$, which is stable.

For $a=3$ or $a=4$, the right-half-plane zero of $P$ is cancelled exactly by a right-half-plane zero of $P_d$, so it never becomes a feedforward pole. A quick answer of "$a<0$" misses these two isolated values.

Final result:
$$
\{a\in\mathbb{R} : a<0\}\ \cup\ \{3,\,4\} \;=\; (-\infty,0)\cup\{3,4\}.
$$

**Topic:**
Ideal disturbance feedforward properness and stability

### R4-080

**Question:**
A discrete-time plant and controller give the loop transfer function

$$
L(z) = K\,\frac{2z^2 + 1}{z^3 + \tfrac{1}{4}z^2 + \tfrac{9}{8}z},
$$

where $K$ is a real gain that may be positive, negative or zero. The loop is closed with negative unity feedback, so the closed-loop characteristic polynomial is $P(z) = \left(z^3 + \tfrac{1}{4}z^2 + \tfrac{9}{8}z\right) + K\,(2z^2+1)$.

The closed loop is called asymptotically stable when every root of $P(z)$ lies strictly inside the unit circle, $|z| < 1$.

Use the Jury (Schur–Cohn) stability conditions for a monic cubic to find the set of **all** real $K$ for which the closed loop is asymptotically stable. Give the answer as an exact set, written as a union of open intervals with exact rational endpoints. The set may contain more than one interval.

**Correct Answer:**
Write $P(z) = z^3 + a z^2 + b z + c$. Then

$a = \tfrac14 + 2K, \quad b = \tfrac98, \quad c = K.$

For a monic cubic, every root lies strictly inside the unit circle if and only if all four of these conditions hold:

1. $P(1) > 0$
2. $P(-1) < 0$
3. $|c| < 1$
4. $|b - ac| < 1 - c^2$

**Condition 1.** $P(1) = 1 + \tfrac14 + 2K + \tfrac98 + K = \tfrac{19}{8} + 3K > 0$, so $K > -\tfrac{19}{24}$.

**Condition 2.** $-P(-1) = 1 - a + b - c = \tfrac{15}{8} - 3K > 0$, so $K < \tfrac58$.

**Condition 3.** $-1 < K < 1$.

**Condition 4.** First compute $b - ac = \tfrac98 - \tfrac{K}{4} - 2K^2$. The condition splits into two inequalities.

- (4a) $(1 - c^2) - (b - ac) = K^2 + \tfrac{K}{4} - \tfrac18 = (K + \tfrac12)(K - \tfrac14) > 0$. This holds when $K < -\tfrac12$ or $K > \tfrac14$.
- (4b) $(1 - c^2) + (b - ac) = \tfrac{17}{8} - \tfrac{K}{4} - 3K^2 > 0$. This is equivalent to $24K^2 + 2K - 17 < 0$, which holds when $\frac{-1-\sqrt{409}}{24} < K < \frac{-1+\sqrt{409}}{24}$, that is, approximately $-0.8843 < K < 0.8010$.

**Intersection.** Conditions 1 and 2 give $-\tfrac{19}{24} < K < \tfrac58$. This interval lies inside the intervals from condition 3 and condition 4b, so those two conditions add nothing:

- $-\tfrac{19}{24} \approx -0.792 > -0.884$
- $\tfrac58 = 0.625 < 0.801$

Condition 4a removes the band $-\tfrac12 \leq K \leq \tfrac14$. At $K = 0$, for example, two roots satisfy $z^2 + \tfrac14 z + \tfrac98 = 0$, so $|z|^2 = \tfrac98 > 1$ and the loop is unstable.

The endpoints correspond to these crossings of the unit circle:

| Endpoint | What happens |
|---|---|
| $K = -\tfrac{19}{24}$ | a root at $z = 1$ |
| $K = \tfrac58$ | a root at $z = -1$ |
| $K = -\tfrac12$ and $K = \tfrac14$ | a complex pair crosses $|z| = 1$ |

Final result:
$$
K \in \left(-\tfrac{19}{24},\,-\tfrac12\right) \cup \left(\tfrac14,\,\tfrac58\right)
$$

**Topic:**
Jury test, disconnected gain stability set

### R4-081

**Question:**
A discrete-time unity-feedback loop runs at integer time steps $k = 0, 1, 2, \dots$ and consists of the following parts.

**Plant (before the output disturbance).** The plant state is $y_p$, with
$$
y_p[k+1] = 0.6\,y_p[k] + 0.2\,u[k], \qquad y_p[0] = 0,
$$
so its transfer function from $u$ to $y_p$ is $G(z) = \dfrac{0.2}{z - 0.6}$.

**Measured output.** The measured output is $y[k] = y_p[k] + d[k]$, where $d$ is an output disturbance step: $d[k] = 2$ for $k \geq 0$ and $d[k] = 0$ for $k < 0$.

**Error.** The reference is $r[k] = 0$ for all $k$. The error is defined with the sign convention
$$
e[k] = r[k] - y[k].
$$

**Controller (PI with a summing integrator).**
$$
s[k] = s[k-1] + e[k], \qquad s[-1] = 0,
$$
$$
u[k] = K_p\,e[k] + K_i\,s[k],
$$
with $K_p = 0.5$ and $K_i = 0.3$. Equivalently, the controller is $C(z) = K_p + K_i\,\dfrac{z}{z-1}$. Signals that are not otherwise specified are zero for $k < 0$.

Because the controller contains an integrator, $e[k] \to 0$. The question does **not** ask for that limit. Instead, define the **cumulative error**
$$
J = \sum_{k=0}^{\infty} e[k].
$$

First verify that the closed loop is asymptotically stable. Then give the exact value of $J$ as a rational number.

**Correct Answer:**
**Stability.** The loop gain is
$$
C(z)G(z) = \frac{(K_p+K_i)z - K_p}{z-1}\cdot\frac{0.2}{z-0.6}.
$$
The characteristic polynomial is
$$
(z-1)(z-0.6) + 0.2(0.8z - 0.5) = z^2 - 1.44z + 0.5.
$$
Its roots are $z = (1.44 \pm \sqrt{0.0736})/2 \approx 0.8556$ and $0.5844$. Both lie inside the unit circle, so the closed loop is asymptotically stable.

**Error transform.** With $r = 0$ and the disturbance at the output,
$$
E(z) = -\frac{D(z)}{1 + C(z)G(z)}, \qquad D(z) = \frac{2z}{z-1}.
$$
Multiply numerator and denominator by $(z-1)(z-0.6)$:
$$
E(z) = -\frac{2z(z-0.6)}{z^2 - 1.44z + 0.5}.
$$
The pole at $z = 1$ cancels, so all poles of $E(z)$ are inside the unit circle. Therefore $e[k]$ decays geometrically, the sum converges, and
$$
J = \sum_{k \geq 0} e[k] = E(1).
$$

**Evaluate.**
$$
E(1) = -\frac{2 \cdot 1 \cdot 0.4}{1 - 1.44 + 0.5} = -\frac{0.8}{0.06} = -\frac{40}{3}.
$$

**Cross-check via the integrator.** The integrator state is the running sum, $s[k] = \sum_{j=0}^{k} e[j]$, so $J = s_\infty$. In steady state $e = 0$, which requires $y_p = -2$. That needs
$$
u_\infty = -\frac{2}{G(1)} = -\frac{2}{0.5} = -4.
$$
Since $u_\infty = K_i s_\infty$, we get $s_\infty = -4/0.3 = -40/3$. This agrees.

In general $J = -d/(K_i G(1))$. Note two easy confusions:
- The steady-state error is $0$, which is not what is asked.
- The input-disturbance formula $-d/K_i = -20/3$ does not apply, because here the disturbance enters at the output.

**Final result:** $J = -\dfrac{40}{3}$ (approximately $-13.33$).

**Topic:**
Cumulative error with discrete PI control

### R4-082

**Question:**
A continuous-time plant is described by

$\dot{y}(t) = -(\ln 2)\, y(t) + (\ln 2)\, u(t)$

It is controlled by a computer through a zero-order hold (ZOH) and an ideal sampler, both synchronized with sample period $h = 1$ s. Write $y[k] = y(kh)$, and let $u(t) = u[k]$ for $kh \leq t < (k+1)h$.

The discrete PI controller is

$u[k] = K_p\, e[k] + K_i \sum_{j=0}^{k-1} e[j], \qquad e[k] = r[k] - y[k],$

so its transfer function is $C(z) = K_p + \dfrac{K_i}{z-1}$. The loop uses unity negative feedback.

The closed loop is called asymptotically stable if every closed-loop pole of the sampled system, meaning every root of the closed-loop characteristic polynomial in $z$, lies strictly inside the unit circle $|z| < 1$. A pole exactly on $|z| = 1$ counts as not asymptotically stable.

Fix $K_p = 4$. Find the set of all real values of $K_i$ for which the sampled closed loop is asymptotically stable. Give the answer as an exact interval and state explicitly whether each endpoint is included or excluded.

**Correct Answer:**
**ZOH discretization.** With $a = \ln 2$ and $h = 1$:

$\Phi = e^{-ah} = 1/2$, and $\Gamma = \int_0^h e^{-a\tau} a\, d\tau = 1 - e^{-ah} = 1/2$.

So $y[k+1] = \tfrac12 y[k] + \tfrac12 u[k]$, which gives $G(z) = \dfrac{0.5}{z - 0.5}$.

**Characteristic polynomial.** The loop transfer function is

$L(z) = \dfrac{K_p(z-1) + K_i}{z-1}\cdot\dfrac{0.5}{z-0.5}$

so the closed-loop characteristic polynomial is

$P(z) = (z-1)(z-0.5) + 0.5\big(K_p(z-1) + K_i\big) = z^2 + (0.5K_p - 1.5)\,z + (0.5 - 0.5K_p + 0.5K_i).$

With $K_p = 4$ this becomes $P(z) = z^2 + 0.5z + (0.5K_i - 1.5)$.

For the record, $L(z)$ has no cancellation on or outside the unit circle when $K_i \neq 0$. The only possible cancellation is at $z = 0.5$, when $K_i = 2$, and that point lies strictly inside the circle. So the roots of $P$ are exactly the closed-loop poles.

**Jury / Schur–Cohn conditions for $z^2 + a_1 z + a_0$.** The roots lie strictly inside the unit circle if and only if all three of these hold strictly:

1. $P(1) > 0$: $1 + 0.5 + 0.5K_i - 1.5 = 0.5K_i > 0$, so $K_i > 0$.
2. $P(-1) > 0$: $1 - 0.5 + 0.5K_i - 1.5 = 0.5K_i - 1 > 0$, so $K_i > 2$.
3. $|a_0| < 1$: $-1 < 0.5K_i - 1.5 < 1$, so $1 < K_i < 5$.

The intersection of the three conditions is $2 < K_i < 5$.

**Endpoints.**
- At $K_i = 2$: $P(z) = z^2 + 0.5z - 0.5 = (z+1)(z-0.5)$. There is a pole at $z = -1$, on the unit circle, so this endpoint is excluded.
- At $K_i = 5$: $P(z) = z^2 + 0.5z + 1$. The roots are complex with $|z|^2 = 1$, so they are on the unit circle and this endpoint is excluded.

**Final result:** $K_i \in (2,\ 5)$, i.e. $2 < K_i < 5$, with both endpoints excluded.

**Topic:**
Discrete PI stability range, ZOH plant

### R4-083

**Question:**
A continuous-time plant has transfer function

$$
G(s) = \frac{3\,e^{-s}}{s^2},
$$

which is a double integrator with gain 3 and a pure input time delay of $\tau = 1$ s. Time is in seconds.

The plant is driven by a zero-order hold:

- $u(t) = u(kh)$ for $kh \leq t < (k+1)h$.
- The sampling period is $h = 2$ s, so the delay equals exactly half a sampling period.
- The output $y(t)$ is sampled at $t = kh$, synchronously with the hold.
- The plant is at rest for $t \leq 0$, with $u(t) = 0$ for $t < 0$.

The pulse transfer function $H(z)$ is defined by $Y(z) = H(z)\,U(z)$. Here $Y(z) = \sum_{k \geq 0} y(kh) z^{-k}$ and $U(z) = \sum_{k \geq 0} u(kh) z^{-k}$.

Determine $H(z)$ exactly. Give it as a ratio of polynomials in $z$ with exact rational coefficients. Factor the denominator completely.

**Correct Answer:**
**Method: state-space sampling with a fractional delay.**

Write $\tau = (d-1)h + \tau'$ with $0 < \tau' \leq h$. This gives $d = 1$ and $\tau' = 1$.

Define $T = h - \tau' = 1$. Over each sampling interval, the delayed input equals $u(kh-h)$ on $[kh, kh+\tau')$. It equals $u(kh)$ on $[kh+\tau', kh+h)$.

The plant is $\dot x_1 = x_2$, $\dot x_2 = 3u$, $y = x_1$. So $A = \begin{pmatrix}0&1\\0&0\end{pmatrix}$, $B = \begin{pmatrix}0\\3\end{pmatrix}$ and $C = (1\;\;0)$.

**Discrete-time matrices.**

$$
\Phi = e^{Ah} = \begin{pmatrix}1 & 2\\ 0 & 1\end{pmatrix}.
$$

We need $\int_0^{\sigma} e^{As}B\,ds = \begin{pmatrix} 3\sigma^2/2 \\ 3\sigma\end{pmatrix}$.

- $\Gamma_0 = \int_0^{T} e^{As}B\,ds = \begin{pmatrix}3/2\\3\end{pmatrix}$, using $T = 1$.
- $\Gamma_1 = e^{AT}\int_0^{\tau'} e^{As}B\,ds = \begin{pmatrix}1&1\\0&1\end{pmatrix}\begin{pmatrix}3/2\\3\end{pmatrix} = \begin{pmatrix}9/2\\3\end{pmatrix}$.

The sampled model is therefore

$$
x(kh+h) = \Phi x(kh) + \Gamma_0 u(kh) + \Gamma_1 u(kh-h),
$$

and

$$
H(z) = C(zI-\Phi)^{-1}\left(\Gamma_0 + \Gamma_1 z^{-1}\right).
$$

**Resolvent.**

$$
(zI-\Phi)^{-1} = \frac{1}{(z-1)^2}\begin{pmatrix} z-1 & 2\\ 0 & z-1\end{pmatrix},
$$

so

$$
C(zI-\Phi)^{-1} = \frac{\big(z-1,\;\; 2\big)}{(z-1)^2}.
$$

Apply this row to each input matrix:

$$
C(zI-\Phi)^{-1}\Gamma_0 = \frac{\tfrac32(z-1)+6}{(z-1)^2} = \frac{\tfrac32 z + \tfrac92}{(z-1)^2}
$$

$$
C(zI-\Phi)^{-1}\Gamma_1 = \frac{\tfrac92(z-1)+6}{(z-1)^2} = \frac{\tfrac92 z + \tfrac32}{(z-1)^2}
$$

**Combine.**

$$
H(z) = \frac{z\left(\tfrac32 z+\tfrac92\right) + \tfrac92 z + \tfrac32}{z(z-1)^2} = \frac{\tfrac32 z^2 + 9z + \tfrac32}{z(z-1)^2}.
$$

**Checks.**

- At $z = 1$ the numerator equals $12 = 3h^2$. This matches the delay-free result $3h^2(z+1)/(2(z-1)^2)$ evaluated at $z = 1$.
- First pulse-response samples: $y(h) = \tfrac32\big[(h-\tau)^2\big] = \tfrac32$ and $y(2h) = \tfrac32\big[(2h-\tau)^2 - (h-\tau)^2\big] = 12$.
- The series expansion of $H(z)$ gives $\tfrac32 z^{-1} + 12 z^{-2} + \dots$, which agrees.

Final result:

$$
H(z) = \frac{3\,(z^2+6z+1)}{2\,z\,(z-1)^2} = \frac{1.5z^2 + 9z + 1.5}{z^3 - 2z^2 + z}.
$$

**Topic:**
Modified z-transform, delayed double integrator

### R4-084

**Question:**
A continuous-time signal

$$
x(t) = 3\sin\left(2\pi \cdot 263\, t + \frac{\pi}{5}\right)
$$

($t$ in seconds, frequency in Hz) is sampled by an ideal sampler with sampling frequency $f_s = 100$ Hz, which gives the sequence $x[k] = x(kT)$ for $k = 0, 1, 2, \dots$ with $T = 1/f_s$.

Write the sampled sequence in the canonical alias form

$$
x[k] = A\cos\left(2\pi f_a\, kT + \theta\right) \quad \text{for all integers } k \geq 0,
$$

using these conventions:
- the amplitude satisfies $A > 0$;
- the apparent (alias) frequency satisfies $0 \leq f_a \leq f_s/2$, in Hz;
- the phase satisfies $-\pi < \theta \leq \pi$, in radians;
- the representation uses a cosine, not a sine.

With these conventions the triple $(A, f_a, \theta)$ is unique for this signal. Give the exact values of $A$, $f_a$ (in Hz), and $\theta$ (in radians, as an exact rational multiple of $\pi$).

**Correct Answer:**
**Reduce the frequency modulo the sampling rate.**
At $t = kT = k/100$, the argument of the sine is $2\pi \cdot 2.63\,k + \pi/5$. Since $2.63k = 3k - 0.37k$ and $3k$ is an integer, the term $2\pi \cdot 3k$ can be dropped:

$$
x[k] = 3\sin\left(-2\pi \cdot 0.37\,k + \frac{\pi}{5}\right).
$$

The normalized frequency $0.63$ lies above the Nyquist value $0.5$. So the alias folds to $1 - 0.63 = 0.37$ cycles per sample, which is $f_a = 0.37 f_s = 37$ Hz. Because $0 < 37 < 50$, the representation is unique. The folding reverses the sign of the time-dependent term.

**Convert to a cosine with a positive frequency term.**
Let $w = 2\pi \cdot 0.37\,k = 2\pi \cdot 37\, kT$. Using $\sin u = \cos(u - \pi/2)$:

$$
x[k] = 3\cos\left(-w + \frac{\pi}{5} - \frac{\pi}{2}\right) = 3\cos\left(-w - \frac{3\pi}{10}\right).
$$

Cosine is even, so this equals $3\cos\left(w + \frac{3\pi}{10}\right)$.

**Check the conventions.**
- $A = 3 > 0$.
- $f_a = 37 \in [0, 50]$.
- $\theta = 3\pi/10 \in (-\pi, \pi]$.

The frequency is strictly inside $(0, f_s/2)$, and $A$ is fixed positive. Under those conditions the phase is unique modulo $2\pi$, and the range condition makes it unique outright.

Final result:

$$
A = 3,\qquad f_a = 37\ \text{Hz},\qquad \theta = \frac{3\pi}{10}\ \text{rad}
$$

so that $x[k] = 3\cos\left(2\pi\cdot 37\,kT + \frac{3\pi}{10}\right)$.

**Topic:**
Aliased frequency and phase of sampled sinusoid

### R4-085

**Question:**
A plant is controlled by a computer with sampling period $h = 0.1$ s. The control signal is applied through a zero-order hold, so $u(t) = u(k)$ for $kh \leq t < (k+1)h$, and the output is sampled as $y(k) = y(kh)$.

Without its transport delay, the ZOH-sampled plant has the pulse transfer function

$$
G_0(z) = \frac{0.2z^2 + 0.5z - 0.1}{z^3 - 1.2z^2 + 0.47z - 0.06} = \frac{0.2z^2 + 0.5z - 0.1}{(z-0.5)(z-0.4)(z-0.3)}.
$$

The plant also has a pure transport delay of exactly $0.2$ s on its input. Because this delay is an integer multiple of $h$, the complete sampled plant is $G(z) = z^{-2}G_0(z)$.

The loop uses unity negative feedback: $e(k) = r(k) - y(k)$ and $U(z) = C(z)E(z)$, where $C(z)$ is a causal linear time-invariant controller. The controller is designed to meet all of the following requirements:

1. The closed loop is internally stable.
2. The transfer functions from $r$ to $y$ and from $r$ to $u$ are both polynomials in $z^{-1}$. This means the loop is deadbeat and ripple-free: after a step in $r$, both $y$ and $u$ become constant after finitely many samples.
3. For a step in $r$, the steady-state error is zero.
4. Among all designs satisfying 1–3, the polynomial from $r$ to $y$ has the least possible degree in $z^{-1}$.

All signals and states are zero for $k < 0$. A unit step is applied at $k = 0$, so $r(k) = 1$ for $k \geq 0$.

(a) Give the smallest integer $k^\ast$ such that $e(k) = 0$ for all $k \geq k^\ast$.

(b) Give the exact values, as fractions, of $u(0)$, $u(1)$, $u(2)$ and $u(3)$.

**Correct Answer:**
**Write the plant in powers of $z^{-1}$.**

$G_0$ has relative degree 1, which is the one-sample delay introduced by the ZOH:

$$
G_0 = \frac{z^{-1}B'(z^{-1})}{A(z^{-1})},
$$

with

- $B'(z^{-1}) = 0.2 + 0.5z^{-1} - 0.1z^{-2}$
- $A(z^{-1}) = 1 - 1.2z^{-1} + 0.47z^{-2} - 0.06z^{-3}$

Including the transport delay gives

$$
G = \frac{z^{-3}B'(z^{-1})}{A(z^{-1})}.
$$

$A$ and $B'$ are coprime: the roots of $B'$ (in $z$) are $\approx 0.186$ and $-2.686$, and neither is a plant pole.

**Find the closed-loop transfer functions.**

Let $T = Y/R$. Then $U/R = T/G = T\,A/(z^{-3}B')$.

- Requirement 2 says $T$ is a polynomial and $TA/(z^{-3}B')$ is a polynomial. Since $A$ and $B'$ are coprime, $z^{-3}B'$ must divide $T$. So $T = z^{-3}B'(z^{-1})Q(z^{-1})$ for some polynomial $Q$.
- Requirement 3 says $T(1) = 1$, so $Q(1) = 1/B'(1)$.
- Requirement 4 (least degree) makes $Q$ the constant $1/B'(1)$.

Here $B'(1) = 0.2 + 0.5 - 0.1 = 0.6$. Therefore

$$
T = \frac{z^{-3}(0.2 + 0.5z^{-1} - 0.1z^{-2})}{0.6}, \qquad \frac{U}{R} = \frac{A(z^{-1})}{0.6}.
$$

The resulting controller is $C = \dfrac{T}{G(1-T)} = \dfrac{A}{0.6 - z^{-3}B'}$.

- It is causal, because the constant term of the denominator is $0.6 \neq 0$.
- It cancels only the stable plant poles $0.5$, $0.4$ and $0.3$.
- All closed-loop maps are either FIR or have poles at those stable points, so the loop is internally stable.

**(a) Count the samples.**

The impulse response of $T$ is zero for $k \leq 2$, and then

$$
t_3 = \tfrac{0.2}{0.6} = \tfrac{1}{3}, \qquad t_4 = \tfrac{5}{6}, \qquad t_5 = -\tfrac{1}{6}.
$$

The step response is the running sum of these:

| $k$ | 0 | 1 | 2 | 3 | 4 | 5 and later |
|---|---|---|---|---|---|---|
| $y(k)$ | 0 | 0 | 0 | $1/3$ | $7/6$ | $1$ |

So $e(4) = -1/6 \neq 0$, and $e(k) = 0$ for all $k \geq 5$.

The count is a sum of separate contributions:

- 1 sample from the ZOH,
- 2 samples from the transport delay,
- 2 samples from the degree of the numerator polynomial $B'$, which cannot be cancelled in a ripple-free design.

This gives $1 + 2 + 2 = 5$.

**(b) Compute the first control values.**

$u(k)$ is the running sum of the coefficients of $A$, divided by $0.6$:

- $u(0) = 1/0.6 = 5/3$
- $u(1) = (1 - 1.2)/0.6 = -1/3$
- $u(2) = (1 - 1.2 + 0.47)/0.6 = 9/20$
- $u(3) = (1 - 1.2 + 0.47 - 0.06)/0.6 = 7/20$

The control stays at $u(k) = 7/20$ for all $k \geq 3$. This equals $A(1)/B'(1)$, which is consistent with $y \to 1$.

**Final result:** $k^\ast = 5$; $u(0) = 5/3$, $u(1) = -1/3$, $u(2) = 9/20$, $u(3) = 7/20$.

**Topic:**
Ripple-free deadbeat control with delay

### R4-086

**Question:**
Consider the autonomous linear system $\dot{x} = A x$ with $x \in \mathbb{R}^2$ and

$A = \begin{pmatrix} 0 & 1 \\ -2 & -3 \end{pmatrix}$.

Consider the quadratic Lyapunov function candidate $V(x) = x^T P x$ with

$P = \begin{pmatrix} p & 1 \\ 1 & 2 \end{pmatrix}$,

where $p$ is a real parameter.

Definition: $V$ is a *strict Lyapunov function* for this system if both of the following hold:

1. $V(x) > 0$ for all $x \neq 0$.
2. $\dot{V}(x) = \frac{d}{dt}V(x(t)) < 0$ along trajectories of $\dot{x} = Ax$, for all $x \neq 0$.

Find **all** real values of $p$ for which $V$ is a strict Lyapunov function. Give your answer as a set, such as an interval, with exact endpoints in simplest radical form. State whether each endpoint is included.

**Correct Answer:**
**Derivative of V.** Along trajectories,

$\dot{V} = \dot{x}^T P x + x^T P \dot{x} = x^T (A^T P + P A) x = x^T Q x$.

So condition 2 holds exactly when $Q = A^T P + PA$ is negative definite. Condition 1 holds exactly when $P$ is positive definite.

**Compute Q.**

$PA = \begin{pmatrix} p & 1 \\ 1 & 2 \end{pmatrix}\begin{pmatrix} 0 & 1 \\ -2 & -3 \end{pmatrix} = \begin{pmatrix} -2 & p-3 \\ -4 & -5 \end{pmatrix}$

$A^T P = (PA)^T = \begin{pmatrix} -2 & -4 \\ p-3 & -5 \end{pmatrix}$

$Q = \begin{pmatrix} -4 & p-7 \\ p-7 & -10 \end{pmatrix}$

**Negative definiteness of Q.** Apply Sylvester's criterion to $-Q$. The first leading minor is $4 > 0$. The determinant condition is

$\det(-Q) = 40 - (p-7)^2 > 0 \iff |p-7| < \sqrt{40} = 2\sqrt{10}$,

so $7 - 2\sqrt{10} < p < 7 + 2\sqrt{10}$.

**Positive definiteness of P.** We need $p > 0$ and $\det P = 2p - 1 > 0$, so $p > 1/2$.

Since $7 - 2\sqrt{10} \approx 0.6754 > 1/2$, this condition is already implied by the condition on $Q$. This is consistent with Lyapunov theory: $A$ is Hurwitz (its eigenvalues are $-1$ and $-2$), so any symmetric $P$ with $A^TP + PA < 0$ must be positive definite.

**Endpoints.** At $p = 7 \pm 2\sqrt{10}$ we have $\det Q = 0$, so $Q$ is only negative semidefinite. Then $\dot{V} = 0$ for nonzero $x$ in the null space of $Q$, so condition 2 fails. Both endpoints are excluded.

A single convenient choice such as $p = 7$, which makes $Q$ diagonal, is only one member of this family.

Final result:

$\{p : 7 - 2\sqrt{10} < p < 7 + 2\sqrt{10}\}$, i.e. the open interval $(7 - 2\sqrt{10},\ 7 + 2\sqrt{10}) \approx (0.6754,\ 13.32)$. Both endpoints are excluded.

**Topic:**
Parameter range for quadratic Lyapunov function

### R4-087

**Question:**
Consider the autonomous nonlinear system

$$
\dot x_1 = -x_1 + x_1 x_2, \qquad \dot x_2 = -x_2 + x_1^2,
$$

with state $x = (x_1, x_2) \in \mathbb{R}^2$. It has an equilibrium at the origin. Take the quadratic Lyapunov function candidate $V(x) = x_1^2 + x_2^2$. For a constant $c > 0$, define the **closed** sublevel set

$$
\Omega_c = \{\, x \in \mathbb{R}^2 : V(x) \leq c \,\}.
$$

Here $\dot V(x) = \nabla V(x)\cdot f(x)$ is the derivative of $V$ along trajectories.

Determine the set of **all** values $c > 0$ such that $\dot V(x) < 0$ (strictly) for every $x \in \Omega_c$ with $x \neq 0$. (Each such $\Omega_c$ is then a certified estimate of the region of attraction of the origin.) Give your answer as an exact interval, and state explicitly whether each endpoint is included.

**Correct Answer:**
**Step 1: compute $\dot V$.**

$$
\dot V = 2x_1(-x_1 + x_1x_2) + 2x_2(-x_2 + x_1^2) = -2x_1^2 - 2x_2^2 + 4x_1^2 x_2 .
$$

Near the origin the quadratic part $-2(x_1^2+x_2^2)$ dominates, so $\dot V<0$ on small punctured neighbourhoods. The admissible $c$ therefore form an interval starting at $0$. Because the sets $\Omega_c$ are nested, the admissible $c$ are exactly those with $\Omega_c$ disjoint from the "bad" set $B=\{x\neq 0:\dot V(x)\geq 0\}$.

**Step 2: describe the bad set.**

$\dot V \geq 0 \iff 2x_1^2x_2 \geq x_1^2 + x_2^2 \iff x_1^2(2x_2-1)\geq x_2^2$.

For $x\neq 0$ this requires $x_2 > 1/2$ and $x_1^2 \geq \dfrac{x_2^2}{2x_2-1}$.

**Step 3: find the smallest value of $V$ on $B$.**

For fixed $x_2>1/2$, $V$ is smallest at $x_1^2 = x_2^2/(2x_2-1)$, which is the curve $\dot V=0$. On that curve

$$
V = \frac{x_2^2}{2x_2-1} + x_2^2 = \frac{2x_2^3}{2x_2-1}.
$$

Its derivative is

$$
\frac{d}{dx_2}\frac{2x_2^3}{2x_2-1} = \frac{2x_2^2(4x_2-3)}{(2x_2-1)^2}.
$$

This is zero at $x_2 = 3/4$, and the point is a minimum because $V\to\infty$ as $x_2\to 1/2^+$ and as $x_2\to\infty$. There $x_1^2 = (9/16)/(1/2) = 9/8$, and

$$
c^* = \min_{B} V = \frac{2(27/64)}{1/2} = \frac{27}{16}.
$$

The minimum is attained at the two points $x=(\pm \tfrac{3}{2\sqrt2}, \tfrac34)$, where $\dot V = 0$ exactly.

(Equivalently, in polar form $\dot V/r^2 = -2 + 4r\cos^2\theta\sin\theta$. Maximising $\cos^2\theta\sin\theta$ gives $2/(3\sqrt3)$, so $r_{\min}^2 = 1/(4\cdot 4/27) = 27/16$.)

**Step 4: decide the endpoints.**

- For $0<c<27/16$: every $x\neq0$ in $\Omega_c$ has $V(x)\leq c<27/16=\min_B V$. So $x\notin B$, i.e. $\dot V(x)<0$. These $c$ are admissible.
- For $c = 27/16$: the closed set $\Omega_{27/16}$ contains $(\pm\tfrac{3}{2\sqrt2},\tfrac34)$, where $\dot V = 0$, which is not strictly negative. So $c = 27/16$ is **not** admissible.
- For $c>27/16$: $\Omega_c$ contains those points too, so these $c$ fail as well.
- $c=0$ is excluded by hypothesis.

(For comparison, the nonzero equilibria $(\pm1,1)$ lie at $V=2>27/16$, which is consistent.)

Final result:

$$
\{c : 0 < c < \tfrac{27}{16}\} = \left(0, \tfrac{27}{16}\right).
$$

Both endpoints are excluded. The supremum $27/16 = 1.6875$ is not attained.

**Topic:**
Lyapunov level-set region of attraction

### R4-089

**Question:**
Consider the scalar plant

$$
\dot x(t) = a\,x(t) + b\,u(t), \qquad a = 3,\; b = 2,
$$

with state $x(t)\in\mathbb{R}$ and input $u(t)\in\mathbb{R}$. The cost to be minimized is the infinite-horizon quadratic cost

$$
J = \int_0^\infty \big( q\,x(t)^2 + r\,u(t)^2 \big)\,dt, \qquad q = 5,\; r = 4.
$$

The controller is static state feedback $u = -Kx$. Use the convention that the optimal gain is $K = r^{-1} b P$, where $P$ is the stabilizing solution of the algebraic Riccati equation

$$
2aP - \frac{b^2}{r}P^2 + q = 0.
$$

"Stabilizing" means the solution for which $a - bK < 0$. Define the loop transfer function obtained by breaking the loop at the plant input as

$$
L(s) = K\,(s-a)^{-1}\,b,
$$

so the return difference is $1 + L(s)$.

Give each answer as an exact closed-form expression. Where a decimal is also requested, give it to 4 significant figures.

(a) Find the stabilizing Riccati solution $P$. Note that the Riccati equation has two roots. State which one you keep and why.

(b) Find the optimal gain $K$, both exactly and as a decimal to 4 significant figures.

(c) Find the closed-loop pole $a - bK$.

(d) Find $|1+L(j\omega)|^2$ as an explicit rational function of the real frequency $\omega$. Use it to verify the return-difference inequality $|1+L(j\omega)| \geq 1$ for all real $\omega$. State whether equality is attained at any finite $\omega$.

**Correct Answer:**
**(a)** Substitute the numbers. We have $b^2/r = 4/4 = 1$, so the Riccati equation becomes

$$
6P - P^2 + 5 = 0 \;\Longleftrightarrow\; P^2 - 6P - 5 = 0.
$$

The quadratic formula gives

$$
P = \frac{6 \pm \sqrt{36 + 20}}{2} = 3 \pm \sqrt{14}.
$$

The root $3 - \sqrt{14} \approx -0.742$ gives $K = (3-\sqrt{14})/2$. The closed-loop pole is then $a - bK = 3 - (3-\sqrt{14}) = +\sqrt{14} > 0$, which is unstable, so we reject it. It is also negative, so it cannot be a cost matrix. We keep

$$
P = 3 + \sqrt{14} \approx 6.742.
$$

**(b)** The gain is

$$
K = \frac{bP}{r} = \frac{2(3+\sqrt{14})}{4} = \frac{3+\sqrt{14}}{2} \approx 3.371.
$$

**(c)** The closed-loop pole is

$$
a - bK = 3 - (3 + \sqrt{14}) = -\sqrt{14} \approx -3.742.
$$

This is stable. As a check, $-\sqrt{a^2 + b^2 q/r} = -\sqrt{9+5} = -\sqrt{14}$.

**(d)** First form the return difference:

$$
1 + L(s) = 1 + \frac{bK}{s-a} = \frac{s - a + bK}{s - a} = \frac{s + \sqrt{14}}{s - 3}.
$$

Then evaluate its squared magnitude on the imaginary axis:

$$
|1+L(j\omega)|^2 = \frac{\omega^2 + 14}{\omega^2 + 9} = 1 + \frac{5}{\omega^2 + 9}.
$$

This agrees with the general identity $|1+L|^2 = 1 + (q/r)\,|b/(j\omega - a)|^2 = 1 + \frac{5}{4}\cdot\frac{4}{\omega^2+9}$.

The term $5/(\omega^2+9)$ is strictly positive for every real $\omega$. Therefore $|1+L(j\omega)|^2 > 1$, so $|1+L(j\omega)| \geq 1$ holds, and in fact strictly. Equality is not attained at any finite $\omega$; the magnitude only tends to 1 as $\omega \to \infty$. At $\omega = 0$ the magnitude is $\sqrt{14}/3 \approx 1.247$.

Final result:
- $P = 3 + \sqrt{14}$
- $K = (3+\sqrt{14})/2 \approx 3.371$
- Closed-loop pole $= -\sqrt{14}$
- $|1+L(j\omega)|^2 = (\omega^2+14)/(\omega^2+9) > 1$ for all real $\omega$, with no finite $\omega$ giving equality.

**Topic:**
Scalar LQR and return-difference check

### R4-090

**Question:**
A scalar quantity drifts as a discrete-time random walk and is measured with additive noise:

$x_{k+1} = x_k + w_k, \qquad y_k = x_k + v_k,$

where $w_k$ and $v_k$ are mutually independent, zero-mean, white Gaussian sequences that are independent of $x_0$. Their variances are $\mathrm{E}[w_k^2] = Q = 2$ and $\mathrm{E}[v_k^2] = R$, with $R > 0$ not yet chosen.

The state is estimated with the standard predictor–corrector Kalman filter:

- **Gain:** $L_k = \dfrac{P_k^-}{P_k^- + R}$
- **Measurement update:** $\hat x_{k|k} = \hat x_{k|k-1} + L_k\,(y_k - \hat x_{k|k-1})$
- **Posterior error variance:** $P_k = (1 - L_k)\,P_k^-$
- **Prediction:** $\hat x_{k+1|k} = \hat x_{k|k}$, with $P_{k+1}^- = P_k + Q$

Here $P_k^- = \mathrm{E}[(x_k - \hat x_{k|k-1})^2]$ is the a priori (predicted) error variance and $P_k = \mathrm{E}[(x_k - \hat x_{k|k})^2]$ is the a posteriori (filtered) error variance. For any initial $P_0^- \geq 0$, these quantities converge as $k \to \infty$ to steady-state values $L_\infty$, $P_\infty^-$ and $P_\infty$.

A designer can choose the sensor, and therefore $R$. The steady-state filter must satisfy all of the following:

1. $\tfrac{1}{3} \leq L_\infty \leq \tfrac{1}{2}$
2. $P_\infty \leq 3$

Find the set of **all** values $R > 0$ for which both requirements hold. Give the answer as an exact set, for example an interval with exact endpoints.

**Correct Answer:**
**Steady-state Riccati equation.** In steady state, $P^- = P + Q$ and $P = P^- - \dfrac{(P^-)^2}{P^- + R}$. Substituting gives

$\dfrac{(P^-)^2}{P^- + R} = Q \quad\Longleftrightarrow\quad (P^-)^2 - Q P^- - Q R = 0.$

This quadratic has one positive root and one negative root. Only the positive root is a variance and is the limit of the recursion:

$P_\infty^- = \dfrac{Q + \sqrt{Q^2 + 4QR}}{2}.$

With $Q = 2$, define $s = \sqrt{1 + 2R}$, so $s > 1$. Then $P_\infty^- = 1 + s$.

**Gain.** From the Riccati equation, $P^- + R = (P^-)^2 / Q$. Therefore

$L_\infty = \dfrac{P^-_\infty}{P^-_\infty + R} = \dfrac{Q}{P_\infty^-} = \dfrac{2}{1 + s}.$

**Posterior variance.** $P_\infty = P_\infty^- - Q = s - 1$.

All three quantities are monotone in $R$, through $s$. Each requirement can now be solved for $s$, and then for $R = (s^2 - 1)/2$:

- $L_\infty \leq \tfrac{1}{2}$ means $\tfrac{2}{1+s} \leq \tfrac{1}{2}$, so $s \geq 3$, so $R \geq 4$.
- $L_\infty \geq \tfrac{1}{3}$ means $\tfrac{2}{1+s} \geq \tfrac{1}{3}$, so $s \leq 5$, so $R \leq 12$.
- $P_\infty \leq 3$ means $s - 1 \leq 3$, so $s \leq 4$, so $R \leq 15/2$.

Intersecting these gives $4 \leq R \leq 15/2$. The upper limit comes from the variance requirement, and the requirement $L_\infty \geq 1/3$ is inactive.

Values at the endpoints:

- At $R = 4$: $L_\infty = 1/2$ and $P_\infty = 2$.
- At $R = 15/2$: $L_\infty = 2/5$ and $P_\infty = 3$.

**Final answer:** $R \in [\,4,\ 15/2\,]$, that is, all $R$ with $4 \leq R \leq 7.5$.

**Topic:**
Steady-state Kalman gain design range

### R4-091

**Question:**
A pendulum consists of a point mass $m = 1\ \text{kg}$ on a massless rigid rod of length $\ell = 2\ \text{m}$. It swings in a vertical plane about a frictional pivot. Take $g = 9.81\ \text{m/s}^2$.

**Conventions**

- The angle $\theta$ (rad) is measured from the **downward** vertical. $\theta = 0$ is the hanging position, and $\theta$ increases counterclockwise.
- The pivot exerts a viscous friction torque $-c\,\dot\theta$ with $c = 0.8\ \text{N·m·s/rad}$.
- There is no other input.

The equation of motion is

$$
m\ell^2\,\ddot\theta = -m g \ell \sin\theta - c\,\dot\theta .
$$

Consider the upright equilibrium $\theta = \pi$, $\dot\theta = 0$. Define the deviation state $x = (x_1, x_2) = (\theta - \pi,\ \dot\theta)$ and linearize the dynamics about this equilibrium to get $\dot x = A x$.

(a) Give the matrix $A$ with exact numerical entries.

(b) Give **all** eigenvalues of $A$. State them as an exact expression and also as decimals to 4 significant figures.

(c) Classify the equilibrium of the linearized system. Your answer must say:
- whether it is asymptotically stable, marginally stable or unstable;
- the phase-plane type, chosen from: stable node, stable focus, center, unstable node, unstable focus, saddle.

**Correct Answer:**
**Linearizing about the upright equilibrium**

Write $\theta = \pi + x_1$. Then

$$
\sin\theta = \sin(\pi + x_1) = -\sin x_1 \approx -x_1 .
$$

The sign flip comes from the downward-vertical angle convention. Substituting into the equation of motion gives

$$m\ell^2\,\ddot x_1 = m g \ell\, x_1 - c\,\dot x_1
\quad\Longrightarrow\quad
\ddot x_1 = \frac{g}{\ell}\,x_1 - \frac{c}{m\ell^2}\,\dot x_1 .$$

With the given numbers:

- $g/\ell = 9.81/2 = 4.905$
- $c/(m\ell^2) = 0.8/4 = 0.2$

**(a)**

$$
A = \begin{pmatrix} 0 & 1 \\ 4.905 & -0.2 \end{pmatrix}.
$$

**(b)** The characteristic polynomial is

$$
\lambda^2 + 0.2\,\lambda - 4.905 = 0 .
$$

Solving it:

$$
\lambda = -0.1 \pm \sqrt{0.01 + 4.905} = -0.1 \pm \sqrt{4.915}, \qquad \sqrt{4.915} \approx 2.216980 .
$$

So the two eigenvalues are:

- $\lambda_1 = -0.1 + \sqrt{4.915} \approx 2.116980$
- $\lambda_2 = -0.1 - \sqrt{4.915} \approx -2.316980$

**(c)** Both eigenvalues are real and have opposite signs. Equivalently, $\det A = -4.905 < 0$.

- The equilibrium is unstable. Friction does not stabilize it, because it only shifts both eigenvalues left by $0.1$.
- The phase-plane type is a saddle.

A common error is to use $\sin\theta \approx \theta$ about $\theta = \pi$. That gives $\lambda = -0.1 \pm j\,2.2125$, which wrongly predicts a stable focus.

Final result:

$$
A = \begin{pmatrix} 0 & 1 \\ 4.905 & -0.2 \end{pmatrix}
$$

The eigenvalues are $\{-0.1 + \sqrt{4.915},\ -0.1 - \sqrt{4.915}\} \approx \{2.117,\ -2.317\}$.

The upright equilibrium is **unstable**, of type **saddle**.

**Topic:**
Upright pendulum linearization with friction

### R4-092

**Question:**
A unity-negative-feedback loop has reference $r=0$, error $e=-y$, and control signal $u$ produced by a symmetric relay with hysteresis acting on $e$. The relay output is $u=+d$ when $e > h$, $u=-d$ when $e < -h$, and otherwise $u$ keeps its previous value. Here $d=0.25$ and $h=0.9$. The plant is

$$
G(s)=\frac{Y(s)}{U(s)}=\frac{1}{s\,(s^2+0.2\,s+1)}.
$$

For a sinusoidal input $e=a\sin\omega t$ with $a \geq h$, the describing function of this relay is

$$
N(a)=\frac{4d}{\pi a}\left(\sqrt{1-\frac{h^2}{a^2}}-i\,\frac{h}{a}\right).
$$

The describing-function method predicts a limit cycle of amplitude $a$ and frequency $\omega>0$ whenever $G(i\omega)=-1/N(a)$.

Classify each predicted limit cycle with the following criterion. For a given $a$, treat $N(a)$ as a constant complex gain. Call the point $-1/N(a)$ "unstable" if the polynomial $s(s^2+0.2s+1)+N(a)$ has at least one root with positive real part, and "stable" otherwise. Equivalently, the point is "unstable" if it is encircled by the Nyquist curve of $G$, with the contour indented to the right around $s=0$. A predicted limit cycle is stable if $-1/N(a)$ is "unstable" for amplitudes slightly below it and "stable" for amplitudes slightly above it. It is unstable if the reverse holds.

How many limit cycles does the describing-function method predict? State the stability of each one, listed in order of increasing amplitude. Give your answer in the form "$n$; stability$_1$, …, stability$_n$".

**Correct Answer:**
**Locus of $-1/N$.** Since $|\sqrt{1-h^2/a^2}-ih/a|=1$,
$$
-\frac{1}{N(a)}=-\frac{\pi}{4d}\left(\sqrt{a^2-h^2}+i\,h\right).
$$
This is a horizontal half-line at height $\operatorname{Im}=-\pi h/(4d)=-0.9\pi\approx-2.827$. It starts at $-0.9\pi i$ when $a=h$ and moves left toward $\operatorname{Re}\to-\infty$ as $a$ increases. Write $c=0.9\pi$.

**Nyquist curve.** Let $u=1-\omega^2$. Then
$$
G(i\omega)=\frac{-0.2-i\,u/\omega}{u^2+0.04\,\omega^2}.
$$
- $\operatorname{Re}G<0$ for all $\omega$.
- $\operatorname{Im}G>0$ for $\omega>1$, so only $0<\omega<1$ can give intersections.
- On $(0,0.99)$ the quantity $u^2+0.04\omega^2$ is decreasing, so $\operatorname{Re}G$ is strictly decreasing there: higher-frequency intersections lie further left.

**Counting intersections.** On $0<\omega<1$, let $f(\omega)=-\operatorname{Im}G=\dfrac{u}{\omega(u^2+0.04\omega^2)}$. Its behaviour:
- $f\to\infty$ as $\omega\to0^+$.
- It falls to a local minimum $f\approx2.516$ at $\omega\approx0.60$.
- It rises to a local maximum $f\approx3.132$ at $\omega\approx0.88$, the resonance hump.
- It then falls to $0$ at $\omega=1$.

Since $2.516<c=2.827<3.132$, the equation $f(\omega)=c$ has three roots, one on each monotone piece:

| | $\omega$ | $\operatorname{Re}G$ | $a=\sqrt{h^2+(4d\,\lvert\operatorname{Re}G\rvert/\pi)^2}$ |
|---|---|---|---|
| 1 | $\approx0.429$ | $\approx-0.30$ | $\approx0.905$ |
| 2 | $\approx0.780$ | $\approx-1.13$ | $\approx0.97$ |
| 3 | $\approx0.925$ | $\approx-3.7$ | $\approx1.47$ |

Because $\operatorname{Re}G$ decreases with $\omega$, the amplitude increases with $\omega$.

**Stability bookkeeping.** Track the encirclement count along the half-line, starting far left (large $a$).
- With real gain $K$, the polynomial $s^3+0.2s^2+s+K$ is stable iff $K<0.2$. So points far to the left are not encircled: "stable".
- Moving right, the line meets the Nyquist branch at $\omega_3$ (curve moving upward), then $\omega_2$ (downward), then $\omega_1$ (upward).
- So the clockwise encirclement count goes $0\to1\to0\to1$.
- The "unstable" stretches are therefore $(\omega_3,\omega_2)$ and the part to the right of $\omega_1$, which is the small-$a$ end.

Classifying each cycle (increasing $a$ means moving left):
- **Cycle 1** ($a\approx0.905$): "unstable" below, "stable" above, so **stable**.
- **Cycle 2** ($a\approx0.97$): "stable" below, "unstable" above, so **unstable**.
- **Cycle 3** ($a\approx1.47$): "unstable" below, "stable" above, so **stable**.

**Final answer:** 3; stable, unstable, stable.

**Topic:**
Relay-hysteresis describing function limit cycles

### R4-093

**Question:**
Consider the stable plant

$$
G(s)=\frac{2}{(s+1)^3}.
$$

It sits in a feedback loop with a static, possibly time-varying nonlinearity: $y = G(s)\,u$ and $u=-\varphi(y,t)$. Here $\varphi$ belongs to the sector $[0,k]$ with $k>0$, meaning $\varphi(0,t)=0$ and

$$
0 \leq y\,\varphi(y,t) \leq k\,y^2
$$

for all $y$ and $t$.

Use the following version of the circle criterion for this sector. Because $G$ is Hurwitz, the closed loop is absolutely stable (globally uniformly asymptotically stable for every $\varphi$ in the sector) if

$$
1 + k\,\mathrm{Re}\,G(j\omega) > 0 \quad \text{for all } \omega \in \mathbb{R}.
$$

Note that this inequality is strict. Call a value $k>0$ certified if this condition holds.

Determine the set of all $k>0$ that are certified. Give the answer exactly, in interval notation. State explicitly whether the supremum of this set belongs to the set.

**Correct Answer:**
**Real part of $G$.**
We have $(1+j\omega)^3 \cdot (1-j\omega)^3 = (1+\omega^2)^3$ and $\mathrm{Re}\,(1-j\omega)^3 = 1-3\omega^2$. Therefore

$$
\mathrm{Re}\,G(j\omega)=\frac{2(1-3\omega^2)}{(1+\omega^2)^3}.
$$

Let $x=\omega^2 \geq 0$. The condition becomes

$$
1+\frac{2k(1-3x)}{(1+x)^3}>0 \quad \text{for all } x\geq 0.
$$

**Case $0\leq x\leq 1/3$.**
Here $1-3x \geq 0$, so the left side is at least 1. The condition holds for every $k>0$.

**Case $x>1/3$.**
The condition is equivalent to

$$
k<h(x)=\frac{(1+x)^3}{2(3x-1)}.
$$

Differentiate:

$$
h'(x)\propto 3(1+x)^2(3x-1)-3(1+x)^3 = 3(1+x)^2(2x-2).
$$

So $h$ decreases on $(1/3,1)$ and increases on $(1,\infty)$. Its minimum is $h(1)=8/4=2$, which is attained at $x=1$, i.e. at $\omega=1$.

Equivalently, $\min_\omega \mathrm{Re}\,G(j\omega) = -1/2$, attained at $\omega=1$.

**Endpoint.**
- For $0<k<2$, the inequality holds for every $\omega$, including $\omega\to\infty$, where the left side tends to 1.
- For $k=2$: at $\omega=1$, $1+2\cdot(-1/2)=0$. The strict inequality fails, so $k=2$ is not certified.
- For $k>2$, the inequality fails near $\omega=1$.

Note that the linear gain margin of $G$ is 4. At the phase crossover $\omega=\sqrt3$, $|G|=1/4$. That number is not the answer here.

**Final result:** the set of certified $k$ is $(0,\,2)$, i.e. $0<k<2$. The supremum $k=2$ does **not** belong to the set.

**Topic:**
Circle criterion: largest certified sector

### R4-094

**Question:**
A unity-gain negative-feedback loop has loop transfer function

$$
L(s) = P(s)C(s) = \frac{6\,(s+3)}{(s-2)(s+4)}.
$$

The loop forms the closed-loop transfer functions in the usual way, and the sensitivity function is defined as $S(s) = \dfrac{1}{1+L(s)}$. The open-loop system has one pole in the open right half-plane, at $s=2$.

(a) Verify that the closed-loop system is asymptotically stable.

(b) Compute the following quantity exactly:

$$
J = \int_{0}^{\infty} \ln\lvert S(j\omega)\rvert \, d\omega .
$$

Here $\ln$ is the natural logarithm, the integrand is not in decibels, and $\omega$ is angular frequency in rad/s. The integration runs over nonnegative frequencies only.

Note that $L(s)$ has relative degree one. Do not assume that $J$ equals $\pi$ times the sum of the unstable open-loop poles. Justify any formula you use.

Give $J$ as an exact closed-form expression, for example a rational multiple of $\pi$.

**Correct Answer:**
**(a) Stability.** The closed-loop characteristic polynomial is

$$
(s-2)(s+4) + 6(s+3) = s^2 + 2s - 8 + 6s + 18 = s^2 + 8s + 10.
$$

Both coefficients are positive and the polynomial is second order, so both roots lie in the open left half-plane. The roots are $-4 \pm \sqrt{6}$, which is approximately $-1.551$ and $-6.449$. The closed loop is therefore asymptotically stable.

**(b) Integral.** The sensitivity function is

$$
S(s) = \frac{(s-2)(s+4)}{s^2+8s+10}.
$$

**Route 1: Bode sensitivity integral with the relative-degree-one correction.** The closed loop is stable, and the open loop has unstable poles $p_k$. Let $k_\infty = \lim_{s\to\infty} sL(s)$. Then

$$
\int_0^\infty \ln|S(j\omega)|\,d\omega = \pi\sum_k \operatorname{Re}(p_k) - \frac{\pi}{2}k_\infty.
$$

The correction term $-\tfrac{\pi}{2}k_\infty$ arises because $\ln S(s) \approx -L(s) \approx -k_\infty/s$ on the large semicircle of the Nyquist contour. When the relative degree is at least two, $k_\infty = 0$.

For this loop, $k_\infty = \lim_{s\to\infty} \dfrac{6s(s+3)}{(s-2)(s+4)} = 6$, and the only unstable pole is $p = 2$. So

$$
J = 2\pi - \frac{\pi}{2}\cdot 6 = 2\pi - 3\pi = -\pi.
$$

**Route 2: Direct evaluation.** Write the squared magnitude of $S$:

$$
|S(j\omega)|^2 = \frac{(\omega^2+4)(\omega^2+16)}{(\omega^2+a^2)(\omega^2+b^2)},
$$

where $a = 4-\sqrt6$ and $b = 4+\sqrt6$ are the magnitudes of the closed-loop poles. Their sum is $a + b = 8$.

Use the standard integral

$$
\int_0^\infty \ln\frac{\omega^2+\alpha^2}{\omega^2+\beta^2}\,d\omega = \pi(\alpha-\beta), \qquad \alpha,\beta>0.
$$

This gives

$$
J = \tfrac12\,\pi\big[(2+4) - (a+b)\big] = \tfrac12\,\pi(6-8) = -\pi.
$$

The two routes agree.

Two answers are easy to reach by mistake:
- $2\pi$ comes from ignoring the relative-degree-one term.
- $-2\pi$ comes from integrating over $(-\infty,\infty)$.

**Final result:** $J = -\pi$ (approximately $-3.142$).

**Topic:**
Bode sensitivity integral, RHP pole

### R4-095

**Question:**
A cart on a frictionless track is modelled as a double integrator,
$$
\dot x_1 = x_2,\qquad \dot x_2 = u,
$$
where $x_1$ is position, $x_2$ is velocity, and the control force (normalised) satisfies $|u(t)| \leq 1$ for all $t$. The initial state is $x_1(0)=a$, $x_2(0)=1$, where $a$ is a real constant. The goal is to bring the state to the origin, $x_1(T)=x_2(T)=0$, in minimum time $T^*(a)$ using any admissible (piecewise-continuous) control.

Find **all** real values of $a$ for which the minimum transfer time is exactly $T^*(a)=3$. For each such $a$, also give:

- the sign of the control on the first arc,
- the exact time $t_s$ at which the time-optimal control switches sign, and
- the total time.

Give exact values. Your final answer should be a set of tuples $(a,\ \text{first-arc control},\ t_s)$.

**Correct Answer:**
**Approach.** For the double integrator with $|u| \leq 1$, the time-optimal control is bang-bang with at most one switch. The switching curve is $x_1 = -\tfrac12 x_2|x_2|$.

- Above or right of the curve ($x_1 > -\tfrac12 x_2|x_2|$), the optimal control uses $u=-1$ first, then $u=+1$.
- Below or left of the curve, it uses $u=+1$ first, then $u=-1$.

With $x_2(0)=1$, the point on the switching curve is at $x_1=-\tfrac12$.

**Case 1: $a > -\tfrac12$, so $u=-1$ first.**

On the first arc, $x_2 = 1-t$, so $x_1 = a + t - t^2/2$. The energy-like quantity $x_1 + x_2^2/2 = a + \tfrac12$ is conserved on this arc.

The switch occurs on the branch $x_1 = x_2^2/2$ with $x_2<0$. There, $x_2^2 = a+\tfrac12$, so $x_2 = -\sqrt{a+\tfrac12}$.

- Switch time: $t_s = 1 + \sqrt{a+\tfrac12}$.
- Second arc (with $u=+1$) lasts $\sqrt{a+\tfrac12}$.
- Total: $T^* = 1 + 2\sqrt{a+\tfrac12}$.

Setting $T^*=3$ gives $\sqrt{a+\tfrac12}=1$, so $a=\tfrac12$. This satisfies $a>-\tfrac12$.

Here $t_s = 2$, and the arcs are $u=-1$ on $[0,2)$ and $u=+1$ on $[2,3]$.

**Case 2: $a < -\tfrac12$, so $u=+1$ first.**

On the first arc, $x_2 = 1+t$, and $x_1 - x_2^2/2 = a - \tfrac12$ is conserved.

The switch occurs on the branch $x_1 = -x_2^2/2$ with $x_2>0$. There, $x_2 = \sqrt{\tfrac12 - a}$.

- Switch time: $t_s = \sqrt{\tfrac12-a} - 1$.
- Second arc (with $u=-1$) lasts $\sqrt{\tfrac12-a}$.
- Total: $T^* = -1 + 2\sqrt{\tfrac12 - a}$.

Setting $T^*=3$ gives $\sqrt{\tfrac12-a}=2$, so $a=-\tfrac72$. This satisfies $a<-\tfrac12$.

Here $t_s = 1$, and the arcs are $u=+1$ on $[0,1)$ and $u=-1$ on $[1,3]$.

**Boundary case: $a=-\tfrac12$.** The state is already on the switching curve. A single $u=-1$ arc reaches the origin with $T^*=1 \neq 3$.

$T^*(a)$ is strictly increasing in $|a+\tfrac12|$ on each side of the boundary. Therefore there are exactly two solutions.

Final result:
$$
\left\{\left(\tfrac12,\ u=-1 \text{ first},\ t_s=2\right),\ \left(-\tfrac72,\ u=+1 \text{ first},\ t_s=1\right)\right\},
$$
with total time $T^*=3$ in both cases.

**Topic:**
Minimum-time double integrator initial-state family
