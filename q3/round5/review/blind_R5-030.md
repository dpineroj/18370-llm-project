**Answers:** (a) 3 asymptotes; (b) θ ∈ {0°, 120°, 240°}; (c) σₐ = −7/3.

**Rewrite the loop transfer function.** Because of the factor (2 − s),

$$L(s) = -K\,\frac{(s-2)(s+3)}{s(s+1)(s+5)(s^2+2s+10)}.$$

The leading coefficient is negative, so for K > 0 this is a complementary (0°) root locus. The characteristic equation 1 + L = 0 becomes

$$\frac{(s-2)(s+3)}{s(s+1)(s+5)(s^2+2s+10)} = \frac{1}{K} > 0.$$

The angle condition is therefore ∠G′(s) = 0° (mod 360°), not 180°.

**Poles and zeros:**
- Poles: 0, −1, −5, −1 ± 3j, so n = 5.
- Zeros: 2, −3, so m = 2.

**(a) Number of asymptotes:** n − m = **3**.

**(b) Angles:** For large |s|, G′(s) ≈ s⁻³. Requiring s⁻³ to be positive real means s³ must be positive real. That gives

$$\theta = \frac{360^\circ k}{3},\quad k = 0, 1, 2 \;\Rightarrow\; \theta \in \{0^\circ,\ 120^\circ,\ 240^\circ\}.$$

The non-minimum-phase zero causes this. With the ordinary 180° rule the angles would have been 60°, 180° and 300°.

**(c) Centroid:**

$$\sigma_a = \frac{\sum p_i - \sum z_i}{n-m} = \frac{(0-1-5-1-1) - (2-3)}{3} = \frac{-8+1}{3} = -\frac{7}{3}.$$

The overall sign of the gain does not change this formula.
