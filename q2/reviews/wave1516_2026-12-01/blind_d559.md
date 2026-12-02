# Blind second-model solve: q2 d559

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
A sampled system with sampling period $T=0.05$ s has a complex pole pair at $z=0.4\pm0.8j$. Mapping these poles back through $z=e^{sT}$ (principal branch, $|\operatorname{Im}s|<\pi/T$), what is the damping ratio $\zeta$ of the equivalent continuous-time pole pair? Give 4 significant figures.
````

## Response

**ζ ≈ 0.1003**

The damping ratio depends only on the angle of the s-plane pole, so T cancels out.

1. **Pole magnitude and angle:** For z = 0.4 + 0.8j:
 - |z| = √(0.4² + 0.8²) = √0.8 ≈ 0.894427
 - θ = arg z = arctan(0.8/0.4) = arctan 2 ≈ 1.107149 rad

2. **Map to the s-plane:** Using s = (1/T)·ln z on the principal branch:
 - σ = ln|z| / T = (½ ln 0.8)/0.05 = −0.111572/0.05 ≈ −2.2314 s⁻¹
 - ω_d = θ/T = 1.107149/0.05 ≈ 22.143 rad/s

3. **Damping ratio:**

$$
\zeta = \frac{-\ln|z|}{\sqrt{(\ln|z|)^2 + \theta^2}} = \frac{0.111572}{\sqrt{0.012448 + 1.225778}} = \frac{0.111572}{1.112757} \approx 0.1003
$$

As a check, the natural frequency is ω_n = 1.112757/0.05 ≈ 22.26 rad/s.
