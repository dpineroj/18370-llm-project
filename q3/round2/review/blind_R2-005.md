**Answer: (n_RHP, n_LHP, n_jω) = (2, 3, 0).** The closed-loop system is unstable, with 2 roots in the right half-plane and none on the imaginary axis.

## (a) Characteristic polynomial

Multiply $1 + L(s) = 0$ through by the denominator:

$$s^3(s+1)(s+2) + 6s^2 + 6s + 9 = s^5 + 3s^4 + 2s^3 + 6s^2 + 6s + 9.$$

$$p(s) = s^5 + 3s^4 + 2s^3 + 6s^2 + 6s + 9$$

## (b) Routh table

| Row | Column 1 | Column 2 | Column 3 |
|---|---|---|---|
| $s^5$ | 1 | 2 | 6 |
| $s^4$ | 3 | 6 | 9 |
| $s^3$ | $\frac{3\cdot2-6}{3}=0 \to \epsilon$ | $\frac{3\cdot6-9}{3}=3$ | |
| $s^2$ | $\frac{6\epsilon-9}{\epsilon} = 6-\frac{9}{\epsilon}$ | 9 | |
| $s^1$ | $3 - \frac{9\epsilon^2}{6\epsilon-9}$ | | |
| $s^0$ | 9 | | |

The $s^3$ row has a zero in the first column, but its other entry (3) is not zero. So the zero is replaced by $\epsilon$.

As $\epsilon \to 0$, the $s^1$ entry tends to 3.

**Limit $\epsilon \to 0^+$:**
- The first column is $1,\ 3,\ \epsilon^+,\ -\infty,\ 3,\ 9$.
- The signs are $+,+,+,-,+,+$.
- There are **2 sign changes**.

**Limit $\epsilon \to 0^-$:**
- The first column is $1,\ 3,\ \epsilon^-,\ +\infty,\ 3,\ 9$.
- The signs are $+,+,-,+,+,+$.
- There are **2 sign changes**.

Both limits agree, so there are 2 roots in the right half-plane.

## (c) Root distribution and proof that $n_{j\omega} = 0$

Substitute $s = j\omega$ with real $\omega$:

$$p(j\omega) = \underbrace{(3\omega^4 - 6\omega^2 + 9)}_{\text{real part}} + j\underbrace{(\omega^5 - 2\omega^3 + 6\omega)}_{\text{imaginary part}}.$$

Complete the square in the real part:

$$\operatorname{Re}\,p(j\omega) = 3\big[(\omega^2-1)^2 + 2\big] \ge 6 > 0.$$

This holds for every real $\omega$, including $\omega = 0$, where $p(0) = 9$. So $p(j\omega) \neq 0$ on the whole imaginary axis, and $n_{j\omega} = 0$.

This also justifies the $\epsilon$ method. With no imaginary-axis roots, the zero in the first column is not caused by roots on the axis. The 2 sign changes therefore count the right-half-plane roots exactly: $n_{RHP} = 2$.

The remaining roots lie in the left half-plane: $n_{LHP} = 5 - 2 - 0 = 3$.

$$\boxed{(n_{RHP},\, n_{LHP},\, n_{j\omega}) = (2,\ 3,\ 0)}$$
