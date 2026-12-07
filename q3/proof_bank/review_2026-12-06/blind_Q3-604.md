**The least McMillan degree is 3, and exactly two models achieve it:**

$$M_a(s)=\frac{32(s+1)(s+2)}{(s+4)^3},\qquad M_b(s)=\frac{24(s+1)(s+2)}{(s+3)(s+4)^2}.$$

**1. Write the controllers in terms of M.**

$$F_1=\frac{M(s)(s+3)}{s+1},\qquad F_2=\frac{M(s)(s+3)}{s+2}.$$

**2. Required zeros.** $F_1$ would have a pole at $-1$ unless $M$ has a zero there. Likewise $F_2$ needs $M$ to have a zero at $-2$. So $(s+1)(s+2)$ must divide the numerator of $M$.

**3. Allowed poles.** Every pole of $M$ passes into each $F_i$, except one pole at $-3$, which the factor $(s+3)$ cancels. So the poles of $M$ can only be:
- $-4$, with any multiplicity, or
- $-3$, with multiplicity at most one.

**4. Lower bound on degree.** $M$ is strictly proper and its numerator contains $(s+1)(s+2)$. So its denominator has degree at least 3. The zeros at $-1,-2$ cannot cancel against poles, which lie only at $-3$ or $-4$. Hence the McMillan degree is at least 3.

**5. All degree-3 models.** At degree 3 the numerator must be exactly $k(s+1)(s+2)$. The denominator is a cubic with roots in $\{-4,-3\}$, using $-3$ at most once. That leaves two choices, and the DC-gain condition $M(0)=1$ fixes $k$:

| Denominator | $D(0)$ | DC gain condition | $k$ | Model |
|---|---|---|---|---|
| $(s+4)^3$ | 64 | $2k/64=1$ | 32 | $M_a$ |
| $(s+3)(s+4)^2$ | 48 | $2k/48=1$ | 24 | $M_b$ |

**6. The resulting controllers.** All are proper, stable, and have poles only at $-4$:

- For $M_a$: $F_1=\dfrac{32(s+2)(s+3)}{(s+4)^3}$ and $F_2=\dfrac{32(s+1)(s+3)}{(s+4)^3}$.
- For $M_b$: $F_1=\dfrac{24(s+2)}{(s+4)^2}$ and $F_2=\dfrac{24(s+1)}{(s+4)^2}$.

**Pole count after cancellation:** each model has 3 poles.
- $M_a$ has a triple pole at $-4$.
- $M_b$ has a simple pole at $-3$ and a double pole at $-4$.
