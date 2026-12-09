**Results:** ζ ≈ 0.5912, ωₙ ≈ 3.895 rad/s, K ≈ 15.17, a ≈ 4.605, **t₂ ≈ 1.266 s**, **y(t₂) ≈ 1.054**.

**Closed loop:** T(s) = K/(s² + as + K). So ωₙ² = K and 2ζωₙ = a.

**1. ζ and ωₙ**

For 10% overshoot:

ζ = −ln(0.1) / √(π² + ln²0.1) = 2.302585 / 3.895061 ≈ **0.5912**

The peak time is t_p = π/ω_d = 1 s, so ω_d = π. Then:

ωₙ = π/√(1−ζ²) = √(π² + ln²0.1) ≈ **3.895 rad/s**

**2. Plant constants**

- K = ωₙ² ≈ **15.17**
- a = 2ζωₙ = 2(2.302585) ≈ **4.605**

**3. Gain multiplied by 4**

- ωₙ′² = 4K = 60.686, so ωₙ′ = 2ωₙ ≈ 7.790 rad/s.
- σ = a/2 = 2.302585 does not change, so ζ′ = ζ/2 ≈ 0.2956.
- ω_d′ = √(60.686 − 5.3019) = √55.3841 ≈ 7.44205 rad/s.

The extrema of the underdamped step response occur at t = nπ/ω_d′. The odd values of n give maxima above 1, with height 1 + e^(−σt). The second overshoot peak is therefore n = 3:

- t₂ = 3π/ω_d′ = 9.424778/7.44205 ≈ **1.266 s**
- y(t₂) = 1 + e^(−σt₂) = 1 + e^(−2.91604) ≈ 1 + 0.05415 = **1.054**
