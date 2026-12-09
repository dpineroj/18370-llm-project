**Exactly one triple exists:**

$$k_p = \frac{29}{40},\qquad k_i = \frac{3}{2},\qquad k_d = \frac{81}{800}.$$

The method is to form the characteristic polynomial, make it monic, and match its coefficients to $(s+2)^2(s+30)$.

**Controller over a common denominator**

$$C(s) = \frac{k_p\, s(1+T_f s) + k_i(1+T_f s) + k_d s^2}{s(1+T_f s)}$$

**Characteristic polynomial**

The numerator of $1+P(s)C(s)$ over $s(s+3)(1+T_f s)$ is:

$$s(s+3)(1+T_f s) + 4\left[k_p s(1+T_f s) + k_i(1+T_f s) + k_d s^2\right]$$

With $T_f = 1/20$, expand each part:

- $s(s+3)\left(1+\tfrac{s}{20}\right) = \tfrac{1}{20}s^3 + \tfrac{23}{20}s^2 + 3s$
- $4k_p s\left(1+\tfrac{s}{20}\right) = \tfrac{k_p}{5}s^2 + 4k_p s$
- $4k_i\left(1+\tfrac{s}{20}\right) = \tfrac{k_i}{5}s + 4k_i$
- $4k_d s^2$

Multiplying the sum by 20 gives the monic form:

$$s^3 + (23 + 4k_p + 80k_d)\,s^2 + (60 + 80k_p + 4k_i)\,s + 80k_i$$

**Target polynomial**

$$(s+2)^2(s+30) = s^3 + 34s^2 + 124s + 120$$

**Coefficient matching**

The system is triangular and linear in the gains, so it has a single solution:

- $s^0$: $80k_i = 120$, so $k_i = \tfrac{3}{2}$.
- $s^1$: $60 + 80k_p + 6 = 124$, so $k_p = \tfrac{58}{80} = \tfrac{29}{40}$.
- $s^2$: $23 + \tfrac{29}{10} + 80k_d = 34$, so $80k_d = \tfrac{81}{10}$ and $k_d = \tfrac{81}{800}$.
