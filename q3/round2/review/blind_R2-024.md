The closed loop is asymptotically stable exactly for **K > 6**. For 0 < K < 6 there are two right-half-plane closed-loop poles, and for K < 0 there is one.

The open loop has one pole in the right half-plane (at s = 1), so **P = 1**. The Nyquist criterion is **Z = N + P = N + 1**, where N is the number of clockwise encirclements of the critical point −1/K by L₀.

## (a) Real-axis crossing and the indentation

**Crossing frequency.** Expand the denominator at s = jω:

jω(jω − 1)(jω + 4) = −3ω² − jω(ω² + 4)

Then

$$L_0(j\omega)=\frac{-\omega^2(\omega^2+7)+j\,\omega(4-2\omega^2)}{9\omega^4+\omega^2(\omega^2+4)^2}$$

- The imaginary part is zero when 4 − 2ω² = 0, so **ω = √2 rad/s**.
- At that frequency the denominator is 9·4 + 2·36 = 108 and the numerator is −2·9 = −18.
- So **L₀(j√2) = −18/108 = −1/6**.

This crossing gives the critical gain K = 6.

**Other features of the plot:**
- As ω → 0⁺, L₀ ≈ −1/(4jω) = j/(4ω). The plot starts at +j∞.
- At low frequency it approaches the vertical asymptote Re = −7/16.
- As ω → ∞, L₀ → 0.

**Indentation.** Near s = 0, L₀(s) ≈ −1/(4s). On the indentation s = εe^{jθ}, θ runs from −90° to +90°. The image is

$$L_0 \approx \frac{1}{4\varepsilon}\,e^{j(\pi-\theta)}$$

The phase of the image therefore runs from 270° (−j∞) through 180° to 90° (+j∞). It is a half-circle of infinite radius 1/(4ε), traversed **clockwise through the left half-plane** and passing the negative real axis at infinity. It joins the ω = 0⁻ branch at −j∞ to the ω = 0⁺ branch at +j∞.

## (b) Closed-loop RHP poles for all K

The characteristic polynomial is s³ + 3s² + (K − 4)s + K. A Routh check gives a first column of 1, 3, (2K − 12)/3, K. This agrees with the Nyquist encirclement count.

| K interval | Position of −1/K | N | Z |
|---|---|---|---|
| (−∞, 0) | positive real axis | 0 | **1** |
| (0, 6) | (−∞, −1/6) | +1 | **2** |
| (6, ∞) | (−1/6, 0) | −1 | **0** |

**Asymptotic stability holds for K ∈ (6, ∞).**

- At K = 0 the closed-loop pole at s = 1 is the open-loop pole itself, so the loop is unstable.
- At K = 6 there are closed-loop poles at s = ±j√2, so the loop is marginal, not asymptotically stable.
