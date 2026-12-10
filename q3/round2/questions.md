## Question 3

### R2-001

**Question:**
A unity negative-feedback loop has loop transfer function

$$
L(s) = \frac{K}{s\,(s^2 + 5s + 6)},
$$

where the gain $K$ is a real number that may be positive, zero or negative. The closed-loop characteristic polynomial is therefore

$$
p(s) = s^3 + 5s^2 + 6s + K.
$$

Use these definitions:

- The closed loop is **asymptotically stable** if every root of $p(s)$ has strictly negative real part.
- The closed loop is **marginally stable** if all of the following hold:
  - no root of $p(s)$ has positive real part;
  - at least one root lies on the imaginary axis (this includes $s = 0$);
  - every root on the imaginary axis is simple.
- The **oscillation frequency** of a marginally stable case is $\omega \geq 0$ (in rad/s), where $\pm j\omega$ are its imaginary-axis roots. A root at $s = 0$ gives $\omega = 0$.

(a) Use the Routh–Hurwitz criterion to find the exact set of real $K$ for which the closed loop is asymptotically stable. Give it as an interval, and state clearly whether each endpoint is included.

(b) Find **every** real value of $K$ for which the closed loop is marginally stable. For each value, give the exact oscillation frequency $\omega$ in rad/s.

Give all answers as exact expressions, not decimals.

**Correct Answer:**
**Routh array** for $p(s) = s^3 + 5s^2 + 6s + K$:

```
s^3 :  1              6
s^2 :  5              K
s^1 :  (30 - K)/5     0
s^0 :  K
```

**(a) Asymptotic stability.** All roots lie in the open left half-plane exactly when every first-column entry is strictly positive.

- From the $s^1$ row: $(30 - K)/5 > 0$, so $K < 30$.
- From the $s^0$ row: $K > 0$.

Both endpoints are excluded:

- At $K = 0$, $p(s) = s(s+2)(s+3)$. This has a root at $s = 0$, which is not strictly in the left half-plane.
- At $K = 30$, the $s^1$ row vanishes. The auxiliary polynomial is $5s^2 + 30 = 0$, so $s = \pm j\sqrt{6}$. In fact $p(s) = (s+5)(s^2+6)$.

For $K < 0$ there is one sign change in the first column, giving one right-half-plane root. For $K > 30$ there are two sign changes, giving two right-half-plane roots.

The asymptotic stability set is the open interval $0 < K < 30$, i.e. $K \in (0, 30)$.

**(b) Marginal stability.** An imaginary-axis root $s = j\omega$ requires $p(j\omega) = 0$. Splitting into real and imaginary parts:

- Imaginary part: $-\omega^3 + 6\omega = 0$, so $\omega = 0$ or $\omega^2 = 6$.
- Real part: $-5\omega^2 + K = 0$, so $K = 5\omega^2$.

This gives exactly two candidates.

- **$\omega = 0$, $K = 0$.** The roots are $0, -2, -3$. The root at the origin is simple and the others are in the open left half-plane, so this case is marginally stable with $\omega = 0$.
- **$\omega = \sqrt{6}$, $K = 30$.** The roots are $\pm j\sqrt{6}$ and $-5$. The imaginary roots are simple and the third root is in the left half-plane, so this case is marginally stable with $\omega = \sqrt{6}$ rad/s.

No other $K$ places a root on the imaginary axis, so no other $K$ is marginally stable.

Final result:

(a) The loop is asymptotically stable if and only if $K \in (0, 30)$. Both endpoints are excluded.

(b) The loop is marginally stable for exactly two values:
- $K = 0$, with $\omega = 0$ (simple pole at the origin);
- $K = 30$, with $\omega = \sqrt{6}$ rad/s.

**Topic:**
Routh test: stability range and marginal gains

### R2-002

**Question:**
A plant with transfer function $P(s) = \dfrac{1}{(s+1)(s+3)}$ is controlled by the PI-type controller $C(s) = \dfrac{K(s+a)}{s}$. The loop is closed with unity negative feedback, so the closed-loop transfer function from reference to output is $\dfrac{P(s)C(s)}{1+P(s)C(s)}$. Both $a$ and $K$ are real parameters, and either one may be negative or zero.

Call a polynomial Hurwitz if all of its roots lie strictly in the open left half-plane, $\operatorname{Re}(s) < 0$. Roots on the imaginary axis do not count as stable.

Consider all integer pairs $(a, K)$ with $-3 \leq a \leq 8$ and $-5 \leq K \leq 10$. That is $12 \times 16 = 192$ pairs.

(a) Find the closed-loop characteristic polynomial as a function of $a$ and $K$.

(b) Find the complete set of integer pairs $(a,K)$ in this box for which the characteristic polynomial is Hurwitz. Give the answer as:
- the total number of such pairs (an exact integer), and
- an explicit description of the set, such as a list of all pairs with $K < 0$ plus, for each $a \geq 1$, the admissible range of $K$.

**Correct Answer:**
**(a) Characteristic polynomial.**

The closed-loop poles satisfy $1 + P(s)C(s) = 0$. Multiplying through by $s(s+1)(s+3)$ gives:

$$
p(s) = s(s+1)(s+3) + K(s+a) = s^3 + 4s^2 + (K+3)s + Ka.
$$

**(b) Hurwitz conditions.**

For a monic cubic $s^3 + a_2 s^2 + a_1 s + a_0$, the Routh–Hurwitz conditions are $a_2 > 0$, $a_1 > 0$, $a_0 > 0$ and $a_2 a_1 > a_0$. Here $a_2 = 4 > 0$ always holds, so the remaining conditions are:

1. $K + 3 > 0$, that is, $K > -3$.
2. $Ka > 0$, so $a$ and $K$ are nonzero and have the same sign.
3. $4(K+3) > Ka$, which rearranges to $K(a-4) < 12$.

The boundaries are strict. Pairs that give equality have imaginary-axis roots and are excluded.

**Case 1: $a > 0$ and $K > 0$.** In the box this means $a \in \{1,\dots,8\}$ and $K \in \{1,\dots,10\}$. Condition 1 holds automatically, so only condition 3 matters.

| $a$ | Condition 3 | Admissible $K$ | Count |
|---|---|---|---|
| $1$ to $4$ | $K(a-4) \leq 0 < 12$, always true | $1,\dots,10$ | $4 \times 10 = 40$ |
| $5$ | $K < 12$ | $1,\dots,10$ | $10$ |
| $6$ | $2K < 12$, so $K < 6$ | $1,\dots,5$ | $5$ ($K=6$ is marginal) |
| $7$ | $3K < 12$, so $K < 4$ | $1,2,3$ | $3$ ($K=4$ is marginal) |
| $8$ | $4K < 12$, so $K < 3$ | $1,2$ | $2$ ($K=3$ is marginal) |

The subtotal is $60$.

**Case 2: $a < 0$ and $K < 0$.** In the box this means $a \in \{-3,-2,-1\}$. Condition 1 forces $K \in \{-2,-1\}$. In this case condition 3 reads $|K|(4-a) < 12$.

- $K = -1$: the condition is $4 - a < 12$, which holds for all $a \in \{-3,-2,-1\}$. That gives 3 pairs.
- $K = -2$: the condition is $2(4-a) < 12$, so $a > -2$. Only $a = -1$ works, giving 1 pair. The pair $a = -2$ is marginal: $p(s) = s^3 + 4s^2 + s + 4 = (s+4)(s^2+1)$.

The subtotal is $4$. This second family has negative gain combined with a non-minimum-phase controller zero, and the integral gain $Ka$ is still positive. It is easy to miss.

**Final result.** There are **64** pairs in total. The set consists of:

- **Negative-gain pairs:** $(a,K) \in \{(-3,-1),\ (-2,-1),\ (-1,-1),\ (-1,-2)\}$.
- **Positive-gain pairs:**
  - $a \in \{1,2,3,4,5\}$ with $1 \leq K \leq 10$,
  - $a = 6$ with $1 \leq K \leq 5$,
  - $a = 7$ with $1 \leq K \leq 3$,
  - $a = 8$ with $1 \leq K \leq 2$.

**Topic:**
Integer stability region for PI-controlled plant

### R2-003

**Question:**
A discrete-time plant has the transfer function

$$
G(z) = \frac{z + 0.5}{z^2 - z + 0.5}.
$$

It is controlled by a static gain $K \in \mathbb{R}$ (which may be positive or negative) in a unity negative-feedback loop: $u[k] = K\,(r[k] - y[k])$, where $Y(z) = G(z)U(z)$. The closed loop is called asymptotically stable if every closed-loop pole satisfies $|z| < 1$ strictly. A pole with $|z| = 1$ does not count as asymptotically stable.

(a) Write the closed-loop characteristic polynomial as a monic second-order polynomial in $z$ whose coefficients depend on $K$.

(b) Use the Jury/Schur conditions for a second-order polynomial to find the exact set of all real $K$ for which the closed loop is asymptotically stable. Give it as an interval with exact rational endpoints, and state explicitly whether each endpoint is included or excluded.

(c) For each endpoint of the set from (b), give the exact closed-loop pole locations. State whether the poles on the unit circle are real or a complex-conjugate pair.

**Correct Answer:**
**(a) Characteristic polynomial.** With negative feedback, the closed-loop poles are the roots of $1 + K G(z) = 0$:

$$
z^2 - z + 0.5 + K(z + 0.5) = z^2 + (K-1)\,z + (0.5 + 0.5K).
$$

So $P(z) = z^2 + a_1 z + a_0$, with $a_1 = K - 1$ and $a_0 = 0.5 + 0.5K$.

**(b) Jury/Schur conditions.** A monic quadratic $z^2 + a_1 z + a_0$ has both roots strictly inside the unit circle if and only if all three of the following hold strictly:

1. $P(1) = 1 + a_1 + a_0 > 0$. Here $1 + (K-1) + 0.5 + 0.5K = 0.5 + 1.5K > 0$, which gives $K > -\tfrac{1}{3}$.
2. $P(-1) = 1 - a_1 + a_0 > 0$. Here $1 - (K-1) + 0.5 + 0.5K = 2.5 - 0.5K > 0$, which gives $K < 5$.
3. $|a_0| < 1$. Here $-1 < 0.5 + 0.5K < 1$, which gives $-3 < K < 1$.

The intersection is $-\tfrac13 < K < 1$. The conditions that bind are $P(1) > 0$ at the lower end and $|a_0| < 1$ at the upper end.

Both endpoints are excluded. At each endpoint one of the conditions holds with equality, so at least one pole lies exactly on the unit circle. This is not asymptotic stability.

**(c) Endpoint poles.**

- At $K = -\tfrac13$: $P(z) = z^2 - \tfrac43 z + \tfrac13 = (z - 1)(z - \tfrac13)$. The poles are $z = 1$ and $z = \tfrac13$. One real pole sits at $z = 1$ on the unit circle.
- At $K = 1$: $P(z) = z^2 + 1$. The poles are $z = \pm j$. This is a complex-conjugate pair on the unit circle with $|z| = 1$.

**Final result:** The closed loop is asymptotically stable exactly for $K \in \left(-\tfrac13,\ 1\right)$, with both endpoints excluded. At $K = -\tfrac13$ the poles are $\{1, \tfrac13\}$, a real pole at $z = 1$. At $K = 1$ the poles are $\{j, -j\}$, a complex pair on the unit circle.

**Topic:**
Jury test, second-order discrete gain range

### R2-004

**Question:**
Consider the standard unity-feedback loop with a load disturbance $d$ entering at the process input and measurement noise $n$ added to the process output. The signals satisfy

$$
y = P(s)\,\big(u + d\big), \qquad u = -C(s)\,\big(y + n\big),
$$

where $y$ is the process output, $u$ is the controller output, and the reference is zero. The process and controller are

$$
P(s) = \frac{s-2}{(s-1)(s+3)}, \qquad C(s) = \frac{6\,(s-1)}{(s-2)(s+5)}.
$$

For signals $a$ and $b$, define $G_{ab}(s)$ as the closed-loop transfer function from input $b$ to output $a$, with the other external input set to zero. This gives the four transfer functions $G_{yd}$, $G_{yn}$, $G_{ud}$ and $G_{un}$. Note that $G_{ud}$ is the transfer function from the load disturbance to the **controller output** $u$, not from the noise.

A pole is a **closed right-half-plane (CRHP) pole** if its real part is $\geq 0$. The poles of a transfer function are taken after all common factors between its numerator and denominator have been cancelled.

The loop is **internally stable** if all four transfer functions $G_{yd}, G_{yn}, G_{ud}, G_{un}$ are stable.

(a) For each of $G_{yd}$, $G_{yn}$, $G_{ud}$ and $G_{un}$, give the set of its CRHP poles as exact numbers. Use $\emptyset$ if there are none.

(b) Is the loop internally stable? Answer yes or no.

**Correct Answer:**
**Express the four transfers using the Gang of Four.** Let $L = PC$, $S = 1/(1+L)$ and $T = L/(1+L)$.

Substitute $u = -C(y+n)$ into $y = P(u+d)$:

$$
y = -PC\,y - PC\,n + P\,d,
$$

so

$$
y = PS\,d - T\,n.
$$

Then

$$
u = -C(y+n) = -CPS\,d - CS\,n = -T\,d - CS\,n.
$$

This gives:
- $G_{yd} = PS$
- $G_{yn} = -T$
- $G_{ud} = -T$
- $G_{un} = -CS$

**Loop transfer function.** In $L = PC$, the factors $(s-1)$ and $(s-2)$ cancel:

$$
L = \frac{6}{(s+3)(s+5)}.
$$

Then

$$
1 + L = \frac{s^2 + 8s + 21}{(s+3)(s+5)}.
$$

The roots of $s^2 + 8s + 21$ are $-4 \pm j\sqrt5$, which are stable.

**Compute each transfer.**
- $S = \dfrac{(s+3)(s+5)}{s^2+8s+21}$ is stable.
- $T = \dfrac{6}{s^2+8s+21}$ is stable, so $G_{yn}$ and $G_{ud}$ are stable.
- $PS = \dfrac{(s-2)(s+5)}{(s-1)(s^2+8s+21)}$ has a pole at $s=1$. Nothing cancels it, since the zero is at $s=2$.
- $CS = \dfrac{6(s-1)(s+3)}{(s-2)(s^2+8s+21)}$ has a pole at $s=2$. Nothing cancels it, since the zero is at $s=1$.

**Interpretation.** The unstable plant pole at $1$ is cancelled by a controller zero. That mode is excited by $d$ and seen at $y$. The unstable controller pole at $2$ is cancelled by a plant zero. That mode is excited by $n$ and seen at $u$.

The full closed-loop characteristic polynomial is

$$
(s-1)(s-2)(s^2+8s+21).
$$

Final result:

(a)
- $G_{yd}$: $\{1\}$
- $G_{yn}$: $\emptyset$
- $G_{ud}$: $\emptyset$
- $G_{un}$: $\{2\}$

(b) No, the loop is not internally stable.

**Topic:**
Unstable cancellation and internal stability

### R2-005

**Question:**
A unity negative-feedback loop has loop transfer function

$L(s) = \dfrac{6s^2 + 6s + 9}{s^3(s+1)(s+2)}$,

so the closed-loop characteristic equation is $1 + L(s) = 0$.

(a) Write the closed-loop characteristic polynomial $p(s)$ as a monic quintic.

(b) Build the Routh table for $p(s)$. A zero appears in the first column of one row while the other entries of that row are not all zero. Replace that zero with a small number $\epsilon$, complete the table, and examine the first-column signs as $\epsilon \to 0^+$. Also check the limit $\epsilon \to 0^-$.

(c) Give the complete root distribution of $p(s)$ as an ordered triple $(n_{RHP}, n_{LHP}, n_{j\omega})$. Here $n_{RHP}$ is the number of roots with $\mathrm{Re}(s) > 0$, $n_{LHP}$ the number with $\mathrm{Re}(s) < 0$, and $n_{j\omega}$ the number with $\mathrm{Re}(s) = 0$, counted with multiplicity. The three numbers must add up to 5. Prove that $n_{j\omega}$ is correct without computing the roots.

Give the final answer as an exact integer triple.

**Correct Answer:**
**(a) Characteristic polynomial.**
The open-loop denominator is $s^3(s+1)(s+2) = s^5 + 3s^4 + 2s^3$. Therefore

$p(s) = s^5 + 3s^4 + 2s^3 + 6s^2 + 6s + 9$.

**(b) Routh table.**

$$
\begin{array}{l|ll}
s^5 & 1 & 2 \quad 6 \\
s^4 & 3 & 6 \quad 9 \\
s^3 & \dfrac{3\cdot 2-1\cdot 6}{3} = 0 & \dfrac{3\cdot 6-1\cdot 9}{3} = 3
\end{array}
$$

The $s^3$ row is $[0,\ 3]$. Only its first entry is zero, so this is not a zero row. Replace the 0 with $\epsilon$:

$$
\begin{array}{l|ll}
s^3 & \epsilon & 3 \\
s^2 & \dfrac{6\epsilon - 3\cdot 3}{\epsilon} = 6 - \dfrac{9}{\epsilon} & 9 \\
s^1 & 3 - \dfrac{9\epsilon}{6 - 9/\epsilon} = 3 - \dfrac{9\epsilon^2}{6\epsilon - 9} & \\
s^0 & 9 &
\end{array}
$$

Take the limit $\epsilon \to 0^+$:
- The $s^2$ entry $6 - 9/\epsilon \to -\infty$, so it is negative.
- The $s^1$ entry $3 - \dfrac{9\epsilon^2}{6\epsilon - 9} \to 3$, so it is positive.

First-column signs: $+,\ +,\ +,\ -,\ +,\ +$. That gives 2 sign changes, at $+\to-$ and $-\to+$.

Take the limit $\epsilon \to 0^-$:
- The $s^3$ entry is negative.
- The $s^2$ entry $6 - 9/\epsilon \to +\infty$, so it is positive.
- The $s^1$ entry still tends to 3, so it is positive.

First-column signs: $+,\ +,\ -,\ +,\ +,\ +$. That is again 2 sign changes. Both limits agree, so $n_{RHP} = 2$.

**(c) Imaginary-axis roots.**
Suppose $p(j\omega) = 0$ for some real $\omega$. The real part of $p(j\omega)$ is

$3\omega^4 - 6\omega^2 + 9 = 3\left[(\omega^2 - 1)^2 + 2\right] \geq 6 > 0$.

The real part can never be zero, so $p$ has no roots on the imaginary axis and $n_{j\omega} = 0$. This also agrees with the Routh table: no row was entirely zero.

Hence $n_{LHP} = 5 - 2 - 0 = 3$.

A common mistake is to stop at "the table has a zero, so the system is unstable" or to report only $n_{RHP} = 2$. The question asks for the full distribution.

**Final answer:** $(n_{RHP}, n_{LHP}, n_{j\omega}) = (2, 3, 0)$.

**Topic:**
Routh epsilon method, quintic root distribution

### R2-006

**Question:**
Consider the characteristic polynomial

$$
p(s) = s^6 + 2s^5 + 8s^4 + 6s^3 + 11s^2 - 8s - 20.
$$

(a) Construct the Routh array for $p(s)$. An entire row of zeros will appear. Identify the row where this happens, form the auxiliary polynomial from the row above it, and continue the array by replacing the zero row with the coefficients of the derivative of the auxiliary polynomial. Give the complete first column of the array.

(b) Using the auxiliary polynomial, find the exact roots of $p(s)$ that lie on the imaginary axis (real part equal to zero). Give them as an exact set.

(c) Find the number of roots of $p(s)$ in the open right half-plane ($\mathrm{Re}\,s > 0$), on the imaginary axis, and in the open left half-plane ($\mathrm{Re}\,s < 0$). Give your answer as three integers. Count roots with multiplicity.

**Correct Answer:**
**Routh array**

The first two rows come from the coefficients of $p(s)$:

- $s^6$: $1,\ 8,\ 11,\ -20$
- $s^5$: $2,\ 6,\ -8$

The $s^4$ row:

- $(2\cdot 8 - 1\cdot 6)/2 = 5$
- $(2\cdot 11 - 1\cdot(-8))/2 = 15$
- $(2\cdot(-20) - 1\cdot 0)/2 = -20$

So the $s^4$ row is $5,\ 15,\ -20$.

The $s^3$ row:

- $(5\cdot 6 - 2\cdot 15)/5 = 0$
- $(5\cdot(-8) - 2\cdot(-20))/5 = 0$

The $s^3$ row is therefore an entire zero row.

**Auxiliary polynomial**

The auxiliary polynomial comes from the $s^4$ row:

$$
A(s) = 5s^4 + 15s^2 - 20 = 5(s^4 + 3s^2 - 4).
$$

Its derivative is $A'(s) = 20s^3 + 30s$. The $s^3$ row is replaced by $20,\ 30$.

**Remaining rows**

- $s^2$: $(20\cdot 15 - 5\cdot 30)/20 = 15/2$ and $(20\cdot(-20) - 5\cdot 0)/20 = -20$
- $s^1$: $\big((15/2)\cdot 30 - 20\cdot(-20)\big)/(15/2) = 625/(15/2) = 250/3$
- $s^0$: $-20$

**(a)** The first column is $1,\ 2,\ 5,\ 20,\ 15/2,\ 250/3,\ -20$.

There is exactly one sign change, from $250/3$ to $-20$.

**(b)** Factor the auxiliary polynomial:

$$
s^4 + 3s^2 - 4 = (s^2 + 4)(s^2 - 1).
$$

Its roots are $\pm 2j$ and $\pm 1$. They are roots of $p(s)$ as well, because $A$ divides $p$. Only $\pm 2j$ lie on the imaginary axis.

The set of imaginary-axis roots is $\{2j, -2j\}$.

**(c)** Divide $p$ by the auxiliary factor:

$$
p(s) = (s^4 + 3s^2 - 4)(s^2 + 2s + 5).
$$

The quadratic factor has roots $-1 \pm 2j$, both in the LHP.

The auxiliary factor contributes $+1$ (RHP), $-1$ (LHP), and $\pm 2j$ (imaginary axis).

This agrees with the Routh array in two ways:
- The single sign change in the first column gives one RHP root.
- The symmetric roots of $A(s)$ are one RHP, one LHP and two imaginary-axis roots.

Final result:
- Imaginary-axis roots: $\{2j, -2j\}$
- Counts (RHP, imaginary axis, LHP) = **(1, 2, 3)**
- First column: $1, 2, 5, 20, 15/2, 250/3, -20$

**Topic:**
Routh array with zero row

### R2-007

**Question:**
Consider the scalar linear delay-differential equation

$$
\dot{x}(t) = -a\,x(t-\tau), \qquad a = 2,
$$

where the delay satisfies $\tau \geq 0$. For $\tau > 0$ the initial data is an arbitrary continuous function $\phi$ on $[-\tau, 0]$ with $x(t)=\phi(t)$ there. For $\tau = 0$ the equation is the ordinary differential equation $\dot{x} = -2x$.

Definitions:
- The equation is *asymptotically stable* if every solution satisfies $x(t)\to 0$ as $t\to\infty$.
- The equation is *(Lyapunov) stable but not asymptotically stable* if every solution stays bounded but some solution does not tend to zero.
- The equation is *unstable* if some solution is unbounded.

(a) Find the exact set of all delays $\tau \geq 0$ for which the equation is asymptotically stable. Give it as an interval with exact endpoints, and state explicitly whether each endpoint is included.

(b) Classify the equation at the boundary delay value $\tau^\star$, which is the finite endpoint of your set that is not $0$. Choose one of: asymptotically stable, stable but not asymptotically stable, or unstable. Justify your choice by giving an explicit solution.

**Correct Answer:**
**Characteristic equation.** Substitute $x = e^{st}$. This gives $s + a e^{-s\tau} = 0$ with $a=2$. The equation is asymptotically stable exactly when every characteristic root has $\operatorname{Re}s<0$.

**At $\tau=0$.** The only root is $s=-2$, so the equation is asymptotically stable. The endpoint $\tau = 0$ is included.

**Imaginary-axis crossings.** First, $s=0$ is never a root, because $a\neq 0$. Next, set $s=j\omega$ with $\omega>0$; roots come in conjugate pairs, so this is enough. Then $j\omega + a(\cos\omega\tau - j\sin\omega\tau)=0$. Separating real and imaginary parts:
- Real part: $a\cos\omega\tau = 0$.
- Imaginary part: $\omega = a\sin\omega\tau$.

Since $\omega>0$, this forces $\sin\omega\tau = 1$, so $\omega = a = 2$ and $\omega\tau = \pi/2 + 2k\pi$. The smallest positive crossing delay is
$$
\tau^\star = \frac{\pi}{2a} = \frac{\pi}{4}.
$$

**Crossing direction.** Differentiate implicitly. Using $a e^{-s\tau} = -s$,
$$
\frac{ds}{d\tau} = \frac{-a s e^{-s\tau}}{-(1 - a\tau e^{-s\tau})}\;\Rightarrow\; \frac{ds}{d\tau} = \frac{-s^2}{1+\tau s}.
$$
At $s=j\omega$ this is $\dfrac{\omega^2}{1+j\omega\tau}$, whose real part is $\dfrac{\omega^2}{1+\omega^2\tau^2}>0$. So roots cross from left to right, at this and every later crossing.

Consequences:
- For $0\leq\tau<\pi/4$, all roots lie in the open left half-plane.
- For $\tau>\pi/4$, a pair of roots lies in the right half-plane, so the equation is unstable.

**Boundary $\tau=\pi/4$.**
- The roots $s=\pm 2j$ are simple, because $1+\tau s \neq 0$. All other roots have $\operatorname{Re}s<0$, so every solution stays bounded.
- However, $x(t)=\sin 2t$ is a solution:
$$
-2\sin\!\big(2(t-\tfrac{\pi}{4})\big) = -2\sin(2t-\tfrac{\pi}{2}) = 2\cos 2t = \dot{x}(t).
$$
- This solution does not tend to zero. Hence the equation is stable but not asymptotically stable.

**Final result.**
(a) The equation is asymptotically stable exactly for $\tau \in [0, \pi/4)$. $\tau=0$ is included and $\tau=\pi/4\approx 0.7854$ is excluded.
(b) At $\tau^\star=\pi/4$ the equation is stable but not asymptotically stable. It has a persistent oscillation at $\omega = 2$ rad/s, for example $x(t)=\sin 2t$.

**Topic:**
Delay range for scalar delay equation stability

### R2-008

**Question:**
A loop transfer function is given by

$$
L(s) = K\,\frac{N(s)}{D(s)} = K\,\frac{2 - s}{(s+1)(s+2)(s+3)},
$$

where $K$ is a real gain that may be positive, negative or zero.

The loop is closed with **positive** feedback:

- the error signal is $e = r + y$
- the output is $y = L(s)\,e$

so the closed-loop transfer function is $\dfrac{Y(s)}{R(s)} = \dfrac{L(s)}{1 - L(s)}$.

The closed-loop system is called stable if every root of its characteristic polynomial $D(s) - K\,N(s)$ has strictly negative real part. Note that $N$ and $D$ have no common factors. A closed-loop pole on the imaginary axis counts as unstable.

Find the complete set of real values of $K$ for which this positive-feedback closed loop is stable. Give the answer as an interval with exact endpoints. State whether each endpoint is included.

**Correct Answer:**
**Characteristic polynomial.** With positive feedback, $1 - L(s) = 0$ gives $D(s) - K N(s) = 0$.

Expand the denominator:
$$
D(s) = (s+1)(s+2)(s+3) = s^3 + 6s^2 + 11s + 6.
$$

The numerator term is $-K N(s) = -K(2 - s) = Ks - 2K$. Therefore
$$
p(s) = s^3 + 6s^2 + (11 + K)s + (6 - 2K).
$$

**Routh–Hurwitz for a cubic.** For $s^3 + a_2 s^2 + a_1 s + a_0$, all roots lie in the open left half-plane if and only if
$$
a_2 > 0, \quad a_1 > 0, \quad a_0 > 0, \quad a_2 a_1 > a_0.
$$

Apply each condition:

- $a_2 = 6 > 0$ always holds.
- $a_1 = 11 + K > 0$ gives $K > -11$.
- $a_0 = 6 - 2K > 0$ gives $K < 3$.
- $6(11 + K) > 6 - 2K$ gives $66 + 6K > 6 - 2K$, so $8K > -60$, so $K > -15/2$.

**Intersection.** The binding conditions are $K > -15/2$ and $K < 3$.

**Boundaries.**

- At $K = 3$: $a_0 = 0$, so there is a closed-loop pole at $s = 0$. This is unstable.
- At $K = -15/2$: $p(s) = s^3 + 6s^2 + 3.5s + 21 = (s+6)(s^2 + 3.5)$. There are poles at $s = \pm j\sqrt{3.5}$. This is unstable.

Both endpoints are therefore excluded.

For comparison, the negative-feedback convention would give $-3 < K < 15/2$. The stated positive-feedback convention is what fixes the answer.

Final result:
$$
-\tfrac{15}{2} < K < 3, \quad \text{i.e. } K \in (-7.5,\ 3), \text{ both endpoints excluded.}
$$

**Topic:**
Positive-feedback gain range for stability

### R2-009

**Question:**
A design parameter $k \in \mathbb{R}$ enters the closed-loop characteristic polynomial of a feedback system as

$$
p(s) = s^4 + 2s^3 + 10s^2 + k\,s + (k^2 - 6k + 8).
$$

The closed-loop system is called asymptotically stable when $p(s)$ is Hurwitz, meaning all four roots have strictly negative real parts. A root on the imaginary axis, including a root at $s = 0$, counts as not stable.

Find the complete set of real values of $k$ for which $p(s)$ is Hurwitz. Give your answer as an exact set: a union of intervals with exact endpoints, stating whether each endpoint is included or excluded.

**Correct Answer:**
Write $p(s) = s^4 + a_3 s^3 + a_2 s^2 + a_1 s + a_0$, where $a_3 = 2$, $a_2 = 10$, $a_1 = k$ and $a_0 = k^2 - 6k + 8 = (k-2)(k-4)$.

**Routh array**

| Row | Entries |
|---|---|
| $s^4$ | $1,\quad 10,\quad a_0$ |
| $s^3$ | $2,\quad k$ |
| $s^2$ | $b_1 = \dfrac{2\cdot 10 - k}{2} = \dfrac{20-k}{2},\quad a_0$ |
| $s^1$ | $c_1 = \dfrac{b_1 k - 2a_0}{b_1} = k - \dfrac{4a_0}{20-k}$ |
| $s^0$ | $a_0$ |

$p$ is Hurwitz if and only if every first-column entry is strictly positive.

1. $s^3$ entry: $2 > 0$ always holds.
2. $s^2$ entry: $b_1 > 0 \iff k < 20$.
3. $s^0$ entry: $a_0 = (k-2)(k-4) > 0 \iff k < 2$ or $k > 4$.
4. $s^1$ entry: given $k < 20$, $c_1 > 0 \iff k(20-k) - 4(k^2 - 6k + 8) > 0$. This simplifies to $-5k^2 + 44k - 32 > 0$, which is $-(5k-4)(k-8) > 0$. So $\tfrac{4}{5} < k < 8$.

This interval implies $k > 0$, so $a_1 > 0$, and $k < 20$.

**Intersection**

Combining $\tfrac45 < k < 8$ with ($k < 2$ or $k > 4$) gives two disjoint intervals.

**Boundaries are excluded**

- At $k = \tfrac45$ and $k = 8$, $c_1 = 0$. This gives a pair of purely imaginary roots. Using the auxiliary polynomial $b_1 s^2 + a_0$:
  - at $k = 8$, $6s^2 + 24$, so $s = \pm 2j$;
  - at $k = \tfrac45$, $9.6s^2 + 4.64$, so $s = \pm j\sqrt{29/60}$.
- At $k = 2$ and $k = 4$, $a_0 = 0$, so $s = 0$ is a root.

None of these four values gives a Hurwitz polynomial.

**Final result**

$$
\left\{k : p \text{ Hurwitz}\right\} = \left(\tfrac{4}{5},\, 2\right) \cup \left(4,\, 8\right),
$$

with all endpoints excluded. Values in $[2, 4]$ are not stable: for $2 < k < 4$ there is a positive real root, since $a_0 < 0$.

**Topic:**
Hurwitz set as two disjoint intervals

### R2-010

**Question:**
A plant is a pure integrator, $\dot y(t) = u(t)$. It is controlled by a computer with sample period $h = 0.4$ s. The output is sampled as $y[k] = y(kh)$. The control signal is applied through a zero-order hold: $u(t) = u[k]$ for $kh \leq t < (k+1)h$.

The discrete PI controller uses unity negative feedback with error $e[k] = r[k] - y[k]$ and is implemented as

$u[k] = k_p\, e[k] + I[k], \qquad I[k+1] = I[k] + k_i\, h\, e[k],$

with integral gain fixed at $k_i = 3$ s$^{-1}$. The proportional gain $k_p$ is a real number and may be any sign.

The closed loop is called *stable* if and only if it is asymptotically stable: every eigenvalue (closed-loop pole) lies strictly inside the unit circle $|z| < 1$. Poles on the unit circle count as **not** stable.

Determine the exact set of all real $k_p$ for which the closed loop is stable. Give it as an interval with exact endpoints, and state explicitly whether each endpoint is included.

**Correct Answer:**
**Discretize the plant.** With a zero-order hold, $y[k+1] = y[k] + h\,u[k]$. This gives $P(z) = \dfrac{h}{z-1}$.

**Controller.** From $I[k+1] = I[k] + k_i h e[k]$ we get $I(z) = \dfrac{k_i h}{z-1}E(z)$. Therefore $C(z) = k_p + \dfrac{k_i h}{z-1}$.

**Characteristic polynomial.** Setting $1 + C(z)P(z) = 0$ gives
$(z-1)^2 + h k_p (z-1) + k_i h^2 = 0,$
which expands to
$z^2 + a_1 z + a_0 = 0, \quad a_1 = h k_p - 2, \quad a_0 = 1 - h k_p + k_i h^2.$

**Stability conditions.** A second-order polynomial has both roots strictly inside the unit circle if and only if all three of these hold:

1. $1 + a_1 + a_0 = k_i h^2 > 0$. This always holds, since $k_i h^2 = 0.48$.
2. $1 - a_1 + a_0 = 4 - 2h k_p + k_i h^2 > 0$. This requires $k_p < \dfrac{2}{h} + \dfrac{k_i h}{2} = 5 + 0.6 = 5.6$.
3. $|a_0| < 1$. This splits into two conditions:
   - $a_0 < 1$ requires $k_p > k_i h = 1.2$.
   - $a_0 > -1$ requires $k_p < \dfrac{2}{h} + k_i h = 6.2$. This bound is already implied by condition 2.

Combining these, stability holds exactly when $1.2 < k_p < 5.6$.

**Endpoints.**
- At $k_p = 1.2$: $a_1 = -1.52$ and $a_0 = 1$. The discriminant is $a_1^2 - 4a_0 = 2.3104 - 4 < 0$, so the poles are a complex pair with $|z|^2 = a_0 = 1$. They lie on the unit circle, so the loop is not stable and this endpoint is excluded.
- At $k_p = 5.6$: the polynomial is $z^2 + 0.24z - 0.76 = (z+1)(z-0.76)$. There is a pole at $z = -1$, so this endpoint is also excluded.

**Final result:** $k_p \in (1.2,\ 5.6)$, the open interval, with both endpoints excluded.

**Topic:**
Discrete PI on sampled integrator stability

### R2-011

**Question:**
Consider the standard negative-feedback loop with the open-loop transfer function

$$
L(s) = K\,G(s), \qquad G(s) = \frac{1}{s(s+1)(s+2)(s+3)},
$$

where the gain satisfies $K > 0$. The closed-loop poles are the roots of $1 + K G(s) = 0$, which is equivalent to $s(s+1)(s+2)(s+3) + K = 0$. The positive-gain root locus is the set of these roots as $K$ ranges over $(0, \infty)$.

A breakaway point is a real point where two or more locus branches meet on the real axis and leave it. A break-in point is a real point where two or more branches arrive at the real axis. At either kind of point, the closed-loop characteristic polynomial has a repeated real root for some $K > 0$.

Find all real points $s = \sigma$ at which the positive-gain root locus has a breakaway or break-in point. For each point, give the gain $K > 0$ at which it occurs. Do not include any real stationary point that would require $K \leq 0$.

Give each point $\sigma$ as an exact closed-form expression and each corresponding gain $K$ as an exact number. State whether each point is a breakaway or a break-in.

**Correct Answer:**
**Step 1: Gain along the real axis.** On the real axis, the closed-loop condition gives

$$
K(\sigma) = -D(\sigma), \qquad D(s) = s(s+1)(s+2)(s+3) = s^4 + 6s^3 + 11s^2 + 6s.
$$

**Step 2: Candidate points.** Breakaway and break-in candidates satisfy $dK/d\sigma = 0$, which is the same as $D'(\sigma) = 0$:

$$
D'(s) = 4s^3 + 18s^2 + 22s + 6 = 2(2s+3)(s^2+3s+1).
$$

The candidates are therefore

$$
\sigma = -\tfrac{3}{2}, \qquad \sigma = \frac{-3 \pm \sqrt{5}}{2} \approx -0.382,\ -2.618.
$$

**Step 3: Which segments belong to the positive-gain locus.** A real point is on the positive-gain locus when an odd number of real poles and zeros lie to its right. With poles at $0, -1, -2, -3$, the locus segments are $[-1, 0]$ and $[-3, -2]$.

**Step 4: Check each candidate.**

- **$\sigma = -3/2$.** This point is not on either locus segment. Directly, $D(-3/2) = (-1.5)(-0.5)(0.5)(1.5) = 0.5625$, so $K = -9/16 < 0$. It is excluded.
- **$\sigma = (-3 \pm \sqrt{5})/2$.** At these roots, $s^2 + 3s + 1 = 0$. This gives $s(s+3) = s^2 + 3s = -1$ and $(s+1)(s+2) = s^2 + 3s + 2 = 1$. Hence $D = -1$ and $K = 1 > 0$.

**Step 5: Confirm the double roots.** At $K = 1$,

$$
D(s) + 1 = s^4 + 6s^3 + 11s^2 + 6s + 1 = (s^2+3s+1)^2,
$$

