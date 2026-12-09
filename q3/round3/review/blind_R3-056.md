**Results:** ω_gc ≈ **2.515 rad/s**, K ≈ **1.977**, g_m ≈ **3.237**

The loop transfer function is

$$L(j\omega)=\frac{30K}{(j\omega+1)(j\omega+3)(j\omega+5)},\qquad \arg L(j\omega) = -\left[\arctan\omega+\arctan\tfrac{\omega}{3}+\arctan\tfrac{\omega}{5}\right]$$

**(a) Frequency for 45° phase margin**

We need the three arctangents to sum to 135°. Let a = ω, b = ω/3, c = ω/5. Then:

- a + b + c = 23ω/15
- ab + bc + ca = 9ω²/15
- abc = ω³/15

The tangent of the sum must equal tan 135° = −1:

$$\frac{\frac{23\omega}{15}-\frac{\omega^3}{15}}{1-\frac{9\omega^2}{15}}=-1 \;\Longrightarrow\; \omega^3+9\omega^2-23\omega-15=0$$

The correct root must lie on the 135° branch. That requires a negative denominator, so ω > 1.29. It also requires a positive numerator, so ω < √23. Newton's method on the cubic in that range gives:

$$\omega_{gc}\approx \mathbf{2.515\ rad/s}$$

**(b) Gain K**

Setting |L(jω_gc)| = 1 gives

$$K=\frac{\sqrt{(\omega^2+1)(\omega^2+9)(\omega^2+25)}}{30}$$

With ω² = 6.32645, the product is 7.32645 · 15.32645 · 31.32645 ≈ 3517.6. Its square root is about 59.309, so

$$K \approx \mathbf{1.977}$$

**(c) Gain margin**

Expand the denominator:

(jω+1)(jω+3)(jω+5) = (15 − 9ω²) + j(23ω − ω³)

The phase reaches −180° when the imaginary part vanishes, which gives ω_pc = √23 ≈ 4.796 rad/s. At that frequency the real part is 15 − 9·23 = −192. Therefore:

- |L(jω_pc)| = 30K/192
- g_m = 192/(30K) = 6.4/K

$$g_m \approx \mathbf{3.237}$$
