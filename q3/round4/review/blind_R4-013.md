**Results:** phase margin $\varphi_m \approx 33.62^\circ$ and gain margin $g_m \approx 2.423$.

**1. Integral time**

The controller zero is at $s = -1/T_i$. Placing it on the slow pole at $s = -0.2$ gives $T_i = 5$ s. The $(5s+1)$ factor then cancels:

$$L(s) = \frac{k_p(5s+1)}{5s}\cdot\frac{3e^{-0.4s}}{(5s+1)(0.8s+1)} = \frac{0.6\,k_p\,e^{-0.4s}}{s(0.8s+1)} \equiv \frac{K e^{-0.4s}}{s(0.8s+1)}, \qquad K = 0.6\,k_p.$$

**2. Gain from the crossover condition at $\omega_{gc} = 0.9$ rad/s**

The delay does not change the magnitude, so setting $|L(j0.9)| = 1$ gives:

$$K = 0.9\sqrt{1 + (0.72)^2} = 0.9\sqrt{1.5184} = 1.10901 \;\Rightarrow\; k_p = K/0.6 \approx 1.8484.$$

**3. Phase margin**

The phase is $\arg L(j\omega) = -90^\circ - \arctan(0.8\omega) - 0.4\omega$ (in rad for the delay term). At $\omega_{gc} = 0.9$:

- $\arctan(0.72) = 35.754^\circ$
- $0.36\text{ rad} = 20.626^\circ$

$$\varphi_m = 90^\circ - 35.754^\circ - 20.626^\circ \approx \mathbf{33.62^\circ}$$

**4. Phase crossover frequency**

The phase reaches $-180^\circ$ when $\arctan(0.8\omega) + 0.4\omega = \pi/2$. Solving numerically with Newton iteration gives $\omega_{pc} \approx 1.6332$ rad/s.

**5. Gain margin**

$$g_m = \frac{\omega_{pc}\sqrt{1 + 0.64\,\omega_{pc}^2}}{K} = \frac{1.63318 \times 1.64531}{1.10901} = \frac{2.68708}{1.10901} \approx \mathbf{2.423}$$
