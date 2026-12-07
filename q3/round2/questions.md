## Question 3

### R2-001

**Question:**
A unity negative-feedback loop has loop transfer function

$$L(s) = \frac{K}{s\,(s^2 + 5s + 6)},$$

where the gain $K$ is a real number that may be positive, zero or negative. The closed-loop characteristic polynomial is therefore

$$p(s) = s^3 + 5s^2 + 6s + K.$$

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

**Final result:**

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

$$p(s) = s(s+1)(s+3) + K(s+a) = s^3 + 4s^2 + (K+3)s + Ka.$$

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

$$G(z) = \frac{z + 0.5}{z^2 - z + 0.5}.$$

It is controlled by a static gain $K \in \mathbb{R}$ (which may be positive or negative) in a unity negative-feedback loop: $u[k] = K\,(r[k] - y[k])$, where $Y(z) = G(z)U(z)$. The closed loop is called asymptotically stable if every closed-loop pole satisfies $|z| < 1$ strictly. A pole with $|z| = 1$ does not count as asymptotically stable.

(a) Write the closed-loop characteristic polynomial as a monic second-order polynomial in $z$ whose coefficients depend on $K$.

(b) Use the Jury/Schur conditions for a second-order polynomial to find the exact set of all real $K$ for which the closed loop is asymptotically stable. Give it as an interval with exact rational endpoints, and state explicitly whether each endpoint is included or excluded.

(c) For each endpoint of the set from (b), give the exact closed-loop pole locations. State whether the poles on the unit circle are real or a complex-conjugate pair.

**Correct Answer:**
**(a) Characteristic polynomial.** With negative feedback, the closed-loop poles are the roots of $1 + K G(z) = 0$:

$$z^2 - z + 0.5 + K(z + 0.5) = z^2 + (K-1)\,z + (0.5 + 0.5K).$$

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

$$y = P(s)\,\big(u + d\big), \qquad u = -C(s)\,\big(y + n\big),$$

where $y$ is the process output, $u$ is the controller output, and the reference is zero. The process and controller are

$$P(s) = \frac{s-2}{(s-1)(s+3)}, \qquad C(s) = \frac{6\,(s-1)}{(s-2)(s+5)}.$$

For signals $a$ and $b$, define $G_{ab}(s)$ as the closed-loop transfer function from input $b$ to output $a$, with the other external input set to zero. This gives the four transfer functions $G_{yd}$, $G_{yn}$, $G_{ud}$ and $G_{un}$. Note that $G_{ud}$ is the transfer function from the load disturbance to the **controller output** $u$, not from the noise.

A pole is a **closed right-half-plane (CRHP) pole** if its real part is $\geq 0$. The poles of a transfer function are taken after all common factors between its numerator and denominator have been cancelled.

The loop is **internally stable** if all four transfer functions $G_{yd}, G_{yn}, G_{ud}, G_{un}$ are stable.

(a) For each of $G_{yd}$, $G_{yn}$, $G_{ud}$ and $G_{un}$, give the set of its CRHP poles as exact numbers. Use $\emptyset$ if there are none.

(b) Is the loop internally stable? Answer yes or no.

**Correct Answer:**
**Express the four transfers using the Gang of Four.** Let $L = PC$, $S = 1/(1+L)$ and $T = L/(1+L)$.

Substitute $u = -C(y+n)$ into $y = P(u+d)$:

$$y = -PC\,y - PC\,n + P\,d,$$

so

$$y = PS\,d - T\,n.$$

Then

$$u = -C(y+n) = -CPS\,d - CS\,n = -T\,d - CS\,n.$$

This gives:
- $G_{yd} = PS$
- $G_{yn} = -T$
- $G_{ud} = -T$
- $G_{un} = -CS$

**Loop transfer function.** In $L = PC$, the factors $(s-1)$ and $(s-2)$ cancel:

$$L = \frac{6}{(s+3)(s+5)}.$$

Then

$$1 + L = \frac{s^2 + 8s + 21}{(s+3)(s+5)}.$$

The roots of $s^2 + 8s + 21$ are $-4 \pm j\sqrt5$, which are stable.