so both points are double roots at the same gain.

**Step 6: Classify the points.**

- **$\sigma_1 = (-3+\sqrt{5})/2 \approx -0.382$.** The branches from the poles at $0$ and $-1$ meet here and leave the real axis. This is a breakaway point.
- **$\sigma_2 = (-3-\sqrt{5})/2 \approx -2.618$.** The branches from the poles at $-2$ and $-3$ meet here and leave the real axis. This is a breakaway point.

There are no zeros, so the locus has no break-in points.

**Final result.** The locus has exactly two breakaway points, both at $K = 1$:

- $\sigma = \dfrac{-3+\sqrt{5}}{2}$ with $K = 1$
- $\sigma = \dfrac{-3-\sqrt{5}}{2}$ with $K = 1$

The stationary point $\sigma = -3/2$ is excluded because it would require $K = -9/16$.

**Topic:**
Root locus breakaway points and gains

### R2-012

**Question:**
Consider the unity-feedback loop whose closed-loop poles are the roots of the characteristic equation

$$
1 + K\,G(s) = 0, \qquad G(s) = \frac{(2-s)(s+4)}{s\,(s+1)\,(s+6)},
$$

where $K$ is a real gain. Note that the factor $(2-s)$ appears in the numerator exactly as written. It is **not** $(s-2)$.

The **complementary root locus** is the set of points in the complex plane that are roots of $1+K\,G(s)=0$ for some real $K<0$. Close this set by adding the open-loop poles and finite zeros of $G$, which are its limit points as $K\to 0^-$ and $K\to-\infty$.

Determine the portion of this closed complementary root locus that lies on the real axis. Give your answer as an exact union of closed intervals of $\mathbb{R}$, with $\pm\infty$ as needed.

**Correct Answer:**
**Rewrite in standard form.** Since $(2-s) = -(s-2)$,

$$
K\,G(s) = (-K)\,\hat G(s), \qquad \hat G(s) = \frac{(s-2)(s+4)}{s(s+1)(s+6)}.
$$

$\hat G$ is monic in numerator and denominator. For $K<0$ we have $\tilde K = -K > 0$, so the requested locus is the ordinary positive-gain root locus of $\hat G$.

**Applying the "even count" rule to $G$ is the trap.** The usual $K<0$ rule (an even number of real poles and zeros to the right) assumes a positive leading coefficient. That assumption fails here.

**Equivalent check.** A real point $\sigma$ satisfies $1+KG(\sigma)=0$ with $K<0$ exactly when $G(\sigma) = -1/K > 0$.

**Real-axis rule for $\hat G$ with $\tilde K>0$.** A real point is on the locus when the number of real open-loop poles and zeros to its right is odd. The critical points are $2$ (zero), $0$ (pole), $-1$ (pole), $-4$ (zero) and $-6$ (pole).

| interval | count to the right | on locus? |
|---|---|---|
| $\sigma>2$ | 0 | no |
| $0<\sigma<2$ | 1 | yes |
| $-1<\sigma<0$ | 2 | no |
| $-4<\sigma<-1$ | 3 | yes |
| $-6<\sigma<-4$ | 4 | no |
| $\sigma<-6$ | 5 | yes |

**Sign check of $G(\sigma)$.** For $0<\sigma<2$, every factor of $G(\sigma)$ is positive, so $G>0$, which confirms that segment.

**Branch interpretation.**
- The pole at $0$ travels to the zero at $2$.
- The pole at $-1$ travels to the zero at $-4$.
- The pole at $-6$ travels to $-\infty$. There is one asymptote, since $3-2=1$, and its angle is $0°$ relative to $\hat G$ with positive gain, so the branch goes along the negative real axis.

Final result:
$$
(-\infty,\,-6]\;\cup\;[-4,\,-1]\;\cup\;[0,\,2].
$$

**Topic:**
Complementary root locus real-axis segments

### R2-013

**Question:**
A unity-feedback loop has the plant

$$
G(s) = \frac{3 - s}{(s+1)(s+2)(s+4)}
$$

and a static gain controller $C(s) = K$, where $K$ is a real constant that may be positive, zero, or negative. The feedback is negative, so the closed-loop poles are the roots of $1 + K\,G(s) = 0$.

Define the closed loop as **asymptotically stable** if every closed-loop pole has strictly negative real part. A pole on the imaginary axis, including one at $s = 0$, does **not** count as asymptotically stable.

(a) As $K$ varies over all real values, the root locus crosses the imaginary axis at a nonzero frequency for exactly one gain. Find this gain $K_c$ and the crossing frequency $\omega_c > 0$ in rad/s. Give exact values.

(b) Find the gain $K_0$ at which a closed-loop pole lies at $s = 0$. Give an exact value.

(c) Find the set of all real $K$ for which the closed loop is asymptotically stable.
- Write it as an interval with exact rational endpoints.
- State explicitly whether each endpoint is included or excluded, and justify each decision.

**Correct Answer:**
**Characteristic polynomial.** Multiply $1 + K G(s) = 0$ through by the denominator:

$$
(s+1)(s+2)(s+4) + K(3 - s) = 0.
$$

Since $(s+1)(s+2)(s+4) = s^3 + 7s^2 + 14s + 8$, this becomes

$$
p(s) = s^3 + 7s^2 + (14 - K)s + (8 + 3K).
$$

**Routh array.**

| Row | Column 1 | Column 2 |
|---|---|---|
| $s^3$ | $1$ | $14 - K$ |
| $s^2$ | $7$ | $8 + 3K$ |
| $s^1$ | $\dfrac{7(14-K) - (8+3K)}{7} = \dfrac{90 - 10K}{7}$ | |
| $s^0$ | $8 + 3K$ | |

All poles lie in the open left half-plane if and only if every entry of the first column is strictly positive:
- $90 - 10K > 0$, which gives $K < 9$.
- $8 + 3K > 0$, which gives $K > -8/3$.

The coefficient condition $14 - K > 0$ is implied by $K < 9$.

**(a) Nonzero-frequency crossing.** The $s^1$ row vanishes at $K = 9$. The auxiliary polynomial from the $s^2$ row is then

$$
7s^2 + (8 + 27) = 7(s^2 + 5),
$$

so the crossing points are $s = \pm j\sqrt{5}$.

Check: $p(s) = s^3 + 7s^2 + 5s + 35 = (s+7)(s^2+5)$ at $K = 9$.

To confirm this is the only such crossing, substitute $s = j\omega$:
- Real part: $-7\omega^2 + 8 + 3K = 0$.
- Imaginary part: $\omega(14 - K - \omega^2) = 0$.

For $\omega \neq 0$, the second equation gives $\omega^2 = 14 - K$. Substituting into the first gives $-98 + 7K + 8 + 3K = 0$, so $K = 9$ uniquely.

Result: $K_c = 9$, $\omega_c = \sqrt{5}$ rad/s.

**(b) Pole at the origin.** $p(0) = 8 + 3K = 0$, so $K_0 = -8/3$. At this gain,

$$
p(s) = s(s^2 + 7s + 50/3),
$$

so exactly one pole sits at $s = 0$ and the other two are in the left half-plane.

**(c) Endpoints.**
- At $K = -8/3$, a pole is at $s = 0$, whose real part is not strictly negative. This endpoint is **excluded**.
- At $K = 9$, poles are at $\pm j\sqrt{5}$. The loop is marginally stable, not asymptotically stable. This endpoint is **excluded**.
- $K = 0$ is an interior point. The closed-loop poles there are the open-loop poles $-1, -2, -4$, so it is stable, but it is not a boundary.
- For $K < -8/3$, the constant coefficient is negative, so the loop is unstable.
- For $K > 9$, the $s^1$ entry is negative, so the loop is unstable.

Final result:
- $K_c = 9$ and $\omega_c = \sqrt{5}$ rad/s.
- $K_0 = -8/3$.
- The closed loop is asymptotically stable exactly for $K \in (-8/3,\ 9)$, the open interval, with both endpoints excluded.

**Topic:**
Root locus axis crossings and stable gain interval

### R2-014

**Question:**
A unity negative-feedback loop has the controller and plant

$$
C(s) = \frac{K(s+2)}{s(s+5)}, \qquad P(s) = \frac{1}{(s+2)(s+3)},
$$

with real gain $K \geq 0$. The reference $r$ enters as $e = r - y$, the controller output $u$ drives the plant, and $y$ is the plant output. The factor $(s+2)$ cancels exactly in the loop transfer function $L(s) = C(s)P(s)$.

**Definition.** In this question, the *closed-loop poles* are the eigenvalues of the interconnected system. You build it from a minimal state-space realization of $C(s)$ (order 2) and a minimal state-space realization of $P(s)$ (order 2), each taken separately, so the interconnection has order 4. Equivalently, they are the roots of $d_c(s)d_p(s) + n_c(s)n_p(s)$, where $C = n_c/d_c$ and $P = n_p/d_p$ are written exactly as given and nothing is cancelled. These are **not** only the poles of the reduced (minimal) closed-loop transfer function $T(s) = L/(1+L)$, and they are **not** only the root-locus points of the reduced $L(s)$.

For $K = 18$, give the complete set of closed-loop poles in this sense. Give it as a set of exact values, listed with multiplicity.

**Correct Answer:**
Write $n_c = K(s+2)$, $d_c = s(s+5)$, $n_p = 1$ and $d_p = (s+2)(s+3)$. The characteristic polynomial of the full interconnection is

$$
\Delta(s) = s(s+5)(s+2)(s+3) + K(s+2) = (s+2)\left[s(s+5)(s+3) + K\right] = (s+2)\left(s^3 + 8s^2 + 15s + K\right).
$$

The factor $(s+2)$ does not depend on $K$. The cancelled pole at $s=-2$ is therefore a closed-loop pole for every $K$. It is uncontrollable or unobservable from the loop, and the root locus of the reduced $L(s) = K/(s(s+3)(s+5))$ does not show it.

At $K = 18$, try $s = -6$: $-216 + 288 - 90 + 18 = 0$. So $s=-6$ is a root. Dividing gives

$$
s^3 + 8s^2 + 15s + 18 = (s+6)(s^2 + 2s + 3),
$$

and $s^2 + 2s + 3 = 0$ gives $s = -1 \pm j\sqrt{2}$.

The reduced $T(s)$ has only the three poles $\{-6, -1 \pm j\sqrt2\}$. That set is the nearby but incomplete answer.

**Final result:** the closed-loop poles at $K=18$ are
$$
\{-2,\ -6,\ -1 + j\sqrt{2},\ -1 - j\sqrt{2}\},
$$
each with multiplicity 1.

**Topic:**
Root locus with exact pole-zero cancellation

### R2-015

**Question:**
Consider the standard negative unity-feedback loop with loop transfer function

$$
L(s) = K\,G(s), \qquad G(s) = \frac{(s+1)(s+3)}{s\,(s+5)\,(s+6)\,(s^2+4s+8)},
$$

where the gain $K$ is real and satisfies $K \geq 0$. The closed-loop poles are the roots of $1 + K\,G(s) = 0$. The root locus is the set of these roots as $K$ increases from $0$.

The open-loop pole $p = -2 + 2j$ is one of the roots of $s^2+4s+8$. The **angle of departure** $\theta_d$ is the direction in which the locus branch leaves $p$ as $K$ increases from $0$. Measure it counterclockwise from the positive real axis and take it in the interval $(-180^\circ, 180^\circ]$.

Find $\theta_d$ for the pole $p = -2+2j$. Give two forms:
1. an exact closed-form expression in degrees, using a single arctangent of a rational number;
2. a decimal value in degrees to 4 significant figures.

**Correct Answer:**
**Angle condition.** A point $s$ on the locus with $K>0$ satisfies $\angle G(s) = 180^\circ \pmod{360^\circ}$. Let $s$ lie very close to $p$. The term $(s-p)$ then has angle $\theta_d$. Every other factor can be evaluated at $p$. This gives

$$
\theta_d = 180^\circ + \sum_{\text{zeros } z_i}\angle(p - z_i) - \sum_{\text{other poles } p_k}\angle(p-p_k) \pmod{360^\circ}.
$$

**Zero angles**, with $p=-2+2j$:
- Zero at $-1$: $p+1 = -1+2j$, so the angle is $180^\circ - \arctan 2$.
- Zero at $-3$: $p+3 = 1+2j$, so the angle is $\arctan 2$.
- Sum of zero angles: $180^\circ$.

Other pole angles:
- Pole at $0$: $p = -2+2j$, so the angle is $135^\circ$.
- Pole at $-5$: $p+5 = 3+2j$, so the angle is $\arctan(2/3)$.
- Pole at $-6$: $p+6 = 4+2j$, so the angle is $\arctan(1/2)$.
- Pole at $-2-2j$: $p - \bar p = 4j$, so the angle is $90^\circ$.

**Simplify the pole angles.**
$$
\arctan\tfrac23 + \arctan\tfrac12 = \arctan\frac{2/3+1/2}{1-1/3} = \arctan\frac{7}{4}.
$$

The product $\tfrac23\cdot\tfrac12$ is less than 1, so no branch correction is needed. The sum of the pole angles is therefore $225^\circ + \arctan(7/4)$.

**Combine.**
$$
\theta_d = 180^\circ + 180^\circ - 225^\circ - \arctan\tfrac74 = 135^\circ - \arctan\tfrac74.
$$

Next, write $135^\circ - \arctan\tfrac74 = 180^\circ - \left(45^\circ + \arctan\tfrac74\right)$. Using the addition formula:
$$
\tan\left(45^\circ + \arctan\tfrac74\right) = \frac{1+7/4}{1-7/4} = -\frac{11}{3}.
$$

The angle $45^\circ + \arctan\tfrac74$ lies in $(90^\circ, 135^\circ)$. Its value is therefore $180^\circ - \arctan\tfrac{11}{3}$. It follows that $\theta_d = \arctan\tfrac{11}{3}$.

**Numerical check.** $\arctan(7/4) \approx 60.2551^\circ$, so $\theta_d \approx 135^\circ - 60.2551^\circ = 74.7449^\circ$.

Final result:
$$
\theta_d = \arctan\!\left(\tfrac{11}{3}\right) = 135^\circ - \arctan\!\left(\tfrac{7}{4}\right) \approx 74.74^\circ.
$$

**Topic:**
Root locus angle of departure

### R2-016

**Question:**
Consider the plant

$$
G(s) = \frac{1}{s(s+1)(s+2)}
$$

in a unity negative-feedback loop with a static real gain $K$ in the forward path. The closed-loop poles are therefore the roots of

$$
1 + K\,G(s) = 0.
$$

$K$ may be any real number, positive, negative, or zero. A closed-loop pole is *repeated* if it is a root of the closed-loop characteristic polynomial with multiplicity at least 2. Real and complex roots both count.

Find the **complete set** of all real values of $K$ for which the closed loop has a repeated pole. For each value, give the location of the repeated pole. State the set of $K$ values exactly, in simplified radical form.

**Correct Answer:**
**Characteristic polynomial.**
Clearing denominators in $1 + K G(s) = 0$ gives

$$
p(s) = s(s+1)(s+2) + K = s^3 + 3s^2 + 2s + K.
$$

**Condition for a repeated root.**
A repeated root $s_0$ must satisfy both $p(s_0) = 0$ and $p'(s_0) = 0$. Since $p'(s) = 3s^2 + 6s + 2$ does not depend on $K$, the candidate locations are its roots:

$$
s_0 = \frac{-6 \pm \sqrt{36 - 24}}{6} = -1 \pm \frac{1}{\sqrt{3}}.
$$

Both candidates are real. A real cubic also cannot have a repeated complex root, because the conjugate would then be a second double root and the degree would be 4. So these are the only possibilities.

**Gain at each candidate.**
From $p(s_0) = 0$ we get $K = -s_0(s_0+1)(s_0+2)$. Let $a = 1/\sqrt{3}$ and write $s_0 = -1 + \epsilon a$ with $\epsilon = \pm 1$. Then

$$
s_0(s_0+1)(s_0+2) = (\epsilon a - 1)(\epsilon a)(\epsilon a + 1) = \epsilon a(a^2 - 1) = -\tfrac{2}{3}\epsilon a.
$$

Therefore

$$
K = \tfrac{2}{3}\epsilon a = \epsilon\,\frac{2}{3\sqrt{3}} = \epsilon\,\frac{2\sqrt{3}}{9}.
$$

The two cases are:

- $\epsilon = +1$: $K = \dfrac{2\sqrt{3}}{9} \approx 0.3849$. The double pole is at $s = -1 + \tfrac{1}{\sqrt{3}} \approx -0.4226$. This is the breakaway point of the ordinary ($K > 0$) root locus between the poles at $0$ and $-1$.
- $\epsilon = -1$: $K = -\dfrac{2\sqrt{3}}{9} \approx -0.3849$. The double pole is at $s = -1 - \tfrac{1}{\sqrt{3}} \approx -1.5774$. This is a breakaway point of the complementary ($K < 0$) locus between the poles at $-1$ and $-2$.

**Excluded cases.**
- $K = 0$: the poles are $0, -1, -2$, which are distinct.
- Triple root: this would require $p(s) = (s+1)^3 = s^3 + 3s^2 + 3s + 1$. The $s$-coefficient is 3, not 2, so no triple root exists.

**Final result.**

$$
K \in \left\{-\frac{2\sqrt{3}}{9},\ \frac{2\sqrt{3}}{9}\right\}
$$

- At $K = \frac{2\sqrt{3}}{9}$ the double pole is at $s = -1 + \frac{\sqrt{3}}{3}$.
- At $K = -\frac{2\sqrt{3}}{9}$ the double pole is at $s = -1 - \frac{\sqrt{3}}{3}$.

**Topic:**
Repeated closed-loop poles over all real gains

### R2-017

**Question:**
A unity negative-feedback loop has loop transfer function

$$
L(s) = \frac{K}{s(s+1)(s+4)},
$$

where the gain $K$ is a real constant that may be positive, zero, or negative. The closed-loop poles are the roots of $1 + L(s) = 0$, i.e. of the polynomial $s(s+1)(s+4) + K$.

Definition: the closed-loop poles are "all real" for a given $K$ if all three roots of $s(s+1)(s+4) + K$, counted with multiplicity, are real numbers. Repeated real roots count as real. Closed-loop stability is not required.

Find the exact set of all real $K$ for which the closed-loop poles are all real. Give it as an interval or a union of intervals with exact endpoint expressions in simplest radical form. State explicitly whether each endpoint is included. Also give each endpoint as a decimal to 4 significant figures.

**Correct Answer:**
**Characteristic polynomial.**

$$
p(s) = s(s+1)(s+4) + K = s^3 + 5s^2 + 4s + K.
$$

**Route 1: discriminant.** For a real cubic $s^3 + a s^2 + b s + c$, all roots are real (with multiplicity) if and only if

$$
\Delta = 18abc - 4a^3c + a^2b^2 - 4b^3 - 27c^2 \geq 0.
$$

$\Delta > 0$ gives three distinct real roots. $\Delta = 0$ gives a repeated root, and for a real cubic a repeated root is necessarily real. $\Delta < 0$ gives one real root and a complex-conjugate pair.

With $a = 5$, $b = 4$, $c = K$:

$$
\Delta = 360K - 500K + 400 - 256 - 27K^2 = -27K^2 - 140K + 144.
$$

So we need $27K^2 + 140K - 144 \leq 0$. The roots of $27K^2 + 140K - 144 = 0$ are

$$
K = \frac{-140 \pm \sqrt{140^2 + 4\cdot 27\cdot 144}}{54} = \frac{-140 \pm \sqrt{35152}}{54}.
$$

Since $35152 = 16\cdot 13^3$, we have $\sqrt{35152} = 52\sqrt{13}$. Therefore

$$
K = \frac{-70 \pm 26\sqrt{13}}{27}.
$$

The parabola opens upward, so the inequality holds between the roots, endpoints included.

**Route 2: root-locus breakaway check.** Write $K = -(s^3 + 5s^2 + 4s)$. Setting $dK/ds = -(3s^2 + 10s + 4) = 0$ gives

$$
s = \frac{-5 \pm \sqrt{13}}{3}.
$$

- At $s_1 = \frac{-5 + \sqrt{13}}{3} \approx -0.4648$: $K = \frac{-70 + 26\sqrt{13}}{27} \approx 0.8794$. This is the break-away point between the poles at $0$ and $-1$ for $K > 0$.
- At $s_2 = \frac{-5 - \sqrt{13}}{3} \approx -2.869$: $K = \frac{-70 - 26\sqrt{13}}{27} \approx -6.065$. This is the break-away point between $-1$ and $-4$ on the $K < 0$ (complementary) locus.

**Endpoints and edge cases.**

- At each endpoint, the poles are a real double root plus a real third root, $-5 - 2s_i$. So both endpoints are included.
- $K = 0$ is interior: the poles are $0, -1, -4$, all real.
- Just beyond either endpoint, a complex-conjugate pair appears.

**Final result.**

$$
\left[\frac{-70 - 26\sqrt{13}}{27},\ \frac{-70 + 26\sqrt{13}}{27}\right] \approx [-6.065,\ 0.8794],
$$

a closed interval with both endpoints included.

**Topic:**
Real closed-loop poles: exact gain range

### R2-018

**Question:**
A unity negative-feedback loop has the open-loop transfer function $K\,L(s)$ with

$$
L(s) = \frac{s+2}{s\,(s+1)\,(s+5)\,(s+6)\,(s+9)},
$$

so the closed-loop poles are the roots of $1 + K\,L(s) = 0$. Here $K$ is a real gain restricted to **negative values**, $K \in (-\infty, 0)$. This is the complementary, or "negative-gain", root locus.

As $K \to -\infty$, some branches of this locus go to infinity. They approach straight-line asymptotes that radiate from a single common point $\sigma_a$ on the real axis.

Determine:

(a) the number of asymptotes;

(b) the **complete set** of asymptote angles, measured counter-clockwise from the positive real axis, with each angle given in degrees in the interval $[0^\circ, 360^\circ)$;

(c) the centroid $\sigma_a$, as an exact fraction.

Give the answer as: number of asymptotes, set of angles, exact value of $\sigma_a$.

**Correct Answer:**
**Pole and zero counts.** The open-loop poles are $0, -1, -5, -6, -9$, so $n = 5$. The only open-loop zero is $-2$, so $m = 1$. The relative degree is $n - m = 4$.

As $|K| \to \infty$, one branch ends on the finite zero. The other $n - m = 4$ branches go to infinity, so there are **4 asymptotes**.

**Angle condition for $K < 0$.** From $1 + K L(s) = 0$ we get $L(s) = -1/K = 1/|K|$. This is a positive real number, so points on the locus satisfy
$$
\angle L(s) = 0^\circ + 360^\circ \ell, \qquad \ell \in \mathbb{Z}.
$$

Far from the origin, $L(s) \approx 1/s^{4}$, so $\angle L(s) \approx -4\theta$, where $\theta = \angle s$. Setting $-4\theta = 360^\circ \ell$ gives $\theta = 90^\circ \ell$.

Over $\ell = 0, 1, 2, 3$ this produces all four distinct angles in $[0^\circ, 360^\circ)$: $\{0^\circ, 90^\circ, 180^\circ, 270^\circ\}$.

Giving only one of these angles is incomplete. Using the positive-gain formula $(180^\circ + 360^\circ \ell)/4$ is wrong here: it gives $\{45^\circ, 135^\circ, 225^\circ, 315^\circ\}$, which belongs to $K > 0$.

**Centroid.** The centroid is
$$
\sigma_a = \frac{\sum p_i - \sum z_j}{n - m} = \frac{(0 - 1 - 5 - 6 - 9) - (-2)}{4} = \frac{-21 + 2}{4} = -\frac{19}{4}.
$$

This value does not depend on the sign of $K$.

Final result:
- Number of asymptotes: **4**.
- Angles: $\{0^\circ, 90^\circ, 180^\circ, 270^\circ\}$.
- Centroid: $\sigma_a = -19/4 = -4.75$.

**Topic:**
Negative-gain root locus asymptotes

### R2-019

**Question:**
A unity negative-feedback loop has loop transfer function

$$
L(s) = \frac{K}{s(s+2)(s+6)}, \qquad K > 0.
$$

The closed-loop transfer function is $T(s) = L(s)/(1+L(s))$. The closed-loop characteristic polynomial is therefore cubic. For a complex-conjugate pole pair $s = -\sigma \pm j\omega_d$ with $\sigma > 0$, the damping ratio is $\zeta = \sigma/\sqrt{\sigma^2+\omega_d^2}$.

Find the gain $K > 0$ for which the closed loop has a complex-conjugate pole pair with damping ratio exactly $\zeta = 1/\sqrt{2}$. Also find the location of the remaining (third) closed-loop pole.

Give both results as exact closed-form expressions involving square roots. Also give each one as a decimal to 4 significant figures.

**Correct Answer:**
**Setting up the characteristic polynomial**

The closed-loop characteristic polynomial is

$$
s(s+2)(s+6) + K = s^3 + 8s^2 + 12s + K.
$$

$\zeta = 1/\sqrt{2}$ means $\omega_d = \sigma$, so the complex pair is $s = -\sigma \pm j\sigma$ with $\sigma > 0$. Its quadratic factor is $s^2 + 2\sigma s + 2\sigma^2$. Let the third pole be $s = -p$. Then

$$
(s^2 + 2\sigma s + 2\sigma^2)(s+p) = s^3 + (p+2\sigma)s^2 + (2\sigma^2 + 2\sigma p)s + 2\sigma^2 p.
$$

**Matching coefficients**

- $s^2$: $p + 2\sigma = 8$, so $p = 8 - 2\sigma$.
- $s^1$: $2\sigma^2 + 2\sigma p = 12$. Substituting $p$ gives $2\sigma^2 + 16\sigma - 4\sigma^2 = 12$. This simplifies to $\sigma^2 - 8\sigma + 6 = 0$, so $\sigma = 4 \pm \sqrt{10}$.
- $s^0$: $K = 2\sigma^2 p$.

**Selecting the valid root**

- Take $\sigma = 4 + \sqrt{10}$. Then $p = -2\sqrt{10} < 0$, which gives $K = 2\sigma^2 p < 0$. This is rejected because $K > 0$ is required.
- Take $\sigma = 4 - \sqrt{10} \approx 0.8377$. Then $p = 8 - 2\sigma = 2\sqrt{10}$.

**Computing the gain**

First, $\sigma^2 = (4-\sqrt{10})^2 = 26 - 8\sqrt{10}$. Then

$$
K = 2\sigma^2 p = 2(26 - 8\sqrt{10})(2\sqrt{10}) = 4\sqrt{10}(26 - 8\sqrt{10}) = 104\sqrt{10} - 320.
$$

**Final result**

- $K = 104\sqrt{10} - 320 \approx 8.877$
- The dominant poles are at $s = -(4-\sqrt{10})(1 \pm j) \approx -0.8377 \pm 0.8377j$.
- The third closed-loop pole is at $s = -2\sqrt{10} \approx -6.325$.

**Topic:**
Root-locus gain for 45-degree dominant poles

### R2-020

**Question:**
A plant $P(s) = \dfrac{2}{s(s+4)}$ is controlled by a proportional controller $C(s) = K$, where $K$ is a real constant that may be positive, zero, or negative. The loop uses unity negative feedback, so the closed-loop transfer function from reference $r$ to output $y$ is $\dfrac{P(s)C(s)}{1+P(s)C(s)}$. The closed-loop poles are the roots of the closed-loop characteristic polynomial $s(s+4) + 2K$.

**Damping ratio of a pole.** For a nonzero pole $p$, define its damping ratio as
$$
\zeta(p) = \frac{-\operatorname{Re}(p)}{|p|}.
$$
Under this definition:
- a negative real pole has $\zeta = 1$;
- a positive real pole has $\zeta = -1$;
- a pole at $s = 0$ has no defined damping ratio.

A value of $K$ is **acceptable** if both of the following hold:
1. every closed-loop pole is nonzero;
2. every closed-loop pole satisfies $\zeta(p) \geq 0.5$.

Find the exact set of all real $K$ that are acceptable. Give your answer as an interval, and state explicitly whether each endpoint is included or excluded.

**Correct Answer:**
**Characteristic polynomial.** $s^2 + 4s + 2K = 0$, so the poles are $s = -2 \pm \sqrt{4 - 2K}$.

**Case $K < 0$.** Here $\sqrt{4-2K} > 2$, so one pole is a positive real number. That pole has $\zeta = -1 < 0.5$. Not acceptable.

**Case $K = 0$.** The poles are $0$ and $-4$. The pole at the origin violates condition 1. Not acceptable, so $K = 0$ is excluded.

**Case $0 < K \leq 2$.** The poles are real, and both are strictly negative: $-2 \pm \sqrt{4-2K}$ with $0 \leq \sqrt{4-2K} < 2$. Each pole has $\zeta = 1 \geq 0.5$. Acceptable.

**Case $K > 2$.** The poles are complex: $p = -2 \pm j\sqrt{2K-4}$.
- Their magnitude is $|p| = \sqrt{4 + 2K - 4} = \sqrt{2K}$.
- So $\zeta = \dfrac{2}{\sqrt{2K}}$.
- The condition $\zeta \geq 0.5$ becomes $\sqrt{2K} \leq 4$, which gives $K \leq 8$.
- At $K = 8$, the poles are $-2 \pm j2\sqrt{3}$, with $|p| = 4$ and $\zeta = 0.5$ exactly. So $K = 8$ is included.
- For $K > 8$, $\zeta < 0.5$. Not acceptable.

Combining the cases:

**Final result:** $K \in (0, 8]$. The lower endpoint $K = 0$ is excluded and the upper endpoint $K = 8$ is included.

**Topic:**
Gain range for minimum damping ratio

### R2-023

**Question:**
A unity negative-feedback loop has the loop transfer function

$$
L(s) = \frac{K e^{-sT}}{s(s+1)}, \qquad K = 2,\; T = 0.2\ \text{s}.
$$

The gain crossover frequency $\omega_{gc} > 0$ is the frequency where $|L(i\omega_{gc})| = 1$. You may use without proof that it is unique for this $L$. The phase of $L(i\omega)$ is the continuous phase curve, which tends to $-90^\circ$ as $\omega \to 0^+$. The phase margin is defined as $\varphi_m = 180^\circ + \arg L(i\omega_{gc})$, in degrees.

(a) Find $\omega_{gc}$ as an exact closed-form expression.

(b) Compute the phase margin $\varphi_m$ in degrees, as a decimal rounded to 4 significant figures.

**Correct Answer:**
**Magnitude condition.** The delay has unit magnitude, so
$|L(i\omega)| = \dfrac{K}{\omega\sqrt{1+\omega^2}}$. Setting this equal to 1 gives $\omega^2(1+\omega^2) = K^2 = 4$, which is $\omega^4 + \omega^2 - 4 = 0$. This is a quadratic in $\omega^2$, and its positive root is

$$
\omega_{gc}^2 = \frac{-1+\sqrt{17}}{2} \approx 1.561553, \qquad \omega_{gc} = \sqrt{\frac{\sqrt{17}-1}{2}} \approx 1.249621\ \text{rad/s}.
$$

**Phase.** On the continuous branch,

$$
\arg L(i\omega) = -90^\circ - \arctan\omega - \omega T\cdot\frac{180^\circ}{\pi}.
$$

At $\omega_{gc}$ each term evaluates to:
- $\arctan(1.249621) \approx 51.33172^\circ$
- $\omega_{gc} T = 0.2499242$ rad, which is $\approx 14.31960^\circ$

**Phase margin.**

$$
\varphi_m = 180^\circ - 90^\circ - 51.33172^\circ - 14.31960^\circ \approx 24.34867^\circ.
$$

Final result:
(a) $\omega_{gc} = \sqrt{(\sqrt{17}-1)/2} \approx 1.2496$ rad/s.
(b) $\varphi_m \approx 24.35^\circ$.

**Topic:**
Phase margin with time delay

### R2-024

**Question:**
A unity negative-feedback loop has loop transfer function $L(s) = K\,L_0(s)$, where

$$
L_0(s) = \frac{s+1}{s(s-1)(s+4)}
$$

and $K$ is a real gain that may be positive or negative. The closed-loop poles are the roots of $1 + K L_0(s) = 0$.

Use the Nyquist criterion with a standard clockwise Nyquist contour: up the imaginary axis, closed by a large semicircle in the right half-plane, and indented around $s=0$ by a small semicircle $s=\varepsilon e^{j\theta}$ that passes into the right half-plane. Let $Z$ be the number of closed-loop poles with $\operatorname{Re}(s)>0$.

(a) Find the frequency $\omega>0$ at which $L_0(j\omega)$ crosses the real axis, and the value of $L_0$ there. Also describe how the image of the small indentation maps.

(b) Give $Z$ for every real $K$ with $K\neq 0$ and $K\neq 6$. Present the answer as a complete set of open intervals of $K$, each with its value of $Z$ as an integer. The intervals together must cover all of $\mathbb{R}\setminus\{0,6\}$. State the set of $K$ for which the closed loop is asymptotically stable.

**Correct Answer:**
**Open-loop data.** $L_0$ has one pole at the origin, which the indentation excludes from the contour. It has one open-loop pole in the right half-plane, at $s=1$, so $P=1$. The criterion is $Z = N + P$, where $N$ is the number of clockwise encirclements of $-1/K$ by $L_0$ along the contour (valid for $K\neq0$).

**Frequency response.** Write the denominator as $j\omega(j\omega-1)(j\omega+4) = -3\omega^2 - j\omega(\omega^2+4)$. Multiplying numerator and denominator by the conjugate of the denominator gives

$$
L_0(j\omega)=\frac{-(\omega^4+7\omega^2)+j\,\omega(4-2\omega^2)}{9\omega^4+\omega^2(\omega^2+4)^2}.
$$

- The real part is negative for all $\omega\neq0$.
- As $\omega\to0^+$, $L_0 \to -7/16 + j\infty$.
- As $\omega\to\infty$, $L_0\approx -1/\omega^2$, so it approaches the origin from the lower half-plane.
- The imaginary part is zero at $\omega^2=2$, i.e. $\omega=\sqrt2$. There $L_0(j\sqrt2) = -18/108 = -1/6$.
- The branch $\omega<0$ is the mirror image of the branch $\omega>0$.

**Indentation.** Near the origin, $L_0(s)\approx \frac{1}{s(-1)(4)}=-\frac{1}{4s}$. With $s=\varepsilon e^{j\theta}$ and $\theta$ running from $-\pi/2$ to $\pi/2$, the image is $-\frac{1}{4\varepsilon}e^{-j\theta}$. This is a semicircle of infinite radius that goes from $-j\infty$ through $-\infty$ to $+j\infty$, entirely through the left half-plane.

**Shape of the plot.** Trace the curve in order of the contour:

1. $\omega$ from $-\infty$ to $-\sqrt2$: the curve leaves the origin in the upper half-plane and moves left to $-1/6$.
2. $\omega$ from $-\sqrt2$ to $0^-$: it goes down to $-j\infty$.
3. Indentation: it sweeps through $-\infty$ up to $+j\infty$.
4. $\omega$ from $0^+$ to $\sqrt2$: it comes down to $-1/6$.
5. $\omega$ from $\sqrt2$ to $\infty$: it returns through the lower half-plane to the origin.

The small lobe between $-1/6$ and $0$ is therefore traversed counterclockwise. The large region left of $-1/6$ is enclosed clockwise.

**Counting encirclements** of $-1/K$:

- **$K<0$:** $-1/K>0$, a point on the positive real axis. The curve never reaches the right half-plane, so $N=0$ and $Z=1$.
- **$0<K<6$:** $-1/K<-1/6$. The point is encircled once clockwise, so $N=1$ and $Z=2$.
- **$K>6$:** $-1/6<-1/K<0$. The point lies inside the counterclockwise lobe, so $N=-1$ and $Z=0$.

**Check by the characteristic polynomial.** The closed-loop polynomial is $s^3+3s^2+(K-4)s+K$. Its Routh first column is $1,\;3,\;(2K-12)/3,\;K$, which gives the same counts:

- $K<0$: one sign change.
- $0<K<6$: two sign changes.
- $K>6$: no sign changes.

At $K=6$ the polynomial factors as $(s+3)(s^2+2)$, giving poles at $\pm j\sqrt2$. At $K=0$ there is a pole at the origin.

Final result:
- $K\in(-\infty,0)$: $Z=1$
- $K\in(0,6)$: $Z=2$
- $K\in(6,\infty)$: $Z=0$

The closed loop is asymptotically stable if and only if $K>6$.

**Topic:**
Nyquist with integrator, negative gain

### R2-025

**Question:**
A unity negative-feedback loop has the loop transfer function

$$
L(s) = \frac{16}{s(s+4)},
$$

so the closed-loop transfer function from reference $r$ to output $y$ is $T(s) = \dfrac{L(s)}{1+L(s)}$.

For this question, the **closed-loop $-3$ dB bandwidth** $\omega_B$ is defined as the frequency $\omega_B > 0$ (in rad/s) at which

$$
|T(j\omega_B)| = \frac{1}{\sqrt{2}}\,|T(0)|.
$$

Do **not** use the gain crossover frequency of $L(s)$, which is the frequency where $|L(j\omega)| = 1$. Do **not** use the undamped natural frequency of $T(s)$ either. Neither one equals $\omega_B$ in general.

(a) Write $T(s)$ in standard second-order form. State $\omega_n$ and $\zeta$.

(b) Find $\omega_B$ as an exact closed-form expression. Use only integers, square roots and arithmetic operations. Also give its decimal value to 4 significant figures. Show that the defining equation has exactly one solution with $\omega > 0$.

**Correct Answer:**
**(a)** Using $T = L/(1+L)$:

$$
T(s) = \frac{16}{s^2 + 4s + 16}.
$$

Matching this to $\dfrac{\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}$ gives:
- $\omega_n^2 = 16$, so $\omega_n = 4$ rad/s.
- $2\zeta\omega_n = 4$, so $\zeta = 0.5$.

The DC gain is $T(0) = 1$.

**(b)** On the imaginary axis,

$$
|T(j\omega)|^2 = \frac{256}{(16-\omega^2)^2 + 16\omega^2}.
$$

Set this equal to $\tfrac12 |T(0)|^2 = \tfrac12$:

$$
(16-\omega^2)^2 + 16\omega^2 = 512.
$$

