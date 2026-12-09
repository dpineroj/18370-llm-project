**Answers:** (a) the closed loop is stable. (b) ω_r ≈ **1.583 rad/s** and M_r ≈ **4.951** (about 13.9 dB).

## (a) Stability

The closed-loop characteristic equation is 1 + L(s) = 0:

$$s(s+1)(s+4) + 12 = s^3 + 5s^2 + 4s + 12 = 0$$

For a cubic s³ + a₂s² + a₁s + a₀, the Routh–Hurwitz conditions are that all coefficients are positive and a₂a₁ > a₀.

- All coefficients are positive.
- a₂a₁ = 5·4 = 20 > 12 = a₀.

The Routh array confirms this:

| Row | Entries |
|---|---|
| s³ | 1, 4 |
| s² | 5, 12 |
| s¹ | (20 − 12)/5 = 1.6 |
| s⁰ | 12 |

The first column has no sign changes, so all closed-loop poles are in the left half-plane. **The closed loop is stable.**

## (b) Resonant peak

The closed-loop transfer function is

$$T(j\omega) = \frac{12}{(12 - 5\omega^2) + j(4\omega - \omega^3)}$$

Maximizing |T| is the same as minimizing the squared magnitude of the denominator. With x = ω²:

$$|D|^2 = (12-5x)^2 + x(4-x)^2 = x^3 + 17x^2 - 104x + 144$$

Setting the derivative to zero gives 3x² + 34x − 104 = 0, so

$$x = \frac{-34 + \sqrt{2404}}{6} \approx 2.50510$$

This is the only positive root. Since d|D|²/dx = −104 < 0 at x = 0, it is a minimum of |D|², so the maximum of |T| occurs at exactly one frequency:

$$\omega_r = \sqrt{2.50510} \approx 1.583 \text{ rad/s}$$

At this frequency, |D|² ≈ 5.87436, so |D| ≈ 2.42371 and

$$M_r = \frac{12}{2.42371} \approx 4.951$$

**Results:**
- ω_r ≈ **1.583 rad/s**
- M_r ≈ **4.951**
