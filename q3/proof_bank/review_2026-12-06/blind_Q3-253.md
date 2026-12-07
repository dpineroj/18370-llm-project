# Repeated real poles of $s(s+2)+K(s+z)$, $K>0$, $z>0$

**Answer:** a nonzero gain gives a repeated real pole only when $z \ge 2$.
- For $z>2$ there are two isolated tangencies: a break-away and a break-in.
- At $z=2$ the zero cancels the pole at $-2$. That fixed pole is crossed by the moving branch at $K=2$, which is not a tangency.
- For $0<z<2$ there is no repeated pole.

## Polynomial and root count

$$
p(s,K) = s^2 + (2+K)s + Kz .
$$

The polynomial is monic of degree 2 for every $K$, so there are always exactly **two** closed-loop roots, counted with multiplicity. A double root occurs when the discriminant is zero:

$$
\Delta(K) = (2+K)^2 - 4Kz = K^2 + 4(1-z)K + 4 = 0 .
$$

Solving for $K$:

$$
K_\pm = 2(z-1) \pm 2\sqrt{z(z-2)} .
$$

The double root is then at $s^* = -(2+K)/2$.

## Which $z$ give a valid gain $K>0$

- **$0<z<2$:** $z(z-2)<0$, so there is no real $K$. Also $\Delta(K)>0$ for all $K\ge 0$, so the poles are always distinct.
- **$z>2$:** there are two distinct real gains. Their product is $4>0$ and their sum is $4(z-1)>0$, so both gains are positive.
- **$z=2$:** the two gains merge into the single value $K=2$.

## Case $z>2$: isolated tangencies

The same points come from setting $dK/ds=0$ with $K=-s(s+2)/(s+z)$. This gives $s^2+2zs+2z=0$:

$$
s_{\text{break-away}} = -z + \sqrt{z(z-2)} \in (-2,0), \qquad \text{at } K_- ,
$$
$$
s_{\text{break-in}} = -z - \sqrt{z(z-2)} < -z, \qquad \text{at } K_+ .
$$

- Each point is a simple zero of $\Delta(K)$. So each is a generic double root: the two branches collide on the real axis and leave perpendicular to it.
- Between $K_-$ and $K_+$ the poles are complex. They lie on the circle with centre $-z$ and radius $\sqrt{z(z-2)}$.
- As $z \to 2^+$, this circle shrinks to the point $-2$.

## Case $z=2$: crossing at a fixed pole, not a tangency

The polynomial factors:

$$
p = s^2 + (2+K)s + 2K = (s+2)(s+K).
$$

- The reduced loop map $K(s+2)/[s(s+2)] = K/s$ shows only one closed-loop pole, $s=-K$.
- The full polynomial still has a second root, $s=-2$, which stays fixed for every $K$ because of the cancellation.
- At $K=2$ the moving root $s=-K$ passes straight through the fixed root at $-2$. This gives a double root, but there is no break-away: the poles stay real on both sides and simply swap order.
- The discriminant shows the difference. Here $\Delta = (K-2)^2$ has a double zero, so it touches zero without changing sign. In the generic case $z>2$, $\Delta$ changes sign at each tangency.

## Summary

| Zero position | Repeated real pole for $K>0$? | Nature |
|---|---|---|
| $0<z<2$ | None | — |
| $z=2$ | $K=2$, $s=-2$ | Moving root $-K$ crosses the hidden fixed root $-2$ (pole–zero cancellation); not a tangency |
| $z>2$ | $K_\pm = 2(z-1)\pm2\sqrt{z(z-2)}$ at $s=-z\pm\sqrt{z(z-2)}$ | Two isolated tangencies (break-away in $(-2,0)$, break-in left of $-z$) |