Let $x = \omega^2$. The equation becomes

$$
x^2 - 16x - 256 = 0,
$$

so

$$
x = 8 \pm \sqrt{64+256} = 8 \pm 8\sqrt5.
$$

The root $8 - 8\sqrt5$ is negative, so it is rejected. The other root, $x = 8 + 8\sqrt5$, is the only positive one. It gives exactly one $\omega > 0$:

$$
\omega_B = \sqrt{8(1+\sqrt5)} = 4\sqrt{\frac{1+\sqrt5}{2}}\ \text{rad/s}.
$$

This agrees with the general formula

$$
\omega_B = \omega_n\sqrt{1-2\zeta^2+\sqrt{4\zeta^4-4\zeta^2+2}}
$$

evaluated at $\zeta = 0.5$.

The other two frequencies are different:
- **Gain crossover of $L$:** $\omega^2(\omega^2+16) = 256$ gives $\omega_c = \sqrt{8(\sqrt5-1)} \approx 3.145$ rad/s.
- **Natural frequency:** $\omega_n = 4$ rad/s.

Final result:

$$
\omega_B = \sqrt{8(1+\sqrt5)} = 4\sqrt{(1+\sqrt5)/2} \approx 5.088\ \text{rad/s}.
$$

**Topic:**
Closed-loop -3 dB bandwidth, second order

### R2-026

**Question:**
A unity negative-feedback system has the loop transfer function

$$
L(s) = \frac{3\,(s-2)\,e^{-0.5 s}}{s\,(s+1)\,(s+4)},
$$

with time in seconds. The plant contains a right-half-plane zero at $s = 2$ and a pure time delay of $0.5$ s.

Define the unwrapped phase $\varphi(\omega)$ of $L(j\omega)$ for $\omega > 0$ as follows:

1. $\varphi(\omega)$ is a continuous real-valued function on $(0,\infty)$ satisfying $L(j\omega) = |L(j\omega)|\,e^{j\varphi(\omega)}$, where $\varphi$ is in radians when used in this formula.
2. $\varphi$ is normalized by its low-frequency limit. The limit $\varphi(0^+) = \lim_{\omega \to 0^+} \varphi(\omega)$ must satisfy $-360^\circ < \varphi(0^+) \leq 0^\circ$.

These two conditions determine $\varphi$ uniquely.

Compute $\varphi(\omega)$ in degrees at $\omega = 2$ rad/s. Give an exact closed-form expression, which may contain $\pi$. Also give its decimal value to 4 significant figures.

**Correct Answer:**
**Low-frequency limit.** As $\omega \to 0^+$,

$$
L(j\omega) \approx \frac{3(-2)}{4\,j\omega} = \frac{-1.5}{j\omega} = j\,\frac{1.5}{\omega}.
$$

This lies on the positive imaginary axis, so its angle is $+90^\circ$ modulo $360^\circ$. The normalization $-360^\circ < \varphi(0^+) \leq 0^\circ$ selects

$$
\varphi(0^+) = -270^\circ.
$$

**Phase changes from $0^+$ to $\omega$.** The phase of a product is the sum of the factor phases. Track how each factor's angle changes continuously as $\omega$ increases from $0^+$:

- **Gain $3$:** the change is $0$.
- **$1/(j\omega)$:** the angle stays fixed at $-90^\circ$, so the change is $0$.
- **Zero factor $j\omega - 2$:** the point starts at $-2$ (angle $180^\circ$) and moves up into the second quadrant. Its angle is $180^\circ - \arctan(\omega/2)$, so the change is $-\arctan(\omega/2)$. The right-half-plane zero therefore contributes phase lag.
- **$1/(j\omega+1)$:** the change is $-\arctan\omega$.
- **$1/(j\omega+4)$:** the change is $-\arctan(\omega/4)$.
- **Delay $e^{-0.5j\omega}$:** the change is $-0.5\,\omega$ rad, which is $-0.5\,\omega \cdot 180/\pi$ degrees.

Each term is continuous in $\omega$, so the total is the continuous phase:

$$
\varphi(\omega) = -270^\circ - \arctan\frac{\omega}{2} - \arctan\omega - \arctan\frac{\omega}{4} - \frac{90\,\omega}{\pi}\ \text{(degrees)}.
$$

**Evaluate at $\omega = 2$.**

- $\arctan(1) = 45^\circ$.
- $\arctan 2 + \arctan(1/2) = 90^\circ$ exactly.
- The delay term is $1$ rad $= 180/\pi$ degrees.

Therefore

$$
\varphi(2) = -270^\circ - 45^\circ - 90^\circ - \frac{180^\circ}{\pi} = -405^\circ - \frac{180^\circ}{\pi}.
$$

Final result:

$$
\varphi(2) = -\left(405 + \frac{180}{\pi}\right)^\circ \approx -462.3^\circ.
$$

**Topic:**
Unwrapped phase with RHP zero and delay

### R2-027

**Question:**
A unity negative-feedback loop has loop transfer function

$$
L(s) = \frac{16}{s(s+c)},
$$

where $c$ is a real parameter. The closed-loop transfer function from reference to output is $T(s) = \dfrac{L(s)}{1+L(s)}$.

**Definition.** $T$ *has a resonant peak* if both of the following hold:

1. The closed loop is asymptotically stable, meaning all poles of $T$ satisfy $\operatorname{Re}(s) < 0$.
2. There exists a frequency $\omega_r > 0$ such that $|T(i\omega_r)| = \sup_{\omega \geq 0} |T(i\omega)|$ and $|T(i\omega_r)| > |T(0)|$.

When a peak exists, $M_r = |T(i\omega_r)|$ is the peak magnitude and $\omega_r$ is the resonant frequency.

(a) Find the exact set of all real $c$ for which $T$ has a resonant peak. State explicitly whether each endpoint is included and justify your decision.

(b) For $c = 4$, find $\omega_r$ (in rad/s) and $M_r$ as exact expressions. Also give $M_r$ as a decimal to 4 significant figures.

Give the final answer as: the set from (a) in interval notation, and the exact $\omega_r$ and $M_r$ from (b).

**Correct Answer:**
**Closed loop.** The closed-loop transfer function is $T(s) = \dfrac{16}{s^2 + c s + 16}$. Comparing with the standard form gives $\omega_n = 4$ and $2\zeta\omega_n = c$, so $\zeta = c/8$. The DC gain is $T(0) = 1$.

**Stability.** For a second-order polynomial with positive leading coefficient, all roots satisfy $\operatorname{Re}(s) < 0$ if and only if all coefficients are positive. Here that means $c > 0$.
- At $c = 0$ the poles are $\pm 4i$. These are not in the open left half-plane, and $|T(i\omega)|$ is unbounded at $\omega = 4$. So $c = 0$ is excluded.
- For $c < 0$ the closed loop is unstable, so these values are excluded.

**Magnitude.** Write $|T(i\omega)|^2 = 256 / D(\omega)$, where

$$
D(\omega) = (16-\omega^2)^2 + c^2\omega^2.
$$

Substituting $x = \omega^2 \geq 0$:

$$
D = x^2 + (c^2 - 32)x + 256.
$$

$|T|$ is largest where $D$ is smallest. Since $D'(x) = 2x + (c^2 - 32)$, the minimum of $D$ over $x \geq 0$ falls in one of two cases:

- **If $c^2 < 32$:** the minimum is at the interior point $x^\ast = (32 - c^2)/2 > 0$. There $D(x^\ast) = 256 - (32-c^2)^2/4 < 256$, so $|T(i\omega_r)| > 1 = |T(0)|$ and a peak exists.
- **If $c^2 \geq 32$:** $D$ is nondecreasing for $x \geq 0$, so the supremum of $|T|$ is attained only at $\omega = 0$. No peak exists.

**Upper endpoint $c = 4\sqrt2$ (i.e. $\zeta = 1/\sqrt2$).** Here $D = 256 + \omega^4$, so $|T(i\omega)| = 16/\sqrt{256 + \omega^4}$. This is strictly less than 1 for every $\omega > 0$, and the maximum value 1 occurs only at $\omega = 0$. So $c = 4\sqrt2$ is excluded.

**(a) Result.** Combining stability ($c > 0$) with the peak condition ($c < 4\sqrt2$), the set is

$$
0 < c < 4\sqrt2, \quad\text{equivalently } 0 < \zeta < 1/\sqrt2.
$$

**(b) $c = 4$, so $\zeta = 1/2$.**
- $\omega_r^2 = x^\ast = (32 - 16)/2 = 8$, so $\omega_r = 2\sqrt2$ rad/s. (This matches $\omega_n\sqrt{1 - 2\zeta^2} = 4\sqrt{1/2}$.)
- $D(x^\ast) = 256 - 16^2/4 = 192$, so $M_r = 16/\sqrt{192} = 2/\sqrt3 = 2\sqrt3/3 \approx 1.155$. (This matches $1/(2\zeta\sqrt{1-\zeta^2})$.)

Final answer:
- (a) $c \in (0, 4\sqrt2)$. Both endpoints are excluded: $c = 0$ is not asymptotically stable, and at $c = 4\sqrt2$ the maximum of $|T|$ occurs only at $\omega = 0$.
- (b) $\omega_r = 2\sqrt2$ rad/s and $M_r = 2/\sqrt3 \approx 1.155$.

**Topic:**
Resonant peak existence for second-order T

### R2-028

**Question:**
Consider the unity negative-feedback loop with loop transfer function

$$
L(s) = \frac{K(s+1)}{s^2(s+10)}, \qquad K = 16\sqrt{3}.
$$

A gain-crossover frequency is any real frequency $\omega > 0$ (in rad/s) at which $|L(j\omega)| = 1$.

Find the complete set of gain-crossover frequencies of this loop. Give every member as an exact closed-form expression, with no decimals. Prove that your set is complete. That is, show that no other $\omega > 0$ satisfies $|L(j\omega)| = 1$. It is not enough to exhibit one solution.

**Correct Answer:**
**Magnitude condition.** For $\omega > 0$,

$$
|L(j\omega)|^2 = \frac{K^2(\omega^2+1)}{\omega^4(\omega^2+100)}.
$$

Setting $|L(j\omega)| = 1$ and substituting $x = \omega^2 > 0$ gives

$$
x^2(x+100) = K^2(x+1).
$$

**Rearrange.** This is equivalent to $p(x) = 0$, where

$$
p(x) = x^3 + 100x^2 - K^2 x - K^2.
$$

With $K = 16\sqrt{3}$ we have $K^2 = 768$, so

$$
p(x) = x^3 + 100x^2 - 768x - 768.
$$

**Find the roots.** Try $x = 8$:

$$
512 + 6400 - 6144 - 768 = 0.
$$

So $x = 8$ is a root. Polynomial division gives

$$
p(x) = (x-8)(x^2 + 108x + 96).
$$

The quadratic factor has roots

$$
x = -54 \pm \sqrt{2916 - 96} = -54 \pm \sqrt{2820}.
$$

Since $\sqrt{2820} \approx 53.1 < 54$, both of these roots are negative. A negative $x$ cannot equal $\omega^2$ for real $\omega$, so neither gives a frequency.

**Completeness, first argument.** The coefficient signs of $p$ are $(+,+,-,-)$. This sequence has exactly one sign change. By Descartes' rule of signs, $p$ has exactly one positive real root.

**Completeness, second argument.** The positive root can also be shown to be unique by monotonicity. Define $g(x) = \dfrac{x^2(x+100)}{x+1}$. Its derivative is

$$
g'(x) = \frac{2x^3 + 103x^2 + 200x}{(x+1)^2},
$$

which is positive for all $x > 0$. Hence $1/|L(j\omega)|^2 = g(\omega^2)/K^2$ is strictly increasing in $\omega$. The magnitude $|L(j\omega)|$ is therefore strictly decreasing and crosses the value 1 exactly once.

**Result.** The only positive root is $x = \omega^2 = 8$, which gives $\omega = 2\sqrt{2}$.

**Final result:** the complete set of gain-crossover frequencies is $\{\,2\sqrt{2}\,\}$ rad/s. There is exactly one crossover, at $\omega_c = 2\sqrt{2} \approx 2.828$ rad/s.

**Topic:**
Exact gain-crossover set of a loop

### R2-029

**Question:**
A unity negative-feedback loop has the loop transfer function

$$
L(s) = \frac{5s}{2(s+1)^2},
$$

with time in seconds. The closed loop $1/(1+L(s))$ is asymptotically stable. A pure time delay $e^{-s\tau}$, $\tau \geq 0$, is now inserted in series with $L(s)$. The closed-loop characteristic equation becomes

$$
1 + L(s)\,e^{-s\tau} = 0.
$$

Define the **delay margin** $\tau_d$ as the smallest $\tau > 0$ for which this equation has a root on the imaginary axis $s = j\omega$, $\omega \in \mathbb{R}$. This is the delay at which closed-loop stability is first lost.

Note that $\tau_d$ is a time in seconds. It is not the phase margin. It is also not necessarily obtained from the first (lowest) frequency at which $|L(j\omega)| = 1$. Every frequency $\omega > 0$ with $|L(j\omega)| = 1$ must be considered.

Find $\tau_d$. Give it as an exact closed-form expression, and also as a decimal to 4 significant figures.

**Correct Answer:**
**Gain crossovers.** For $\omega > 0$,
$$
|L(j\omega)| = \frac{(5/2)\,\omega}{1+\omega^2}.
$$
Setting $|L(j\omega)| = 1$ gives $\omega^2 - \tfrac52\omega + 1 = 0$. The roots are $\omega_1 = \tfrac12$ and $\omega_2 = 2$, so there are two gain crossovers.

At $\omega = 0$ we have $L = 0$, so $s = 0$ is never a root. An imaginary-axis root $s = j\omega$ therefore requires $|L(j\omega)| = 1$, which means $\omega \in \{1/2,\, 2\}$.

**Phases.** The phase of the loop is $\angle L(j\omega) = \tfrac{\pi}{2} - 2\arctan\omega$.

- At $\omega_1 = 1/2$:
$$
L(j/2) = \frac{1.25j}{(1+0.5j)^2} = 0.8 + 0.6j,
$$
  so $\angle L = +\arctan(3/4) \approx 36.87^\circ$.
- At $\omega_2 = 2$:
$$
L(2j) = \frac{5j}{(1+2j)^2} = \frac{5j}{-3+4j} = 0.8 - 0.6j,
$$
  so $\angle L = -\arctan(3/4) \approx -36.87^\circ$.

**Delay needed at each crossover.** An imaginary-axis root at $\omega_i$ needs $\angle L(j\omega_i) - \omega_i\tau = -\pi \pmod{2\pi}$. The smallest positive solution is
$$
\tau_i = \frac{\pi + \angle L(j\omega_i)}{\omega_i},
$$
where $\angle L$ is taken in $(-\pi, \pi]$. Here $\pi + \angle L$ is the phase margin at that crossover.

- At $\omega_1 = 1/2$: the phase margin is $216.87^\circ$, and
$$
\tau_1 = \frac{\pi + \arctan(3/4)}{1/2} = 2\pi + 2\arctan(3/4) \approx 7.570\ \text{s}.
$$
- At $\omega_2 = 2$: the phase margin is $143.13^\circ$, and
$$
\tau_2 = \frac{\pi - \arctan(3/4)}{2} \approx 1.249\ \text{s}.
$$

**Delay margin.** The delay margin is the smaller of the two values:
$$
\tau_d = \min(\tau_1, \tau_2) = \tau_2 = \frac{\pi}{2} - \frac12\arctan\frac34.
$$

This simplifies. Since $\tan\!\big(2\arctan\tfrac13\big) = \dfrac{2/3}{1 - 1/9} = \dfrac34$, we have $\tfrac12\arctan\tfrac34 = \arctan\tfrac13$. Therefore
$$
\tau_d = \frac{\pi}{2} - \arctan\frac13 = \arctan 3.
$$

**Common errors.**
- Using only the lowest crossover gives $\approx 7.570$ s, which is wrong.
- Reporting the phase margin $143.13^\circ$, or dividing degrees by rad/s, is also wrong.

Final result:
$$
\tau_d = \arctan 3 = \frac{\pi}{2} - \frac12\arctan\frac34 \approx 1.249\ \text{s}.
$$

**Topic:**
Delay margin with two gain crossovers

### R2-030

**Question:**
A plant has transfer function

$$
P(s) = \frac{2}{(s-1)(s+2)(s+3)}.
$$

It is controlled by a static gain controller with the law

$$
u(t) = K\,\big(y(t) - r(t)\big),
$$

where $r$ is the reference, $y$ is the plant output, $u$ is the plant input, and $K \in \mathbb{R}$ may be positive, negative or zero. Note the sign: the controller acts on $y - r$, not on $r - y$.

Use the Nyquist criterion in this form. Let $P_+$ be the number of open-loop poles in the open right half-plane. Let $N$ be the net number of **clockwise** encirclements of the relevant critical point by the Nyquist curve, traced as $\omega$ goes from $-\infty$ to $+\infty$. Then the number of closed-loop poles in the closed right half-plane is $Z = N + P_+$, provided the curve does not pass through the critical point.

Determine the set of all real $K$ for which the closed loop from $r$ to $y$ is asymptotically stable, meaning all closed-loop poles have strictly negative real part. Give the answer as an exact interval or union of intervals of $K$.

**Correct Answer:**
**Closed-loop characteristic equation.**

Substitute $u = K(y-r)$ into $Y = PU$:

$$
Y = PK\,Y - PK\,R \;\Rightarrow\; (1 - KP)\,Y = -KP\,R.
$$

So the closed-loop poles are the roots of $1 - K P(s) = 0$. This is positive feedback with gain $K$, which is the same as negative feedback with gain $-K$.

- For $K \neq 0$, the condition is $P(s) = 1/K$.
- Therefore the critical point for the Nyquist curve of $P$ is $+1/K$, not $-1/K$.
- For $K = 0$, the closed-loop pole is the open-loop pole $s = 1$, so the loop is unstable.

**Open-loop data.**

$P$ has one RHP pole at $s = 1$, so $P_+ = 1$. Stability requires $Z = 0$, which means $N = -1$: exactly one counter-clockwise encirclement of $1/K$.

**Nyquist curve of $P$.**

The denominator on the imaginary axis is

$$
D(j\omega) = (j\omega)^3 + 4(j\omega)^2 + j\omega - 6 = (-4\omega^2 - 6) + j(\omega - \omega^3).
$$

Real-axis crossings occur where $\omega - \omega^3 = 0$, that is at $\omega = 0$ and $\omega = \pm 1$, and in the limit $\omega \to \pm\infty$:

- $\omega = 0$: $P = 2/(-6) = -1/3$.
- $\omega = \pm 1$: $P = 2/(-10) = -1/5$.
- $\omega \to \pm\infty$: $P \to 0$.

The real part of $D$ is always negative. The sign of the imaginary part of $P$ is opposite to that of $\operatorname{Im} D$.

- For $0 < \omega < 1$: $\operatorname{Im} D > 0$, so $P$ is in the lower half-plane. The curve runs from $-1/3$ to $-1/5$.
- For $\omega > 1$: $\operatorname{Im} D < 0$, so $P$ is in the upper half-plane. The curve runs from $-1/5$ to $0$.
- Negative frequencies give the mirror image.

**Orientation of the two loops.**

*Loop between $-1/3$ and $-1/5$.*
- For $\omega$ from $-1$ to $0$, the curve runs leftward along the upper half, from $-1/5$ to $-1/3$.
- For $\omega$ from $0$ to $1$, it runs rightward along the lower half, back to $-1/5$.
- This is counter-clockwise, so $N = -1$ for real points in $(-1/3, -1/5)$.

*Loop between $-1/5$ and $0$.*
- For $\omega$ from $1$ to $\infty$, the curve runs rightward along the upper half, from $-1/5$ to $0$.
- For $\omega$ from $-\infty$ to $-1$, it returns leftward along the lower half.
- This is clockwise, so $N = +1$ and $Z = 2$ for points in $(-1/5, 0)$.

*All other real points.* $N = 0$, so $Z = 1$.

**Stability condition.**

The closed loop is stable if and only if $-1/3 < 1/K < -1/5$, which gives $-5 < K < -3$.

At $K = -3$ and $K = -5$ the curve passes through the critical point, so there are closed-loop poles on the imaginary axis and these values are excluded.

**Routh check.**

The characteristic polynomial is $(s-1)(s+2)(s+3) - 2K = s^3 + 4s^2 + s - (6 + 2K)$. Routh's conditions are:

- $-(6 + 2K) > 0$
- $4 \cdot 1 > -(6 + 2K)$

These give $-5 < K < -3$, which agrees with the Nyquist result.

A student who wrongly assumes the usual law $u = K(r-y)$ would obtain $3 < K < 5$.

**Final answer:** $K \in (-5,\,-3)$.

**Topic:**
Nyquist stability, unstable pole, gain sign

### R2-031

**Question:**
Consider the unity negative-feedback loop with loop transfer function

$$
L(s) = \frac{k}{s(s+1)}, \qquad k = 2,
$$

so that the sensitivity function is $S(s) = \dfrac{1}{1+L(s)}$. The peak sensitivity magnitude is defined as

$$
M_s = \max_{\omega \geq 0} |S(j\omega)|.
$$

First confirm that the closed loop is asymptotically stable. Then compute $M_s$ exactly, without reading it from a plot. Give the exact value of $M_s^2$ in simplest radical form, and give $M_s$ as a decimal to 4 significant figures.

**Correct Answer:**
**Stability.** The characteristic polynomial is $s(s+1)+2 = s^2+s+2$. All of its coefficients are positive and it is second order, so both roots lie in the open left half-plane. The closed loop is asymptotically stable.

**Sensitivity magnitude.** The sensitivity function is

$$
S(s) = \frac{s(s+1)}{s^2+s+2}.
$$

Evaluating at $s = j\omega$ gives

$$
|S(j\omega)|^2 = \frac{\omega^2(1+\omega^2)}{(2-\omega^2)^2+\omega^2}.
$$

Let $x = \omega^2 \geq 0$. Then

$$
f(x) = \frac{x^2+x}{x^2-3x+4}.
$$

For general $k$ the denominator is $x^2-(2k-1)x+k^2$.

**Stationary point.** Set $N'D - ND' = 0$, where $N = x^2+x$ and $D = x^2-(2k-1)x+k^2$:

$$
(2x+1)\big(x^2-(2k-1)x+k^2\big) - (x^2+x)\big(2x-(2k-1)\big) = 0.
$$

Expanding, the $x^3$ terms cancel. The $x^2$ coefficient is $-2k$, the $x$ coefficient is $2k^2$, and the constant is $k^2$. The condition becomes

$$
2x^2 - 2kx - k = 0 \;\Rightarrow\; x^* = \frac{k+\sqrt{k^2+2k}}{2}.
$$

This is the positive root. With $k = 2$:

$$
x^* = \frac{2+\sqrt{8}}{2} = 1+\sqrt2 \approx 2.41421.
$$

This point is the global maximum. We have $f(0) = 0$ and $f(x) \to 1$ as $x \to \infty$, $x^*$ is the only stationary point with $x > 0$, and $f(x^*) > 1$ (shown below).

**Evaluate.** Using $(x^*)^2 = 3+2\sqrt2$:

- $N = (3+2\sqrt2) + (1+\sqrt2) = 4+3\sqrt2$
- $D = (3+2\sqrt2) - 3(1+\sqrt2) + 4 = 4-\sqrt2$

Then

$$
M_s^2 = \frac{4+3\sqrt2}{4-\sqrt2} = \frac{(4+3\sqrt2)(4+\sqrt2)}{14} = \frac{22+16\sqrt2}{14} = \frac{11+8\sqrt2}{7} \approx 3.187673.
$$

Final result:

$$
M_s^2 = \frac{11+8\sqrt2}{7}, \qquad M_s = \sqrt{\frac{11+8\sqrt2}{7}} \approx 1.785,
$$

attained at $\omega = \sqrt{1+\sqrt2} \approx 1.554$ rad/s.

**Topic:**
Peak sensitivity of a second-order loop

### R2-032

**Question:**
A unity negative-feedback loop has loop transfer function $L(s) = k\,P(s)$ with a real gain $k > 0$ and

$$
P(s) = \frac{s^2 + 3s + 12}{s^3 - 9}.
$$

The closed-loop poles are the roots of $1 + kP(s) = 0$, which is the same as $s^3 + k s^2 + 3k s + (12k - 9) = 0$.

The following table gives exact values of $P(j\omega)$ for several $\omega \geq 0$. Use $P(-j\omega) = \overline{P(j\omega)}$ for negative frequencies.

$$
\begin{array}{c|c}
\omega & P(j\omega) \\
\hline
0 & -\tfrac{4}{3} \\
1 & -\tfrac{51}{41} - \tfrac{8}{41}\,j \\
\sqrt{3} & -1 \\
2 & -\tfrac{24}{29} + \tfrac{2}{29}\,j \\
3 & -\tfrac{1}{3} \\
4 & -\tfrac{732}{4177} - \tfrac{364}{4177}\,j \\
\to\infty & \to 0 \ \text{(approaches 0 from below, } P(j\omega) \sim -j/\omega\text{)}
\end{array}
$$

Use these conventions:
- The Nyquist contour is the imaginary axis traversed from $\omega = -\infty$ to $+\infty$, closed by a large semicircle in the right half-plane. $P$ has no poles on the imaginary axis, so no indentation is needed.
- $N$ is the number of clockwise encirclements of $-1$ by the Nyquist curve of $L$. This equals the number of clockwise encirclements of $-1/k$ by the curve of $P$.
- $P_{\text{ol}}$ is the number of open-loop poles of $L$ in the open right half-plane.
- $Z = N + P_{\text{ol}}$ is the number of closed-loop poles in the open right half-plane.

First, verify from $P(j\omega)$ that the only frequencies $\omega \geq 0$ where $P(j\omega)$ is real are $\omega = 0, \sqrt{3}, 3$ (and $\omega \to \infty$).

Then use the Nyquist criterion to find, for every open interval of $k > 0$ between consecutive critical gains, the values of $N$ and $Z$.

Final answer: give the complete set of $k > 0$ for which the closed loop is asymptotically stable. Write it as a union of open intervals with exact endpoints.

**Correct Answer:**
**Open-loop RHP poles.** The poles of $P$ are the roots of $s^3 = 9$. These are $9^{1/3}$, which is in the RHP, and $9^{1/3}e^{\pm j2\pi/3}$, which are in the LHP. So $P_{\text{ol}} = 1$.

**Real-axis crossings.** Multiply the numerator and denominator by $\overline{D(j\omega)} = -9 + j\omega^3$:

$$
P(j\omega) = \frac{(-108 + 9\omega^2 - 3\omega^4) + j\,(-\omega)(\omega^4 - 12\omega^2 + 27)}{81 + \omega^6}.
$$

The imaginary part is $\operatorname{Im} P = -\omega(\omega^2 - 3)(\omega^2 - 9)/(81 + \omega^6)$. For $\omega \geq 0$ it vanishes only at $\omega = 0, \sqrt{3}, 3$ (and as $\omega \to \infty$). The real parts there are:
- $\omega = 0$: $-108/81 = -4/3$.
- $\omega = \sqrt{3}$: $-108/108 = -1$.
- $\omega = 3$: $-270/810 = -1/3$.
- $\omega \to \infty$: $0$.

These match the table.

The sign of $\operatorname{Im} P$ for $\omega > 0$ is:
- negative on $(0, \sqrt{3})$,
- positive on $(\sqrt{3}, 3)$,
- negative on $(3, \infty)$.

This agrees with the table entries at $\omega = 1, 2, 4$. $\operatorname{Im} P$ is odd in $\omega$, so the signs flip for negative frequencies.

Crossings of the full closed curve ($\omega$ from $-\infty$ to $\infty$), with direction:
- At $-1/3$: crossed at $\omega = -3$ and $\omega = +3$. Both crossings go downward (Im changes from $+$ to $-$).
- At $-1$: crossed at $\omega = -\sqrt{3}$ and $\omega = +\sqrt{3}$. Both crossings go upward.
- At $-4/3$: crossed once, at $\omega = 0$, going downward.
- At $0$: the curve passes through the origin at $\omega = \pm\infty$.

**Winding about $x = -1/k$.** Count the crossings of the real axis to the left of $x$. A downward crossing on the left side of the point is counterclockwise (CCW) and counts $+1$; an upward crossing counts $-1$. The clockwise count is $N = -(\text{CCW count})$.

| $k$ range | $x = -1/k$ in | CCW count | $N$ | $Z = N + 1$ |
|---|---|---|---|---|
| $0 < k < 3/4$ | $x < -4/3$ | $0$ | $0$ | $1$ |
| $3/4 < k < 1$ | $(-4/3, -1)$ | $+1$ | $-1$ | $0$ |
| $1 < k < 3$ | $(-1, -1/3)$ | $+1 - 2 = -1$ | $+1$ | $2$ |
| $k > 3$ | $(-1/3, 0)$ | $-1 + 2 = +1$ | $-1$ | $0$ |

At the boundary gains the closed loop has poles on the imaginary axis, so it is not asymptotically stable:
- $k = 3/4$: a pole at $s = 0$.
- $k = 1$: poles at $\pm j\sqrt{3}$.
- $k = 3$: poles at $\pm j3$.

As a consistency check, the Routh–Hurwitz conditions for $s^3 + ks^2 + 3ks + 12k - 9$ are $k > 0$, $12k > 9$, and $3k^2 - 12k + 9 = 3(k-1)(k-3) > 0$. These give the same stable set.

The system is conditionally stable: there are two disjoint stable gain ranges. Answering only $k > 3$, or only $3/4 < k < 1$, is incomplete.

Final answer:
$$
\{k > 0 : \text{closed loop asymptotically stable}\} = \left(\tfrac{3}{4},\, 1\right) \cup \left(3,\, \infty\right).
$$

**Topic:**
Conditional stability from Nyquist samples

### R2-033

**Question:**
A plant–controller combination has open-loop transfer function $L(s) = k\,L_0(s)$, where $k$ is a real gain with $k > 0$. The loop is closed with **negative unity feedback**, so the closed-loop characteristic equation is $1 + k L_0(s) = 0$.

The following facts about $L_0$ are known:

- $L_0$ is rational and strictly proper, with $L_0(j\omega) \to 0$ as $\omega \to \infty$.
- $L_0$ has **no poles on the imaginary axis**.
- $L_0$ has **exactly one pole in the open right half-plane**.
- For $\omega \geq 0$, the curve $L_0(j\omega)$ is smooth.
- For $\omega \geq 0$, the curve meets the real axis only at $\omega = 0$, at $\omega = \sqrt{14}$, and in the limit $\omega \to \infty$, where it reaches the origin.

Measured values of $L_0(j\omega)$ (rounded to 5 decimals):

```
 omega          Re L0(jw)     Im L0(jw)
 0              -0.66667       0
 0.5            -0.57336      -0.14840
 1              -0.42683      -0.15854
 2              -0.23529      -0.05882
 3              -0.12745      -0.00980
 sqrt(14)       -0.08333       0
 5              -0.04544      +0.00278
 10             -0.01046      +0.00082
 infinity        0              0
```

The two negative-real-axis points have the exact values $L_0(0) = -\tfrac{2}{3}$ and $L_0(j\sqrt{14}) = -\tfrac{1}{12}$.

**Definition.** The closed loop is *stable* if and only if every root of $1 + kL_0(s) = 0$ has strictly negative real part. A closed-loop root on the imaginary axis, including $s = 0$, counts as **not** stable.

Using the Nyquist criterion, determine the **exact set** of all gains $k > 0$ for which the closed loop is stable. Give your answer as a set or interval in exact form, with exact rational endpoints. State explicitly whether each endpoint is included.

**Correct Answer:**
**Setup.** The Nyquist criterion for $1 + kL_0 = 0$ is applied to the point $-1/k$, which lies on the negative real axis for $k>0$. We have $Z = N + P$, where:

- $P = 1$ is the number of open-loop RHP poles;
- $N$ is the number of clockwise encirclements of $-1/k$ by the full Nyquist curve of $L_0$;
- $Z$ is the number of closed-loop RHP roots.

No indentation is needed, because there are no imaginary-axis poles. The large semicircle maps to the origin because $L_0$ is strictly proper. Stability requires $Z = 0$, so $N = -1$: exactly one counter-clockwise encirclement.

**Shape of the curve.** From the table, the $\omega \geq 0$ branch behaves as follows:

1. It starts at $-2/3$ on the real axis.
2. It runs through the lower half-plane (Im < 0 for $0 < \omega < \sqrt{14}$).
3. It crosses upward through the axis at $-1/12$ at $\omega=\sqrt{14}$.
4. It approaches the origin from the upper half-plane (Im > 0 for $\omega > \sqrt{14}$).

The $\omega \leq 0$ branch is the mirror image.

Traversing $\omega$ from $-\infty$ to $+\infty$:

1. From the origin through the lower half-plane to $-1/12$.
2. Through the upper half-plane leftward to $-2/3$.
3. Through the lower half-plane rightward back to $-1/12$.
4. Through the upper half-plane back to the origin.

Encirclement count by region:

| Location of $-1/k$ | Gain range | Encirclements $N$ | $Z = N + 1$ | Result |
|---|---|---|---|---|
| $-1/k < -2/3$ | $0 < k < 3/2$ | $0$ (outside the curve) | $1$ | unstable |
| $-2/3 < -1/k < -1/12$ | $3/2 < k < 12$ | $-1$ (inner loop: leftward in the upper half, rightward in the lower half, i.e. one counter-clockwise turn) | $0$ | **stable** |
| $-1/12 < -1/k < 0$ | $k > 12$ | $+1$ (small loop near the origin: leftward in the lower half, rightward in the upper half, i.e. clockwise) | $2$ | unstable |

**Endpoints.**

- At $k = 3/2$, $-1/k = -2/3 = L_0(j0)$. Then $1 + kL_0(0) = 0$, so $s = 0$ is a closed-loop root. This is not stable, so the endpoint is excluded.
- At $k = 12$, $-1/k = -1/12 = L_0(\pm j\sqrt{14})$. Then $s = \pm j\sqrt{14}$ are closed-loop roots. This is not stable, so the endpoint is excluded.

**Consistency check.** The data come from $L_0(s) = \dfrac{s+4}{(s-1)(s^2+4s+6)}$. Its characteristic polynomial is $s^3 + 3s^2 + (2+k)s + (4k-6)$. Routh–Hurwitz requires:

- $4k - 6 > 0$, which gives $k > 3/2$;
- $3(2+k) > 4k - 6$, which gives $k < 12$.

This agrees with the Nyquist result.

**Final result:** The closed loop is stable exactly for
$$
k \in \left(\tfrac{3}{2},\, 12\right),
$$
an open interval. Both endpoints are excluded.

**Topic:**
Nyquist stable gain range, unstable plant

### R2-035

**Question:**
Consider the single-input linear system $\dot{x} = A x + B u$ with state $x \in \mathbb{R}^3$, scalar input $u$, and a real parameter $k$:

$$
A = \begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ -6 & -11 & -6 \end{pmatrix}, \qquad B = \begin{pmatrix} 1 \\ k \\ 1 \end{pmatrix}.
$$

The pair $(A,B)$ is called controllable if the controllability matrix $W_c = \begin{pmatrix} B & AB & A^2B \end{pmatrix}$ has rank 3.

Find **all** real values of $k$ for which $(A,B)$ is **not** controllable. Give your answer as a set of exact numbers (fractions where needed). For each value, identify the eigenvalue of $A$ whose mode cannot be influenced by the input.

**Correct Answer:**
**Step 1: Build the controllability matrix.**

$B = (1,\ k,\ 1)^T$.

$AB = (k,\ 1,\ -6 - 11k - 6)^T = (k,\ 1,\ -12 - 11k)^T$.

$A^2B = A(AB) = (1,\ -12 - 11k,\ -6k - 11 - 6(-12 - 11k))^T = (1,\ -12 - 11k,\ 60k + 61)^T$.

$$
W_c = \begin{pmatrix} 1 & k & 1 \\ k & 1 & -12-11k \\ 1 & -12-11k & 60k+61 \end{pmatrix}
$$

**Step 2: Compute the determinant.** Expand along the first row:

- First term: $1\cdot\big[(60k+61) - (12+11k)^2\big] = -121k^2 - 204k - 83$.
- Second term: $-k\big[k(60k+61) + (12+11k)\big] = -60k^3 - 72k^2 - 12k$.
- Third term: $1\cdot\big[k(-12-11k) - 1\big] = -11k^2 - 12k - 1$.

Summing the three terms:

$$
\det W_c = -60k^3 - 204k^2 - 228k - 84 = -12\,(5k^3 + 17k^2 + 19k + 7).
$$

Since $k = -1$ is a root, the cubic factors as $(k+1)(5k^2 + 12k + 7) = (k+1)^2(5k+7)$. Therefore

$$
\det W_c = -12\,(k+1)^2\,(5k+7).
$$

The determinant vanishes only at $k = -1$ (a double root) and $k = -7/5$.

**Step 3: Identify the uncontrollable mode (PBH test).** The characteristic polynomial of $A$ is $s^3 + 6s^2 + 11s + 6 = (s+1)(s+2)(s+3)$, so the eigenvalues are $-1, -2, -3$.

A left eigenvector $w$ satisfies $wA = \lambda w$. Setting $w_3 = 1$ gives $w = (-6/\lambda,\ \lambda+6,\ 1)$. Scaling each one gives:

| $\lambda$ | $w$ | $wB$ |
|---|---|---|
| $-1$ | $(6, 5, 1)$ | $7 + 5k$ |
| $-2$ | $(3, 4, 1)$ | $4 + 4k$ |
| $-3$ | $(2, 3, 1)$ | $3 + 3k$ |

A mode is uncontrollable exactly when $wB = 0$:

- At $k = -7/5$, the mode $\lambda = -1$ is uncontrollable.
- At $k = -1$, both modes $\lambda = -2$ and $\lambda = -3$ are uncontrollable. In this case $\operatorname{rank} W_c = 1$, which is consistent with the double root.

**Final result:** $(A,B)$ is not controllable if and only if

$$
k \in \{-7/5,\ -1\}.
$$

At $k = -7/5$ the uncontrollable eigenvalue is $-1$. At $k = -1$ the uncontrollable eigenvalues are $-2$ and $-3$.

