# Blind second-model solve: q3 d109

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
A proportional gain $K>0$ closes a unity negative feedback loop around a plant, giving the loop transfer function
$$
L(s)=\dfrac{K(s+1)}{(s+0.5)(s+1.5)(s+4)(s+5)(s^{2}+0.6s+4)}
$$
The closed loop is called stable when every closed-loop pole has negative real part; it is stable for all sufficiently small $K>0$. Let $K^{*}$ be the supremum of the gains such that the closed loop is stable for every $K$ with $0<K<K^{*}$. At $K=K^{*}$ the closed loop has a sustained sinusoidal mode. Find its angular frequency $\omega^{*}>0$ in rad/s. Give $\omega^{*}$ as a single number to 4 significant figures.
````

## Response

**ω\* ≈ 1.890 rad/s**

**Approach.** As K increases from zero, the closed loop first loses stability where the root locus crosses the jω-axis. That happens at a phase-crossover frequency, where ∠L(jω) = −180°. I used the analytic phase directly; the values were computed by hand, not with software.

**Phase of L(jω):**

$$
\angle L(j\omega)=\arctan\omega-\arctan\frac{\omega}{0.5}-\arctan\frac{\omega}{1.5}-\arctan\frac{\omega}{4}-\arctan\frac{\omega}{5}-\angle\big(4-\omega^2+j0.6\omega\big)
$$

**Sample values:**

| ω (rad/s) | phase (°) |
|---|---|
| 1.0 | −88.8 |
| 1.5 | −124.7 |
| 1.8 | −162.6 |
| 1.89 | −179.95 |
| 1.90 | −182.05 |
| 2.5 | −274.4 |

**Only one crossing.** Past the lightly damped resonance (ω_n = 2, ζ = 0.15), the phase keeps decreasing toward −450°. It never comes back up through −180° or reaches −540°. So there is exactly one phase crossover, and it sets K\*. The −180° crossing is also where the magnitude is boosted near the resonance, so K\* = 1/|G(jω\*)| is relatively small.

**Refining the crossing.**
- At ω = 1.89 the phase is −179.952°.
- The slope there is about −209°/(rad/s). Almost all of it, about −177°/(rad/s), comes from the complex pole pair.
- Linear interpolation gives ω\* ≈ 1.89 + 0.048/209 ≈ 1.8902 rad/s.
- A check at ω = 1.892 gives −180.37°, which agrees with that slope.

To 4 significant figures, **ω\* = 1.890 rad/s**. The phase would need to be off by about 0.06° to change the fourth figure.
