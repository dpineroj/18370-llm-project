**(a)** $\;G_d(z) = \dfrac{1-e^{-2}}{1+e^{-1/2}}\cdot\dfrac{(z+1)(z-e^{-1})}{(z-e^{-1/2})(z-e^{-2})}$

**(b)** $\;K_d \approx 0.5382$

**Mapping the poles and zeros** (with $T = 0.5$)

- Pole $s=-1$ maps to $z = e^{-0.5}$.
- Pole $s=-4$ maps to $z = e^{-2}$.
- Zero $s=-2$ maps to $z = e^{-1}$.
- The zero at $s=\infty$ maps to $z=-1$.

**Matching the DC gain**

The continuous DC gain is
$$G(0)=\frac{4\cdot 2}{1\cdot 4}=2.$$

Setting $G_d(1)=G(0)$ gives
$$K_d\,\frac{(1+1)(1-e^{-1})}{(1-e^{-1/2})(1-e^{-2})}=2.$$

Solving for $K_d$:
$$K_d=\frac{(1-e^{-1/2})(1-e^{-2})}{1-e^{-1}}.$$

Since $1-e^{-1}=(1-e^{-1/2})(1+e^{-1/2})$, this simplifies to
$$K_d=\frac{1-e^{-2}}{1+e^{-1/2}}.$$

**Numerical value of $K_d$**

$$K_d=\frac{0.864665}{1.606531}\approx 0.538219 \approx 0.5382.$$

This is the gain $K_d$ that appears in the result in (a).