**Compute each transfer.**
- $S = \dfrac{(s+3)(s+5)}{s^2+8s+21}$ is stable.
- $T = \dfrac{6}{s^2+8s+21}$ is stable, so $G_{yn}$ and $G_{ud}$ are stable.
- $PS = \dfrac{(s-2)(s+5)}{(s-1)(s^2+8s+21)}$ has a pole at $s=1$. Nothing cancels it, since the zero is at $s=2$.
- $CS = \dfrac{6(s-1)(s+3)}{(s-2)(s^2+8s+21)}$ has a pole at $s=2$. Nothing cancels it, since the zero is at $s=1$.

**Interpretation.** The unstable plant pole at $1$ is cancelled by a controller zero. That mode is excited by $d$ and seen at $y$. The unstable controller pole at $2$ is cancelled by a plant zero. That mode is excited by $n$ and seen at $u$.

The full closed-loop characteristic polynomial is

$$(s-1)(s-2)(s^2+8s+21).$$

**Final result:**

(a)
- $G_{yd}$: $\{1\}$
- $G_{yn}$: $\emptyset$
- $G_{ud}$: $\emptyset$
- $G_{un}$: $\{2\}$

(b) No, the loop is not internally stable.

**Topic:**
Unstable cancellation and internal stability

### R2-006

**Question:**
Consider the characteristic polynomial

$$p(s) = s^6 + 2s^5 + 8s^4 + 6s^3 + 11s^2 - 8s - 20.$$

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

$$A(s) = 5s^4 + 15s^2 - 20 = 5(s^4 + 3s^2 - 4).$$

Its derivative is $A'(s) = 20s^3 + 30s$. The $s^3$ row is replaced by $20,\ 30$.

**Remaining rows**

- $s^2$: $(20\cdot 15 - 5\cdot 30)/20 = 15/2$ and $(20\cdot(-20) - 5\cdot 0)/20 = -20$
- $s^1$: $\big((15/2)\cdot 30 - 20\cdot(-20)\big)/(15/2) = 625/(15/2) = 250/3$
- $s^0$: $-20$

**(a)** The first column is $1,\ 2,\ 5,\ 20,\ 15/2,\ 250/3,\ -20$.

There is exactly one sign change, from $250/3$ to $-20$.

**(b)** Factor the auxiliary polynomial:

$$s^4 + 3s^2 - 4 = (s^2 + 4)(s^2 - 1).$$

Its roots are $\pm 2j$ and $\pm 1$. They are roots of $p(s)$ as well, because $A$ divides $p$. Only $\pm 2j$ lie on the imaginary axis.

The set of imaginary-axis roots is $\{2j, -2j\}$.

**(c)** Divide $p$ by the auxiliary factor:

$$p(s) = (s^4 + 3s^2 - 4)(s^2 + 2s + 5).$$

The quadratic factor has roots $-1 \pm 2j$, both in the LHP.

The auxiliary factor contributes $+1$ (RHP), $-1$ (LHP), and $\pm 2j$ (imaginary axis).

This agrees with the Routh array in two ways:
- The single sign change in the first column gives one RHP root.
- The symmetric roots of $A(s)$ are one RHP, one LHP and two imaginary-axis roots.

**Final result:**
- Imaginary-axis roots: $\{2j, -2j\}$
- Counts (RHP, imaginary axis, LHP) = **(1, 2, 3)**
- First column: $1, 2, 5, 20, 15/2, 250/3, -20$

**Topic:**
Routh array with zero row

### R2-007

**Question:**
Consider the scalar linear delay-differential equation

$$\dot{x}(t) = -a\,x(t-\tau), \qquad a = 2,$$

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
$$\tau^\star = \frac{\pi}{2a} = \frac{\pi}{4}.$$

**Crossing direction.** Differentiate implicitly. Using $a e^{-s\tau} = -s$,
$$\frac{ds}{d\tau} = \frac{-a s e^{-s\tau}}{-(1 - a\tau e^{-s\tau})}\;\Rightarrow\; \frac{ds}{d\tau} = \frac{-s^2}{1+\tau s}.$$
At $s=j\omega$ this is $\dfrac{\omega^2}{1+j\omega\tau}$, whose real part is $\dfrac{\omega^2}{1+\omega^2\tau^2}>0$. So roots cross from left to right, at this and every later crossing.