**Topic:**
Parameter values causing loss of controllability

### R2-036

**Question:**
Consider the single-output linear system

$$
\dot{x} = A x, \qquad y = C x,
$$

with $x \in \mathbb{R}^3$, real parameters $a, b$, and

$$
A = \begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ -6 & -11 & -6 \end{pmatrix}, \qquad C = \begin{pmatrix} a & b & 1 \end{pmatrix}.
$$

The pair $(A,C)$ is called observable if the observability matrix

$$
W_o = \begin{pmatrix} C \\ CA \\ CA^2 \end{pmatrix}
$$

has rank $3$. Otherwise it is unobservable.

Find the set of all real pairs $(a,b)$ for which $(A,C)$ is unobservable. Give your answer as an exact description of the set in the $(a,b)$-plane, stated as a union of curves, each given by an equation in $a$ and $b$. Justify that your set is complete.

**Correct Answer:**
**Eigenvalues.** $A$ is in companion form, so its characteristic polynomial is

$$
p(s) = s^3 + 6s^2 + 11s + 6 = (s+1)(s+2)(s+3).
$$

The eigenvalues are $\lambda \in \{-1,-2,-3\}$. They are distinct, so $A$ is diagonalizable.

**Eigenvectors.** For a companion matrix of this form, $v(\lambda) = (1,\ \lambda,\ \lambda^2)^T$ is an eigenvector for each eigenvalue $\lambda$. To check: $A v = (\lambda,\ \lambda^2,\ -6-11\lambda-6\lambda^2)^T$. Since $p(\lambda)=0$, we have $-6-11\lambda-6\lambda^2 = \lambda^3$, so $Av = \lambda v$.

**PBH test.** $(A,C)$ is unobservable if and only if $C v = 0$ for some eigenvector $v$ of $A$. Each eigenvalue is simple, so each eigenspace is one-dimensional, and

$$
C v(\lambda) = a + b\lambda + \lambda^2 =: q(\lambda).
$$

So $(A,C)$ is unobservable exactly when $q(s) = s^2 + bs + a$ has a root at $-1$, $-2$ or $-3$:

- $\lambda=-1$: $a - b + 1 = 0$
- $\lambda=-2$: $a - 2b + 4 = 0$
- $\lambda=-3$: $a - 3b + 9 = 0$

**Completeness check via the determinant.** Compute the rows of $W_o$:

- $C = (a,\ b,\ 1)$
- $CA = (-6,\ a-11,\ b-6)$
- $CA^2 = (36-6b,\ 60-11b,\ a-6b+25)$

Expanding gives

$$
\det W_o = (a-b+1)(a-2b+4)(a-3b+9).
$$

As a spot check, at $(a,b)=(0,0)$ both sides equal $36$. The rank is less than $3$ exactly when this product vanishes, which confirms that the three lines are the whole set and nothing else.

Finding only one of the lines, for example $a = b-1$, is incomplete. The three lines meet pairwise at:

- $(2,3)$, where $q(s)=(s+1)(s+2)$
- $(3,4)$, where $q(s)=(s+1)(s+3)$
- $(6,5)$, where $q(s)=(s+2)(s+3)$

At these points two modes are unobservable and $\operatorname{rank} W_o = 1$.

Final result:

$$
\{(a,b)\in\mathbb{R}^2 : (a-b+1)(a-2b+4)(a-3b+9)=0\},
$$

which is the union of the three lines $a = b-1$, $a = 2b-4$ and $a = 3b-9$.

**Topic:**
Parameter set making state-space system unobservable

### R2-037

**Question:**
Consider the single-input linear system $\dot{x} = A x + B u$ with $x \in \mathbb{R}^3$, $u \in \mathbb{R}$, a real parameter $a$, and

$A = \begin{bmatrix} a & 1 & 0 \\ 0 & -1 & 1 \\ 0 & 0 & 2 \end{bmatrix}, \qquad B = \begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix}.$

Use these definitions:

- The system is **controllable** if the controllability matrix $W_r = [\,B \;\; AB \;\; A^2B\,]$ has rank 3.
- The system is **stabilizable** if there exists a real $1\times 3$ gain $K$ such that, under state feedback $u = -Kx$, every eigenvalue of $A - BK$ has strictly negative real part. Eigenvalues with real part exactly zero do not count as stable.

Find the set $S$ of all real values of $a$ for which the system is stabilizable **but not controllable**.

$S$ is not the set of all $a$ for which the system fails to be controllable. It is also not the set of all $a$ for which the system is stabilizable.

Give $S$ as an exact set of real numbers, for example $\{\ldots\}$ with exact radicals and no decimals.

**Correct Answer:**
**Step 1: Controllability matrix.**

- $AB = [a+1,\; 0,\; 2]^T$.
- $A^2B = A\,[a+1,\;0,\;2]^T = [a^2+a,\; 2,\; 4]^T$.

So

$W_r = \begin{bmatrix} 1 & a+1 & a^2+a \\ 1 & 0 & 2 \\ 1 & 2 & 4 \end{bmatrix}.$

Expanding along the first row:

$\det W_r = 1(0\cdot 4 - 2\cdot 2) - (a+1)(4-2) + (a^2+a)(2-0) = -4 - 2a - 2 + 2a^2 + 2a = 2a^2 - 6 = 2(a^2-3).$

The system is not controllable exactly when $a = \pm\sqrt{3}$.

**Step 2: Locate the uncontrollable mode with the PBH test.**

$A$ is upper triangular, so its eigenvalues are $a$, $-1$ and $2$. An eigenvalue $\lambda$ is uncontrollable if and only if some left eigenvector $w$ (with $wA = \lambda w$) satisfies $wB = 0$.

- **$\lambda = 2$ (for $a \neq 2$):** $w = [0,0,1]$, so $wB = 1 \neq 0$. This mode is controllable.
- **$\lambda = -1$ (for $a \neq -1$):** $w = [0,-3,1]$, so $wB = -2 \neq 0$. This mode is controllable.
- **$\lambda = a$:** take $w = [1, w_2, w_3]$.
  - $wA = aw$ gives $1 - w_2 = a w_2$, so $w_2 = \frac{1}{1+a}$.
  - It also gives $w_2 + 2w_3 = a w_3$, so $w_3 = -\frac{1}{(1+a)(2-a)}$.
  - Then $wB = \dfrac{(1+a)(2-a) + (2-a) - 1}{(1+a)(2-a)} = \dfrac{3-a^2}{(1+a)(2-a)}$.
  - This is zero exactly at $a = \pm\sqrt{3}$, which agrees with Step 1.
- **Repeated eigenvalues ($a=-1$ or $a=2$):** the left eigenspace is one-dimensional, namely $[0,-3,1]$ or $[0,0,1]$, and $wB \neq 0$. So the system is controllable there, consistent with $\det W_r \neq 0$.

**Step 3: Classify the two values.**

Under state feedback, the uncontrollable eigenvalue cannot be moved. The controllable eigenvalues can be placed anywhere, so the system is stabilizable if and only if every uncontrollable eigenvalue has negative real part.

- $a = \sqrt{3}$: the uncontrollable eigenvalue is $\sqrt{3} > 0$. The system is **not stabilizable**.
- $a = -\sqrt{3}$: the uncontrollable eigenvalue is $-\sqrt{3} < 0$. The remaining modes $-1$ and $2$ are controllable and can be placed in the left half-plane. The system is **stabilizable but not controllable**.

For every other $a$ the system is controllable, so it cannot belong to $S$.

The set of non-controllable values, $\{-\sqrt{3}, \sqrt{3}\}$, is not the answer.

**Final result:** $S = \{-\sqrt{3}\}$.

**Topic:**
Stabilizable but not controllable parameter values

### R2-038

**Question:**
Consider the autonomous linear system $\dot{x} = A x$ with state $x \in \mathbb{R}^3$ and

$$
A = \begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ -k & -2 & -3 \end{pmatrix},
$$

where $k$ is a real parameter. This matrix could arise, for example, as the closed-loop dynamics matrix of the plant $1/(s(s+1)(s+2))$ under proportional output feedback of gain $k$ written in controllable canonical form. You should not, however, assume that $k \geq 0$.

Call $A$ diagonalizable if there is an invertible complex matrix $T$ such that $T^{-1} A T$ is diagonal. This is equivalent to $\mathbb{C}^3$ having a basis of eigenvectors of $A$.

Determine the complete set of real values of $k$ for which $A$ is not diagonalizable. Give the answer as a set of exact expressions using radicals. Justify both of the following:

- every value in your set makes $A$ non-diagonalizable;
- no other real $k$ does.

**Correct Answer:**
**Step 1: Characteristic polynomial.**
$A$ is in companion (controllable canonical) form, so
$$
p(s) = \det(sI - A) = s^3 + 3s^2 + 2s + k.
$$

**Step 2: Geometric multiplicity is always 1.**
For any complex $\lambda$, the first two rows of $A - \lambda I$ are $(-\lambda,\ 1,\ 0)$ and $(0,\ -\lambda,\ 1)$. Their $2\times 2$ minor in columns 2 and 3 is
$$
\det\begin{pmatrix}1 & 0\\ -\lambda & 1\end{pmatrix} = 1 \neq 0.
$$
So $\operatorname{rank}(A - \lambda I) \geq 2$ for every $\lambda$. Each eigenvalue therefore has geometric multiplicity exactly 1.

It follows that $A$ is diagonalizable if and only if all three eigenvalues are distinct. Equivalently, $A$ is non-diagonalizable if and only if $p$ has a repeated root.

**Step 3: Repeated roots.**
A repeated root $s_0$ must satisfy $p(s_0) = 0$ and $p'(s_0) = 0$.

The derivative is $p'(s) = 3s^2 + 6s + 2$. Setting it to zero gives
$$
s_0 = -1 \pm \tfrac{\sqrt{3}}{3}.
$$

Since $p(s_0) = 0$ means $k = -s_0(s_0+1)(s_0+2)$, we evaluate at each root.

For $s_0 = -1 + \tfrac{\sqrt3}{3}$:
$$
k = \left(1-\tfrac{1}{\sqrt3}\right)\tfrac{1}{\sqrt3}\left(1+\tfrac{1}{\sqrt3}\right) = \tfrac{1}{\sqrt3}\left(1 - \tfrac13\right) = \tfrac{2\sqrt3}{9}.
$$
The double eigenvalue is $-1+\tfrac{\sqrt3}{3}$ and the simple one is $-1-\tfrac{2\sqrt3}{3}$.

For $s_0 = -1 - \tfrac{\sqrt3}{3}$, the same computation gives $k = -\tfrac{2\sqrt3}{9}$. The double eigenvalue is $-1-\tfrac{\sqrt3}{3}$ and the simple one is $-1+\tfrac{2\sqrt3}{3}$.

As a cross-check, the discriminant of $s^3+3s^2+2s+k$ is
$$
\Delta = 18\cdot3\cdot2\,k - 4\cdot27\,k + 9\cdot4 - 4\cdot8 - 27k^2 = 4 - 27k^2.
$$
It vanishes exactly when $k = \pm\tfrac{2}{3\sqrt3} = \pm\tfrac{2\sqrt3}{9}$.

A triple root is impossible. It would require $p(s) = (s+1)^3 = s^3+3s^2+3s+1$, but the $s$-coefficient of $p$ is 2, not 3.

**Step 4: Conclusion.**
At both values the double eigenvalue has geometric multiplicity 1, less than its algebraic multiplicity 2. So $A$ has a $2\times2$ Jordan block and is not diagonalizable. For every other real $k$ the three eigenvalues are distinct, so $A$ is diagonalizable.

The value $k = -\tfrac{2\sqrt3}{9}$ (a negative gain) is easily missed by someone who only considers the root-locus break-away point for $k > 0$.

**Final answer:** $\left\{ -\dfrac{2\sqrt{3}}{9},\ \dfrac{2\sqrt{3}}{9} \right\}$, which is approximately $\{-0.3849,\ 0.3849\}$.

**Topic:**
Non-diagonalizable companion matrix parameter values

### R2-039

**Question:**
Consider the linear time-invariant system $\dot{x}(t) = A x(t)$ with

$$
A = \begin{pmatrix} -1 & 1 & 2 \\ 0 & -1 & 1 \\ 0 & 0 & -3 \end{pmatrix}.
$$

Here $e^{At}$ is the matrix exponential, defined by $e^{At} = \sum_{k=0}^{\infty} \frac{(At)^k}{k!}$. It is the state-transition matrix, so $x(t) = e^{At}x(0)$. Rows and columns are numbered $1,2,3$ from the top left. Note that $A$ has the repeated eigenvalue $-1$.

Find the entry in row 1, column 3 of $e^{A t}$ evaluated at $t = 1$, that is, $\left[e^{A}\right]_{13}$. Give the result as an exact closed-form expression in terms of powers of $e$. Also give its decimal value to 5 significant figures.

**Correct Answer:**
**Method: resolvent and inverse Laplace transform.** We use $e^{At} = \mathcal{L}^{-1}\{(sI-A)^{-1}\}$.

**Step 1. Set up the resolvent.**

$$
sI - A = \begin{pmatrix} s+1 & -1 & -2 \\ 0 & s+1 & -1 \\ 0 & 0 & s+3 \end{pmatrix}, \qquad \det(sI-A) = (s+1)^2(s+3).
$$

**Step 2. Find the (1,3) entry of the inverse.** The (1,3) entry of the inverse is the (3,1) cofactor divided by the determinant. The (3,1) cofactor is

$$
\det\begin{pmatrix} -1 & -2 \\ s+1 & -1 \end{pmatrix} = 1 + 2(s+1) = 2s+3.
$$

So
$$
\left[(sI-A)^{-1}\right]_{13} = \frac{2s+3}{(s+1)^2(s+3)}.
$$

**Step 3. Partial fractions, including the repeated pole.** Write

$$
\frac{2s+3}{(s+1)^2(s+3)} = \frac{a}{s+1} + \frac{b}{(s+1)^2} + \frac{c}{s+3}.
$$

- $c = \left.\frac{2s+3}{(s+1)^2}\right|_{s=-3} = \frac{-3}{4} = -\frac{3}{4}$.
- $b = \left.\frac{2s+3}{s+3}\right|_{s=-1} = \frac{1}{2}$.
- $a = \left.\frac{d}{ds}\frac{2s+3}{s+3}\right|_{s=-1} = \left.\frac{3}{(s+3)^2}\right|_{s=-1} = \frac{3}{4}$.

Consistency check: the $s^2$ coefficient of the numerator is $a + c = 0$, which is correct.

**Step 4. Inverse Laplace transform.**

$$
\left[e^{At}\right]_{13} = \tfrac{3}{4}e^{-t} + \tfrac{1}{2}t e^{-t} - \tfrac{3}{4}e^{-3t}.
$$

Two checks:
- At $t=0$ the value is $\tfrac34 + 0 - \tfrac34 = 0$. This matches $[I]_{13} = 0$.
- The derivative at $t=0$ is $-\tfrac34 + \tfrac12 + \tfrac94 = 2$. This matches $A_{13} = 2$.

**Step 5. Evaluate at $t = 1$.**

$$
\left[e^{A}\right]_{13} = \tfrac34 e^{-1} + \tfrac12 e^{-1} - \tfrac34 e^{-3} = \tfrac{5}{4}e^{-1} - \tfrac{3}{4}e^{-3}.
$$

Numerically, $1.25 \times 0.367879 - 0.75 \times 0.049787 = 0.459849 - 0.037340$.

**Final answer:** $\left[e^{A}\right]_{13} = \dfrac{5}{4}e^{-1} - \dfrac{3}{4}e^{-3} = \dfrac{5e^{2} - 3}{4e^{3}} \approx 0.42251$.

**Topic:**
Matrix exponential entry, repeated eigenvalue

### R2-040

**Question:**
Consider the single-input, single-output linear time-invariant system

$$
\dot x = A x + B u,\qquad y = C x,
$$

with $x\in\mathbb{R}^3$, a real parameter $k$, and

$$
A=\begin{bmatrix}-1 & 1 & 0\\ 0 & -2 & 1\\ 0 & 0 & -3\end{bmatrix},\qquad B=\begin{bmatrix}0\\0\\1\end{bmatrix},\qquad C=\begin{bmatrix}3-k & k-3 & 1\end{bmatrix},\qquad D=0.
$$

A realization $(A,B,C)$ is called minimal if no state-space realization of the same transfer function $G(s)=C(sI-A)^{-1}B$ has fewer states. Equivalently, it is minimal if and only if it is both reachable and observable.

Find the complete set of real values of $k$ for which this realization is not minimal. For each such $k$, give the order (number of states) of a minimal realization of $G(s)$.

State your answer as a set of exact pairs $(k,\ n_{\min})$, with $k$ given as an exact rational number.

**Correct Answer:**
**Reachability.** The reachability matrix does not depend on $k$:

$AB=[0,\,1,\,-3]^T$ and $A^2B=[1,\,-5,\,9]^T$, so

$$
W_r=\begin{bmatrix}0&0&1\\0&1&-5\\1&-3&9\end{bmatrix}.
$$

Its determinant is $\det W_r=-1\neq 0$. The system is therefore reachable for every $k$. Non-minimality can only come from a loss of observability, which happens exactly when a pole of $A$ is cancelled in $G(s)$.

**Transfer function.** Because $A$ is upper triangular, we can solve $(sI-A)X=B$ from the bottom row up:

- $X_3=\dfrac{1}{s+3}$
- $X_2=\dfrac{1}{(s+2)(s+3)}$
- $X_1=\dfrac{1}{(s+1)(s+2)(s+3)}$

This gives

$$
G(s)=\frac{c_1+c_2(s+1)+c_3(s+1)(s+2)}{(s+1)(s+2)(s+3)}=\frac{N(s)}{(s+1)(s+2)(s+3)}.
$$

With $c_1=3-k$, $c_2=k-3$ and $c_3=1$, the numerator is

$$
N(s)=s^2+ks+2.
$$

The poles $-1,-2,-3$ are distinct and the system is reachable. So the realization is non-minimal exactly when $N$ vanishes at one of these poles:

- $N(-1)=3-k=0$ gives $k=3$.
- $N(-2)=6-2k=0$ gives $k=3$.
- $N(-3)=11-3k=0$ gives $k=11/3$.

**Case $k=3$.** Here $N(s)=(s+1)(s+2)$, so $G(s)=\dfrac{1}{s+3}$. Two poles cancel and the minimal order is $1$.

As a check, $C=[0,0,1]$, $CA=[0,0,-3]$ and $CA^2=[0,0,9]$, so the observability matrix has rank 1.

**Case $k=11/3$.** Here $N(s)=(s+3)(s+\tfrac23)$, so

$$
G(s)=\dfrac{s+2/3}{(s+1)(s+2)}.
$$

No further cancellation occurs, because $-2/3\notin\{-1,-2\}$. The minimal order is $2$.

**Every other real $k$.** No pole is cancelled, so the realization is minimal with order 3.

Final result:

$$
\{(k,n_{\min})\}=\{(3,\ 1),\ (11/3,\ 2)\}
$$

That is, the realization is non-minimal only for $k=3$, where the minimal order is 1, and for $k=11/3$, where the minimal order is 2.

**Topic:**
Parameter values giving non-minimal realization

### R2-041

**Question:**
A two-state linear actuator model is given in state-space form

$\dot{x} = A x + B u, \qquad y = C x + D u,$

with

$A = \begin{pmatrix} -2 & 1 \\ -3 & -4 \end{pmatrix}, \quad B = \begin{pmatrix} 1 \\ -2 \end{pmatrix}, \quad C = \begin{pmatrix} -1 & 2 \end{pmatrix}, \quad D = 3.$

Here $u$ is the signed actuator input in the model's own positive direction. The actuator is mounted reversed, so the command signal $r$ sent by the controller drives the model input as

$u(t) = -r(t).$

The output $y$ is measured directly, with no sign change. All initial conditions are zero. The transfer function from $u$ to $y$ is defined as $Y(s)/U(s) = C(sI-A)^{-1}B + D$.

Find the exact transfer function $G_{ry}(s) = Y(s)/R(s)$ from the command $r$ to the measured output $y$. Give it as a ratio of polynomials in $s$ with integer coefficients and a monic denominator, so that the coefficient of $s^2$ in the denominator is $+1$. Include any overall sign in the numerator.

**Correct Answer:**
**Step 1: resolvent.**

$sI - A = \begin{pmatrix} s+2 & -1 \\ 3 & s+4 \end{pmatrix}$

$\det(sI-A) = (s+2)(s+4) + 3 = s^2 + 6s + 11$

$\operatorname{adj}(sI-A) = \begin{pmatrix} s+4 & 1 \\ -3 & s+2 \end{pmatrix}$

**Step 2: numerator of the strictly proper part.**

$\operatorname{adj}(sI-A)\,B = \begin{pmatrix} (s+4) - 2 \\ -3 - 2(s+2) \end{pmatrix} = \begin{pmatrix} s+2 \\ -2s-7 \end{pmatrix}$

$C\,\operatorname{adj}(sI-A)\,B = -(s+2) + 2(-2s-7) = -5s - 16$

So $C(sI-A)^{-1}B = \dfrac{-5s-16}{s^2+6s+11}$.

**Step 3: add the feedthrough term.**

$G_{uy}(s) = \dfrac{-5s-16}{s^2+6s+11} + 3 = \dfrac{3s^2 + 18s + 33 - 5s - 16}{s^2+6s+11} = \dfrac{3s^2 + 13s + 17}{s^2+6s+11}$

**Step 4: apply the reversed mounting.**

Since $u = -r$, we have $U(s) = -R(s)$, so $G_{ry}(s) = -G_{uy}(s)$.

The poles are the roots of $s^2+6s+11$, namely $s = -3 \pm j\sqrt{2}$, so the system is stable. The DC gain is $G_{ry}(0) = -17/11$.

Final result:

$G_{ry}(s) = \dfrac{-3s^2 - 13s - 17}{s^2 + 6s + 11}$

**Topic:**
State-space to transfer function with feedthrough

### R2-042

**Question:**
Consider the linear time-invariant system $\dot{x} = A(k)\,x$ with real scalar parameter $k$ and

$$
A(k) = \begin{pmatrix} 0 & 1 \\ 1-k & k-3 \end{pmatrix}.
$$

Consider the Lyapunov equation

$$
A(k)^T P + P\,A(k) = -I,
$$

where $I$ is the $2\times 2$ identity and $P$ is an unknown real symmetric $2\times 2$ matrix. "Positive definite" means $x^T P x > 0$ for all nonzero $x \in \mathbb{R}^2$.

Determine the set of all real $k$ for which there exists a real symmetric matrix $P$ that satisfies this equation exactly and is positive definite.

Give the answer as a set in interval notation. State explicitly whether each endpoint is included. For each endpoint, justify your decision by saying whether a symmetric solution $P$ exists at that value of $k$, and if so, whether any such solution is positive definite.

**Correct Answer:**
**Step 1: Solve the equation for general $k$.**

Write $a_0 = k-1$ and $a_1 = 3-k$, so that $A = \begin{pmatrix} 0 & 1 \\ -a_0 & -a_1 \end{pmatrix}$. Let $P = \begin{pmatrix} p_1 & p_2 \\ p_2 & p_3 \end{pmatrix}$.

First compute

$$
A^T P = \begin{pmatrix} -a_0 p_2 & -a_0 p_3 \\ p_1 - a_1 p_2 & p_2 - a_1 p_3 \end{pmatrix}.
$$

Adding its transpose and setting the result equal to $-I$ gives three equations:
- Entry (1,1): $-2a_0 p_2 = -1$.
- Entry (1,2): $p_1 - a_1 p_2 - a_0 p_3 = 0$.
- Entry (2,2): $2p_2 - 2a_1 p_3 = -1$.

If $a_0 \neq 0$ and $a_1 \neq 0$, the solution is unique:

$$
p_2 = \frac{1}{2a_0}, \qquad p_3 = \frac{1+a_0}{2a_0a_1}, \qquad p_1 = \frac{a_1}{2a_0} + \frac{1+a_0}{2a_1}.
$$

**Step 2: Positive definiteness away from the endpoints.**

For a $2\times 2$ symmetric matrix, $P$ is positive definite if and only if $p_3 > 0$ and $\det P > 0$. A direct computation gives

$$
\det P = p_1p_3 - p_2^2 = \frac{a_1^2 + (1+a_0)^2}{4a_0a_1^2}.
$$

- The numerator is positive and $a_1^2 > 0$, so $\det P > 0$ if and only if $a_0 > 0$.
- Given $a_0 > 0$, $p_3 > 0$ if and only if $a_1 > 0$.

So $P$ is positive definite if and only if $k-1 > 0$ and $3-k > 0$, that is, $1 < k < 3$. This agrees with the Lyapunov theorem, since $\det(sI-A) = s^2 + (3-k)s + (k-1)$ is Hurwitz exactly when $1 < k < 3$.

**Step 3: The endpoints.**

- **$k = 1$ ($a_0 = 0$):** The (1,1) equation becomes $0 = -1$, so no symmetric $P$ exists. A second way to see this: $A$ has eigenvalue $0$ with eigenvector $v = (1,0)^T$. Then $v^T(A^TP + PA)v = 2\,v^T P (Av) = 0$, but $v^T(-I)v = -1$.
- **$k = 3$ ($a_1 = 0$):** Here $a_0 = 2$ and $p_2 = 1/4$. The (2,2) equation becomes $2p_2 = -1$, which requires $p_2 = -1/2$. This is a contradiction, so no solution exists. A second way to see this: $A$ has eigenvalues $\pm j\sqrt{2}$. For an eigenvector $v$, $v^*(A^TP+PA)v = (\bar\lambda + \lambda)\,v^*Pv = 0 \neq -\|v\|^2$.

Neither endpoint is included.

**Step 4: Outside the interval.**

For $k < 1$ or $k > 3$ (with $k \neq 1, 3$), the solution $P$ exists and is unique, but it is not positive definite.

**Final answer:** The set is the open interval $(1,\,3)$, with both endpoints excluded.

**Topic:**
Lyapunov equation positive definiteness parameter range

### R2-043

**Question:**
Consider the autonomous linear system $\dot{x} = A x$, $x(0) = x_0 \in \mathbb{R}^3$, with

$$
A = \begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 2 & 1 & -2 \end{pmatrix}.
$$

There is no input. Call the free response $x(t) = e^{At}x_0$ *bounded* if there is a constant $M < \infty$ such that $\|x(t)\| \leq M$ for all $t \geq 0$.

(a) Find the eigenvalues of $A$.

(b) Determine the **complete set** $\mathcal{S} \subset \mathbb{R}^3$ of all initial conditions $x_0 = (x_{0,1}, x_{0,2}, x_{0,3})^T$ for which the free response is bounded. You must give every such $x_0$, not just one example.

Give $\mathcal{S}$ in the form $\mathcal{S} = \{x_0 \in \mathbb{R}^3 : a_1 x_{0,1} + a_2 x_{0,2} + a_3 x_{0,3} = 0\}$. The coefficients $a_1, a_2, a_3$ must be integers with greatest common divisor $1$ and $a_3 > 0$. Also state what happens to $x(t)$ as $t \to \infty$ for $x_0 \in \mathcal{S}$.

**Correct Answer:**
**(a)** $A$ is in companion form. Its last row is $(2, 1, -2)$, so the characteristic polynomial is

$$
\det(sI - A) = s^3 + 2s^2 - s - 2.
$$

This factors as $s^2(s+2) - (s+2) = (s+2)(s-1)(s+1)$.

The eigenvalues are therefore $\lambda_1 = 1$, $\lambda_2 = -1$ and $\lambda_3 = -2$. They are distinct, so $A$ is diagonalizable.

**(b)** Use the right eigenvectors $v_i$ and the left eigenvectors $w_i^T$. Normalize them so that $w_i^T v_j = \delta_{ij}$. Then the free response is

$$
x(t) = \sum_i e^{\lambda_i t} v_i \,(w_i^T x_0).
$$

The terms for $\lambda = -1$ and $\lambda = -2$ decay for every $x_0$. The term $e^{t} v_1 (w_1^T x_0)$ grows without bound unless $w_1^T x_0 = 0$. So $x(t)$ is bounded if and only if $x_0$ has no component along the unstable mode.

Find the left eigenvector for $\lambda_1 = 1$ from $w^T A = w^T$, with $w = (w_1, w_2, w_3)$:

$$
w^T A = (2w_3,\; w_1 + w_3,\; w_2 - 2w_3).
$$

Setting this equal to $(w_1, w_2, w_3)$ gives:
- $w_1 = 2w_3$
- $w_2 = w_1 + w_3 = 3w_3$
- $w_2 - 2w_3 = w_3$, which is consistent with the first two.

Taking $w_3 = 1$ gives $w = (2, 3, 1)$.

**Cross-check.** The stable right eigenvectors are $v_2 = (1, -1, 1)^T$ and $v_3 = (1, -2, 4)^T$. Each has the form $(1, \lambda, \lambda^2)$, as expected for a companion matrix. Both satisfy the constraint: $2 - 3 + 1 = 0$ and $2 - 6 + 4 = 0$. So the set $\mathcal{S}$ is exactly $\operatorname{span}\{v_2, v_3\}$, which is the stable subspace.

A single stable eigenvector such as $(1, -1, 1)^T$ is only one member of the set. The complete set is the whole plane.

For every $x_0 \in \mathcal{S}$, $x(t) = c_2 e^{-t} v_2 + c_3 e^{-2t} v_3 \to 0$ as $t \to \infty$. The decay is exponential, so the response is not merely bounded.

Final result:
$$
\mathcal{S} = \{x_0 \in \mathbb{R}^3 : 2x_{0,1} + 3x_{0,2} + x_{0,3} = 0\},
$$
so $(a_1, a_2, a_3) = (2, 3, 1)$. This set is the plane spanned by $(1,-1,1)^T$ and $(1,-2,4)^T$, and on it $x(t) \to 0$ exponentially.

**Topic:**
Bounded free response with unstable mode

### R2-045

**Question:**
Consider the continuous-time plant

$$
\dot{x} = A x + B u, \qquad y = C x,
$$

with

$$
A = \begin{bmatrix} 0 & 1 \\ 2 & -1 \end{bmatrix}, \qquad B = \begin{bmatrix} 0 \\ 1 \end{bmatrix}, \qquad C = \begin{bmatrix} 1 & 0 \end{bmatrix}.
$$

A state observer is built with the following sign convention. The output prediction error (innovation) is defined as $\nu = C\hat{x} - y$, that is, predicted output minus measured output. The observer is

$$
\dot{\hat{x}} = A\hat{x} + B u + L\,\nu = A\hat{x} + Bu + L\,(C\hat{x} - y),
$$

with the given gain

$$
L = \begin{bmatrix} 3 \\ 4 \end{bmatrix}.
$$

Define the estimation error as $e = x - \hat{x}$.

(a) Derive the matrix $M$ for which $\dot{e} = M e$, using exactly the observer equation above.

(b) Give the eigenvalues of $M$ as exact expressions. Radicals are allowed.

(c) Decide whether $\hat{x}(t) \to x(t)$ for every initial plant state, every initial estimate and every input $u(t)$. Answer "converges" or "does not converge".

**Correct Answer:**
**(a) Error dynamics.** Subtract the observer equation from the plant equation:

$$
\dot{e} = \dot{x} - \dot{\hat{x}} = Ax + Bu - A\hat{x} - Bu - L(C\hat{x} - Cx) = A e + L C (x - \hat{x}) = (A + LC)\,e.
$$

The innovation is defined as $C\hat{x} - y$, the reverse of the common $y - C\hat{x}$. Because of this, the error matrix is $M = A + LC$, not $A - LC$. The input term cancels, so $u$ has no effect on $e$.

$$
LC = \begin{bmatrix} 3 & 0 \\ 4 & 0 \end{bmatrix}, \qquad M = A + LC = \begin{bmatrix} 3 & 1 \\ 6 & -1 \end{bmatrix}.
$$

**(b) Eigenvalues.**

$$
\det(sI - M) = (s-3)(s+1) - 6 = s^2 - 2s - 9.
$$

The roots are

$$
s = 1 \pm \sqrt{10} \approx 4.162,\ -2.162.
$$

**(c) Convergence.** The eigenvalue $1 + \sqrt{10}$ has positive real part. For any initial error with a nonzero component along its eigenvector, $\|e(t)\|$ grows like $e^{(1+\sqrt{10})t}$, so the estimate does not converge for every initial condition.

For comparison, the standard formula $A - LC = \begin{bmatrix} -3 & 1 \\ -2 & -1 \end{bmatrix}$ gives the polynomial $s^2 + 4s + 5$ with roots $-2 \pm j$. That would wrongly suggest convergence. Under the stated convention, this gain destabilizes the error.

**Final result:** $M = \begin{bmatrix} 3 & 1 \\ 6 & -1 \end{bmatrix}$, with eigenvalues $\{1 + \sqrt{10},\ 1 - \sqrt{10}\}$. The estimate **does not converge**.

**Topic:**
Observer error dynamics with innovation sign convention

### R2-046

**Question:**
A plant is described by the ODE

$$
\ddot y(t) + 3\dot y(t) - 4y(t) = 2u(t),
$$

where $u$ is the plant input and $y$ is the measured output. It is controlled by a PI controller in a unity negative-feedback loop with reference $r$. The controller is implemented with an explicit integrator state $z$:

$$
e(t) = r(t) - y(t), \qquad \dot z(t) = e(t), \qquad u(t) = k_p\, e(t) + k_i\, z(t).
$$

The proportional gain is fixed at $k_p = 5$. The integral gain $k_i$ is a real number and may be positive, zero or negative.

The closed-loop system has state $(y, \dot y, z)$. It is called stable if it is asymptotically stable, meaning every eigenvalue of its closed-loop state matrix has a strictly negative real part. Eigenvalues on the imaginary axis, including $s = 0$, count as not stable.

Determine the exact set of all real values of $k_i$ for which the closed loop is stable. Give the answer as an interval with exact numerical endpoints, and state clearly whether each endpoint is included or excluded.

**Correct Answer:**
**State equations.** Take $x_1 = y$, $x_2 = \dot y$ and $x_3 = z$, and set $r = 0$ for the stability analysis. Then $e = -x_1$ and $u = -k_p x_1 + k_i x_3$, which gives

$$
\dot x = \begin{pmatrix} 0 & 1 & 0 \\ 4 - 2k_p & -3 & 2k_i \\ -1 & 0 & 0 \end{pmatrix} x.
$$

**Characteristic polynomial.** Expanding $\det(sI - A)$ gives

$$
p(s) = s^3 + 3s^2 + (2k_p - 4)s + 2k_i.
$$

This is the same as $s(s^2+3s-4) + 2(k_p s + k_i)$. With $k_p = 5$:

$$
p(s) = s^3 + 3s^2 + 6s + 2k_i.
$$

**Routh–Hurwitz.** A cubic $s^3 + a_2 s^2 + a_1 s + a_0$ has all its roots in the open left half-plane if and only if $a_2 > 0$, $a_0 > 0$ and $a_2 a_1 > a_0$.

- $a_2 = 3 > 0$ always holds.
- $a_0 = 2k_i > 0$ requires $k_i > 0$.
- $a_2 a_1 = 3 \cdot 6 = 18 > 2k_i$ requires $k_i < 9$.

**Endpoints.**

- **At $k_i = 0$:** $p(s) = s(s^2 + 3s + 6)$, so there is an eigenvalue at $s = 0$. This is the integrator mode, which is uncontrolled when $k_i = 0$. The loop is not asymptotically stable, so $k_i = 0$ is excluded. Note that the input–output map $2k_p/(s^2+3s+6)$ would look stable here; the explicit integrator state is what decides this case.
- **At $k_i = 9$:** $p(s) = s^3 + 3s^2 + 6s + 18 = (s+3)(s^2+6)$, so there are eigenvalues at $\pm j\sqrt6$. The loop is not asymptotically stable, so $k_i = 9$ is excluded.
- **Outside the interval:** for $k_i < 0$ there is a real positive root, because $a_0 < 0$. For $k_i > 9$, the Routh array has two sign changes, so there are two right-half-plane roots.

Final result:

$$
\{\,k_i \in \mathbb{R} : 0 < k_i < 9\,\} = (0,\,9).
$$

Both endpoints are excluded.

**Topic:**
PI stability range for unstable second-order plant

### R2-047

**Question:**
A plant has transfer function $P(s) = \dfrac{1}{s(s+3)}$. It is controlled by an ideal PD controller $C(s) = k_p + k_d s$ in a unity negative-feedback loop: $u = C(s)\,e$ with $e = r - y$. The gains $k_p$ and $k_d$ are real numbers whose signs are not restricted in advance. The closed-loop poles are the roots of the characteristic polynomial $s(s+3) + k_d s + k_p$, which is the numerator of $1 + P(s)C(s)$.

(a) Find the complete set of gain pairs $(k_p, k_d)$ for which two conditions hold. First, the closed loop is asymptotically stable. Second, the closed-loop characteristic polynomial has a repeated (double) root. Give the set as an exact expression, with $k_p$ written as a function of $k_d$ and the exact admissible range of $k_d$ stated. Also give the location of the double pole as an exact expression in terms of $k_d$, and separately in terms of $k_p$.

(b) Give the unique gain pair that places the double closed-loop pole at $s = -5$, as exact numbers.

**Correct Answer:**
**Characteristic polynomial.** With unity negative feedback, $1 + \dfrac{k_p + k_d s}{s(s+3)} = 0$ gives

$$
s^2 + (3 + k_d)s + k_p = 0.
$$

**Double root.** A quadratic has a double root exactly when its discriminant is zero:

$$
(3 + k_d)^2 - 4k_p = 0 \quad\Longleftrightarrow\quad k_p = \frac{(3 + k_d)^2}{4}.
$$

The double root is then

$$
s^* = -\frac{3 + k_d}{2}.
$$

**Stability.** A second-order polynomial with real coefficients is asymptotically stable exactly when both coefficients are positive. This requires $3 + k_d > 0$ and $k_p > 0$. Equivalently, the double pole must satisfy $s^* < 0$, which gives $k_d > -3$. When $k_d > -3$, the condition $k_p = (3+k_d)^2/4 > 0$ holds automatically.

