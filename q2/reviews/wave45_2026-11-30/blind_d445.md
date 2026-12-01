# Blind second-model solve: q2 d445

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
A motor with rotor inertia $0.002\,\mathrm{kg\,m^{2}}$ drives a pure inertia load of $0.08\,\mathrm{kg\,m^{2}}$ through an ideal, lossless gear with ratio $n$ (the motor turns $n$ times per load turn). Friction and gear inertia are negligible. For a fixed motor torque, which ratio $n>0$ gives the largest load angular acceleration? Give $n$ exactly.
````

## Response

$n = 2\sqrt{10} \approx 6.32$, which is the inertia-matching ratio.

**Derivation**

With motor torque $T$ and motor speed $n$ times the load speed, the load angular acceleration $\alpha$ is:

$$\alpha = \frac{nT}{n^2 J_m + J_L}$$

Setting $d\alpha/dn = 0$:

$$J_m n^2 + J_L - 2J_m n^2 = 0 \;\Rightarrow\; n^2 = \frac{J_L}{J_m}$$

Substituting the values:

$$n = \sqrt{\frac{0.08}{0.002}} = \sqrt{40} = 2\sqrt{10}$$

At this ratio, the load inertia reflected to the motor shaft, $J_L/n^2$, equals the rotor inertia $J_m$.
