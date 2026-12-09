**Answers:** (a) PO ≈ **6.702 %**. (b) **Yes**, the overshoot of T(s) exceeds that of T₀(s), whose PO ≈ **0.008070 %**.

**Closed loop**

L(s) = 5(s+2)/(s(s+1)), so

T(s) = 5(s+2) / (s² + 6s + 10).

The poles are at s = −3 ± j. This gives ωₙ² = 10, ωₙ = √10, ζ = 3/√10 ≈ 0.9487 and ω_d = 1. The DC gain is T(0) = 10/10 = 1, so y∞ = 1.

**(a) Step response of T(s)**

Write the transform as partial fractions:

Y(s) = 5(s+2) / (s(s² + 6s + 10)) = 1/s − (s+1)/((s+3)² + 1).

Rewrite the numerator as s + 1 = (s+3) − 2. Then

y(t) = 1 − e^{−3t} cos t + 2e^{−3t} sin t.

Differentiate:

y′(t) = 5e^{−3t}(cos t − sin t).

So y′ = 0 at t = π/4 + kπ. The decaying envelope makes the first of these, t = π/4, the global maximum. At that point:

y_max = 1 + (√2/2)·e^{−3π/4} ≈ 1 + 0.70711 × 0.094780 ≈ 1.067020.

**PO ≈ 6.702 %**

**(b) No-zero reference system**

T₀(s) = 10/(s² + 6s + 10) is underdamped, with ζ/√(1−ζ²) = σ/ω_d = 3/1 = 3. Its overshoot is

PO₀ = 100·e^{−πζ/√(1−ζ²)} = 100·e^{−3π} ≈ **0.008070 %**.

The left-half-plane zero at s = −2 adds a derivative term, y = y₀ + 0.5·ẏ₀. This raises the overshoot by almost three orders of magnitude, from about 0.008 % to about 6.7 %.