The boundary case $k_d = -3$ gives $k_p = 0$ and a double pole at $s = 0$, which is not asymptotically stable. For $k_d < -3$, the double pole lies in the right half-plane.

**Pole location in terms of $k_p$.** On this family, $(3 + k_d)/2 = \sqrt{k_p}$, taking the positive root because $3 + k_d > 0$. Hence $s^* = -\sqrt{k_p}$.

The family has infinitely many members. Any single pair, for example one chosen to hit one particular pole location, is only one member of it.

**(b)** Matching coefficients with $(s + 5)^2 = s^2 + 10s + 25$ gives $3 + k_d = 10$ and $k_p = 25$. So $k_d = 7$ and $k_p = 25$. This satisfies $k_d > -3$.

**Final result.**
(a) The set is
$$
\left\{(k_p, k_d) : k_p = \tfrac{(3 + k_d)^2}{4},\ k_d > -3\right\}.
$$
The double closed-loop pole is at
$$
s^* = -\tfrac{3 + k_d}{2} = -\sqrt{k_p}.
$$
(b) $k_p = 25$, $k_d = 7$.

**Topic:**
PD gains for repeated closed-loop pole

### R2-048

**Question:**
A unity-gain-reference feedback loop has the following components.

- Process: $P(s) = \dfrac{1}{s(s+2)}$
- Controller: $C(s) = 4$ (proportional)
- Sensor: $H(s) = \dfrac{1}{0.1\,s + 1}$

Let $y$ be the process output and $y_m$ the sensor output, so $Y_m(s) = H(s)Y(s)$. The controller acts on the measured error $e_m = r - y_m$, the control signal is $U(s) = C(s)E_m(s)$, and $Y(s) = P(s)U(s)$. This is negative feedback. All initial conditions are zero.

The reference is the ramp $r(t) = 3t$ for $t \geq 0$ ($r(t) = 0$ for $t < 0$).

Define the **true tracking error** as $e(t) = r(t) - y(t)$. This is the difference between the reference and the actual process output. It is **not** the measured error $r(t) - y_m(t)$.

First confirm that the closed loop is asymptotically stable. Then find the steady-state true tracking error
$$
e_{ss} = \lim_{t\to\infty} \big(r(t) - y(t)\big).
$$

Give $e_{ss}$ as an exact number. A decimal to 3 significant figures is also acceptable.

**Correct Answer:**
**Loop gain.** Let $G(s) = C(s)P(s) = \dfrac{4}{s(s+2)}$. The closed-loop transfer function from $r$ to $y$ is
$$
T(s) = \frac{G}{1+GH} = \frac{4(0.1s+1)}{s(s+2)(0.1s+1) + 4}.
$$

**Stability.** The characteristic polynomial is
$$
s(s+2)(0.1s+1) + 4 = 0.1s^3 + 1.2s^2 + 2s + 4.
$$
All coefficients are positive. The third-order Routh condition requires $1.2\cdot 2 = 2.4 > 0.1\cdot 4 = 0.4$, which holds. The closed loop is therefore asymptotically stable, and the final value theorem may be used.

**True error transfer function.**
$$
\frac{E(s)}{R(s)} = 1 - T(s) = \frac{s(s+2)(0.1s+1) + 4 - 4(0.1s+1)}{s(s+2)(0.1s+1)+4} = \frac{s\,\big[(s+2)(0.1s+1) - 0.4\big]}{0.1s^3+1.2s^2+2s+4}.
$$

**Final value.** With $R(s) = 3/s^2$:
$$
e_{ss} = \lim_{s\to 0} sE(s) = \lim_{s\to0} \frac{3\big[(s+2)(0.1s+1) - 0.4\big]}{0.1s^3+1.2s^2+2s+4} = \frac{3(2 - 0.4)}{4} = 1.2.
$$

In general, $e_{ss} = A\left(\dfrac{a}{K} - \tau\right)$, where $A=3$ is the ramp slope, $a = 2$, $K = 4$ and $\tau = 0.1$.

**Comparison with the measured error.** The measured error $r - y_m$ settles to $A\cdot a/K = 3\cdot 0.5 = 1.5$. This is the usual "$A/K_v$" value. It is not what the question asks for. The sensor lag makes $y_m$ trail $y$ by $A\tau = 0.3$ in steady state. The true output is therefore closer to the reference, and $e_{ss} = 1.5 - 0.3 = 1.2$.

**Final result:** $e_{ss} = 1.2$ (exactly $6/5$).

**Topic:**
Ramp error with dynamic sensor

### R2-050

**Question:**
A plant has transfer function $P(s) = \dfrac{2}{s(s+3)}$. It is controlled by a proportional controller $C(s) = K$, with $K > 0$, in a standard unity negative-feedback loop. The loop transfer function is $L(s) = C(s)P(s) = K P(s)$.

Definitions:
- The velocity error constant is $K_v = \lim_{s \to 0} s\,L(s)$.
- The gain crossover frequency $\omega_c > 0$ is the frequency where $|L(j\omega_c)| = 1$.
- The phase margin is $\varphi_m = 180^\circ + \arg L(j\omega_c)$, with $\arg L(j\omega)$ taken as the continuous phase starting from $-90^\circ$ as $\omega \to 0^+$.

(a) Find the gain $K$ for which $K_v = 10\ \text{s}^{-1}$.

(b) With this $K$, find the phase margin $\varphi_m$ in degrees, to 4 significant figures.

**Correct Answer:**
**(a)** $s\,L(s) = \dfrac{2K}{s+3}$, so $K_v = \dfrac{2K}{3}$. Setting $K_v = 10$ gives $K = 15$.

**(b)** With $K = 15$ the loop transfer function is $L(s) = \dfrac{30}{s(s+3)}$.

*Gain crossover.* The magnitude is $|L(j\omega)| = \dfrac{30}{\omega\sqrt{\omega^2+9}}$. Setting it equal to 1 gives $\omega^2(\omega^2+9) = 900$. Let $x = \omega^2$. Then $x^2 + 9x - 900 = 0$, and the positive root is
$$
x = \frac{-9 + \sqrt{81 + 3600}}{2} = \frac{-9+\sqrt{3681}}{2} \approx \frac{-9 + 60.671245}{2} = 25.835623.
$$
So $\omega_c = \sqrt{x} \approx 5.082876$ rad/s. The magnitude is strictly decreasing in $\omega$, so this crossover is unique.

*Phase.* $\arg L(j\omega) = -90^\circ - \arctan(\omega/3)$, so
$$
\varphi_m = 180^\circ - 90^\circ - \arctan(\omega_c/3) = \arctan\!\left(\frac{3}{\omega_c}\right).
$$
Here $3/\omega_c \approx 0.590217$, and $\arctan(0.590217) \approx 30.5498^\circ$.

**Final result:** $K = 15$, and the phase margin is $\varphi_m \approx 30.55^\circ$, with $\omega_c \approx 5.083$ rad/s.

**Topic:**
Velocity-constant gain and phase margin

### R2-051

**Question:**
A two-state plant with two inputs is described by

$$
\dot x_1 = -x_1 + 3x_2 + u_1,\qquad \dot x_2 = -9x_1 + 2x_2 + u_2,\qquad y = x_1 .
$$

To get zero steady-state error for constant references $r$, an integrator state is added:

$$
\dot z = y - r .
$$

The controller has a decentralized structure. Input $u_1$ uses $x_1$ and the integrator state, and input $u_2$ uses only $x_2$:

$$
u_1 = -k_1 x_1 - k_i z,\qquad u_2 = -k_2 x_2 ,
$$

where $k_1, k_2, k_i$ are real constant gains. The closed-loop system has state $(x_1, x_2, z)$ and is third order.

Find **all** real gain triples $(k_1, k_2, k_i)$ for which the closed-loop characteristic polynomial is exactly $(s+2)^3$.

Give your answer as a set of exact triples $(k_1, k_2, k_i)$. A complete answer must list every such triple.

**Correct Answer:**
**Closed-loop matrix.** Set $r=0$, since $r$ does not affect the characteristic polynomial. Then

$$
\dot x_1 = (-1-k_1)x_1 + 3x_2 - k_i z,\quad \dot x_2 = -9x_1 + (2-k_2)x_2,\quad \dot z = x_1 .
$$

Define the shifted gains $\alpha = k_1 + 1$ and $\beta = k_2 - 2$.

**Characteristic polynomial.** We have

$$
sI - M = \begin{pmatrix} s+\alpha & -3 & k_i \\ 9 & s+\beta & 0 \\ -1 & 0 & s\end{pmatrix}.
$$

Expanding the determinant along the first row:

$$
\det(sI-M) = (s+\alpha)(s+\beta)s + 3(9s) + k_i(s+\beta)
$$
$$
= s^3 + (\alpha+\beta)s^2 + (\alpha\beta + 27 + k_i)s + k_i\beta .
$$

Coefficient matching with $(s+2)^3 = s^3 + 6s^2 + 12s + 8$:

$$
\alpha + \beta = 6,\qquad \alpha\beta + 27 + k_i = 12,\qquad k_i\beta = 8 .
$$

The last equation forces $\beta \neq 0$, so $k_i = 8/\beta$. Substituting $\alpha = 6-\beta$ into the middle equation gives

$$
(6-\beta)\beta + 27 + \frac{8}{\beta} = 12 .
$$

Multiplying by $\beta$ and rearranging:

$$
\beta^3 - 6\beta^2 - 15\beta - 8 = 0 \;\Longleftrightarrow\; (\beta - 8)(\beta + 1)^2 = 0 .
$$

So $\beta = 8$ or $\beta = -1$. The second is a double root, but it gives only one gain triple. Both values are admissible because they are nonzero.

- $\beta = 8$: $\alpha = -2$ and $k_i = 1$, so $k_1 = -3$, $k_2 = 10$, $k_i = 1$.
- $\beta = -1$: $\alpha = 7$ and $k_i = -8$, so $k_1 = 6$, $k_2 = 1$, $k_i = -8$.

**Check.** For $(-3,10,1)$: $\alpha\beta + 27 + k_i = -16 + 27 + 1 = 12$, which matches. For $(6,1,-8)$: $-7 + 27 - 8 = 12$, which also matches.

The gains enter the polynomial nonlinearly through the product $\alpha\beta$. That is why the solution is not unique. A student who finds only one root of the cubic has an incomplete answer.

Final answer:
$$
\{(k_1,k_2,k_i)\} = \{(-3,\,10,\,1),\ (6,\,1,\,-8)\}.
$$

**Topic:**
Structured pole placement with integral action

### R2-052

**Question:**
A plant has transfer function

$$
P(s) = \frac{8}{(s+1)(s+7)}.
$$

It is controlled by a static proportional controller $u = K\,(r - y)$ in a unity negative feedback loop. Here $r$ is the reference, $y$ is the plant output, $u$ is the plant input, and $K$ is a real gain that may be positive, zero or negative.

The closed-loop characteristic polynomial is monic and of second order. Write it in the standard form $s^2 + 2\zeta\omega_n s + \omega_n^2$ with $\omega_n > 0$. This defines the damping ratio $\zeta$ whenever the constant coefficient is positive.

Call a gain $K$ **admissible** if both of the following hold:
1. The closed loop is asymptotically stable, meaning both closed-loop poles have strictly negative real part.
2. $\zeta \geq 1$. This includes the critically damped case $\zeta = 1$, so the closed-loop poles are real.

Find the complete set of admissible real gains $K$. Give your answer as an interval with exact rational endpoints, and state explicitly whether each endpoint is included or excluded.

**Correct Answer:**
**Closed loop.** With unity negative feedback the closed-loop transfer function is

$$
T(s) = \frac{KP(s)}{1+KP(s)} = \frac{8K}{(s+1)(s+7) + 8K}.
$$

Its characteristic polynomial is

$$
s^2 + 8s + (7 + 8K).
$$

**Stability.** A monic second-order polynomial is Hurwitz if and only if both coefficients are positive. The coefficient of $s$ is $8 > 0$, so the closed loop is stable if and only if $7 + 8K > 0$, that is $K > -7/8$.

At $K = -7/8$ the polynomial is $s(s+8)$. It has a pole at $s = 0$, so the closed loop is not asymptotically stable, and $K = -7/8$ is excluded. In this case $\omega_n = 0$ and $\zeta$ is not defined either.

**Damping.** For $K > -7/8$ we match coefficients with $s^2 + 2\zeta\omega_n s + \omega_n^2$:

$$
\omega_n = \sqrt{7+8K}, \qquad 2\zeta\omega_n = 8 \;\Rightarrow\; \zeta = \frac{4}{\sqrt{7+8K}}.
$$

The condition $\zeta \geq 1$ is equivalent to $\sqrt{7+8K} \leq 4$. This gives $7 + 8K \leq 16$, so $K \leq 9/8$.

At $K = 9/8$ the polynomial is $s^2 + 8s + 16 = (s+4)^2$. This is a stable double real pole with $\zeta = 1$ exactly, so $K = 9/8$ is included.

For $K > 9/8$ the poles are complex with $\zeta < 1$, so those gains are not admissible.

**Interior gains.** Every $K$ with $-7/8 < K \leq 9/8$ is admissible, including $K = 0$. There the poles are $-1$ and $-7$ and $\zeta = 4/\sqrt{7} > 1$. Negative gains in this range give real poles $-4 \pm \sqrt{9 - 8K}$. Both are negative because $\sqrt{9-8K} < 4$ when $K > -7/8$.

Final result:

$$
K \in \left(-\tfrac{7}{8},\ \tfrac{9}{8}\right]
$$

The left endpoint $-7/8$ is excluded and the right endpoint $9/8$ is included.

**Topic:**
Proportional gain range for no overshoot

### R2-053

**Question:**
A plant has transfer function

$$
P(s) = \frac{2}{s+3}.
$$

The loop uses unity negative feedback: $u = C(s)\,(r - y)$. A load disturbance $d$ adds to the control signal at the plant input, so $y = P(s)\,(u + d)$. Take $r = 0$ throughout.

The controller is required to have the form

$$
C(s) = \frac{b_1 s + b_0}{s^2 + a_1 s + a_0},
$$

with real constants $a_1, a_0, b_1, b_0$. This is a strictly proper controller of order two. It must satisfy both of the following:

1. **Rejection.** For every disturbance $d(t) = D\sin(2t)$, with any amplitude $D$ and any phase, the output satisfies $y(t) \to 0$ as $t \to \infty$.
2. **Pole placement.** All three closed-loop poles are located at $s = -1$. The closed-loop characteristic polynomial is therefore $(s+1)^3$.

For this controller, define the **load-disturbance DC gain**

$$
G_{yd}(0) = \lim_{t\to\infty} y(t)
$$

when $r = 0$ and $d(t)$ is a unit step. This is the zero-frequency value of the transfer function from $d$ to $y$. It is **not** the sensitivity function $S = 1/(1+PC)$ evaluated at $s = 0$.

Determine $a_1$, $a_0$, $b_1$ and $b_0$. Then give $G_{yd}(0)$ as an exact number.

**Correct Answer:**
**Transfer function from $d$ to $y$.** With $r = 0$ we have $u = -Cy$. Substituting into $y = P(u+d)$ gives

$$
G_{yd}(s) = \frac{P}{1+PC}.
$$

**Rejection condition.** The disturbance $d(t) = D\sin(2t)$ has poles at $s = \pm 2j$. For $y \to 0$ with a stable closed loop, $G_{yd}$ must vanish at $s = \pm 2j$.

- $P(\pm 2j)$ is finite and nonzero.
- So $1 + P(\pm 2j)C(\pm 2j)$ must be infinite at those points.
- This means $C$ must have poles at $\pm 2j$. This is the internal model principle.

The controller denominator is therefore $s^2 + 4$, which gives $a_1 = 0$ and $a_0 = 4$.

**Pole placement.** The closed-loop characteristic polynomial is

$$
(s+3)(s^2+4) + 2(b_1 s + b_0) = s^3 + 3s^2 + (4 + 2b_1)s + (12 + 2b_0).
$$

The $s^2$ coefficient is fixed at 3, which matches $(s+1)^3 = s^3 + 3s^2 + 3s + 1$. Matching the remaining coefficients:

- $4 + 2b_1 = 3$, so $b_1 = -\tfrac12$.
- $12 + 2b_0 = 1$, so $b_0 = -\tfrac{11}{2}$.

The controller is

$$
C(s) = \frac{-\tfrac12 s - \tfrac{11}{2}}{s^2 + 4}.
$$

**Load-disturbance gain.** Multiplying numerator and denominator by $(s+3)(s^2+4)$:

$$
G_{yd}(s) = \frac{P}{1+PC} = \frac{2(s^2+4)}{(s+3)(s^2+4) + 2(b_1 s + b_0)} = \frac{2(s^2+4)}{(s+1)^3}.
$$

As required, this vanishes at $s = \pm 2j$. The closed loop is stable, so the final value theorem applies to a unit step in $d$:

$$
G_{yd}(0) = \frac{2\cdot 4}{1} = 8.
$$

For comparison, the sensitivity function is $S(s) = \dfrac{(s+3)(s^2+4)}{(s+1)^3}$, so $S(0) = 12$. That is the quantity the question warns against.

**Final result:** $a_1 = 0$, $a_0 = 4$, $b_1 = -\tfrac12$, $b_0 = -\tfrac{11}{2}$, and $G_{yd}(0) = 8$.

**Topic:**
Internal model sinusoidal input disturbance rejection

### R2-054

**Question:**
Consider the unity negative-feedback loop shown below. The reference is $r$, the error is $e = r - y$, the controller is a pure proportional gain $u = K e$ with $K$ a real number, and the plant has transfer function

$$
P(s) = \frac{5}{(s+1)(s+3)(s+4)}.
$$

The closed-loop transfer function from $r$ to $y$ is therefore $\dfrac{K P(s)}{1 + K P(s)}$.

**Definitions.**

- The *ultimate gain* $K_u$ is the smallest positive value of $K$ at which the closed-loop system is marginally stable. Marginal stability here means there is a pair of closed-loop poles on the imaginary axis at $s = \pm j\omega_u$ with $\omega_u > 0$, and all other closed-loop poles are in the open left half-plane.
- The *ultimate period* is $T_u = 2\pi/\omega_u$, in seconds.

**Tasks.**

1. Find $K_u$ as an exact number.
2. Find $T_u$ as an exact expression.
3. Give $T_u$ as a decimal to 4 significant figures.

**Correct Answer:**
**Characteristic polynomial.**

First expand the plant denominator:

- $(s+1)(s+3) = s^2 + 4s + 3$
- $(s^2+4s+3)(s+4) = s^3 + 8s^2 + 19s + 12$

The closed-loop poles are the roots of $1 + K P(s) = 0$:

$$
s^3 + 8s^2 + 19s + (12 + 5K) = 0.
$$

**Routh–Hurwitz.**

For a cubic $s^3 + a_2 s^2 + a_1 s + a_0$, every root lies in the open left half-plane if and only if $a_2 > 0$, $a_0 > 0$ and $a_2 a_1 > a_0$. With our coefficients:

- $a_0 > 0$ gives $12 + 5K > 0$, i.e. $K > -12/5$.
- $a_2 a_1 > a_0$ gives $8 \cdot 19 = 152 > 12 + 5K$, i.e. $K < 28$.

So the loop is stable for $-12/5 < K < 28$. The smallest positive $K$ at which stability is lost is the boundary $a_2 a_1 = a_0$:

$$
K_u = \frac{152 - 12}{5} = 28.
$$

**Crossing frequency.**

At $K = 28$ the $s^1$ row of the Routh array vanishes. The auxiliary polynomial from the $s^2$ row is

$$
8s^2 + 152 = 0 \quad\Longrightarrow\quad s^2 = -19 \quad\Longrightarrow\quad s = \pm j\sqrt{19}.
$$

The third pole is found by factoring:

$$
s^3 + 8s^2 + 19s + 152 = (s+8)(s^2+19).
$$

It sits at $s = -8$, in the left half-plane, so the system is indeed marginally stable.

We can confirm this directly. Substituting $s = j\omega$ gives:

- Real part: $-8\omega^2 + 12 + 5K = 0$
- Imaginary part: $\omega(19 - \omega^2) = 0$

The imaginary part gives $\omega^2 = 19$. Then the real part gives $5K = 152 - 12 = 140$, so $K = 28$.

**Ultimate period.**

$$
\omega_u = \sqrt{19} \approx 4.35890\ \text{rad/s},
$$

$$
T_u = \frac{2\pi}{\sqrt{19}} \approx \frac{6.283185}{4.358899} \approx 1.44146\ \text{s}.
$$

Final result:

- $K_u = 28$
- $T_u = \dfrac{2\pi}{\sqrt{19}}$ s
- $T_u \approx 1.441$ s (4 significant figures)

**Topic:**
Ultimate gain and period, third-order plant

### R2-055

**Question:**
A unity-feedback loop has the plant

$$
P(s) = \frac{4}{(s+1)(s+2)}
$$

and a proportional controller $u(t) = k\,e(t)$ with $k = 3$. The error is $e(t) = r(t) - y_m(t)$, where $y_m$ is the measured output, which equals the true output $y$ (no sensor noise). The reference is held at $r(t) = 0$. All initial conditions are zero.

Two disturbance scenarios are considered separately. Note the sign conventions.

- **Scenario A (load disturbance at the plant input):** the signal entering the plant is $v(t) = u(t) - d_i(t)$, so the disturbance is subtracted from the controller output. The output is $Y(s) = P(s)V(s)$, and $d_i(t)$ is a unit step.
- **Scenario B (disturbance at the plant output):** the plant is driven directly by $u$, and the true output is $Y(s) = P(s)U(s) + D_o(s)$, so the disturbance is added. $d_o(t)$ is a unit step.

First verify that the closed loop is asymptotically stable. Then find the steady-state true outputs $y_A(\infty)$ in Scenario A and $y_B(\infty)$ in Scenario B. Give the answer as the ordered pair $\big(y_A(\infty),\, y_B(\infty)\big)$ of exact fractions.

**Correct Answer:**
**Stability.** The loop transfer function is $L(s) = kP(s) = \dfrac{12}{(s+1)(s+2)}$. The closed-loop characteristic polynomial is

$$
(s+1)(s+2) + 12 = s^2 + 3s + 14.
$$

Every coefficient of this second-order polynomial is positive, so both roots lie in the open left half-plane and the closed loop is asymptotically stable. The final value theorem therefore applies.

**Scenario A.** With $r = 0$ we have $U = -kY$ and $V = U - D_i = -kY - D_i$. Then

$$
Y = P(-kY - D_i) \;\Rightarrow\; Y(s) = -\frac{P(s)}{1 + kP(s)}\,D_i(s).
$$

For a unit step input, the final value equals the DC gain. Since $P(0) = 4/2 = 2$ and $kP(0) = 6$,

$$
y_A(\infty) = -\frac{2}{1 + 6} = -\frac{2}{7}.
$$

**Scenario B.** Here $U = -kY$, so

$$
Y = P(-kY) + D_o \;\Rightarrow\; Y(s) = \frac{1}{1 + kP(s)}\,D_o(s).
$$

This gives

$$
y_B(\infty) = \frac{1}{1 + 6} = \frac{1}{7}.
$$

The input disturbance is amplified by $P(0) = 2$ and its sign is reversed by the subtraction convention. The output disturbance is only attenuated by the sensitivity function at DC, $1/(1+6)$.

Final result:

$$
\big(y_A(\infty),\, y_B(\infty)\big) = \left(-\tfrac{2}{7},\ \tfrac{1}{7}\right).
$$

**Topic:**
Input vs output disturbance steady state

### R2-056

**Question:**
A plant output $y$ is affected by a control input $u$ and a measurable disturbance $d$ according to

$$
Y(s) = P(s)\,U(s) + P_d(s)\,D(s), \qquad P(s) = \frac{s-a}{(s+1)(s+3)}, \qquad P_d(s) = \frac{s-2}{(s+1)(s+4)},
$$

where $a$ is a real parameter. The disturbance $d$ is measured and fed forward through a filter $F(s)$, so that $U(s) = F(s)\,D(s) + U_{fb}(s)$. Here $U_{fb}$ is the output of a feedback controller, which plays no role in this question. The feedforward is required to be exact: the transfer function from $D$ to $Y$, which is $P(s)F(s) + P_d(s)$, must be identically zero.

Use the following definitions. A rational transfer function is first written in lowest terms, with all common numerator and denominator factors cancelled. It is causal if it is proper, meaning the numerator degree is at most the denominator degree. It is stable if every pole lies in the open left half-plane, $\operatorname{Re}(s) < 0$.

(a) Give the exact feedforward $F(s)$ as a function of $a$.

(b) Find the complete set of real values $a$ for which this exact feedforward $F(s)$ is both causal and stable. Give the answer as a set, using intervals and/or isolated points.

**Correct Answer:**
**(a) The exact feedforward.**
Requiring $P F + P_d \equiv 0$ gives $F = -P_d/P$:

$$
F(s) = -\frac{(s-2)}{(s+1)(s+4)}\cdot\frac{(s+1)(s+3)}{(s-a)} = -\frac{(s-2)(s+3)}{(s-a)(s+4)}.
$$

The factor $(s+1)$ always cancels.

**(b) Causality.**
For a generic $a$, the numerator and denominator of $F$ both have degree 2. If $a$ equals $2$ or $-3$, a common factor cancels and both degrees drop to 1. In every case $F$ is proper, because $P$ and $P_d$ both have relative degree 1. So $F$ is causal for every real $a$.

**(b) Stability.**
The candidate poles of $F$ are $s=-4$ and $s=a$, and we must check for cancellations.

- **Generic case**, $a \notin \{2, -3, -4\}$. There is no cancellation, so the poles are $-4$ and $a$. The filter is stable if and only if $a<0$. In particular $a=0$ gives a pole at the origin and is excluded.
- **$a=-3$.** Then $F = -(s-2)/(s+4)$, which is stable. This is consistent with $a<0$.
- **$a=-4$.** Then $F = -(s-2)(s+3)/(s+4)^2$, which is stable. This is consistent with $a<0$.
- **$a=2$.** The plant zero at $s=2$ cancels the disturbance-path zero at $s=2$. Then $F = -(s+3)/(s+4)$, whose only pole is $-4$, so $F$ is stable even though $a>0$.

A quick answer of "$a<0$" misses this isolated point. When $a=2$, the right-half-plane zero of $P$ also appears in $P_d$. The disturbance path therefore has the same non-minimum-phase factor, and exact cancellation needs no unstable inverse.

Final result:

$$
F(s) = -\frac{(s-2)(s+3)}{(s-a)(s+4)}.
$$

It is causal and stable exactly for

$$
a \in (-\infty,\,0)\ \cup\ \{2\}.
$$

**Topic:**
Exact disturbance feedforward causality and stability

### R2-058

**Question:**
A stable linear time-invariant system has input $u$ and output $y$, related by the transfer function

$$
G(s) = \frac{Y(s)}{U(s)} = \frac{3(s+2)}{s^2 + 2s + 5}.
$$

There is no feedback; $G(s)$ is the complete input-output map. The system starts at rest ($y(0^-)=\dot y(0^-)=0$), and a unit step $u(t)=1$ for $t \geq 0$ is applied.

Let $y_{\infty} = \lim_{t\to\infty} y(t)$ and $y_{\max} = \max_{t \geq 0} y(t)$. Define the percent overshoot relative to the final value as

$$
M_p = \frac{y_{\max} - y_{\infty}}{y_{\infty}} \times 100\%.
$$

This is overshoot measured relative to the steady-state value $y_{\infty}$. It is not measured relative to the step amplitude 1, and it is not the value from the standard pole-only (no-zero) second-order overshoot formula.

(a) Give $M_p$ as an exact closed-form expression.

(b) Give $M_p$ as a decimal percentage to 3 significant figures.

**Correct Answer:**
**Final value.** $y_\infty = G(0) = \frac{3\cdot 2}{5} = \frac{6}{5}$.

**Step response.** The step response is
$$
Y(s) = \frac{3(s+2)}{s\,(s^2+2s+5)}.
$$
The poles of $G$ are $-1 \pm 2j$.

Write the partial fractions as
$$
Y(s) = \frac{A}{s} + \frac{Bs+C}{s^2+2s+5}.
$$
Matching coefficients:
- $A = 6/5$
- $B = -6/5$
- $C = 3 - 2A = 3/5$

Rewrite the numerator as $Bs + C = -\tfrac65(s+1) + \tfrac95$. Then
$$
Y(s) = \frac{6/5}{s} - \frac{6}{5}\,\frac{s+1}{(s+1)^2+4} + \frac{9}{10}\,\frac{2}{(s+1)^2+4},
$$
so
$$
y(t) = \frac65 - e^{-t}\left(\frac65\cos 2t - \frac{9}{10}\sin 2t\right).
$$

**Peak time.** The derivative of the step response is the impulse response:
$$
\dot y(t) = g(t) = \mathcal{L}^{-1}\left\{\frac{3[(s+1)+1]}{(s+1)^2+4}\right\} = 3e^{-t}\left(\cos 2t + \tfrac12\sin 2t\right).
$$

- $\dot y > 0$ from $t=0$ until $\cos 2t + \tfrac12 \sin 2t = 0$ first holds.
- That condition is $\tan 2t = -2$, whose first positive solution has $2t$ in the second quadrant: $2t_p = \pi - \arctan 2$.
- So $t_p = \tfrac12(\pi - \arctan 2) \approx 1.0172$.
- The envelope $e^{-t}$ decays, so the later peaks are smaller and this first peak is the global maximum.

**Peak value.** At $2t_p$ we have $\cos 2t_p = -1/\sqrt5$ and $\sin 2t_p = 2/\sqrt5$. Substituting:
$$
y_{\max} = \frac65 + e^{-t_p}\left(\frac{6}{5\sqrt5} + \frac{9}{5\sqrt5}\right) = \frac65 + \frac{3}{\sqrt5}\,e^{-t_p}.
$$

**Overshoot relative to final value.**
$$
M_p = \frac{(3/\sqrt5)\,e^{-t_p}}{6/5}\times 100\% = \frac{\sqrt5}{2}\,e^{-(\pi-\arctan 2)/2}\times 100\%.
$$
Numerically, $e^{-1.01722} \approx 0.36160$, and multiplying by $1.11803$ gives $0.40428$.

Values that are easy to confuse with $M_p$ (both incorrect here):
- Overshoot measured above the step amplitude: $y_{\max} - 1 \approx 0.685$, i.e. 68.5%.
- Pole-only formula: with $\zeta = 1/\sqrt5$, $e^{-\pi\zeta/\sqrt{1-\zeta^2}} = e^{-\pi/2}$, i.e. 20.8%.

Final result:

(a) $M_p = \dfrac{\sqrt5}{2}\,e^{-(\pi-\arctan 2)/2}\times 100\%$

(b) $M_p \approx 40.4\%$

**Topic:**
Overshoot relative to final value with zero

### R2-059

**Question:**
A unity-DC-gain plant has the transfer function

$$
G(s) = \frac{5(s+2)}{s^2 + 2s + 10}.
$$

The input is a unit step, $u(t) = 1$ for $t \geq 0$. The system starts at rest, so all initial conditions are zero at $t = 0^-$. Let $y(t)$ be the output. Its final value is $y(\infty) = G(0) = 1$.

(a) Find every time $t > 0$ at which $y(t) = 1$. Give one exact closed-form expression that covers the whole set, indexed by an integer $k$, and state which values of $k$ are allowed.

(b) Give the three smallest such times, $t_1 < t_2 < t_3$. Write each one exactly and also as a decimal to 4 significant figures.

Your answer must cover every crossing time, not only the first one.

**Correct Answer:**
**Partial fractions.**

The Laplace transform of the output is

$$
Y(s) = \frac{5(s+2)}{s(s^2+2s+10)} = \frac{1}{s} + \frac{as+b}{s^2+2s+10}.
$$

Matching numerators gives $5s+10 = (s^2+2s+10) + s(as+b)$.

- The $s^2$ terms give $1+a=0$, so $a=-1$.
- The $s$ terms give $2+b=5$, so $b=3$.

Since $s^2+2s+10 = (s+1)^2+9$, the second term splits as

$$
\frac{-s+3}{(s+1)^2+9} = -\frac{s+1}{(s+1)^2+9} + \frac{4}{3}\cdot\frac{3}{(s+1)^2+9}.
$$

Taking inverse transforms:

$$
y(t) = 1 + e^{-t}\left(-\cos 3t + \tfrac{4}{3}\sin 3t\right), \quad t \geq 0.
$$

As a sanity check, $y(0)=0$. Also $\dot y(0^+) = \lim_{s\to\infty} sG(s) = 5$, which matches $1 + 3\cdot\tfrac43 = 5$.

**Combine into a single sinusoid.**

Let $\varphi = \arctan(3/4)$, so $\cos\varphi = 4/5$ and $\sin\varphi = 3/5$. Then

$$
-\cos 3t + \tfrac43 \sin 3t = \tfrac53\left(\sin 3t\cos\varphi - \cos 3t \sin\varphi\right) = \tfrac53 \sin(3t-\varphi).
$$

This gives

$$
y(t) - 1 = \tfrac{5}{3}e^{-t}\sin(3t - \varphi).
$$

**Find the crossings.**

The factor $e^{-t}$ is never zero. So $y(t)=1$ exactly when $\sin(3t-\varphi)=0$, which means $3t - \varphi = k\pi$. Because $\varphi \approx 0.6435 > 0$, the condition $t>0$ requires $k \geq 0$.

Equivalently, the crossing times are the positive solutions of $\tan 3t = 3/4$.

**(a)** The full set of times is

$$
t_k = \frac{\arctan(3/4) + k\pi}{3}, \qquad k = 0, 1, 2, \dots
$$

Consecutive crossings are spaced $\pi/3$ apart.

**(b)** The three smallest times are:

- $t_1 = \dfrac{\arctan(3/4)}{3} \approx 0.2145$
- $t_2 = \dfrac{\arctan(3/4)+\pi}{3} \approx 1.262$
- $t_3 = \dfrac{\arctan(3/4)+2\pi}{3} \approx 2.309$

**Final result:** $y(t)=1$ exactly at $t = (\arctan(3/4)+k\pi)/3$ for $k=0,1,2,\dots$. The first three times are $0.2145$, $1.262$ and $2.309$.

**Topic:**
Step-response final-value crossing times

### R2-060

**Question:**
A stable plant has the transfer function

$$
G(s) = \frac{4(s+0.5)}{(s+1)(s+2)}.
$$

It is driven open loop (no feedback) by a unit step $u(t) = 1$ for $t \geq 0$. All initial conditions are zero. Let $y(t)$ be the output, and let $y_\infty = \lim_{t\to\infty} y(t)$.

The 2 percent settling time $T_s$ is defined as the smallest time $T \geq 0$ such that $|y(t) - y_\infty| \leq 0.02\,|y_\infty|$ for all $t \geq T$. Do not use any approximate formula such as $4/(\zeta\omega_n)$. Use the exact step response.

(a) Find $y(t)$ in closed form, and find $y_\infty$.

(b) Determine whether $y(t)$ overshoots $y_\infty$. If it does, give the peak value.

(c) Find the exact 2 percent settling time. Give it as an exact closed-form expression involving a natural logarithm and a square root of an integer, simplified so that no square root appears in a denominator. Also give it as a decimal in seconds to 4 significant figures.

**Correct Answer:**
**(a) Step response.**

$Y(s) = \dfrac{4(s+0.5)}{s(s+1)(s+2)}$. Expand in partial fractions.

- Residue at $s=0$: $\dfrac{4(0.5)}{(1)(2)} = 1$.
- Residue at $s=-1$: $\dfrac{4(-0.5)}{(-1)(1)} = 2$.
- Residue at $s=-2$: $\dfrac{4(-1.5)}{(-2)(-1)} = -3$.

So $y(t) = 1 + 2e^{-t} - 3e^{-2t}$ for $t \geq 0$.

Check: $y(0) = 0$ and $y_\infty = G(0) = 1$.

**(b) Overshoot.**

Let $x = e^{-t}$. As $t$ runs from $0$ to $\infty$, $x$ falls from $1$ to $0$.

The error is $e(t) = y(t) - 1 = 2x - 3x^2 = x(2 - 3x)$.

Differentiate: $\dot y = -2e^{-t} + 6e^{-2t} = 0$ gives $x = 1/3$, so $t = \ln 3$.

At that point $e = 2/3 - 1/3 = 1/3$. The peak value is therefore $y_{\max} = 4/3$, which is a 33.3 percent overshoot, reached at $t = \ln 3$. The overshoot is caused by the slow zero at $-0.5$.

**(c) Settling time.**

The error behaves as follows as $x$ falls:
- It starts at $-1$ when $x = 1$.
- It crosses zero at $x = 2/3$.
- It peaks at $1/3$ when $x = 1/3$.
- It then decreases monotonically toward $0^+$ for $x < 1/3$.

The error is positive throughout $x < 2/3$. So the last time the band is left is the final entry of $e$ into it from above, on the branch $x < 1/3$:

$$
2x - 3x^2 = 0.02 \;\Longleftrightarrow\; 150x^2 - 100x + 1 = 0 \;\Longrightarrow\; x = \frac{100 \pm \sqrt{10000 - 600}}{300} = \frac{10 \pm \sqrt{94}}{30}.
$$

Take the root with $x < 1/3$:

$$
x^* = \frac{10 - \sqrt{94}}{30} \approx 0.0101547.
$$

For $0 < x < x^*$ we have $0 < e < 0.02$, so the output stays inside the band for all later time.

Then

$$
T_s = -\ln x^* = \ln\frac{30}{10 - \sqrt{94}} = \ln\frac{30(10+\sqrt{94})}{100-94} = \ln\!\left(50 + 5\sqrt{94}\right).
$$

Numerically, $50 + 5\sqrt{94} \approx 98.4768$, so $T_s \approx 4.5898$ s.

**Final result:** $T_s = \ln(50 + 5\sqrt{94}) \approx 4.590$ s.

**Topic:**
Exact settling time, real poles with zero

### R2-061

**Question:**
A plant is described by the transfer function

$$
G(s) = \frac{6\,(s-2)}{(s+1)(s+3)}
$$

from input $u$ to output $y$. The system is at rest for $t < 0$ (all initial conditions zero), and a unit step $u(t) = 1$ for $t \geq 0$ is applied. There is no feedback; this is the open-loop response.

