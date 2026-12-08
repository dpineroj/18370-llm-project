**K = 104√10 − 320 ≈ 8.877**, and the third closed-loop pole is at **s = −2√10 ≈ −6.325**. The complex pair is at s = −(4 − √10) ± j(4 − √10) ≈ −0.8377 ± j0.8377.

**Characteristic polynomial**

$$1 + L(s) = 0 \;\Rightarrow\; s^3 + 8s^2 + 12s + K = 0.$$

**Shape of the complex pair**

If ζ = 1/√2, then σ/√(σ² + ω_d²) = 1/√2. This gives ω_d = σ, so the pair is s = −σ ± jσ.

That pair produces the quadratic factor s² + 2σs + 2σ². Let the third pole be s = −p.

**Match coefficients**

$$(s^2 + 2\sigma s + 2\sigma^2)(s + p) = s^3 + (p + 2\sigma)s^2 + (2\sigma p + 2\sigma^2)s + 2\sigma^2 p.$$

Setting this equal to the characteristic polynomial gives three equations:

- s² term: p + 2σ = 8
- s term: 2σp + 2σ² = 12, so σp + σ² = 6
- constant term: K = 2σ²p

**Solve for σ**

Substitute p = 8 − 2σ into the second equation:

$$\sigma(8 - 2\sigma) + \sigma^2 = 6 \;\Rightarrow\; \sigma^2 - 8\sigma + 6 = 0 \;\Rightarrow\; \sigma = 4 \pm \sqrt{10}.$$

The root σ = 4 + √10 gives p = −2√10 < 0. That makes K = 2σ²p negative, so it is rejected.

The valid root is σ = 4 − √10 ≈ 0.8377. This gives p = 8 − 2σ = 2√10.

**Gain**

$$K = 2\sigma^2 p = 4\sqrt{10}\,(4 - \sqrt{10})^2 = 4\sqrt{10}\,(26 - 8\sqrt{10}) = 104\sqrt{10} - 320 \approx 8.877.$$

**Third pole**

$$s_3 = -2\sqrt{10} \approx -6.325.$$

**Check**

The three poles sum to −2σ − p = −8 + 2√10 − 2√10 = −8, which matches the s² coefficient. Since 0 < K < 96, the closed loop is stable.