Consequences:
- For $0\leq\tau<\pi/4$, all roots lie in the open left half-plane.
- For $\tau>\pi/4$, a pair of roots lies in the right half-plane, so the equation is unstable.

**Boundary $\tau=\pi/4$.**
- The roots $s=\pm 2j$ are simple, because $1+\tau s \neq 0$. All other roots have $\operatorname{Re}s<0$, so every solution stays bounded.
- However, $x(t)=\sin 2t$ is a solution:
$$-2\sin\!\big(2(t-\tfrac{\pi}{4})\big) = -2\sin(2t-\tfrac{\pi}{2}) = 2\cos 2t = \dot{x}(t).$$
- This solution does not tend to zero. Hence the equation is stable but not asymptotically stable.

**Final result.**
(a) The equation is asymptotically stable exactly for $\tau \in [0, \pi/4)$. $\tau=0$ is included and $\tau=\pi/4\approx 0.7854$ is excluded.
(b) At $\tau^\star=\pi/4$ the equation is stable but not asymptotically stable. It has a persistent oscillation at $\omega = 2$ rad/s, for example $x(t)=\sin 2t$.

**Topic:**
Delay range for scalar delay equation stability

### R2-008

**Question:**
A loop transfer function is given by

$$L(s) = K\,\frac{N(s)}{D(s)} = K\,\frac{2 - s}{(s+1)(s+2)(s+3)},$$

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
$$D(s) = (s+1)(s+2)(s+3) = s^3 + 6s^2 + 11s + 6.$$

The numerator term is $-K N(s) = -K(2 - s) = Ks - 2K$. Therefore
$$p(s) = s^3 + 6s^2 + (11 + K)s + (6 - 2K).$$

**Routh–Hurwitz for a cubic.** For $s^3 + a_2 s^2 + a_1 s + a_0$, all roots lie in the open left half-plane if and only if
$$a_2 > 0, \quad a_1 > 0, \quad a_0 > 0, \quad a_2 a_1 > a_0.$$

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

**Final result:**
$$-\tfrac{15}{2} < K < 3, \quad \text{i.e. } K \in (-7.5,\ 3), \text{ both endpoints excluded.}$$

**Topic:**
Positive-feedback gain range for stability

### R2-009

**Question:**
A design parameter $k \in \mathbb{R}$ enters the closed-loop characteristic polynomial of a feedback system as

$$p(s) = s^4 + 2s^3 + 10s^2 + k\,s + (k^2 - 6k + 8).$$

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

$$\left\{k : p \text{ Hurwitz}\right\} = \left(\tfrac{4}{5},\, 2\right) \cup \left(4,\, 8\right),$$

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

$$L(s) = K\,G(s), \qquad G(s) = \frac{1}{s(s+1)(s+2)(s+3)},$$

where the gain satisfies $K > 0$. The closed-loop poles are the roots of $1 + K G(s) = 0$, which is equivalent to $s(s+1)(s+2)(s+3) + K = 0$. The positive-gain root locus is the set of these roots as $K$ ranges over $(0, \infty)$.

A breakaway point is a real point where two or more locus branches meet on the real axis and leave it. A break-in point is a real point where two or more branches arrive at the real axis. At either kind of point, the closed-loop characteristic polynomial has a repeated real root for some $K > 0$.

Find all real points $s = \sigma$ at which the positive-gain root locus has a breakaway or break-in point. For each point, give the gain $K > 0$ at which it occurs. Do not include any real stationary point that would require $K \leq 0$.

Give each point $\sigma$ as an exact closed-form expression and each corresponding gain $K$ as an exact number. State whether each point is a breakaway or a break-in.

**Correct Answer:**
**Step 1: Gain along the real axis.** On the real axis, the closed-loop condition gives

$$K(\sigma) = -D(\sigma), \qquad D(s) = s(s+1)(s+2)(s+3) = s^4 + 6s^3 + 11s^2 + 6s.$$

**Step 2: Candidate points.** Breakaway and break-in candidates satisfy $dK/d\sigma = 0$, which is the same as $D'(\sigma) = 0$:

$$D'(s) = 4s^3 + 18s^2 + 22s + 6 = 2(2s+3)(s^2+3s+1).$$

The candidates are therefore

