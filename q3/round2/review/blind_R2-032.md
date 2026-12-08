# Nyquist Stability Analysis for L(s) = kP(s)

**Answer:** The closed loop is asymptotically stable exactly for **k ∈ (3/4, 1) ∪ (3, ∞)**.

## 1. Where P(jω) is real

Multiply P(jω) above and below by the conjugate of the denominator, (−9 + jω³):

$$P(j\omega)=\frac{(12-\omega^2+3j\omega)(-9+j\omega^3)}{\omega^6+81}
=\frac{(-3\omega^4+9\omega^2-108)\;+\;j\,\omega(-\omega^4+12\omega^2-27)}{\omega^6+81}.$$

The imaginary part is zero when

$$\omega(\omega^4-12\omega^2+27)=\omega(\omega^2-3)(\omega^2-9)=0.$$

So for ω ≥ 0 the only real values occur at ω = 0, √3, 3, plus the limit ω → ∞.

The real part at these frequencies is:

| ω | Re P(jω) |
|---|---|
| 0 | −108/81 = −4/3 |
| √3 | −108/108 = −1 |
| 3 | −270/810 = −1/3 |
| → ∞ | 0 |

These match the table.

## 2. Open-loop RHP poles

The poles of P are the roots of s³ = 9:
- one real root, 9^{1/3} > 0;
- a complex pair at angle ±120°, which has negative real part.

So **P_ol = 1**.

## 3. Shape and direction of the curve

**Positive frequencies (ω from 0 to +∞).** The curve:
- starts at −4/3;
- moves into the lower half-plane (ω = 1);
- crosses upward through −1 at ω = √3;
- passes through the upper half-plane (ω = 2);
- crosses downward through −1/3 at ω = 3;
- approaches 0 from below.

**Negative frequencies.** The curve is the mirror image. Traversed from ω = −∞ upward, it crosses −1/3 downward at ω = −3 and crosses −1 upward at ω = −√3. It then reaches −4/3 at ω = 0, moving downward.

**Large semicircle.** It maps to the origin.

**Counting encirclements of −1/k.** Look at real-axis crossings to the left of −1/k:
- A downward crossing there counts as one counter-clockwise turn (−1).
- An upward crossing there counts as one clockwise turn (+1).

The crossings are:
- at −4/3 (ω = 0): one downward crossing → −1;
- at −1 (ω = ±√3): two upward crossings → +2;
- at −1/3 (ω = ±3): two downward crossings → −2.

## 4. Critical gains and results by interval

The critical gains are where −1/k hits a crossing point:
- −1/k = −4/3 gives k = 3/4;
- −1/k = −1 gives k = 1;
- −1/k = −1/3 gives k = 3.

| k interval | Location of −1/k | N | Z = N + 1 | Stable? |
|---|---|---|---|---|
| 0 < k < 3/4 | left of −4/3 | 0 | 1 | no |
| 3/4 < k < 1 | (−4/3, −1) | −1 | 0 | **yes** |
| 1 < k < 3 | (−1, −1/3) | −1 + 2 = 1 | 2 | no |
| k > 3 | (−1/3, 0) | −1 + 2 − 2 = −1 | 0 | **yes** |

At the critical gains themselves (k = 3/4, 1, 3) the curve passes through −1/k. That means there are closed-loop poles on the imaginary axis, so those gains are not asymptotically stable.

## 5. Routh check

Apply the Routh test to s³ + ks² + 3ks + (12k − 9). It requires:
- k > 0;
- 12k − 9 > 0, which gives k > 3/4;
- 3k² > 12k − 9, which simplifies to (k − 1)(k − 3) > 0.

This gives the same stable set, and the sign changes in the first column reproduce the Z values in the table.

## Final answer

$$\boxed{k\in\left(\tfrac34,\,1\right)\cup\left(3,\,\infty\right)}$$
