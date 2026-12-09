**$GM_{dB} \approx 11.50\ \text{dB}$**

**1. Phase-crossover frequency.** Solve

$$0.5\,\omega + \arctan\omega + \arctan(\omega/2) = \pi.$$

Newton iteration, starting from $\omega = 2$:

- At $\omega = 2$, the left-hand side is $1 + 1.10715 + 0.78540 = 2.89255$. The derivative is $0.5 + 0.2 + 0.25 = 0.95$, so the next estimate is $\omega \approx 2.262$.
- At $\omega = 2.262$, the left-hand side is $1.131 + 1.15452 + 0.84680 = 3.13231$. The derivative is $0.8829$, so the next estimate is $\omega \approx 2.2725$.
- A second-order correction gives $\omega_{pc} \approx 2.27252$ rad/s.

**2. Magnitude at $\omega_{pc}$.** With $\omega_{pc}^2 = 5.16435$:

$$|L(j\omega_{pc})| = \frac{2}{\sqrt{(1+\omega_{pc}^2)(4+\omega_{pc}^2)}} = \frac{2}{\sqrt{6.16435 \times 9.16435}} = \frac{2}{7.51613} \approx 0.266094.$$

**3. Gain margin.**

$$GM_{dB} = -20\log_{10}(0.266094) = 20\log_{10}(3.75807) \approx 11.499 \approx 11.50\ \text{dB}.$$

These values were computed by hand with series expansions and Newton steps, not checked numerically. The rounding to 4 significant figures (11.50) has a comfortable margin.