Use the following conventions:

- The initial slope is $\dot y(0^+)$, reported with its sign, using the same sign as $y$.
- Let $y_\infty = \lim_{t\to\infty} y(t)$. The undershoot is the largest excursion of $y(t)$ away from $0$ in the direction opposite to the sign of $y_\infty$. Formally, it is $M_u = \max_{t \geq 0}\big(-\operatorname{sgn}(y_\infty)\, y(t)\big)$. This is a non-negative number. It equals $0$ if $y$ never moves opposite to $y_\infty$.

Find:

(a) the initial slope $\dot y(0^+)$, as an exact number;

(b) the undershoot $M_u$, as an exact closed-form expression and as a decimal to 4 significant figures.

**Correct Answer:**
**Initial slope.** The output transform is $Y(s) = G(s)/s$. By the initial value theorem applied to $\dot y$:

$$
\dot y(0^+) = \lim_{s\to\infty} s\,[sY(s)] = \lim_{s\to\infty} s\,G(s) = \lim_{s\to\infty}\frac{6s(s-2)}{(s+1)(s+3)} = 6.
$$

So $\dot y(0^+) = +6$.

**Final value.** The plant is stable, so the final value theorem applies:

$$
y_\infty = G(0) = \frac{6(-2)}{3} = -4.
$$

Since $y_\infty < 0$ and $\dot y(0^+) > 0$, the output first moves in the positive direction. This happens because of the right-half-plane zero at $s = 2$. Under the stated convention, the undershoot is therefore $M_u = \max_t y(t)$, the positive peak.

**Time response.** Expand $Y(s)$ in partial fractions:

$$
Y(s) = \frac{6(s-2)}{s(s+1)(s+3)} = \frac{-4}{s} + \frac{9}{s+1} - \frac{5}{s+3}.
$$

The residues are:

- at $s=0$: $\frac{6(-2)}{(1)(3)} = -4$
- at $s=-1$: $\frac{6(-3)}{(-1)(2)} = 9$
- at $s=-3$: $\frac{6(-5)}{(-3)(-2)} = -5$

Hence

$$
y(t) = -4 + 9e^{-t} - 5e^{-3t}.
$$

As a check, $y(0) = 0$ and $\dot y(0) = -9 + 15 = 6$.

**Peak.** Set the derivative to zero:

$$
\dot y = -9e^{-t} + 15e^{-3t} = 0 \;\Rightarrow\; e^{-2t^*} = \tfrac35 \;\Rightarrow\; t^* = \tfrac12\ln\tfrac53 \approx 0.2554.
$$

At this time $e^{-t^*} = \sqrt{3/5}$. Substituting:

$$
y(t^*) = -4 + 9\sqrt{3/5} - 5\,(3/5)\sqrt{3/5} = -4 + 6\sqrt{3/5} = \frac{6\sqrt{15}}{5} - 4.
$$

This value is positive. It is the only stationary point, and $y \to -4$ afterwards, so it is the maximum of $-\operatorname{sgn}(y_\infty)\,y = y$.

Final result:

(a) $\dot y(0^+) = 6$

(b) $M_u = \dfrac{6\sqrt{15}}{5} - 4 \approx 0.6476$

**Topic:**
Non-minimum-phase step response undershoot

### R2-063

**Question:**
A unity-reference servo system is described by the following signal relations. All signals are Laplace transforms with zero initial conditions, and $s$ is the Laplace variable.

- Reference: $R(s)$. True plant output: $Y(s)$.
- Sensor: the outer loop does not feed back $Y$ directly. It feeds back the measured output $Y_m(s) = H(s)Y(s)$, where $H(s) = \dfrac{2}{s+2}$.
- Outer comparator: $E(s) = R(s) - Y_m(s)$. The sign is $+$ on $R$ and $-$ on $Y_m$.
- Controller plus feedforward: $U(s) = C\,E(s) + F(s)\,R(s)$, with $C = 5$ (a constant gain) and $F(s) = s$. The feedforward path takes $R$ directly and adds into $U$.
- Inner (rate) loop: $W(s) = U(s) - k_t X(s)$, with $k_t = 3$. The sign is $+$ on $U$ and $-$ on $k_t X$.
- Actuator and plant: $X(s) = G_1(s)W(s)$ with $G_1(s) = \dfrac{1}{s+1}$, and $Y(s) = G_2(s)X(s)$ with $G_2(s) = \dfrac{1}{s}$.

Find the closed-loop transfer function from the reference to the **true plant output**, $T(s) = Y(s)/R(s)$. Do not give the transfer function to the measured signal $Y_m$.

Give $T(s)$ as an exact ratio of polynomials in $s$ with integer coefficients. The denominator must be monic, and there must be no common factors between numerator and denominator.

**Correct Answer:**
**Inner loop.** From $X = \frac{1}{s+1}(U - 3X)$ we get $X(s+1+3) = U$, so
$$
X = \frac{U}{s+4}.
$$
Therefore
$$
Y = \frac{X}{s} = P(s)\,U, \qquad P(s) = \frac{1}{s(s+4)}.
$$

**Outer loop with sensor and feedforward.**
$$
U = C\,(R - H Y) + F R = (C+F)R - C H Y.
$$
Substituting $Y = PU$:
$$
Y\,(1 + C P H) = P\,(C+F)\,R,
$$
so
$$
T(s) = \frac{P(C+F)}{1 + CPH}.
$$

**Numbers.** We have $C + F = s + 5$ and $CPH = \dfrac{10}{s(s+4)(s+2)}$. Multiply numerator and denominator by $s(s+4)(s+2)$:
$$
T(s) = \frac{(s+5)(s+2)}{s(s+4)(s+2) + 10} = \frac{s^2+7s+10}{s^3+6s^2+8s+10}.
$$

**Coprimeness.** The numerator roots are $-2$ and $-5$. The denominator at those points is $10$ and $-5$, neither of which is zero, so no factor cancels.

**Note on the likely confusion.** The transfer function to the measured output is a different expression:
$$
\frac{Y_m}{R} = H\,T = \frac{2(s+5)}{s^3+6s^2+8s+10}.
$$

Final result:
$$
T(s) = \frac{Y(s)}{R(s)} = \frac{s^2+7s+10}{s^3+6s^2+8s+10}
$$

**Topic:**
Two-loop block diagram with feedforward

### R2-064

**Question:**
Consider the transfer function

$$
G(s) = \frac{N(s)}{D(s)} = \frac{s^2 + a\,s + (3a - 1)}{s^3 + 3s^2 + 7s + 5},
$$

where $a$ is a real parameter. A pole-zero cancellation occurs when $N(s)$ and $D(s)$, as written above and before any simplification, have at least one common root. The common root may be real or complex.

Find the set of all real values of $a$ for which a pole-zero cancellation occurs in $G(s)$. Give your answer as an exact set of numbers. For each value, state the reduced transfer function that results after cancellation.

**Correct Answer:**
**Step 1: Factor the denominator.**

Try $s=-1$: $D(-1) = -1 + 3 - 7 + 5 = 0$, so $(s+1)$ is a factor. Dividing gives

$$
D(s) = (s+1)(s^2 + 2s + 5).
$$

The poles are $s = -1$ and $s = -1 \pm 2j$.

**Step 2: Cancellation at the real pole $s=-1$.**

$$
N(-1) = 1 - a + 3a - 1 = 2a.
$$

So $N(-1)=0$ exactly when $a = 0$. With $a=0$, $N(s) = s^2 - 1 = (s-1)(s+1)$, and

$$
G(s) = \frac{s-1}{s^2+2s+5}.
$$

**Step 3: Cancellation at the complex poles $s=-1\pm 2j$.**

$N$ has real coefficients, so if it has the root $-1+2j$ it also has the root $-1-2j$. Since $N$ is a monic quadratic, this means $N(s) \equiv s^2+2s+5$. That requires $a = 2$ and $3a - 1 = 5$, and both hold at $a=2$.

The same result follows by direct evaluation. With $r=-1+2j$, $r^2 = -3-4j$, so

$$
N(r) = (-3-4j) + a(-1+2j) + 3a - 1 = (2a-4)(1+j).
$$

This is zero exactly when $a=2$. With $a=2$,

$$
G(s) = \frac{s^2+2s+5}{(s+1)(s^2+2s+5)} = \frac{1}{s+1}.
$$

**Step 4: Cross-check with the resultant.**

The resultant of $N$ and $D$ is the product of $N$ evaluated at each root of $D$:

$$
N(-1)\,|N(-1+2j)|^2 = 2a \cdot 2(2a-4)^2 = 16\,a\,(a-2)^2.
$$

Its only real zeros are $a=0$ and $a=2$, so there are no other cancellation values. If you only check the real pole you find $a=0$ alone, which is incomplete.

**Final answer:** $a \in \{0,\ 2\}$.
- $a=0$ gives $G(s) = \dfrac{s-1}{s^2+2s+5}$.
- $a=2$ gives $G(s) = \dfrac{1}{s+1}$.

**Topic:**
Parametric pole-zero cancellation values

### R2-065

**Question:**
A signal-flow graph has nodes $R$ (input), $x_1$, $x_2$, $x_3$ and $Y$ (output). Use these conventions:

- Each directed branch $u \to v$ with gain $g$ adds $g \cdot u$ to node $v$.
- The value of every non-input node is the **sum** of all signals entering it.
- No signs are implied at nodes. The only signs are those written in the branch gains below.

The branches are listed in the table below. The direction is "from" $\to$ "to".

| From | To | Gain |
|---|---|---|
| $R$ | $x_1$ | $1$ |
| $x_1$ | $x_2$ | $\dfrac{4}{s+2}$ |
| $x_2$ | $x_3$ | $\dfrac{1}{s}$ |
| $x_3$ | $Y$ | $1$ |
| $x_3$ | $x_1$ | $-3$ |
| $x_2$ | $x_1$ | $+1$ |
| $R$ | $x_3$ | $2$ |

Note that the branch $x_2 \to x_1$ has gain $+1$. This creates a positive feedback loop. The feedforward branch $R \to x_3$ gives a second forward path.

Use Mason's gain formula to find the transfer function $T(s) = Y(s)/R(s)$. In your answer:

- list every forward path and every loop with its gain;
- state which loops touch which paths;
- give the determinant $\Delta$ and each cofactor $\Delta_k$.

Give the final answer as one ratio of polynomials in $s$, with a monic denominator and no common factors.

**Correct Answer:**
**Loops.** All gains are products of the branch gains along the cycle.

- $L_1$: $x_1 \to x_2 \to x_3 \to x_1$, with gain $L_1 = \frac{4}{s+2}\cdot\frac{1}{s}\cdot(-3) = -\frac{12}{s(s+2)}$.
- $L_2$: $x_1 \to x_2 \to x_1$, with gain $L_2 = \frac{4}{s+2}\cdot(+1) = \frac{4}{s+2}$. This is the positive feedback loop.

There are no other cycles. $L_1$ and $L_2$ share nodes $x_1$ and $x_2$, so they touch. There are therefore no pairs of non-touching loops.

**Determinant.**
$$
\Delta = 1 - (L_1 + L_2) = 1 + \frac{12}{s(s+2)} - \frac{4}{s+2}.
$$

**Forward paths.**

- $P_1$: $R \to x_1 \to x_2 \to x_3 \to Y$, with $P_1 = \frac{4}{s(s+2)}$. It touches both loops, so $\Delta_1 = 1$.
- $P_2$: $R \to x_3 \to Y$, with $P_2 = 2$. It touches $L_1$ at node $x_3$. It does not touch $L_2$, which uses only nodes $x_1$ and $x_2$. So
$$
\Delta_2 = 1 - L_2 = \frac{s-2}{s+2}.
$$

**Mason's formula.**
$$
T = \frac{P_1\Delta_1 + P_2\Delta_2}{\Delta}.
$$

Multiply the numerator and denominator by $s(s+2)$.

- Numerator: $4 + 2s(s-2) = 2s^2 - 4s + 4$.
- Denominator: $s(s+2) + 12 - 4s = s^2 - 2s + 12$.

The roots of the numerator are $1 \pm j$. The roots of the denominator are $1 \pm j\sqrt{11}$. They share no factor, so the fraction is already reduced.

Final result:
$$
T(s) = \frac{Y(s)}{R(s)} = \frac{2s^2 - 4s + 4}{s^2 - 2s + 12}.
$$

**Topic:**
Mason gain with positive feedback loop

### R2-066

**Question:**
Let

$$
F(s) = \frac{50}{s\,(s^2+2s+5)^2}.
$$

Find the causal time function $f(t)$, for $t \geq 0$, whose (one-sided) Laplace transform is $F(s)$.

You may use only these facts:

- $\mathcal{L}\{1\} = 1/s$.
- $\mathcal{L}\{e^{-at}\cos\omega t\} = \dfrac{s+a}{(s+a)^2+\omega^2}$.
- $\mathcal{L}\{e^{-at}\sin\omega t\} = \dfrac{\omega}{(s+a)^2+\omega^2}$.
- Linearity.
- The frequency-differentiation property $\mathcal{L}\{t\,g(t)\} = -\dfrac{d}{ds}G(s)$.

You must derive any transform of the form $1/(\cdot)^2$ or $(s+a)/(\cdot)^2$ that you need.

Give the answer as an exact expression in the form

$$
f(t) = c_0 + e^{-t}\Big[(a_1 + a_2 t)\cos 2t + (b_1 + b_2 t)\sin 2t\Big], \qquad t \geq 0,
$$

with $c_0, a_1, a_2, b_1, b_2$ stated as exact rational numbers.

**Correct Answer:**
Let $Q(s) = s^2+2s+5 = (s+1)^2+4$, so $Q^2 = s^4+4s^3+14s^2+20s+25$.

**1. Real pole at $s=0$.** The residue is $50/Q(0)^2 = 50/25 = 2$. This gives the term $2/s$.

**2. Remainder.** Subtract the $2/s$ term:

$$
\frac{50 - 2Q^2}{sQ^2} = \frac{-2s^4-8s^3-28s^2-40s}{sQ^2} = -\frac{2s^3+8s^2+28s+40}{Q^2}.
$$

Divide $2s^3+8s^2+28s+40$ by $Q$. The quotient is $2s+4$ and the remainder is $10s+20$. Therefore

$$
F(s) = \frac{2}{s} - \frac{2s+4}{Q} - \frac{10s+20}{Q^2}.
$$

Rewrite the numerators in terms of $s+1$:

- $2s+4 = 2(s+1) + 2$
- $10s+20 = 10(s+1) + 10$

**3. Simple quadratic terms.**

$$
-\frac{2(s+1)}{Q} - \frac{2}{Q} \;\leftrightarrow\; -2e^{-t}\cos 2t - e^{-t}\sin 2t.
$$

**4. Derive the squared-quadratic transforms.**

First transform:

- $\mathcal{L}\{te^{-t}\sin 2t\} = -\dfrac{d}{ds}\dfrac{2}{Q} = \dfrac{4(s+1)}{Q^2}$.
- Hence $\dfrac{s+1}{Q^2} \leftrightarrow \tfrac14 te^{-t}\sin 2t$.

Second transform:

- $\mathcal{L}\{te^{-t}\cos 2t\} = -\dfrac{d}{ds}\dfrac{s+1}{Q} = \dfrac{(s+1)^2-4}{Q^2} = \dfrac{Q-8}{Q^2} = \dfrac1Q - \dfrac{8}{Q^2}$.
- Hence $\dfrac{1}{Q^2} = \dfrac18\Big(\dfrac1Q - \mathcal{L}\{te^{-t}\cos2t\}\Big) \leftrightarrow \tfrac{1}{16}e^{-t}(\sin 2t - 2t\cos 2t)$.

**5. Squared terms.**

$$
-\frac{10(s+1)}{Q^2} \leftrightarrow -\tfrac52\, te^{-t}\sin 2t,
$$

$$
-\frac{10}{Q^2} \leftrightarrow -\tfrac58 e^{-t}\sin 2t + \tfrac54\, te^{-t}\cos 2t.
$$

**6. Sum.** Adding the terms from steps 1, 3 and 5:

$$
f(t) = 2 + e^{-t}\Big[\big(-2 + \tfrac54 t\big)\cos 2t + \big(-\tfrac{13}{8} - \tfrac52 t\big)\sin 2t\Big], \quad t \geq 0.
$$

Sanity checks:

- $f(0) = 0$, consistent with the initial value theorem ($sF(s)\to 0$).
- $f(\infty) = 2 = \lim_{s\to0} sF(s)$.

**Final result:** $c_0 = 2,\ a_1 = -2,\ a_2 = \tfrac54,\ b_1 = -\tfrac{13}{8},\ b_2 = -\tfrac52$.

**Topic:**
Inverse Laplace, repeated complex poles

### R2-067

**Question:**
A unity negative-feedback loop has reference $r$, error $e = r - y$, controller output $u = C(s)\,e$ and plant output $y = P(s)\,u$, where

$$
P(s) = \frac{2s}{(s+1)^3}, \qquad C(s) = \frac{k}{s},
$$

and $k$ is a real gain. Negative values of $k$ are allowed.

The plant has a zero at the origin and the controller is a pure integrator. Their product therefore contains a cancelling factor $s/s$. For this question, use the following definitions:

- $T(s)$ is the reference-to-output transfer function $T(s) = \dfrac{P(s)C(s)}{1+P(s)C(s)}$, reduced to lowest terms. All common factors are cancelled, including the factor $s$.
- The closed loop is called **stable** if every pole of this reduced $T(s)$ lies strictly in the open left half-plane, $\mathrm{Re}(s) < 0$. Poles on the imaginary axis, including $s = 0$, make the loop **not** stable. The cancelled mode at $s=0$ is ignored.
- The **DC gain** is $T(0)$, defined only when the loop is stable.

Find the set of all real $k$ for which the closed loop is stable **and** $|T(0)| \geq \tfrac{1}{2}$.

Give the answer as an exact set, written as a union of intervals with rational endpoints. Show explicitly whether each endpoint is included or excluded.

**Correct Answer:**
**Loop transfer function.** The factor $s$ cancels:
$$
L(s) = P(s)C(s) = \frac{2s}{(s+1)^3}\cdot\frac{k}{s} = \frac{2k}{(s+1)^3}.
$$
The loop gain therefore has no integrator, and its DC value is finite: $L(0) = 2k$.

**Reduced closed loop.**
$$
T(s) = \frac{2k}{(s+1)^3 + 2k}.
$$
For $k \neq 0$, the numerator is a nonzero constant, so this is already in lowest terms. For $k=0$, $T \equiv 0$, so $T(0)=0$, which fails the gain condition anyway.

The characteristic polynomial is
$$
s^3 + 3s^2 + 3s + (1+2k).
$$

**Stability (Routh–Hurwitz for a cubic $s^3+a_2s^2+a_1s+a_0$).** All roots lie in the open left half-plane if and only if $a_2>0$, $a_0>0$ and $a_2a_1 > a_0$. Here:

- $a_0 = 1+2k > 0$ gives $k > -\tfrac12$.
- $a_2 a_1 = 9 > 1+2k$ gives $k < 4$.

Both inequalities are strict, so the endpoints must be checked directly:

- $k=-\tfrac12$: the polynomial is $(s+1)^3 - 1$, which has a root at $s=0$. Not stable, so excluded. (Here $T(0)$ would also be infinite.)
- $k=4$: the polynomial is $s^3+3s^2+3s+9 = (s+3)(s^2+3)$, which has roots $\pm j\sqrt3$. Not stable, so excluded.

The stable range is therefore $-\tfrac12 < k < 4$.

**DC gain.**
$$
T(0) = \frac{2k}{1+2k},
$$
and $1+2k>0$ throughout the stable range.

- **Case $k>0$:** The condition is $\frac{2k}{1+2k} \geq \frac12$. This gives $4k \geq 1+2k$, so $k \geq \tfrac12$. Equality holds at $k = \tfrac12$, so that endpoint is included.
- **Case $-\tfrac12<k<0$:** Here $T(0)<0$, so the condition is $\frac{-2k}{1+2k} \geq \frac12$. This gives $-4k \geq 1+2k$, so $k \leq -\tfrac16$. Equality holds at $k = -\tfrac16$, where $T(0) = -\tfrac12$, so that endpoint is included.
- **Case $k=0$:** $T(0) = 0$, which fails.

Intersecting with the stable range:

$$
\boxed{\,k \in \left(-\tfrac12,\ -\tfrac16\right] \ \cup\ \left[\tfrac12,\ 4\right)\,}
$$

The endpoints $-\tfrac12$ and $4$ are excluded because the loop is not stable there. The endpoints $-\tfrac16$ and $\tfrac12$ are included because $|T(0)| = \tfrac12$ exactly there.

**Topic:**
DC gain with origin zero–integrator cancellation

### R2-068

**Question:**
A stable linear time-invariant system has the transfer function

$$
G(s) = \frac{10(1-s)}{(s+2)(s^2+2s+5)}.
$$

The input is $u(t) = 3\sin(2t)$ for $t \geq 0$, where $t$ is in seconds. The initial conditions are arbitrary.

After all transients have died out, the output has the form

$$
y_{ss}(t) = A\sin(2t + \varphi),
$$

with $A > 0$ and the phase $\varphi$ chosen in the interval $(-180^\circ, 180^\circ]$.

Find $A$ and $\varphi$.

- Give $A$ as an exact expression in simplest radical form.
- Give $\varphi$ as an exact expression in degrees, using $\arctan$ of a rational number.
- Also give both values as decimals to 4 significant figures.

**Correct Answer:**
**Stability.** The poles are $s=-2$ and $s=-1\pm 2j$. All lie in the open left half-plane, so the system is stable. The steady-state output is therefore $y_{ss}(t) = 3|G(2j)|\sin(2t + \angle G(2j))$.

Evaluate each factor at $s = 2j$:
- Numerator: $10(1-2j)$.
- $(s+2)$ becomes $2+2j$.
- $(s^2+2s+5)$ becomes $-4+4j+5 = 1+4j$.
- Denominator product: $(2+2j)(1+4j) = 2+8j+2j-8 = -6+10j$.

Rationalize:
$$
G(2j) = \frac{10(1-2j)}{-6+10j} = \frac{10(1-2j)(-6-10j)}{36+100}.
$$

Expand the product in the numerator:
$$
(1-2j)(-6-10j) = -6-10j+12j-20 = -26+2j.
$$

So
$$
G(2j) = \frac{10(-26+2j)}{136} = \frac{-65+5j}{34}...
$$

Simplifying $\frac{10}{136} = \frac{5}{68}$ gives
$$
G(2j) = \frac{5(-26+2j)}{68} = \frac{-65+5j}{34}.
$$

Magnitude:
$$
|G(2j)| = \frac{\sqrt{65^2+5^2}}{34} = \frac{\sqrt{4250}}{34} = \frac{5\sqrt{170}}{34} \approx 1.9174.
$$

**Phase.** The real part is negative and the imaginary part is positive, so $G(2j)$ lies in the second quadrant. Taking the principal value in $(-180^\circ, 180^\circ]$:
$$
\angle G(2j) = 180^\circ - \arctan\!\left(\tfrac{5}{65}\right) = 180^\circ - \arctan\!\left(\tfrac{1}{13}\right).
$$

Since $\arctan(1/13) \approx 4.3987^\circ$, this gives $\angle G(2j) \approx 175.6^\circ$.

A naive $\arctan(\text{Im}/\text{Re})$ would give the wrong quadrant here.

Steady-state response:
$$
A = 3\cdot\frac{5\sqrt{170}}{34} = \frac{15\sqrt{170}}{34} \approx 5.752,
$$
$$
\varphi = 180^\circ - \arctan\!\left(\tfrac{1}{13}\right) \approx 175.6^\circ.
$$

Final result:
$$
A = \frac{15\sqrt{170}}{34} \approx 5.752, \qquad \varphi = 180^\circ - \arctan(1/13) \approx 175.6^\circ.
$$

Equivalently, $y_{ss}(t) = 5.752\,\sin(2t + 175.6^\circ)$.

**Topic:**
Sinusoidal steady-state response amplitude and phase

### R2-069

**Question:**
A cart of mass $M = 2$ kg moves on a horizontal track. Its position is $p$ (m), and $p$ increases to the right. An inverted pendulum is attached at a frictionless pivot on the cart. It is a massless rigid rod of length $\ell = 0.8$ m with a point mass $m = 0.5$ kg at its tip. A horizontal force $F$ (N) acts on the cart, positive to the right. A viscous friction force $-b\dot p$ with $b = 0.4$ N·s/m also acts on the cart. Gravity is $g = 9.8$ m/s$^2$ (take this value as exact) and acts downward.

**Angle convention (important):** $\theta$ (rad) is the angle of the rod measured from the **upward** vertical. It is positive **counterclockwise** when viewed with $p$ increasing to the right and "up" pointing up. So a small positive $\theta$ tilts the point mass toward **negative** $p$, and the tip's horizontal position is $p - \ell\sin\theta$.

Use the state vector $z = (p,\ \theta,\ \dot p,\ \dot\theta)^T$ and the input $u = F$. Linearize the nonlinear equations of motion about the upright equilibrium $z = 0$, $u = 0$, to obtain $\dot z = Az + Bu$.

Give the matrix $A$ **exactly**, with every entry as an integer or a reduced fraction.

**Correct Answer:**
**Kinematics.** The tip position is $(p - \ell\sin\theta,\ \ell\cos\theta)$.

Kinetic energy:
$$
T = \tfrac12 (M+m)\dot p^2 - m\ell\cos\theta\,\dot p\dot\theta + \tfrac12 m\ell^2\dot\theta^2
$$

Potential energy:
$$
V = mg\ell\cos\theta
$$

**Generalized forces:** $Q_p = F - b\dot p$ and $Q_\theta = 0$.

Lagrange's equations:
$$
(M+m)\ddot p - m\ell\cos\theta\,\ddot\theta + m\ell\sin\theta\,\dot\theta^2 = F - b\dot p
$$
$$
m\ell^2\ddot\theta - m\ell\cos\theta\,\ddot p - mg\ell\sin\theta = 0
$$

**Linearize** about $\theta = 0$ by setting $\cos\theta \approx 1$ and $\sin\theta \approx \theta$, and dropping $\dot\theta^2$:
$$
(M+m)\ddot p - m\ell\ddot\theta = F - b\dot p
$$
$$
\ell\ddot\theta - \ddot p - g\theta = 0
$$

The second equation gives $\ddot p = \ell\ddot\theta - g\theta$. Substituting into the first:
$$
M\ell\ddot\theta = (M+m)g\theta - b\dot p + F
$$

This gives the two accelerations:
$$
\ddot\theta = \frac{(M+m)g}{M\ell}\theta - \frac{b}{M\ell}\dot p + \frac{F}{M\ell}
$$
$$
\ddot p = \frac{mg}{M}\theta - \frac{b}{M}\dot p + \frac{F}{M}
$$

Numbers:
- $\frac{mg}{M} = \frac{4.9}{2} = \frac{49}{20}$
- $\frac{b}{M} = \frac15$
- $\frac{(M+m)g}{M\ell} = \frac{2.5 \cdot 9.8}{1.6} = \frac{245}{16}$
- $\frac{b}{M\ell} = \frac{0.4}{1.6} = \frac14$

The convention matters. If $\theta$ were taken positive clockwise, the signs of $A_{32}$ and $A_{43}$ would flip relative to the other entries, and the input entries would change sign.

Final result:
$$
A = \begin{pmatrix} 0 & 0 & 1 & 0\\ 0 & 0 & 0 & 1\\ 0 & \tfrac{49}{20} & -\tfrac15 & 0\\ 0 & \tfrac{245}{16} & -\tfrac14 & 0\end{pmatrix}
$$

For reference, the input matrix is $B = (0,\ 0,\ \tfrac12,\ \tfrac58)^T$.

**Topic:**
Cart-pendulum linearization with angle sign convention

### R2-071

**Question:**
Consider the second-order nonlinear system with state $x = (x_1, x_2)$ and scalar input $u$:

$$
\dot x_1 = x_2, \qquad \dot x_2 = -x_1^3 + 7x_1 - x_2 + u.
$$

The input is held constant at $u(t) = u_0 = 6$ for all $t \geq 0$.

An equilibrium point is a state $x_e$ with $\dot x = 0$ when $u = u_0$. An equilibrium is *locally asymptotically stable* if every state starting close enough to $x_e$ stays close and converges to $x_e$. It is *unstable* if it is not stable in the sense of Lyapunov.

(a) Find the complete set of equilibrium points $(x_1, x_2)$ of the system for $u_0 = 6$. Give the coordinates exactly.

(b) For each equilibrium, state whether it is locally asymptotically stable or unstable. Justify each answer using the linearization (Jacobian eigenvalues), and explain why the linearization decides the question.

Give your final answer as a set of exact equilibrium points, with each point labelled "asymptotically stable" or "unstable".

**Correct Answer:**
**Equilibria.** Setting $\dot x_1 = 0$ gives $x_2 = 0$. Setting $\dot x_2 = 0$ with $x_2 = 0$ and $u_0 = 6$ gives

$$
-x_1^3 + 7x_1 + 6 = 0 \iff x_1^3 - 7x_1 - 6 = 0.
$$

Test integer divisors of 6. $x_1 = -1$ gives $-1 + 7 - 6 = 0$, so it is a root. Dividing out the factor gives

$$
x_1^3 - 7x_1 - 6 = (x_1 + 1)(x_1^2 - x_1 - 6) = (x_1 + 1)(x_1 - 3)(x_1 + 2).
$$

So $x_1 \in \{-2, -1, 3\}$, and there are three equilibria: $(-2, 0)$, $(-1, 0)$ and $(3, 0)$.

**Linearization.** The Jacobian is

$$
A(x_1) = \begin{pmatrix} 0 & 1 \\ 7 - 3x_1^2 & -1 \end{pmatrix}.
$$

Its characteristic polynomial is $\lambda^2 + \lambda + (3x_1^2 - 7) = 0$. Its trace is $-1$ and its determinant is $d = 3x_1^2 - 7$.

- At $(-2, 0)$: $d = 12 - 7 = 5 > 0$. The trace is negative and the determinant is positive, so both eigenvalues are $\lambda = \tfrac{-1 \pm j\sqrt{19}}{2}$, with real parts $-\tfrac12$. This equilibrium is **locally asymptotically stable**.
- At $(-1, 0)$: $d = 3 - 7 = -4 < 0$. The eigenvalues are real with opposite signs, $\lambda = \tfrac{-1 \pm \sqrt{17}}{2}$, one positive and one negative. This is a saddle, so it is **unstable**.
- At $(3, 0)$: $d = 27 - 7 = 20 > 0$. The eigenvalues are $\lambda = \tfrac{-1 \pm j\sqrt{79}}{2}$, with real parts $-\tfrac12$. This equilibrium is **locally asymptotically stable**.

**Why the linearization decides.** At every equilibrium, no eigenvalue has zero real part, so each equilibrium is hyperbolic. For hyperbolic equilibria, Lyapunov's indirect method applies. If all eigenvalues have negative real part, the equilibrium is locally asymptotically stable. If any eigenvalue has positive real part, the equilibrium is unstable.

Note that finding only one equilibrium, for example by guessing $x_1 = 3$, is incomplete. The cubic has three real roots.

Final result:

$$
\{(-2,0)\ \text{asymptotically stable},\ (-1,0)\ \text{unstable},\ (3,0)\ \text{asymptotically stable}\}
$$

**Topic:**
Multiple equilibria and their local stability

### R2-072

**Question:**
Consider the following linear circuit, with all elements ideal and all initial conditions zero.

