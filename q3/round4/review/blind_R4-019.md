**Answers:** (a) $\beta_1 \approx 0.4261$, $\beta_0 \approx 0.3608$. (b) $z^2 + (0.4261K - 1.6065)\,z + (0.6065 + 0.3608K)$. (c) **K ≈ 0.1686** is the only gain.

## (a) ZOH-equivalent pulse transfer function

Write $G(s) = \dfrac{4}{s(s+1)}$. The standard ZOH equivalent of $\dfrac{1}{s(s+1)}$ is

$$
\frac{(T-1+e^{-T})\,z + (1-e^{-T}-Te^{-T})}{(z-1)(z-e^{-T})}.
$$

With $T = 0.5$, $e^{-0.5} = 0.6065307$. Multiplying by 4 gives:

$$
\beta_1 = 4(T-1+e^{-T}) \approx 0.4261, \qquad \beta_0 = 4(1-e^{-T}-Te^{-T}) \approx 0.3608
$$

More precisely, $\beta_1 = 0.426123$ and $\beta_0 = 0.360816$.

## (b) Closed-loop characteristic polynomial

The characteristic equation is $(z-1)(z-e^{-T}) + K(\beta_1 z + \beta_0) = 0$, which expands to

$$
z^2 + \underbrace{(0.4261K - 1.6065)}_{c_1(K)}\,z + \underbrace{(0.6065 + 0.3608K)}_{c_0(K)}
$$

## (c) Gains giving ζ = 0.5

**Pole location for ζ = 0.5.** Here $s = \omega_n\left(-\tfrac12 \pm j\tfrac{\sqrt3}{2}\right)$. Mapping with $z = e^{sT}$:

- $\theta = \tfrac{\sqrt3}{2}\omega_n T$
- $\ln\rho = -\theta/\sqrt3$, so $\rho = e^{-\theta/\sqrt3}$

The principal-log condition requires $0 < \theta < \pi$.

**Matching conditions.** The pole pair must satisfy:

- $\rho^2 = c_0$, which gives $e^{-2\theta/\sqrt3} = 0.60653 + 0.36082K$.
- $2\rho\cos\theta = -c_1$, which gives $2e^{-\theta/\sqrt3}\cos\theta = 1.60653 - 0.42612K$.

**Constraint on θ.** Since $K > 0$, $c_0 > e^{-0.5}$. Therefore $2\theta/\sqrt3 < 0.5$, so $\theta < 0.433$ rad.

**Single equation in θ.** Eliminating $K$ through $K = (e^{-2\theta/\sqrt3} - e^{-0.5})/\beta_0$ gives

$$
f(\theta) = -1.606531 + \frac{\beta_1}{\beta_0}\left(e^{-2\theta/\sqrt3} - 0.606531\right) + 2e^{-\theta/\sqrt3}\cos\theta = 0,
\qquad \frac{\beta_1}{\beta_0} = 1.180997
$$

**Solving.** $f$ decreases monotonically on $(0, 0.433)$:

| θ | f(θ) |
|---|---|
| 0.1 | 0.608 |
| 0.3 | 0.119 |
| 0.35 | 0.00053 |
| 0.4 | −0.116 |

So there is exactly one root. A Newton step from 0.35 gives $\theta \approx 0.35023$ rad. At this root, $\rho \approx 0.8169$. The pair is complex because $\theta \neq 0$.

**Gain.**

$$
K = \frac{e^{-2(0.35023)/\sqrt3} - 0.606531}{0.360816} = \frac{0.667373 - 0.606531}{0.360816} \approx 0.16862
$$

$$
\boxed{K \approx 0.1686}
$$

This is the only gain. The closed-loop poles are $z \approx 0.817\,e^{\pm j0.350}$.
