**Two zero crossings:** downward (+ to −) at $t_1=\ln(4-\sqrt7)\approx 0.303$ s and upward (− to +) at $t_2=\ln(4+\sqrt7)\approx 1.894$ s. The error is $e(t)=\tfrac12e^{-t}-4e^{-2t}+\tfrac92e^{-3t}$.

## 1. Finding the coefficients

The three conditions give three linear equations:

- Initial value $e(0)=1$: $\;A+B+C=1$.
- Zero area $\int_0^\infty e\,dt=0$: $\;A+\tfrac B2+\tfrac C3=0$.
- Zero time-weighted area $\int_0^\infty t\,e\,dt=0$: $\;A+\tfrac B4+\tfrac C9=0$.

Substitute $A=1-B-C$ into the second and third equations:

- The second becomes $3B+4C=6$.
- The third becomes $27B+32C=36$.

Multiply the first of these by 9 to get $27B+36C=54$. Subtracting gives $4C=18$, so $C=\tfrac92$. Then $B=-4$ and $A=\tfrac12$:

$$e(t)=\tfrac12e^{-t}-4e^{-2t}+\tfrac92e^{-3t}.$$

## 2. Zero crossings

Let $x=e^{-t}$. As $t$ runs over $(0,\infty)$, $x$ runs over $(0,1)$, decreasing. Then

$$e=\tfrac{x}{2}\,(9x^2-8x+1).$$

The quadratic factor has roots

$$x=\frac{4\pm\sqrt7}{9}\approx 0.738,\;0.150.$$

Both lie in $(0,1)$. Since $(4+\sqrt7)(4-\sqrt7)=9$, we have $\tfrac{9}{4\pm\sqrt7}=4\mp\sqrt7$. The crossing times $t=-\ln x$ are therefore:

| Crossing | Time | Direction |
|---|---|---|
| $t_1=\ln(4-\sqrt7)$ | $\approx 0.3033$ s | + → − |
| $t_2=\ln(4+\sqrt7)$ | $\approx 1.8940$ s | − → + |

**Direction:** $e(0)=1>0$. The quadratic factor is negative only between its roots, which corresponds to $t_1<t<t_2$. Both roots are simple, so each one is a genuine sign change. After $t_2$ the error stays positive and decays like $\tfrac12e^{-t}$.

**Exactly two:** $e/x$ is a quadratic in $x$, so there can be no other zeros for $t>0$.

## 3. Why the two zero-area conditions force at least two sign changes

Let $e$ be continuous, not identically zero, exponentially decaying, and with finitely many zeros. Exponential decay makes both integrals converge. Finitely many zeros means $e$ has a well-defined, finite sequence of sign changes.

- **No sign change.** Suppose $e\ge0$ everywhere (or $e\le0$ everywhere). Then $\int_0^\infty e\,dt=0$ together with continuity forces $e\equiv0$. This is a contradiction.
- **Exactly one sign change, at $\tau$.** Then $e$ has one sign on $(0,\tau)$ and the opposite sign on $(\tau,\infty)$. So $(t-\tau)\,e(t)$ has a single constant sign, and it is not identically zero. However, the two conditions give
  $$\int_0^\infty (t-\tau)\,e(t)\,dt=\int_0^\infty t\,e\,dt-\tau\int_0^\infty e\,dt=0-0=0.$$
  A continuous function of constant sign that is not identically zero cannot integrate to zero. This is also a contradiction.

Hence at least two sign changes are needed. In general, $e$ must be orthogonal to $1$ and $t$, so it cannot be matched in sign by any linear function $t-\tau$.

The servo error attains this minimum exactly: two crossings, at $\ln(4-\sqrt7)$ and $\ln(4+\sqrt7)$.