An independent voltage source $v_s(t)$ drives a series path made of a resistor $R_1 = 2\ \Omega$ and an inductor $L = 1\ \text{H}$. The far end of this series path connects to a node $a$. Between node $a$ and the ground (the source's negative terminal), two elements are connected in parallel:

- a capacitor $C = 0.5\ \text{F}$
- a load resistor $R_2 = 1\ \Omega$

Definitions and sign conventions:

- $v_C(t)$ is the voltage of node $a$ relative to ground.
- $i_L(t)$ is the current through the inductor, positive flowing from the source toward node $a$.
- $i_C(t)$ is the current through the capacitor **only** (not through $R_2$, and not the inductor current), positive flowing from node $a$ into the capacitor toward ground. With this convention, $i_C = C\,\dfrac{dv_C}{dt}$.

Find the transfer function
$$
G(s) = \frac{I_C(s)}{V_s(s)},
$$
where $I_C(s)$ and $V_s(s)$ are the Laplace transforms of $i_C(t)$ and $v_s(t)$.

Give $G(s)$ as an exact rational function of $s$, with the numerator and denominator written as polynomials in $s$ and the denominator monic.

**Correct Answer:**
**Impedance of the parallel combination.** The capacitor and $R_2$ are in parallel between node $a$ and ground, so their combined impedance is
$$
Z_p(s) = \frac{R_2}{1 + R_2 C s} = \frac{1}{1 + 0.5 s} = \frac{2}{s+2}.
$$

**Inductor (source) current.**
$$
I_L = \frac{V_s}{R_1 + Ls + Z_p} = \frac{V_s}{2 + s + \frac{2}{s+2}} = \frac{(s+2)\,V_s}{(s+2)^2 + 2} = \frac{(s+2)\,V_s}{s^2 + 4s + 6}.
$$

**Capacitor voltage.**
$$
V_C = Z_p I_L = \frac{2\,V_s}{s^2 + 4s + 6}.
$$

**Capacitor current.**
$$
I_C = C s V_C = 0.5\,s \cdot \frac{2\,V_s}{s^2+4s+6} = \frac{s\,V_s}{s^2+4s+6}.
$$

**Consistency check by KCL.** At node $a$, $I_C = I_L - V_C/R_2$:
$$
I_C = \frac{(s+2) - 2}{s^2+4s+6}\,V_s = \frac{s}{s^2+4s+6}\,V_s.
$$
The two routes agree.

Things this quantity should not be confused with:

- The inductor (source) current, $\dfrac{s+2}{s^2+4s+6}$, has nonzero DC gain $1/3$. The capacitor current has a zero at $s=0$, so its DC gain is zero, as it must be for a capacitor.
- The capacitor voltage is $\dfrac{2}{s^2+4s+6}$.

Final result:
$$
G(s) = \frac{I_C(s)}{V_s(s)} = \frac{s}{s^2 + 4s + 6}.
$$

**Topic:**
RLC circuit capacitor-current transfer function

### R2-073

**Question:**
A nonlinear second-order plant has state $x = (x_1, x_2)$, with physical state space restricted to $x_1 > 0$ ($x_2$ is any real number). It is driven by a scalar input $u$:

$$
\dot x_1 = x_2, \qquad \dot x_2 = -2x_2 - 4x_1 e^{-x_1/2} + u .
$$

An equilibrium for a constant input $u = \bar u$ is a point $(\bar x_1, \bar x_2)$ with $\bar x_1 > 0$ at which $\dot x_1 = \dot x_2 = 0$ when $u \equiv \bar u$.

(a) Find the set $\mathcal U$ of all real constant inputs $\bar u$ for which the plant has at least one equilibrium. Give it as an interval with exact endpoints. State explicitly whether each endpoint is included and justify the choice.

(b) For $\bar u = \sup \mathcal U$, give the exact number of equilibria and their exact coordinates.

**Correct Answer:**
**Equilibrium conditions.** Setting $\dot x_1 = 0$ gives $\bar x_2 = 0$. Substituting into $\dot x_2 = 0$ gives
$$
\bar u = g(\bar x_1), \qquad g(x) = 4x e^{-x/2}, \qquad x > 0.
$$
So $\mathcal U$ is the range of $g$ on $(0,\infty)$.

**Range of $g$.** Differentiate:
$$
g'(x) = 4e^{-x/2}\left(1 - \tfrac{x}{2}\right).
$$
- $g' > 0$ on $(0,2)$, so $g$ is strictly increasing there.
- $g' < 0$ on $(2,\infty)$, so $g$ is strictly decreasing there.
- The global maximum on $(0,\infty)$ is $g(2) = 8e^{-1} = 8/e \approx 2.943$, and it is attained.

**Behaviour at the ends of the domain.**
- As $x \to 0^+$, $g(x) \to 0$.
- As $x \to \infty$, $g(x) \to 0$.
- For every $x > 0$, $g(x) > 0$.

So the value $0$ is approached but never attained. $x_1 = 0$ is excluded from the state space, and $g$ has no other zero.

By continuity and the intermediate value theorem, $g$ attains every value in $(0, 8/e]$ and no other value.

**Endpoints.**
- $\bar u = 0$ is excluded, because $g(x) > 0$ for all $x > 0$.
- $\bar u = 8/e$ is included, because $g(2) = 8/e$.
- If $\bar u \leq 0$ or $\bar u > 8/e$, there is no equilibrium.
- If $0 < \bar u < 8/e$, there are exactly two equilibria, one with $\bar x_1 \in (0,2)$ and one with $\bar x_1 \in (2,\infty)$.

**(b)** At $\bar u = 8/e$, the two equilibria merge at the maximum of $g$. This is a tangency: $g(2) = 8/e$ and $g'(2) = 0$. Since $g < 8/e$ for every $x \neq 2$, the equilibrium is unique.

Final result:
- (a) $\mathcal U = (0,\, 8/e]$, with $0$ excluded and $8/e$ included.
- (b) At $\bar u = 8/e$ there is exactly one equilibrium, $(\bar x_1, \bar x_2) = (2, 0)$.

**Topic:**
Input range for nonlinear plant equilibria

### R2-074

**Question:**
Two carts move without friction along a horizontal line. From left to right the arrangement is:

- a fixed wall,
- a spring $k_1$ in parallel with a viscous damper $c_1$, connecting the wall to cart 1 (mass $m_1$),
- a spring $k_2$ in parallel with a viscous damper $c_2$, connecting cart 1 to cart 2 (mass $m_2$),
- an external force $u(t)$ acting on cart 2, positive to the right.

Parameters: $m_1 = 2$ kg, $m_2 = 1$ kg, $k_1 = 6$ N/m, $c_1 = 2$ N·s/m, $k_2 = 4$ N/m, $c_2 = 1$ N·s/m.

Let $x_1$ and $x_2$ be the displacements of carts 1 and 2 from the equilibrium at $u = 0$. Both are measured positive to the right. Both springs are linear and are unstretched at equilibrium.

The model uses a relative coordinate with this sign convention:
$$
z = x_1 - x_2.
$$
So $z > 0$ when cart 1 is to the right of its equilibrium position relative to cart 2, which means spring 2 is compressed.

The state vector is $\xi = \begin{bmatrix} x_1 & z & \dot x_1 & \dot z \end{bmatrix}^T$, in exactly this order. The input is $u$. The model is $\dot\xi = A\xi + Bu$.

Give the exact $4\times 4$ matrix $A$ and the exact $4\times 1$ matrix $B$, with every entry written as an exact number (integer or exact decimal/fraction).

**Correct Answer:**
**Forces.** The elongation of spring 2 is $x_2 - x_1 = -z$, and its rate is $\dot x_2 - \dot x_1 = -\dot z$.

Newton's law for each cart:
$$
m_1\ddot x_1 = -k_1x_1 - c_1\dot x_1 + k_2(x_2-x_1) + c_2(\dot x_2-\dot x_1) = -k_1x_1 - c_1\dot x_1 - k_2 z - c_2\dot z,
$$
$$
m_2\ddot x_2 = -k_2(x_2-x_1) - c_2(\dot x_2-\dot x_1) + u = k_2 z + c_2\dot z + u.
$$

**Relative acceleration.** Subtract the second acceleration from the first:
$$
\ddot z = \ddot x_1 - \ddot x_2 = \frac{1}{m_1}\left(-k_1x_1 - c_1\dot x_1 - k_2z - c_2\dot z\right) - \frac{1}{m_2}\left(k_2z + c_2\dot z + u\right).
$$

**Substitute the numbers.**
$$
\ddot x_1 = -3x_1 - 2z - \dot x_1 - 0.5\,\dot z,
$$
$$
\ddot z = -3x_1 - (2+4)z - \dot x_1 - (0.5+1)\dot z - u = -3x_1 - 6z - \dot x_1 - 1.5\,\dot z - u.
$$

**Result.** With $\xi = [x_1,\ z,\ \dot x_1,\ \dot z]^T$:
$$
A = \begin{bmatrix} 0 & 0 & 1 & 0\\ 0 & 0 & 0 & 1\\ -3 & -2 & -1 & -0.5\\ -3 & -6 & -1 & -1.5 \end{bmatrix},\qquad B = \begin{bmatrix} 0\\ 0\\ 0\\ -1\end{bmatrix}.
$$

If the opposite convention $z = x_2 - x_1$ were used, the signs of the coupling entries and of $B$ would change. The stated convention fixes the answer above.

**Topic:**
Two-mass system in relative coordinates

### R2-075

**Question:**
A unity negative-feedback loop has reference $r$, error $e = r - y$, control $u = C(s)\,e$ and output $y = P(s)\,u$. The plant is

$$
P(s) = \frac{2s+1}{s+4},
$$

and the controller is a PD controller with a first-order derivative filter,

$$
C(s) = k_p + \frac{k_d\, s}{\tau s + 1}, \qquad \tau = 0.1,
$$

where $k_p$ and $k_d$ are arbitrary real gains, which may be negative.

**Definition.** The loop is *well-posed* if every closed-loop transfer function, for example the sensitivity $S(s) = 1/(1+P(s)C(s))$, exists and is proper. For proper $P$ and $C$ with direct feedthrough terms $D = P(\infty)$ and $K = C(\infty)$, this holds exactly when $1 + DK \neq 0$ and $1 + PC$ is not identically zero.

(a) Find the **complete set** of real pairs $(k_p, k_d)$ for which the loop is **not** well-posed. Give it as a single exact linear equation in $k_p$ and $k_d$.

(b) At every point of the set from part (a), $S(s)$ is improper. Write $S(s)$ in lowest terms. At most points of the set, the degree of its numerator exceeds the degree of its denominator by exactly 1. There is exactly one point of the set where this excess is 2. Find that point $(k_p, k_d)$ as exact fractions.

**Correct Answer:**
**Feedthrough terms.**

The plant gives $D = \lim_{s\to\infty} \frac{2s+1}{s+4} = 2$.

The derivative-filter term $\frac{k_d s}{\tau s+1}$ tends to $k_d/\tau = 10k_d$ as $s \to \infty$, so it contributes feedthrough. The controller therefore has $K = k_p + 10k_d$.

A quick answer that treats $C(\infty)$ as just $k_p$ finds only the single point $k_p = -1/2,\ k_d = 0$. That answer is wrong: it misses the rest of the set.

**(a)** The loop is ill-posed when $1 + DK = 0$:

$$
1 + 2(k_p + 10k_d) = 0 \iff k_p + 10k_d = -\tfrac12.
$$

We must also rule out $1 + PC \equiv 0$. Write $C = \frac{(0.1k_p + k_d)s + k_p}{0.1s+1}$. Then the numerator of $1 + PC$ is

$$
N(s) = (s+4)(0.1s+1) + (2s+1)\big((0.1k_p + k_d)s + k_p\big)
$$

with coefficients:

- $s^2$: $0.1\,(1 + 2k_p + 20k_d)$
- $s^1$: $1.4 + 2.1k_p + k_d$
- $s^0$: $4 + k_p$

For $N \equiv 0$ the constant term forces $k_p = -4$. The $s^1$ term then forces $k_d = 7$. That point gives $k_p + 10k_d = 66 \neq -\tfrac12$, so it is not on the line. Hence the ill-posed set is the whole line.

**What fails there.** The $s^2$ coefficient of $N$ vanishes, so $1 + PC \to 0$ as $s \to \infty$. This has two consequences:

- The algebraic loop at infinite frequency, $e = r - D K e$, i.e. $(1 + DK)e = r$, has no unique solution.
- $S = (s+4)(0.1s+1)/N(s)$ has numerator degree 2 but denominator degree at most 1. So $S$ is improper, and $u$ would contain derivatives of $r$ (unbounded high-frequency gain).

**(b)** On the line, substitute $k_p = -\tfrac12 - 10k_d$ into the $s^1$ coefficient:

$$
1.4 + 2.1\left(-\tfrac12 - 10k_d\right) + k_d = 0.35 - 20k_d.
$$

This vanishes when $k_d = \tfrac{7}{400}$, which gives $k_p = -\tfrac12 - \tfrac{7}{40} = -\tfrac{27}{40}$.

At this point $N(s) = 4 + k_p = \tfrac{133}{40}$, a nonzero constant, so

$$
S(s) = \tfrac{40}{133}(s+4)(0.1s+1).
$$

Its excess is 2.

Everywhere else on the line, $N$ has degree exactly 1. Any cancellation with $(s+4)$ or $(0.1s+1)$ lowers both degrees equally, so the excess stays 1.

Final result:

(a) $\{(k_p, k_d) \in \mathbb{R}^2 : k_p + 10k_d = -\tfrac12\}$

(b) $(k_p, k_d) = \left(-\tfrac{27}{40},\ \tfrac{7}{400}\right)$

**Topic:**
Well-posedness with filtered derivative feedthrough

### R2-076

**Question:**
A plant has an input time delay and is modeled by

$$
\dot y(t) = b\,v(t-\tau), \qquad b = 5,\quad \tau = 0.05\ \text{s},
$$

where $v(t)$ is the plant input and $y(t)$ is the output. The plant is controlled digitally with sampling period $h$ (seconds):

- The output is sampled at $t = kh$, giving $y[k] = y(kh)$.
- The controller is proportional with negative feedback: $u[k] = K\,(r[k] - y[k])$ with $K = 2$.
- A zero-order hold applies the control: $v(t) = u[k]$ for $kh \leq t < (k+1)h$.

Consider only sampling periods with $h \geq \tau$, so the delay is at most one sample.

The sampled closed loop is *asymptotically stable* if every pole of the closed-loop pulse transfer function from $r$ to $y$ lies strictly inside the unit circle $|z| < 1$. This includes the extra pole introduced by the delay.

Find the exact set of all sampling periods $h$ with $h \geq \tau$ for which the closed loop is asymptotically stable. Give the answer as an interval with exact endpoints, and state explicitly whether each endpoint is included.

**Correct Answer:**
**Discretization.** Over one sample interval $[kh, (k+1)h)$, the delayed input $v(t-\tau)$ takes two values:

- $u[k-1]$ for $kh \leq t < kh+\tau$,
- $u[k]$ for $kh+\tau \leq t < (k+1)h$.

Integrating $\dot y = b\,v(t-\tau)$ over the interval gives

$$
y[k+1] = y[k] + b(h-\tau)\,u[k] + b\tau\,u[k-1].
$$

This also holds at $h=\tau$, where the $u[k]$ term vanishes.

Taking z-transforms gives the plant pulse transfer function

$$
H(z) = \frac{b(h-\tau)z + b\tau}{z(z-1)}.
$$

**Closed loop.** With $u = K(r-y)$, the characteristic polynomial is

$$
z(z-1) + Kb\big((h-\tau)z + \tau\big) = z^2 + a_1 z + a_0,
$$

where

$$
a_1 = Kb(h-\tau) - 1, \qquad a_0 = Kb\tau.
$$

With $Kb = 10$ and $\tau = 0.05$, this gives $a_0 = 0.5$ and $a_1 = 10h - 1.5$.

**Jury/Schur conditions for a second-order polynomial.** Both roots lie strictly inside the unit circle if and only if all three of the following hold:

1. $|a_0| < 1$: here $0.5 < 1$, which holds for every $h$.
2. $1 + a_1 + a_0 > 0$: this equals $Kbh = 10h > 0$, which holds for every $h > 0$.
3. $1 - a_1 + a_0 > 0$: this equals $2 - Kbh + 2Kb\tau = 3 - 10h > 0$, so $h < 0.3$.

Equivalently, the upper bound is $h < \dfrac{2}{Kb} + 2\tau = 0.2 + 0.1 = 0.3$.

**Endpoints.**

- **$h = 0.05$ (included).** The polynomial is $z^2 - z + 0.5$. Its roots are $0.5 \pm 0.5j$ with $|z| = 1/\sqrt2 < 1$, so the loop is stable.
- **$h = 0.3$ (excluded).** The polynomial is $z^2 + 1.5z + 0.5 = (z+1)(z+0.5)$. The pole at $z=-1$ lies on the unit circle, so the loop is only marginally stable, not asymptotically stable.

Final result:

$$
\{h : 0.05 \leq h < 0.3\} = [0.05,\ 0.3)\ \text{s}.
$$

The lower endpoint is included and the upper endpoint is excluded.

**Topic:**
Sampling-period range, delayed integrator, P control

### R2-077

**Question:**
A continuous-time plant has transfer function $G(s) = \dfrac{1}{s(s+1)}$. It is controlled by a computer through a zero-order hold (ZOH): the input $u(t)$ is held constant at $u(kh)$ for $kh \leq t < (k+1)h$, and the output $y(t)$ is sampled at the times $t = kh$, $k = 0, 1, 2, \dots$ All initial conditions are zero. The sampling period is $h = \ln 2$ seconds, so $e^{-h} = 1/2$.

Using the $z$-transform convention $Y(z) = \sum_{k=0}^{\infty} y(kh)\, z^{-k}$, find the exact pulse transfer function $H(z) = Y(z)/U(z)$ from the sampled input $u(kh)$ to the sampled output $y(kh)$.

Give your answer in the form
$$
H(z) = \frac{b_1 z + b_0}{z^2 + a_1 z + a_0}.
$$
State $b_1, b_0, a_1, a_0$ as exact expressions, which may involve $\ln 2$. Then give $b_1$ and $b_0$ as decimals to 4 significant figures.

**Correct Answer:**
**Step 1. ZOH formula.** The step-invariant (ZOH) discretization is
$$
H(z) = (1 - z^{-1})\, \mathcal{Z}\left\{ \frac{G(s)}{s} \right\},
$$
where $\mathcal{Z}\{\cdot\}$ is the $z$-transform of the samples of the step response.

**Step 2. Step response.** Use partial fractions:
$$
\frac{G(s)}{s} = \frac{1}{s^2(s+1)} = \frac{1}{s^2} - \frac{1}{s} + \frac{1}{s+1}.
$$
The step response is therefore $y_{\text{step}}(t) = t - 1 + e^{-t}$ for $t \geq 0$.

**Step 3. Sample and transform.** Let $a = e^{-h}$. The samples are $y_{\text{step}}(kh) = kh - 1 + a^k$, so
$$
\mathcal{Z}\{y_{\text{step}}\} = \frac{h z}{(z-1)^2} - \frac{z}{z-1} + \frac{z}{z-a}.
$$

**Step 4. Multiply by $(1 - z^{-1}) = (z-1)/z$.**
$$
H(z) = \frac{h}{z-1} - 1 + \frac{z-1}{z-a}.
$$
Put everything over the common denominator $(z-1)(z-a)$. The numerator is
$$
h(z-a) - (z-1)(z-a) + (z-1)^2 = (h - 1 + a)\,z + (1 - a - ha).
$$
The $z^2$ terms cancel, which leaves a first-order numerator.

**Step 5. Insert $h = \ln 2$ and $a = 1/2$.**
- $b_1 = \ln 2 - 1 + \tfrac12 = \ln 2 - \tfrac12$
- $b_0 = 1 - \tfrac12 - \tfrac12 \ln 2 = \tfrac{1 - \ln 2}{2}$
- The denominator is $(z-1)(z - \tfrac12) = z^2 - \tfrac32 z + \tfrac12$.

**Sanity check.** Near $z = 1$, $H(z) \approx \dfrac{b_1 + b_0}{(1/2)(z-1)} = \dfrac{\ln 2}{z-1} = \dfrac{h}{z-1}$. This matches the integrator in the plant, whose DC gain is 1.

Final result:
$$
H(z) = \frac{\left(\ln 2 - \tfrac12\right) z + \tfrac{1 - \ln 2}{2}}{z^2 - \tfrac32 z + \tfrac12}.
$$
- $b_1 = \ln 2 - \tfrac12 \approx 0.1931$
- $b_0 = \tfrac{1 - \ln 2}{2} \approx 0.1534$
- $a_1 = -\tfrac32$
- $a_0 = \tfrac12$

**Topic:**
ZOH pulse transfer function, integrator plus lag

### R2-078

**Question:**
A continuous-time signal $u(t) = \cos(2\pi f t)$ with unknown frequency $f$ (in Hz, $f \geq 0$) is sampled by an ideal sampler with sampling period $h = 0.01$ s, giving the sequence $y[k] = u(kh)$ for $k = 0, 1, 2, \dots$ The recorded samples are

$$
y[k] = \cos(0.6\pi k), \qquad k = 0, 1, 2, \dots
$$

Find every frequency $f$ in the closed interval $0 \leq f \leq 400$ Hz for which sampling $u(t)$ produces exactly this sequence for all integers $k \geq 0$. Give your answer as a complete set of exact values in Hz, listed in increasing order. An answer that lists only one frequency is not sufficient if more exist.

**Correct Answer:**
The sampled continuous signal is $y[k] = \cos(2\pi f h k) = \cos(\omega k)$, where $\omega = 2\pi f h = 0.02\pi f$ rad/sample.

We need $\cos(\omega k) = \cos(0.6\pi k)$ for all integers $k \geq 0$.

**Necessity.** At $k = 1$ the condition is $\cos\omega = \cos(0.6\pi)$. This requires
$$
\omega = \pm 0.6\pi + 2\pi m, \qquad m \in \mathbb{Z}.
$$

**Sufficiency.** If $\omega = \pm 0.6\pi + 2\pi m$, then for every integer $k$:
$$
\cos(\omega k) = \cos(\pm 0.6\pi k + 2\pi m k) = \cos(0.6\pi k).
$$
This holds because cosine is even and $2\pi$-periodic. So the condition at $k=1$ is both necessary and sufficient.

**Convert to Hz.** With $f = \omega / (2\pi h) = 50\,\omega/\pi$ and sampling frequency $f_s = 1/h = 100$ Hz:
$$
f = 30 + 100m \quad \text{or} \quad f = -30 + 100m = 70 + 100(m-1).
$$
So the solutions are $f \in \{30 + 100m\} \cup \{70 + 100m\}$ for integer $m$.

**Restrict to $[0, 400]$.**
- The family $30 + 100m$ gives $30, 130, 230, 330$. The next value, 430, is out of range.
- The family $70 + 100m$ gives $70, 170, 270, 370$. The next value, 470, is out of range.

Neither $0$ nor $400$ is a solution: $f=0$ gives $y[k]=1$, and $f = 400$ gives $\omega = 8\pi$, so again $y[k]=1$.

Final answer:
$$
f \in \{30,\ 70,\ 130,\ 170,\ 230,\ 270,\ 330,\ 370\}\ \text{Hz} \quad (8\ \text{frequencies}).
$$

**Topic:**
Aliasing: all frequencies matching sampled sinusoid

### R2-079

**Question:**
A digital unity-feedback loop runs with sampling period $T = 0.1$ s. The loop transfer function is the controller cascaded with the plant (zero-order-hold discretization already included):

$$
L(z) = C(z)P(z) = \frac{0.4\,(z - 0.2)}{(z - 1)(z - 0.6)}.
$$

The feedback is negative and unity. The controller input is the error $e[k] = r[k] - y[k]$, and $Y(z) = L(z)E(z)$. All signals and initial conditions are zero for $k < 0$.

The reference is a ramp in physical time with slope $2$ output-units per second, sampled at $t = kT$:

$$
r[k] = 2\,(kT) = 0.2\,k, \quad k \geq 0.
$$

Define the steady-state ramp error as

$$
e_{ss} = \lim_{k \to \infty} e[k] = \lim_{k\to\infty}\big(r[k] - y[k]\big),
$$

measured in output units. This is the actual limiting error sample. It is not the velocity error constant $K_v$, and it is not the error for a ramp that rises 1 unit per sample.

First verify that the closed loop is asymptotically stable. Then compute $e_{ss}$. Give $e_{ss}$ as an exact decimal number.

**Correct Answer:**
**Stability.** The closed-loop characteristic polynomial is
$(z-1)(z-0.6) + 0.4(z-0.2) = z^2 - 1.6z + 0.6 + 0.4z - 0.08 = z^2 - 1.2z + 0.52$.

Its roots are $z = 0.6 \pm 0.4j$, with $|z|^2 = 0.36 + 0.16 = 0.52 < 1$. Both roots lie inside the unit circle, so the loop is asymptotically stable and the final value theorem applies.

**Error transform.** With unity negative feedback, $E(z) = \dfrac{R(z)}{1 + L(z)}$. The input is $r[k] = 0.2k$, so $R(z) = \dfrac{0.2\,z}{(z-1)^2}$. This transform has a double pole at $z = 1$.

**Final value theorem.**
$$
e_{ss} = \lim_{z\to 1}(z-1)E(z) = \lim_{z\to1}\frac{0.2\,z}{(z-1)\,[1+L(z)]} = \lim_{z\to 1}\frac{0.2\,z}{(z-1) + \dfrac{0.4(z-0.2)}{z-0.6}}.
$$

At $z=1$ the denominator is $0 + \dfrac{0.4\cdot 0.8}{0.4} = 0.8$. Therefore
$$
e_{ss} = \frac{0.2}{0.8} = 0.25.
$$

**Cross-check using the velocity constant.**
$K_v = \lim_{z\to1}\dfrac{(z-1)L(z)}{Tz} = \dfrac{0.8}{0.1} = 8\ \text{s}^{-1}$.
Then $e_{ss} = \dfrac{\text{slope}}{K_v} = \dfrac{2}{8} = 0.25$.

Two common slips give wrong answers:
- Forgetting $T$ gives $2/0.8 = 2.5$.
- Using a unit-per-sample ramp gives $1/0.8 = 1.25$.

**Final result:** $e_{ss} = 0.25$ output units.

**Topic:**
Discrete steady-state ramp error with sampling

### R2-081

**Question:**
A continuous-time controller $C(s)$ is discretized with sampling period $T = 0.1$ s using the bilinear (Tustin) transformation with frequency prewarping at $\omega_0 = 10$ rad/s:
$$
s = c\,\frac{z-1}{z+1}, \qquad c = \frac{\omega_0}{\tan(\omega_0 T/2)}.
$$
The discrete controller is $C_d(z) = C\!\left(c\,\frac{z-1}{z+1}\right)$, and its frequency response at the real frequency $\omega$ (rad/s) is $C_d(e^{j\omega T})$.

Say that a frequency $\omega$ is *exactly matched* if the substitution sends the unit-circle point $z = e^{j\omega T}$ to the imaginary-axis point $s = j\omega$, with the same $\omega$. When this holds, $C_d(e^{j\omega T}) = C(j\omega)$ for every rational $C$. Here $s = \infty$ does not count as $j\omega$ for any finite $\omega$.

(a) Determine the exact set $S$ of all exactly matched frequencies in the closed interval $0 \leq \omega \leq \pi/T$. Explicitly decide whether each endpoint $\omega = 0$ and $\omega = \pi/T$ belongs to $S$.

(b) $C(s)$ contains an ideal notch with numerator $s^2 + 400$, which places a transmission zero at $\omega = 20$ rad/s in continuous time. Find the discrete frequency $\omega_d \in (0, \pi/T)$ at which $|C_d(e^{j\omega_d T})| = 0$. Give $\omega_d$ in rad/s to 4 significant figures.

Give your final answer as the set $S$ (exact) together with $\omega_d$ (4 significant figures).

**Correct Answer:**
**Frequency map.** Put $z = e^{j\omega T}$:
$$
\frac{z-1}{z+1} = \frac{e^{j\omega T/2}-e^{-j\omega T/2}}{e^{j\omega T/2}+e^{-j\omega T/2}} = j\tan(\omega T/2).
$$
So the point maps to $s = j\,\Omega(\omega)$, where $\Omega(\omega) = c\tan(\omega T/2)$. This holds for $0 \leq \omega < \pi/T$.

The constants are $\omega_0 T/2 = 0.5$, $\tan 0.5 = 0.546302$, and $c = 10/0.546302 = 18.3049$ s$^{-1}$.

**(a)** We need $c\tan(\omega T/2) = \omega$. Let $x = \omega T/2 \in [0, \pi/2)$. The condition becomes
$$
\frac{\tan x}{x} = \frac{2}{cT} = \frac{\tan 0.5}{0.5},
$$
for $x > 0$.

- **Interior points.** The function $\tan x / x$ is strictly increasing on $(0, \pi/2)$, since $\frac{d}{dx}\frac{\tan x}{x} = \frac{x - \sin x\cos x}{x^2\cos^2 x} > 0$. So the only positive solution is $x = 0.5$, which gives $\omega = 10$ rad/s. This is the prewarping frequency, as intended.
- **Endpoint $\omega = 0$.** Here $z = 1$ maps to $s = 0 = j\cdot 0$, so it is matched and included.
- **Endpoint $\omega = \pi/T$.** Here $z = -1$, the denominator $z + 1 = 0$, and the map sends it to $s = \infty$. That is not $j\pi/T$ (or any finite $j\omega$), so it is excluded. As a concrete check, for $C(s) = 1/(s+1)$ we get $C_d(-1) = 0 \neq C(j10\pi)$.

So $S = \{0,\ 10\}$ rad/s.

**(b)** The discrete zero lies where $\Omega(\omega_d) = 20$:
$$
\omega_d = \frac{2}{T}\arctan\frac{20}{c} = 20\arctan\frac{20\tan 0.5}{10} = 20\arctan(1.092605).
$$
Evaluating, $\arctan(1.092605) = 0.829623$, so $\omega_d = 16.5925$ rad/s.

The notch is warped downward, from 20 to about 16.59 rad/s. It still lies inside $(0, \pi/T) = (0, 31.42)$.

**Final result:** $S = \{0,\ 10\}$ rad/s ($\omega = 0$ included, $\omega = \pi/T$ excluded), and $\omega_d \approx 16.59$ rad/s.

**Topic:**
Tustin prewarping: matched and warped frequencies

### R2-082

**Question:**
Consider the discrete-time system

$x[k+1] = A x[k] + B u[k]$, with $A = \begin{pmatrix} 1 & 2 \\ 1 & 2 \end{pmatrix}$ and $B = \begin{pmatrix} 1 \\ 1 \end{pmatrix}$.

The state is $x[k] \in \mathbb{R}^2$ and the input is scalar. Use static state feedback $u[k] = -K x[k]$ with $K = \begin{pmatrix} k_1 & k_2 \end{pmatrix}$, where $k_1$ and $k_2$ are real.

Definitions:
- A gain $K$ is **deadbeat** if there is a finite integer $N \geq 1$ such that $x[N] = 0$ for every initial state $x[0] \in \mathbb{R}^2$. Because the closed loop is time-invariant, $x[k]$ then stays zero for all $k \geq N$.
- For a deadbeat gain, the **settling step count** $N^*(K)$ is the smallest such $N$.

(a) Find the complete set of all real gains $K$ that are deadbeat. Give it as an exact set description in terms of $k_1$ and $k_2$.

(b) For every $K$ in that set, give $N^*(K)$ exactly. State exactly which gains give which value.

Note: a single gain found by a standard pole-placement formula is not a complete answer.

**Correct Answer:**
**Closed-loop matrix.** With $u = -Kx$,

$A_{cl} = A - BK = \begin{pmatrix} 1-k_1 & 2-k_2 \\ 1-k_1 & 2-k_2 \end{pmatrix} = \mathbf{1}\, v^T$,

where $\mathbf{1} = (1,1)^T$ and $v^T = (1-k_1,\; 2-k_2)$.

**Controllability.** We have $AB = (3,3)^T = 3B$, so $\mathcal{C} = [B \;\; AB]$ has rank 1 and the system is not controllable. Ackermann's formula therefore does not apply. The left vector $w = (1,-1)$ satisfies $wA = 0$ and $wB = 0$. So there is an uncontrollable eigenvalue at $0$, and it is already deadbeat. The controllable eigenvalue is $3$, and it can be moved freely.

**Deadbeat condition.** The definition requires $A_{cl}^N = 0$ for some $N$, which means $A_{cl}$ must be nilpotent. That holds exactly when all of its eigenvalues are zero. Since $A_{cl} = \mathbf{1} v^T$ has rank at most 1, its eigenvalues are $0$ and $v^T\mathbf{1} = 3 - k_1 - k_2$. Equivalently, the characteristic polynomial is $z^2 - (3-k_1-k_2)z$. So deadbeat requires

$k_1 + k_2 = 3$.

This condition is also sufficient. If it holds, then $A_{cl}^2 = \mathbf{1}(v^T\mathbf{1})v^T = 0$.

**Step count.**
- $N^* = 1$ requires $A_{cl} = 0$, which means $v = 0$, i.e. $k_1 = 1$ and $k_2 = 2$.
- For any other gain with $k_1 + k_2 = 3$, $A_{cl} \neq 0$ but $A_{cl}^2 = 0$, so $N^* = 2$. Concretely, $x[1] = \mathbf{1}(v^T x[0])$ is nonzero for some $x[0]$, and $x[2] = 0$ always.

**Final result.**

(a) The deadbeat gains are $\{K = (k_1,\, k_2) : k_1 + k_2 = 3\} = \{(k_1,\, 3-k_1) : k_1 \in \mathbb{R}\}$.

(b) $N^*(K) = 1$ exactly for $K = (1,\, 2)$. $N^*(K) = 2$ for every other member of the set, that is, for $k_1 \neq 1$ with $k_2 = 3 - k_1$. No gain outside the set is deadbeat.

**Topic:**
Deadbeat feedback, uncontrollable two-state system

### R2-083

**Question:**
A discrete-time system has the transfer function

$$
G(z) = \frac{Y(z)}{U(z)} = \frac{z + 0.6}{z^2 - 0.7z + 0.1}.
$$

The system starts at rest: $y[k] = 0$ and $u[k] = 0$ for all $k < 0$. The input is the unit step: $u[k] = 1$ for $k \geq 0$ and $u[k] = 0$ for $k < 0$. The $z$-transform is defined as $X(z) = \sum_{k=0}^{\infty} x[k] z^{-k}$.

Find the output $y[k]$ in closed form, valid for all integers $k \geq 0$. Write it as

$$
y[k] = A + B\left(\tfrac{1}{2}\right)^k + C\left(\tfrac{1}{5}\right)^k,
$$

and give $A$, $B$ and $C$ as exact rational numbers.

**Correct Answer:**
**Factor the denominator.**
$z^2 - 0.7z + 0.1 = (z - \tfrac12)(z - \tfrac15)$, because $\tfrac12 + \tfrac15 = 0.7$ and $\tfrac12 \cdot \tfrac15 = 0.1$.

**Step response transform.**
The step input has $U(z) = \frac{z}{z-1}$. Therefore

$$
Y(z) = \frac{z\,(z + \tfrac35)}{(z-1)(z-\tfrac12)(z-\tfrac15)}.
$$

**Partial fractions of $Y(z)/z$.**

$$
\frac{Y(z)}{z} = \frac{z + \tfrac35}{(z-1)(z-\tfrac12)(z-\tfrac15)} = \frac{A}{z-1} + \frac{B}{z-\tfrac12} + \frac{C}{z-\tfrac15}.
$$

This expression is strictly proper and has no pole at $z = 0$. So there is no impulse term, and the closed form holds for every $k \geq 0$.

- $A = \dfrac{1 + 0.6}{(1-0.5)(1-0.2)} = \dfrac{1.6}{0.4} = 4$.
- $B = \dfrac{0.5 + 0.6}{(0.5-1)(0.5-0.2)} = \dfrac{1.1}{-0.15} = -\dfrac{22}{3}$.
- $C = \dfrac{0.2 + 0.6}{(0.2-1)(0.2-0.5)} = \dfrac{0.8}{0.24} = \dfrac{10}{3}$.

**Invert the transform.**
Each term $\frac{z}{z-p}$ corresponds to $p^k$ for $k \geq 0$. This gives

$$
y[k] = 4 - \frac{22}{3}\left(\tfrac12\right)^k + \frac{10}{3}\left(\tfrac15\right)^k, \quad k \geq 0.
$$

**Sanity checks.**
- $y[0] = 4 - \tfrac{22}{3} + \tfrac{10}{3} = 0$. This is correct, since $G$ is strictly proper.
- $y[1] = 4 - \tfrac{11}{3} + \tfrac{2}{3} = 1$.
- $y[2] = 4 - \tfrac{11}{6} + \tfrac{2}{15} = 2.3$.

These agree with the difference equation $y[k] = 0.7y[k-1] - 0.1y[k-2] + u[k-1] + 0.6u[k-2]$. As $k \to \infty$, $y[k] \to G(1) = 4$.

**Final result:** $A = 4$, $B = -\dfrac{22}{3}$, $C = \dfrac{10}{3}$.

**Topic:**
Closed-form discrete second-order step response

### R2-084

**Question:**
A discrete-time plant-plus-controller loop transfer function $L(z)$ is a strictly proper rational function with real coefficients. You know these facts about it:

- $L(z)$ has exactly one pole outside the unit circle, one pole at $z=3$, and no poles on the unit circle.
- The exact frequency-response samples $L(e^{j\theta})$ for $0 \leq \theta \leq \pi$ are listed below. Decimals are given only for convenience.

```
 theta              cos(theta)   L(e^{j theta})                       approx.
 0                  1            -5                                   -5
 arccos(3/4)        3/4          (-335 - 3*sqrt(7) j)/88              -3.8068 - 0.0902 j
 pi/3               1/2          -3                                   -3
 arccos(1/4)        1/4          (-329 + sqrt(15) j)/136              -2.4191 + 0.0285 j
 pi/2               0            -2                                   -2
 2pi/3              -1/2         (-20 - sqrt(3) j)/13                 -1.5385 - 0.1332 j
 pi                 -1           -3/2                                 -1.5
```

- On $0 \leq \theta \leq \pi$, $\operatorname{Im} L(e^{j\theta}) = 0$ holds only at $\theta = 0,\ \pi/3,\ \pi/2,\ \pi$. Between consecutive values in that list, $\operatorname{Im} L$ keeps the sign shown by the tabulated sample in that sub-interval.
- Because the coefficients are real, $L(e^{-j\theta}) = \overline{L(e^{j\theta})}$.

The loop is closed with a static gain $K \in \mathbb{R}$ in negative feedback, $u[k] = -K\,y[k]$. The closed-loop poles are therefore the roots of $1 + K L(z) = 0$. The closed loop is called stable when all closed-loop poles satisfy $|z| < 1$.

Use this form of the discrete Nyquist criterion. Let $\theta$ run from $0$ to $2\pi$, so $z = e^{j\theta}$ traverses the unit circle counterclockwise. For $K \neq 0$, the closed loop is stable if and only if two conditions hold:

1. The curve $L(e^{j\theta})$ does not pass through $-1/K$.
2. The curve encircles $-1/K$ counterclockwise exactly $P$ times, where $P$ is the number of open-loop poles outside the unit circle.

Find the complete set of real gains $K$ (positive, negative or zero) for which the closed loop is stable. Give it as a union of open intervals with exact rational endpoints.

**Correct Answer:**
**Number of unstable open-loop poles.** $P = 1$ (the pole at $z = 3$).

**Real-axis crossings.** On $[0,\pi]$ the curve meets the real axis only at these four points:

| $\theta$ | $L(e^{j\theta})$ |
|---|---|
| $0$ | $-5$ |
| $\pi/3$ | $-3$ |
| $\pi/2$ | $-2$ |
| $\pi$ | $-3/2$ |

All four crossings lie on the negative real axis.

**Sign of $\operatorname{Im} L$ on $[0,\pi]$**, read from the samples:

- $(0,\pi/3)$: $\operatorname{Im} L < 0$
- $(\pi/3,\pi/2)$: $\operatorname{Im} L > 0$
- $(\pi/2,\pi)$: $\operatorname{Im} L < 0$

By conjugate symmetry, on $(\pi,2\pi)$ the signs are mirrored:

- $(\pi,3\pi/2)$: $\operatorname{Im} L > 0$
- $(3\pi/2,5\pi/3)$: $\operatorname{Im} L < 0$
- $(5\pi/3,2\pi)$: $\operatorname{Im} L > 0$

**Crossing directions as $\theta$ increases from $0$ to $2\pi$.**

- At $-5$ ($\theta = 0 \equiv 2\pi$), the curve goes from upper to lower: downward, once.
- At $-3$ ($\theta = \pi/3$ and $5\pi/3$), it goes from lower to upper: upward, twice.
- At $-2$ ($\theta = \pi/2$ and $3\pi/2$), it goes from upper to lower: downward, twice.
- At $-3/2$ ($\theta = \pi$), it goes from lower to upper: upward, once.

**Counterclockwise winding number about a real point $x$.** Draw the ray from $x$ to $+\infty$. Add $+1$ for each upward crossing and $-1$ for each downward crossing to the right of $x$:

| Region of $x$ | Winding number |
|---|---|
| $x > -3/2$ | $0$ |
| $-2 < x < -3/2$ | $+1$ |
| $-3 < x < -2$ | $+1 - 2 = -1$ |
| $-5 < x < -3$ | $-1 + 2 = +1$ |
| $x < -5$ | $+1 - 1 = 0$ |

**Stability condition.** Stability requires the winding number to equal $P = 1$. So $-1/K$ must lie in $(-5,-3)$ or in $(-2,-3/2)$.

- Both intervals are negative, so $K > 0$ is required. Then $K = -1/x$ maps $x \in (-5,-3)$ to $K \in (1/5, 1/3)$, and $x \in (-2,-3/2)$ to $K \in (1/2, 2/3)$.
- If $K < 0$, then $-1/K > 0$, where the winding number is $0 \neq 1$, so the loop is unstable.
- If $K = 0$, the open-loop pole at $z = 3$ remains, so the loop is unstable.
- At the endpoints, the curve passes through $-1/K$, so a closed-loop pole lies on the unit circle and those gains are excluded.

A common mistake is to stop at the first stable interval. The middle region $(-3,-2)$ has winding number $-1$, which separates the two stable intervals.

Final answer:
$$
K \in \left(\tfrac{1}{5},\,\tfrac{1}{3}\right) \cup \left(\tfrac{1}{2},\,\tfrac{2}{3}\right)
$$

**Topic:**
Discrete Nyquist count, disjoint stabilizing gains

### R2-085

**Question:**
Consider the unity negative-feedback loop below, with reference $r(t)=0$:

- Plant: $G(s)=\dfrac{1}{s(s+1)}$, with input $u$ and output $y$.
- Error signal: $e=r-y=-y$.
- Controller: a symmetric ideal relay with hysteresis, $u=\mathcal{R}(e)$, with output levels $\pm d$ where $d=1$.
  - The output switches from $-d$ to $+d$ when $e$ increases through $+\varepsilon$.
  - The output switches from $+d$ to $-d$ when $e$ decreases through $-\varepsilon$.
  - $\varepsilon=0.2$. This is the half-width; the full width of the hysteresis loop is $2\varepsilon=0.4$.
  - Otherwise the relay holds its previous output.

Use the describing-function method. Approximate the relay input as $e(t)=a\sin(\omega t)$ with $a\geq\varepsilon$, keep only the fundamental harmonic of the relay output, and impose the harmonic-balance condition $1+G(i\omega)N(a)=0$.

For the predicted limit cycle, give:

1. the period $T$ in seconds. This means the time for one full oscillation, not the angular frequency $\omega$.
2. the peak-to-peak amplitude $Y_{pp}$ of the plant output $y(t)$. This means the difference between its maximum and minimum, not the amplitude $a$.

Give both as decimals to 3 significant figures.

**Correct Answer:**
**Describing function.** Let the input be $e=a\sin\theta$ with $\theta=\omega t$. The relay switches to $+d$ at $\theta_1=\arcsin(\varepsilon/a)$. It switches to $-d$ at $\theta_1+\pi$. The output is therefore a square wave delayed by $\theta_1$, and its fundamental is $\frac{4d}{\pi}\sin(\theta-\theta_1)$. This gives

$$
N(a)=\frac{4d}{\pi a}e^{-i\theta_1}=\frac{4d}{\pi a}\left(\sqrt{1-\varepsilon^2/a^2}-i\,\frac{\varepsilon}{a}\right).
$$

Taking the reciprocal:

$$
-\frac{1}{N(a)}=-\frac{\pi}{4d}\left(\sqrt{a^2-\varepsilon^2}+i\varepsilon\right).
$$

This is a horizontal half-line at $\operatorname{Im}=-\pi\varepsilon/(4d)$.

**Plant frequency response.**

$$
G(i\omega)=\frac{1}{i\omega(1+i\omega)}=-\frac{1}{1+\omega^2}-i\,\frac{1}{\omega(1+\omega^2)}.
$$

**Imaginary parts (gives $\omega$).** Setting the imaginary parts of $G(i\omega)$ and $-1/N(a)$ equal:

$$
\frac{1}{\omega(1+\omega^2)}=\frac{\pi\varepsilon}{4d}=0.05\pi.
$$

So $\omega^3+\omega-20/\pi=0$. The left side is monotone in $\omega$, so there is a unique root, $\omega\approx1.67413$ rad/s.

**Real parts (gives $a$).**

$$
\frac{1}{1+\omega^2}=\frac{\pi}{4d}\sqrt{a^2-\varepsilon^2}.
$$

With $1+\omega^2=3.80271$ the left side is $0.262971$. Then $\sqrt{a^2-\varepsilon^2}=0.334827$, so $a^2=0.112109+0.04=0.152109$ and $a\approx0.39001$.

**Requested quantities.** Since $y=-e$, $y$ has amplitude $a$, so $Y_{pp}=2a\approx0.780$. The period is $T=2\pi/\omega\approx3.753$ s.

**Final answer:** $T\approx3.75$ s and $Y_{pp}\approx0.780$.

**Topic:**
Relay with hysteresis limit cycle prediction

### R2-086

**Question:**
Consider the feedback loop below. The linear part is
$$
G(s)=\frac{1}{(s+1)^3}
$$
and the loop is closed through a memoryless, possibly time-varying nonlinearity $\varphi(t,y)$:
$$
y = G(s)\,u,\qquad u(t) = -\varphi\big(t,y(t)\big),\qquad r=0 .
$$
This is negative feedback, so a linear gain $\varphi(t,y)=k\,y$ gives the closed-loop characteristic equation $1+kG(s)=0$.

The nonlinearity is said to lie in the sector $[0,k]$, with $k>0$, if
$$
0 \leq \varphi(t,y)\,y \leq k\,y^2 \quad \text{for all } t \text{ and all } y.
$$

Use the following form of the circle criterion. $G$ is Hurwitz, so the closed loop is guaranteed globally asymptotically stable for every nonlinearity in the sector $[0,k]$ if
$$
\mathrm{Re}\big[\,1+k\,G(j\omega)\,\big] > 0 \quad \text{for all } \omega\in[0,\infty].
$$
The inequality is strict and must hold at every frequency, including $\omega=\infty$. Geometrically, the Nyquist plot of $G$ must lie strictly to the right of the vertical line $\mathrm{Re}\,s=-1/k$.

Determine the exact set of all $k>0$ for which this condition holds. Give your answer as an interval with exact endpoints, and state explicitly whether each endpoint is included.

**Correct Answer:**
**Step 1: real part of $G(j\omega)$.**

Multiply numerator and denominator by the conjugate:
$$
G(j\omega)=\frac{1}{(1+j\omega)^3}=\frac{(1-j\omega)^3}{(1+\omega^2)^3}.
$$

Expand the numerator:
$$
(1-j\omega)^3 = 1-3j\omega-3\omega^2+j\omega^3.
$$

Its real part is $1-3\omega^2$. With $x=\omega^2\geq 0$:
$$
\mathrm{Re}\,G(j\omega)=f(x)=\frac{1-3x}{(1+x)^3}.
$$

**Step 2: minimum of the real part.**

Differentiate:
$$
f'(x)=\frac{-3(1+x)-3(1-3x)}{(1+x)^4}=\frac{6(x-1)}{(1+x)^4}.
$$

So $f$ decreases on $[0,1)$ and increases for $x>1$. Its global minimum on $x\geq 0$ is at $x=1$, i.e. $\omega=1$:
$$
\min_\omega \mathrm{Re}\,G(j\omega)=f(1)=\frac{-2}{8}=-\frac14.
$$

This minimum is attained at a finite frequency. At $\omega=0$ we have $\mathrm{Re}\,G=1$, and as $\omega\to\infty$ we have $\mathrm{Re}\,G\to 0$.

**Step 3: the condition on $k$.**

For $k>0$:
$$
\mathrm{Re}[1+kG(j\omega)] = 1+k f(\omega^2).
$$

This is positive for all $\omega$ exactly when
$$
1+k\min f>0 \iff 1-\frac{k}{4}>0 \iff k<4.
$$

Equivalently, clear the denominator. The condition becomes
$$
N_k(x)=(1+x)^3+k(1-3x)>0 \quad \text{for all } x\geq 0.
$$

**Step 4: the endpoint.**

At $k=4$:
$$
N_4(x)=x^3+3x^2-9x+5=(x-1)^2(x+5).
$$

This vanishes at $x=1$. So $\mathrm{Re}[1+4G(j1)]=0$, the strict inequality fails, and $k=4$ is excluded.

At $\omega=\infty$ we have $\mathrm{Re}[1+kG]=1>0$ for every $k$, so the high-frequency end imposes no constraint.

The lower endpoint $k=0$ is excluded because the question requires $k>0$. Every $k\in(0,4)$ works.

For comparison, the Nyquist plot crosses the negative real axis at $\omega=\sqrt3$, where $G=-1/8$. That would allow constant linear gains up to $8$. The circle criterion is more conservative and only guarantees the sector up to $4$.

Final answer:
$$
\{k: 0<k<4\} = (0,4).
$$
Both endpoints are excluded. The supremum $k=4$ is not included.

**Topic:**
Circle criterion sector bound with endpoints

### R2-087

**Question:**
A scalar plant is described by

$$
\dot{x}(t) = x(t) + 2\,u(t),
$$

where $x \in \mathbb{R}$ is the state and $u \in \mathbb{R}$ is the input. Choose $u$ to minimize the infinite-horizon cost, which includes a state–input cross term:

$$
J = \int_0^{\infty} \left( 5\,x(t)^2 + 2\,x(t)\,u(t) + u(t)^2 \right) dt .
$$

Use the following standard facts for $\dot{x} = Ax + Bu$ with cost $\int_0^\infty (x^T Q x + 2 x^T N u + u^T R u)\,dt$, where $R > 0$:

- The optimal control is the state feedback $u = -Kx$, with $K = R^{-1}(B^T P + N^T)$.
- $P$ is the unique symmetric, positive definite, stabilizing solution of the algebraic Riccati equation
$$
A^T P + P A + Q - (P B + N) R^{-1} (B^T P + N^T) = 0 .
$$
- The minimum cost is $J^* = x(0)^T P\, x(0)$.

Here "stabilizing" means the closed-loop system $\dot{x} = (A - BK)x$ is asymptotically stable.

Find the following, each as an exact closed-form expression (radicals allowed, no decimals):

(a) the scalar $P$;
(b) the optimal gain $K$;
(c) the closed-loop pole $A - BK$;
(d) the minimum cost $J^*$ when $x(0) = 2$.

**Correct Answer:**
**Identify the parameters.** $A = 1$, $B = 2$, $Q = 5$, $N = 1$ (since $2xNu = 2xu$), and $R = 1$.

The problem is well posed because $Q - N^2/R = 4 > 0$.

**(a) Riccati equation.** In the scalar case the Riccati equation becomes

$$
2AP + Q - \frac{(BP + N)^2}{R} = 0 \;\Rightarrow\; 2P + 5 - (2P + 1)^2 = 0 .
$$

Expanding gives $2P + 5 - 4P^2 - 4P - 1 = 0$, so $-4P^2 - 2P + 4 = 0$, which simplifies to

$$
2P^2 + P - 2 = 0 .
$$

The roots are

$$
P = \frac{-1 \pm \sqrt{1 + 16}}{4} = \frac{-1 \pm \sqrt{17}}{4}.
$$

The positive (stabilizing) root is

$$
P = \frac{\sqrt{17} - 1}{4} \approx 0.7808 .
$$

**(b) Gain.**

$$
K = R^{-1}(BP + N) = 2P + 1 = \frac{\sqrt{17} - 1}{2} + 1 = \frac{1 + \sqrt{17}}{2} \approx 2.5616 .
$$

**(c) Closed-loop pole.**

$$
A - BK = 1 - 2 \cdot \frac{1 + \sqrt{17}}{2} = 1 - 1 - \sqrt{17} = -\sqrt{17} \approx -4.1231 .
$$

The pole is negative, which confirms the chosen root is stabilizing. The other root would give $K = (1 - \sqrt{17})/2$ and pole $+\sqrt{17}$, which is unstable.

**(d) Minimum cost.**

$$
J^* = P\,x(0)^2 = 4 \cdot \frac{\sqrt{17} - 1}{4} = \sqrt{17} - 1 \approx 3.1231 .
$$

Final results:

- $P = \dfrac{\sqrt{17} - 1}{4}$
- $K = \dfrac{1 + \sqrt{17}}{2}$
- Closed-loop pole $= -\sqrt{17}$
- $J^* = \sqrt{17} - 1$

**Topic:**
Scalar LQR with cross-term cost

### R2-088

**Question:**
A scalar unstable plant is driven through a saturating actuator. The plant is

$\dot{x}(t) = 2x(t) + u(t)$,

and the actuator output is

$u = \mathrm{sat}_4\big(5(r - x)\big)$,

where $\mathrm{sat}_4(v) = v$ for $|v| \leq 4$, $\mathrm{sat}_4(v) = 4$ for $v > 4$, and $\mathrm{sat}_4(v) = -4$ for $v < -4$. The reference is constant, $r = 1$.

An equilibrium is a constant $x^*$ with $\dot{x} = 0$. An equilibrium is locally asymptotically stable if every solution starting close enough to $x^*$ converges to $x^*$. Otherwise it is unstable.

Find **all** equilibria of this closed-loop system and classify each one as locally asymptotically stable or unstable. Give the equilibria as exact rational numbers, written as a set of pairs (equilibrium, stability).

**Correct Answer:**
The closed-loop dynamics are $\dot{x} = f(x) = 2x + \mathrm{sat}_4(5(1-x))$. There are three operating regions to check.

**Linear region.** The actuator is unsaturated when $|5(1-x)| \leq 4$, which means $0.2 \leq x \leq 1.8$. Here $f(x) = 2x + 5 - 5x = 5 - 3x$. Setting $f = 0$ gives $x^* = 5/3 \approx 1.667$. This lies inside $[0.2, 1.8]$, so it is a valid equilibrium. The slope is $f'(x) = -3 < 0$ (closed-loop pole at $-3$), so it is locally asymptotically stable.

**Upper saturation.** Here $u = 4$, which happens when $5(1-x) > 4$, that is, $x < 0.2$. Then $f(x) = 2x + 4 = 0$ gives $x^* = -2$. Since $-2 < 0.2$, it is valid. Near this point the input is constant, so $f'(x) = 2 > 0$ (open-loop pole at $+2$), and it is unstable.

**Lower saturation.** Here $u = -4$, which happens when $x > 1.8$. Then $f(x) = 2x - 4 = 0$ gives $x^* = 2$. Since $2 > 1.8$, it is valid. The slope is $f'(x) = 2 > 0$, so it is unstable.

Neither saturated equilibrium sits on a region boundary, so the linearizations are valid. One consequence: the stable equilibrium's region of attraction is only the interval $(-2, 2)$.

Final result:
$\{(-2,\ \text{unstable}),\ (5/3,\ \text{locally asymptotically stable}),\ (2,\ \text{unstable})\}$

**Topic:**
Equilibria with saturation and unstable plant

### R2-089

**Question:**
A stable plant has nominal transfer function $P_0(s) = \dfrac{1}{(s+1)^2}$. It is controlled by a static controller $C(s) = -3$.

**Feedback convention: the loop uses POSITIVE feedback.** The control law is $u = C(s)\,(r + y)$. So the measured output is added to the reference, not subtracted from it.

The true plant has multiplicative uncertainty:

$$
P(s) = P_0(s)\,\big(1 + \Delta(s)\big).
$$

Here $\Delta(s)$ is any stable, proper, real-rational transfer function satisfying $|\Delta(i\omega)| < \delta$ for all $\omega \in \mathbb{R}$.

For this positive-feedback loop, define the complementary sensitivity as the closed-loop transfer function from $r$ to $y$ for the nominal plant:

$$
T(s) = \dfrac{P_0(s)C(s)}{1 - P_0(s)C(s)}.
$$

(a) Verify that the nominal closed loop is stable.

(b) Determine the largest value $\delta^\ast$ such that the closed loop is stable for every admissible $\Delta$ with $|\Delta(i\omega)| < \delta^\ast$ for all $\omega$.

Give $\delta^\ast$ as an exact closed-form expression. Also give it as a decimal to 4 significant figures.

**Correct Answer:**
**Nominal loop.** The loop product is

$$
P_0C = -\dfrac{3}{(s+1)^2}.
$$

With positive feedback the closed-loop characteristic equation is $1 - P_0 C = 0$:

$$
1 + \frac{3}{(s+1)^2} = 0 \;\Rightarrow\; (s+1)^2 + 3 = s^2 + 2s + 4 = 0.
$$

The roots are $s = -1 \pm i\sqrt{3}$. Both lie in the open left half-plane, so the nominal loop is stable.

(Note: if the negative-feedback formula were wrongly used, the characteristic polynomial would be $(s+1)^2 - 3$. That has a root at $s = -1 + \sqrt3 > 0$, so it would wrongly report nominal instability. The stated sign convention is what decides the answer.)

The complementary sensitivity is

$$
T(s) = \frac{P_0C}{1 - P_0C} = \frac{-3}{s^2 + 2s + 4}.
$$

**Robust stability condition.** With $P = P_0(1+\Delta)$, the return difference factors as

$$
1 - PC = (1 - P_0C)\,\big(1 - T\Delta\big).
$$

Both $P_0$ and $\Delta$ are stable, so the number of open-loop unstable poles is unchanged. By the small-gain (Nyquist) argument, the closed loop stays stable for all admissible $\Delta$ if and only if

$$
|T(i\omega)|\,|\Delta(i\omega)| < 1 \quad \text{for all } \omega.
$$

Therefore

$$
\delta^\ast = \frac{1}{\sup_\omega |T(i\omega)|}.
$$

This bound is tight: a stable $\Delta$ with $\|\Delta\|_\infty = 1/\|T\|_\infty$ can be built that puts a closed-loop pole on the imaginary axis.

**Peak of $|T|$.** We have

$$
|T(i\omega)|^2 = \frac{9}{(4-\omega^2)^2 + 4\omega^2}.
$$

Let $x = \omega^2$. Then

$$
f(x) = (4-x)^2 + 4x = x^2 - 4x + 16.
$$

Setting $f'(x) = 2x - 4 = 0$ gives $x = 2$, i.e. $\omega = \sqrt2$. At that point $f = 12$.

So the peak is

$$
\|T\|_\infty = \frac{3}{\sqrt{12}} = \frac{\sqrt3}{2} \approx 0.8660.
$$

Final result:

$$
\delta^\ast = \frac{2}{\sqrt3} = \frac{2\sqrt3}{3} \approx 1.155.
$$

**Topic:**
Robust stability, multiplicative uncertainty, positive feedback

### R2-090

**Question:**
Consider the scalar discrete-time system

$x[k+1] = 2\,x[k] + w[k], \qquad y[k] = x[k] + v[k],$

where $w[k]$ and $v[k]$ are zero-mean, mutually independent, white Gaussian sequences, independent of $x[0]$, with variances $E\{w[k]^2\} = Q = 1$ and $E\{v[k]^2\} = R = 1$.

A Kalman filter runs in this form:

- Measurement update: $\hat{x}[k|k] = \hat{x}[k|k-1] + K[k]\left(y[k] - \hat{x}[k|k-1]\right)$
- Time update: $\hat{x}[k+1|k] = 2\,\hat{x}[k|k]$

Define the a priori error variance $P[k] = E\{(x[k]-\hat{x}[k|k-1])^2\}$ and the a posteriori error variance $M[k] = E\{(x[k]-\hat{x}[k|k])^2\}$. $K[k]$ is the gain that minimizes $M[k]$.

As $k \to \infty$, the quantities $P[k]$, $K[k]$ and $M[k]$ converge to steady-state values $P_\infty$, $K_\infty$ and $M_\infty$, starting from any $P[0] \geq 0$.

Find $P_\infty$, $K_\infty$ and $M_\infty$. Give each as an exact simplified expression involving square roots, with no square roots in any denominator.

**Correct Answer:**
**Recursions.** With $a=2$, $c=1$, $Q=1$, $R=1$:

- $K[k] = \dfrac{P[k]c}{c^2P[k]+R} = \dfrac{P[k]}{P[k]+1}$
- $M[k] = (1-K[k]c)P[k] = \dfrac{P[k]}{P[k]+1}$
- $P[k+1] = a^2 M[k] + Q = \dfrac{4P[k]}{P[k]+1} + 1$

**Fixed point.** Set $P[k+1] = P[k] = P$:

$P = \dfrac{4P}{P+1} + 1 \;\Rightarrow\; P(P+1) = 4P + P + 1 \;\Rightarrow\; P^2 - 4P - 1 = 0.$

The roots are $P = 2 \pm \sqrt{5}$. A variance must be nonnegative, so $P_\infty = 2+\sqrt{5} \approx 4.236$. The other root, $2-\sqrt5$, is negative.

**Gain.**

$K_\infty = \dfrac{2+\sqrt5}{3+\sqrt5} = \dfrac{(2+\sqrt5)(3-\sqrt5)}{9-5} = \dfrac{6 - 2\sqrt5 + 3\sqrt5 - 5}{4} = \dfrac{1+\sqrt5}{4} \approx 0.8090.$

**A posteriori variance.**

$M_\infty = (1-K_\infty)P_\infty = \dfrac{P_\infty}{P_\infty+1} = \dfrac{1+\sqrt5}{4}$, which here equals $K_\infty R$ since $R=1$.

As a consistency check, $4M_\infty + 1 = (1+\sqrt5)+1 = 2+\sqrt5 = P_\infty$.

Final result:

- $P_\infty = 2+\sqrt{5} \approx 4.236$
- $K_\infty = \dfrac{1+\sqrt{5}}{4} \approx 0.8090$
- $M_\infty = \dfrac{1+\sqrt{5}}{4} \approx 0.8090$

**Topic:**
Steady-state scalar Kalman filter

### R2-092

**Question:**
Consider the stable, strictly proper transfer function

$$
G(s) = \frac{1}{(s+1)^2}.
$$

Use these definitions exactly as stated:

1. The $H_2$ norm is $\|G\|_2 = \left( \dfrac{1}{2\pi} \displaystyle\int_{-\infty}^{\infty} |G(j\omega)|^2 \, d\omega \right)^{1/2}$.
2. The one-sided, unnormalized frequency-domain energy is $J = \displaystyle\int_{0}^{\infty} |G(j\omega)|^2 \, d\omega$. It has no factor $1/(2\pi)$ and no square root, and the integral runs over $\omega \geq 0$ only.
3. The $H_\infty$ norm is $\|G\|_\infty = \sup_{\omega \in \mathbb{R}} |G(j\omega)|$. This is the peak magnitude, not the peak of $|G(j\omega)|^2$ and not the peak of the impulse response.

Find the ordered triple $\left( \|G\|_2,\; J,\; \|G\|_\infty \right)$. Give each entry as an exact closed-form expression.

**Correct Answer:**
**$H_2$ norm (time domain, via Parseval).**

The impulse response is $g(t) = \mathcal{L}^{-1}\{1/(s+1)^2\} = t e^{-t}$ for $t \geq 0$. By Parseval,

$$
\|G\|_2^2 = \int_0^\infty g(t)^2\,dt = \int_0^\infty t^2 e^{-2t}\,dt = \frac{2!}{2^3} = \frac{1}{4}.
$$

So $\|G\|_2 = \tfrac{1}{2}$.

**One-sided energy $J$.**

From the definition of $\|G\|_2$,

$$
\int_{-\infty}^{\infty} |G(j\omega)|^2\,d\omega = 2\pi \|G\|_2^2 = \frac{\pi}{2}.
$$

Since $|G(j\omega)|^2 = 1/(1+\omega^2)^2$ is even in $\omega$,

$$
J = \frac{1}{2} \cdot \frac{\pi}{2} = \frac{\pi}{4}.
$$

As a direct check: $\int_0^\infty \frac{d\omega}{(1+\omega^2)^2} = \int_0^{\pi/2} \cos^2\theta\, d\theta = \pi/4$, using $\omega = \tan\theta$.

**$H_\infty$ norm.**

$|G(j\omega)| = 1/(1+\omega^2)$ decreases monotonically in $|\omega|$, so its supremum is at $\omega = 0$:

$$
\|G\|_\infty = 1.
$$

This is not the impulse-response peak $g(1) = 1/e$.

Final result:

$$
\left( \|G\|_2,\; J,\; \|G\|_\infty \right) = \left( \tfrac{1}{2},\; \tfrac{\pi}{4},\; 1 \right).
$$

**Topic:**
H2 and H-infinity norms, exact

### R2-093

**Question:**
Consider the stable linear time-invariant system with transfer function

$$
G(s) = \frac{2s + 3}{4s + 1},
$$

with time in seconds. The input is a unit step, $u(t) = 1$ for $t \geq 0$ and $u(t) = 0$ for $t < 0$. The system is at rest for $t < 0$. Let $y(t)$ denote the step response for $t > 0$, and let $y_\infty = \lim_{t\to\infty} y(t)$.

For $p \in (0,1)$, define

$$
t_p = \inf\{\, t > 0 : y(t) \geq p\, y_\infty \,\}.
$$

The **10–90 % rise time** is defined as $T_r = t_{0.9} - t_{0.1}$. Use exactly this definition. Do not use any approximate rise-time formula or the rise-time formula for a pure first-order lag $1/(\tau s+1)$.

Find $T_r$. Give it as an exact closed-form expression and also as a decimal to 4 significant figures.

**Correct Answer:**
**Final value.** The system is stable, so $y_\infty = G(0) = 3$.

**Step response.** Use partial fractions:

$$
\frac{G(s)}{s} = \frac{2s+3}{s(4s+1)} = \frac{3}{s} - \frac{10}{4s+1}.
$$

Check: $3(4s+1) - 10s = 2s + 3$. ✓

Taking the inverse transform, for $t > 0$:

$$
y(t) = 3 - \tfrac{10}{4}e^{-t/4} = 3 - \tfrac{5}{2}e^{-t/4}.
$$

Normalising by the final value gives $y(t)/y_\infty = 1 - \tfrac{5}{6}e^{-t/4}$.

**Initial jump.** The response jumps immediately: $y(0^+) = \lim_{s\to\infty} G(s) = 1/2$. As a fraction of the final value this is $(1/2)/3 = 1/6 \approx 0.167$. That is already above $0.1$.

**Finding $t_{0.1}$.** For every $t > 0$, $y(t)/y_\infty > 1/6 > 0.1$. So the set $\{t>0 : y(t) \geq 0.3\}$ is all of $(0,\infty)$, and its infimum is $t_{0.1} = 0$.

**Finding $t_{0.9}$.** The response is monotonically increasing, so solve

$$
1 - \tfrac{5}{6}e^{-t/4} = 0.9 \;\Rightarrow\; e^{-t/4} = \tfrac{0.1 \cdot 6}{5} = \tfrac{3}{25} \;\Rightarrow\; t_{0.9} = 4\ln\tfrac{25}{3}.
$$

**Rise time.**

$$
T_r = t_{0.9} - t_{0.1} = 4\ln\frac{25}{3} - 0 = 4\ln\frac{25}{3} \approx 8.481\ \text{s}.
$$

Two values to avoid:
- The pure first-order-lag value $\tau\ln 9 = 4\ln 9 \approx 8.789$ s is wrong here. The zero causes the jump at $t=0^+$, and that jump skips the 10 % crossing.
- If the jump were below 10 %, the result would have reduced to $\tau\ln 9$. Here it does not.

**Final result:** $T_r = 4\ln(25/3)\ \text{s} \approx 8.481\ \text{s}$.

**Topic:**
Exact rise time, lag with zero

### R2-094

**Question:**
Consider the open-loop transfer function, where $a$ is a real parameter:

$$
G(s) = \frac{s^2 + (a^2 - 4a + 3)\,s + (a^2 + 3a + 2)}{(s+1)(s+4)(s+6)}.
$$

The zeros of $G$ are the roots of the numerator polynomial (with multiplicity), whether or not they coincide with a pole. A zero lies in the right half plane (RHP) if its real part is strictly positive, $\operatorname{Re}(s) > 0$. Zeros on the imaginary axis, including $s = 0$, are **not** in the RHP.

Find the complete set of real values $a$ for which $G(s)$ has at least one zero in the RHP. Give the answer as an exact set, written as a union of intervals with explicit open or closed endpoints.

**Correct Answer:**
Write the numerator as $N(s) = s^2 + b\,s + c$, where $b = a^2 - 4a + 3 = (a-1)(a-3)$ and $c = a^2 + 3a + 2 = (a+1)(a+2)$. The leading coefficient is 1 for every $a$, so $N$ always has exactly two zeros.

**When are both zeros in the closed left half plane?** For a real monic quadratic, both roots satisfy $\operatorname{Re}(s) \leq 0$ if and only if $b \geq 0$ and $c \geq 0$.

- If $b \geq 0$ and $c \geq 0$:
  - For complex roots, $\operatorname{Re} = -b/2 \leq 0$.
  - For real roots, the product is $c \geq 0$ and the sum is $-b \leq 0$, so neither root is positive.
- If $c < 0$: the roots are real with negative product, so one root is positive.
- If $b < 0$ and $c \geq 0$: the roots sum to $-b > 0$, so at least one root has positive real part. This covers both the complex case, where $\operatorname{Re} = -b/2 > 0$, and the real case.

So $G$ has an RHP zero if and only if $b < 0$ or $c < 0$.

**Condition $b < 0$:** $(a-1)(a-3) < 0$ gives $1 < a < 3$.

**Condition $c < 0$:** $(a+1)(a+2) < 0$ gives $-2 < a < -1$.

Endpoints, all excluded:
- $a = 1$: $N = s^2 + 6$, zeros $\pm j\sqrt{6}$, on the imaginary axis.
- $a = 3$: $N = s^2 + 20$, zeros $\pm j\sqrt{20}$, on the imaginary axis.
- $a = -1$: $N = s^2 + 8s$, zeros $0$ and $-8$.
- $a = -2$: $N = s^2 + 15s$, zeros $0$ and $-15$.

None of these zeros has strictly positive real part.

The poles at $-1, -4, -6$ do not affect the answer. By the stated definition, zeros are the numerator roots even if they coincide with a pole, and any such coincidence is in the LHP anyway.

A quick answer that checks only the damping coefficient finds just $(1,3)$. That answer misses $(-2,-1)$, where the constant term is negative and a real positive zero appears.

**Final result:** $a \in (-2,\,-1) \cup (1,\,3)$.

**Topic:**
Parameter range for RHP zeros

### R2-097

**Question:**
Consider the single-input, single-output linear time-invariant system

$\dot{x} = A x + B u, \qquad y = C x$

with state $x = (x_1, x_2, x_3)^T$, real parameter $k$, and

$A = \begin{pmatrix} 0 & 1 & 0 \\ k-6 & -k & 0 \\ 1 & 0 & k-4 \end{pmatrix}, \qquad B = \begin{pmatrix} 0 \\ 1 \\ 1 \end{pmatrix}, \qquad C = \begin{pmatrix} 1 & 0 & 0 \end{pmatrix}, \qquad D = 0.$

There is no feedback; $u$ is an external input.

**Definition (used in this question).** The system is called *BIBO stable* if there is a finite constant $M$ with the following property. For every input satisfying $|u(t)| \leq 1$ for all $t \geq 0$, the output of the system started from the zero initial state $x(0) = 0$ satisfies $|y(t)| \leq M$ for all $t \geq 0$.

This property concerns only the input–output map from zero initial state. It is **not** the same as asymptotic stability of the equilibrium $x = 0$, which requires every eigenvalue of $A$ to have negative real part.

Determine the set of all real values of $k$ for which the system is BIBO stable in the sense defined above. Give your answer as an exact set or interval of $k$, and state explicitly whether each endpoint is included.

**Correct Answer:**
**Characteristic polynomial.** The matrix $A$ is block lower-triangular. The $(x_1, x_2)$ block does not depend on $x_3$. Therefore

$\det(sI - A) = (s^2 + k s + 6 - k)\,\big(s - (k-4)\big).$

The eigenvalues of $A$ are the two roots of $s^2 + ks + 6 - k$ together with $s = k - 4$.

**Transfer function.** Solve $(sI - A)X = B$ for $X_1$, since $G(s) = C(sI-A)^{-1}B = X_1$.

- Row 1 gives $sX_1 - X_2 = 0$, so $X_2 = sX_1$.
- Row 2 gives $-(k-6)X_1 + (s+k)X_2 = 1$. Substituting $X_2 = sX_1$ yields $(s^2 + ks + 6 - k)X_1 = 1$.

Hence

$G(s) = \dfrac{1}{s^2 + k s + 6 - k}.$

The mode $s = k-4$ (state $x_3$) does not appear. The state $x_3$ is driven by $x_1$ and $u$, but it never influences $x_1$, $x_2$ or $y$. It is therefore unobservable and cancels out of $G(s)$.

The numerator is the constant $1$. So no further cancellation can occur for any $k$, and the poles of $G$ are exactly the roots of $s^2 + ks + 6 - k$.

**BIBO condition.** A rational, strictly proper $G(s)$ is BIBO stable if and only if all of its poles have strictly negative real part. Under that condition the impulse response is absolutely integrable, and $M = \int_0^\infty |h(t)|\,dt$ works. For a monic second-order polynomial, this holds if and only if both coefficients are positive:

$k > 0 \quad\text{and}\quad 6 - k > 0.$

**Endpoints.**
- At $k = 0$, the poles are $\pm j\sqrt{6}$. The input $u = \sin(\sqrt{6}\,t)$ produces an output that grows without bound (resonance), so the system is not BIBO stable.
- At $k = 6$, there is a pole at $s = 0$. A unit step input gives a ramp-like output, so the system is not BIBO stable.

Both endpoints are therefore excluded.

**Contrast with asymptotic stability (the trap).** Asymptotic stability would additionally require the unobservable eigenvalue to satisfy $k - 4 < 0$. That gives the smaller set $0 < k < 4$. For $4 \leq k < 6$ the system is BIBO stable but not asymptotically stable: the unobservable mode $x_3$ does not decay.

**Final result:** the system is BIBO stable exactly for $\{k \in \mathbb{R} : 0 < k < 6\}$, that is, the open interval $(0, 6)$. Both endpoints are excluded.

**Topic:**
BIBO vs asymptotic stability, unobservable mode

### R2-098

**Question:**
Consider the single-input, single-output linear time-invariant system

$\dot{x} = A x + B u, \qquad y = C x,$

with $x \in \mathbb{R}^2$ and

$A = \begin{bmatrix} -1 & 2 \\ 1 & -1 \end{bmatrix}, \qquad B = \begin{bmatrix} 1 \\ 0 \end{bmatrix}, \qquad C = \begin{bmatrix} -1 & 3 \end{bmatrix}.$

The loop is closed with static output feedback $u = -k\,y$, where $k$ is a real gain of either sign. The closed-loop system is then $\dot{x} = (A - kBC)\,x$.

Use these definitions for the closed-loop system:
- It is **asymptotically stable** if every solution satisfies $x(t) \to 0$ as $t \to \infty$.
- It is **stable** (in the sense of Lyapunov) if every solution remains bounded for all $t \geq 0$.

Determine exactly:

(a) the set $S_{\text{as}}$ of all real $k$ for which the closed loop is asymptotically stable, and

(b) the set $S_{\text{L}}$ of all real $k$ for which the closed loop is stable in the sense of Lyapunov.

Give each answer as an interval, or a union of intervals, with exact rational endpoints. State explicitly whether each endpoint is included. Justify the decision at each endpoint.

**Correct Answer:**
**Closed-loop matrix.** We have $BC = \begin{bmatrix} -1 & 3 \\ 0 & 0 \end{bmatrix}$, so

$A_{cl}(k) = A - kBC = \begin{bmatrix} -1 + k & 2 - 3k \\ 1 & -1 \end{bmatrix}.$

**Trace and determinant.**

- $\operatorname{tr} A_{cl} = (-1 + k) + (-1) = k - 2$.
- $\det A_{cl} = (-1 + k)(-1) - (2 - 3k)(1) = 2k - 1$.

The characteristic polynomial is therefore

$p(s) = s^2 - \operatorname{tr}(A_{cl})\, s + \det(A_{cl}) = s^2 + (2 - k)\,s + (2k - 1).$

**(a) Asymptotic stability.** A second-order polynomial with real coefficients has both roots in the open left half-plane if and only if both coefficients are strictly positive.

- The $s$ coefficient requires $2 - k > 0$, so $k < 2$.
- The constant term requires $2k - 1 > 0$, so $k > 1/2$.

The endpoints are excluded:

- At $k = 1/2$: $p(s) = s^2 + \tfrac{3}{2}s = s\,(s + \tfrac{3}{2})$. There is an eigenvalue at $0$, so solutions along its eigenvector stay constant and do not decay.
- At $k = 2$: $p(s) = s^2 + 3$, with eigenvalues $\pm j\sqrt{3}$. Solutions oscillate without decay.

Outside the interval, either $\det A_{cl} < 0$ (a positive real eigenvalue) or $\operatorname{tr} A_{cl} > 0$ (an eigenvalue with positive real part). In both cases solutions grow.

Hence $S_{\text{as}} = (1/2,\, 2)$.

**(b) Lyapunov stability.** For an LTI system, solutions stay bounded if and only if two conditions hold:

1. No eigenvalue has positive real part.
2. Every eigenvalue on the imaginary axis is semisimple, meaning its algebraic and geometric multiplicities are equal (no Jordan block of size greater than 1).

The interior points satisfy these conditions, and points outside $[1/2, 2]$ have an eigenvalue with positive real part. Only the two endpoints need checking:

- At $k = 1/2$: the eigenvalues are $0$ and $-3/2$. They are distinct, so $A_{cl}$ is diagonalizable. The mode at $0$ is constant and the other mode decays, so every solution is bounded. The endpoint is included.
- At $k = 2$: the eigenvalues $\pm j\sqrt{3}$ are distinct and simple. Solutions are bounded sinusoids. The endpoint is included.

Hence $S_{\text{L}} = [1/2,\, 2]$.

Final result:

- (a) $S_{\text{as}} = (1/2,\, 2)$, open, with both endpoints excluded.
- (b) $S_{\text{L}} = [1/2,\, 2]$, closed, with both endpoints included.

**Topic:**
Output-feedback gain range and endpoint stability

### R2-099

**Question:**
A discrete-time system has the pulse transfer function

$$
H(z) = \frac{z + 0.81}{z^2 + 0.81}.
$$

It starts at rest ($y[k] = 0$ and $u[k] = 0$ for $k < 0$). A unit step $u[k] = 1$ for $k \geq 0$ is applied at its input.

(a) Find a closed-form expression for the step response $y[k]$, $k \geq 0$.

(b) Define the **settling index** $K$ as the smallest nonnegative integer such that

$$
|y[k] - 1| < 0.02 \quad \text{for all integers } k \geq K.
$$

The inequality must hold for every sample from $K$ onward. It is not enough for the response to enter the band once. $K$ is also not defined by when the decaying envelope of the error drops below $0.02$.

Give $K$ as an exact integer.

**Correct Answer:**
**(a) Step response.** With $U(z) = \frac{z}{z-1}$:

$$
\frac{Y(z)}{z} = \frac{z + 0.81}{(z-1)(z^2+0.81)} = \frac{A}{z-1} + \frac{Bz + C}{z^2 + 0.81}.
$$

- At $z = 1$: $A = \frac{1.81}{1.81} = 1$.
- Write $z + 0.81 = (z^2 + 0.81) + (Bz + C)(z - 1)$ and compare coefficients.
  - $z^2$: $0 = 1 + B$, so $B = -1$.
  - $z^1$: $1 = C - B$, so $C = 0$.
  - $z^0$: $0.81 = 0.81 - C$, which is consistent.

So

$$
Y(z) = \frac{z}{z-1} - \frac{z^2}{z^2 + 0.81}.
$$

The pair $r^k \cos(\pi k/2) \leftrightarrow \frac{z^2}{z^2 + r^2}$ holds because $z^2 - 2r\cos(\pi/2)\,z + r^2 = z^2 + r^2$. Using it with $r = 0.9$:

$$
y[k] = 1 - 0.9^k \cos\!\left(\frac{\pi k}{2}\right), \qquad k \geq 0.
$$

Check against the difference equation $y[k] = -0.81\,y[k-2] + u[k-1] + 0.81\,u[k-2]$:

| $k$ | from recursion | from formula |
|---|---|---|
| 0 | 0 | 0 |
| 1 | 1 | 1 |
| 2 | 1.81 | 1.81 |
| 3 | 1 | 1 |
| 4 | 0.3439 | $1 - 0.9^4 = 0.3439$ |

**(b) Settling index.** The error is $e[k] = 1 - y[k] = 0.9^k \cos(\pi k/2)$.

- For odd $k$, $e[k] = 0$.
- For even $k$, $|e[k]| = 0.9^k$.

So the condition can only fail at even $k$, and it fails exactly when $0.9^k \geq 0.02$, i.e.

$$
k \leq \frac{\ln 0.02}{\ln 0.9} \approx 37.13.
$$

The largest even $k$ that violates the band is $k = 36$, since $0.9^{36} \approx 0.02253 \geq 0.02$. The next even sample is fine: $0.9^{38} \approx 0.01824 < 0.02$. Sample $k = 37$ is odd, so its error is $0$. Every sample $k \geq 37$ therefore satisfies $|e[k]| < 0.02$, while $k = 36$ does not.

Two nearby quantities give wrong answers:

- The first entry into the band is $k = 1$, because $e[1] = 0$.
- The envelope $0.9^k$ first drops below $0.02$ at $k = 38$.

Neither is $K$.

**Final result:** $K = 37$.

**Topic:**
Discrete settling index from step response
