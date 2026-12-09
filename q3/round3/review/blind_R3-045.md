## Result

There are three points, all inside the real-axis segment $[-9, -1]$:

| $s_0$ | Type | Gain $K$ |
|---|---|---|
| $-5$ | break-in | $80/9$ |
| $-4$ | breakaway | $9$ |
| $-6$ | breakaway | $9$ |

## Derivation

**1. Reduce to one variable.** Write $u = s^2 + 10s = (s+5)^2 - 25$. Then:
- $(s+1)(s+9) = u + 9$
- the other denominator factor is $u + 30$
- the numerator is $u + 34$

So

$$K(s) = -\frac{D(s)}{N(s)} = -\frac{(u+9)(u+30)}{u+34}.$$

**2. Find the candidate points.** These are where $dK/ds = 0$. Since $\dfrac{dK}{ds} = \dfrac{dK}{du}\,(2s+10)$, there are two cases.

- **Case $2s + 10 = 0$:** this gives $s = -5$, so $u = -25$.
- **Case $dK/du = 0$:** this requires $(2u+39)(u+34) - (u+9)(u+30) = 0$, which simplifies to $u^2 + 68u + 1056 = 0$. The roots are $u = -24$ and $u = -44$.
  - $u = -44$ is rejected, because a real $s$ requires $u \ge -25$.
  - $u = -24$ gives $(s+5)^2 = 1$, so $s = -4$ or $s = -6$.

**3. Gains at the candidates.**
- At $s = -4$ and $s = -6$ ($u = -24$): $K = -\dfrac{(-15)(6)}{10} = 9$.
- At $s = -5$ ($u = -25$): $K = -\dfrac{(-16)(5)}{9} = \dfrac{80}{9}$.

Both gains are positive, so all three points lie on the $K > 0$ locus.

**4. Classify the points.** On the real axis, the locus is $[-9, -1]$. The complex poles $-5 \pm j\sqrt5$ and the complex zeros $-5 \pm 3j$ do not affect which real segments are on the locus. Along this segment $K(s)$ behaves as follows:

- $K = 0$ at $s = -9$
- local maximum $K = 9$ at $s = -6$
- local minimum $K = 80/9 \approx 8.89$ at $s = -5$
- local maximum $K = 9$ at $s = -4$
- $K = 0$ at $s = -1$

As $K$ increases, the closed-loop poles move like this:

- **$0 < K < 80/9$:** the two real poles move inward from $-1$ and $-9$. The other two poles are a complex pair that starts at $-5 \pm j\sqrt5$.
- **$K = 80/9$:** the complex pair lands on the real axis at $s = -5$. This is the **break-in** point. Just above this gain it splits into two real poles, which move toward $-4$ and $-6$.
- **$80/9 < K < 9$:** all four closed-loop poles are real.
- **$K = 9$:** each split pole meets the real pole coming from $-1$ (at $s = -4$) or from $-9$ (at $s = -6$). These are the two **breakaway** points. For $K > 9$ both pairs leave the real axis as complex-conjugate pairs and head toward the zeros $-5 \pm 3j$ and to infinity.