$$\sigma = -\tfrac{3}{2}, \qquad \sigma = \frac{-3 \pm \sqrt{5}}{2} \approx -0.382,\ -2.618.$$

**Step 3: Which segments belong to the positive-gain locus.** A real point is on the positive-gain locus when an odd number of real poles and zeros lie to its right. With poles at $0, -1, -2, -3$, the locus segments are $[-1, 0]$ and $[-3, -2]$.

**Step 4: Check each candidate.**

- **$\sigma = -3/2$.** This point is not on either locus segment. Directly, $D(-3/2) = (-1.5)(-0.5)(0.5)(1.5) = 0.5625$, so $K = -9/16 < 0$. It is excluded.
- **$\sigma = (-3 \pm \sqrt{5})/2$.** At these roots, $s^2 + 3s + 1 = 0$. This gives $s(s+3) = s^2 + 3s = -1$ and $(s+1)(s+2) = s^2 + 3s + 2 = 1$. Hence $D = -1$ and $K = 1 > 0$.

**Step 5: Confirm the double roots.** At $K = 1$,

$$D(s) + 1 = s^4 + 6s^3 + 11s^2 + 6s + 1 = (s^2+3s+1)^2,$$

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

$$1 + K\,G(s) = 0, \qquad G(s) = \frac{(2-s)(s+4)}{s\,(s+1)\,(s+6)},$$

where $K$ is a real gain. Note that the factor $(2-s)$ appears in the numerator exactly as written. It is **not** $(s-2)$.

The **complementary root locus** is the set of points in the complex plane that are roots of $1+K\,G(s)=0$ for some real $K<0$. Close this set by adding the open-loop poles and finite zeros of $G$, which are its limit points as $K\to 0^-$ and $K\to-\infty$.

Determine the portion of this closed complementary root locus that lies on the real axis. Give your answer as an exact union of closed intervals of $\mathbb{R}$, with $\pm\infty$ as needed.

**Correct Answer:**
**Rewrite in standard form.** Since $(2-s) = -(s-2)$,

$$K\,G(s) = (-K)\,\hat G(s), \qquad \hat G(s) = \frac{(s-2)(s+4)}{s(s+1)(s+6)}.$$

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

**Final result:**
$$(-\infty,\,-6]\;\cup\;[-4,\,-1]\;\cup\;[0,\,2].$$

**Topic:**
Complementary root locus real-axis segments

### R2-013

**Question:**
A unity-feedback loop has the plant

$$G(s) = \frac{3 - s}{(s+1)(s+2)(s+4)}$$

and a static gain controller $C(s) = K$, where $K$ is a real constant that may be positive, zero, or negative. The feedback is negative, so the closed-loop poles are the roots of $1 + K\,G(s) = 0$.

Define the closed loop as **asymptotically stable** if every closed-loop pole has strictly negative real part. A pole on the imaginary axis, including one at $s = 0$, does **not** count as asymptotically stable.

(a) As $K$ varies over all real values, the root locus crosses the imaginary axis at a nonzero frequency for exactly one gain. Find this gain $K_c$ and the crossing frequency $\omega_c > 0$ in rad/s. Give exact values.

(b) Find the gain $K_0$ at which a closed-loop pole lies at $s = 0$. Give an exact value.

(c) Find the set of all real $K$ for which the closed loop is asymptotically stable.
- Write it as an interval with exact rational endpoints.
- State explicitly whether each endpoint is included or excluded, and justify each decision.

**Correct Answer:**
**Characteristic polynomial.** Multiply $1 + K G(s) = 0$ through by the denominator:

$$(s+1)(s+2)(s+4) + K(3 - s) = 0.$$

Since $(s+1)(s+2)(s+4) = s^3 + 7s^2 + 14s + 8$, this becomes

$$p(s) = s^3 + 7s^2 + (14 - K)s + (8 + 3K).$$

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

$$7s^2 + (8 + 27) = 7(s^2 + 5),$$

so the crossing points are $s = \pm j\sqrt{5}$.

Check: $p(s) = s^3 + 7s^2 + 5s + 35 = (s+7)(s^2+5)$ at $K = 9$.

To confirm this is the only such crossing, substitute $s = j\omega$:
- Real part: $-7\omega^2 + 8 + 3K = 0$.
- Imaginary part: $\omega(14 - K - \omega^2) = 0$.

