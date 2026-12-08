**(a) K = 15 and (b) φ_m ≈ 30.55°.**

**(a) Gain for K_v = 10 s⁻¹**

$$K_v = \lim_{s\to 0} s\cdot\frac{2K}{s(s+3)} = \frac{2K}{3} = 10 \quad\Rightarrow\quad K = 15$$

**(b) Phase margin**

With K = 15:

$$L(s) = \frac{30}{s(s+3)}$$

**Crossover frequency.** Set the magnitude equal to 1:

$$|L(j\omega)| = \frac{30}{\omega\sqrt{\omega^2+9}} = 1 \;\Rightarrow\; \omega^4 + 9\omega^2 - 900 = 0$$

Solve as a quadratic in ω²:

$$\omega_c^2 = \frac{-9+\sqrt{3681}}{2} \approx 25.8356 \quad\Rightarrow\quad \omega_c \approx 5.0829\ \text{rad/s}$$

**Phase.** The integrator contributes −90° and the pole at s = −3 contributes −arctan(ω/3):

$$\arg L(j\omega_c) = -90^\circ - \arctan\!\left(\frac{\omega_c}{3}\right)$$

**Phase margin:**

$$\varphi_m = 180^\circ + \arg L(j\omega_c) = 90^\circ - \arctan\!\left(\frac{\omega_c}{3}\right) = \arctan\!\left(\frac{3}{\omega_c}\right) = \arctan(0.59022)$$

$$\varphi_m \approx 30.55^\circ$$