For $\omega \neq 0$, the second equation gives $\omega^2 = 14 - K$. Substituting into the first gives $-98 + 7K + 8 + 3K = 0$, so $K = 9$ uniquely.

Result: $K_c = 9$, $\omega_c = \sqrt{5}$ rad/s.

**(b) Pole at the origin.** $p(0) = 8 + 3K = 0$, so $K_0 = -8/3$. At this gain,

$$p(s) = s(s^2 + 7s + 50/3),$$

so exactly one pole sits at $s = 0$ and the other two are in the left half-plane.

**(c) Endpoints.**
- At $K = -8/3$, a pole is at $s = 0$, whose real part is not strictly negative. This endpoint is **excluded**.
- At $K = 9$, poles are at $\pm j\sqrt{5}$. The loop is marginally stable, not asymptotically stable. This endpoint is **excluded**.
- $K = 0$ is an interior point. The closed-loop poles there are the open-loop poles $-1, -2, -4$, so it is stable, but it is not a boundary.
- For $K < -8/3$, the constant coefficient is negative, so the loop is unstable.
- For $K > 9$, the $s^1$ entry is negative, so the loop is unstable.

**Final result:**
- $K_c = 9$ and $\omega_c = \sqrt{5}$ rad/s.
- $K_0 = -8/3$.
- The closed loop is asymptotically stable exactly for $K \in (-8/3,\ 9)$, the open interval, with both endpoints excluded.

**Topic:**
Root locus axis crossings and stable gain interval

### R2-014

**Question:**
A unity negative-feedback loop has the controller and plant

$$C(s) = \frac{K(s+2)}{s(s+5)}, \qquad P(s) = \frac{1}{(s+2)(s+3)},$$

with real gain $K \geq 0$. The reference $r$ enters as $e = r - y$, the controller output $u$ drives the plant, and $y$ is the plant output. The factor $(s+2)$ cancels exactly in the loop transfer function $L(s) = C(s)P(s)$.

**Definition.** In this question, the *closed-loop poles* are the eigenvalues of the interconnected system. You build it from a minimal state-space realization of $C(s)$ (order 2) and a minimal state-space realization of $P(s)$ (order 2), each taken separately, so the interconnection has order 4. Equivalently, they are the roots of $d_c(s)d_p(s) + n_c(s)n_p(s)$, where $C = n_c/d_c$ and $P = n_p/d_p$ are written exactly as given and nothing is cancelled. These are **not** only the poles of the reduced (minimal) closed-loop transfer function $T(s) = L/(1+L)$, and they are **not** only the root-locus points of the reduced $L(s)$.

For $K = 18$, give the complete set of closed-loop poles in this sense. Give it as a set of exact values, listed with multiplicity.

**Correct Answer:**
Write $n_c = K(s+2)$, $d_c = s(s+5)$, $n_p = 1$ and $d_p = (s+2)(s+3)$. The characteristic polynomial of the full interconnection is

$$\Delta(s) = s(s+5)(s+2)(s+3) + K(s+2) = (s+2)\left[s(s+5)(s+3) + K\right] = (s+2)\left(s^3 + 8s^2 + 15s + K\right).$$

The factor $(s+2)$ does not depend on $K$. The cancelled pole at $s=-2$ is therefore a closed-loop pole for every $K$. It is uncontrollable or unobservable from the loop, and the root locus of the reduced $L(s) = K/(s(s+3)(s+5))$ does not show it.

At $K = 18$, try $s = -6$: $-216 + 288 - 90 + 18 = 0$. So $s=-6$ is a root. Dividing gives

$$s^3 + 8s^2 + 15s + 18 = (s+6)(s^2 + 2s + 3),$$

and $s^2 + 2s + 3 = 0$ gives $s = -1 \pm j\sqrt{2}$.

The reduced $T(s)$ has only the three poles $\{-6, -1 \pm j\sqrt2\}$. That set is the nearby but incomplete answer.

**Final result:** the closed-loop poles at $K=18$ are
$$\{-2,\ -6,\ -1 + j\sqrt{2},\ -1 - j\sqrt{2}\},$$
each with multiplicity 1.

**Topic:**
Root locus with exact pole-zero cancellation
