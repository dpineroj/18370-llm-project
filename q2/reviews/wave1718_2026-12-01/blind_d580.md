# Blind second-model solve: q2 d580

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
A sampled closed loop with sampling period $T=0.1$ s has a dominant real pole at $z=0.8$. Mapping it to the s-plane with $z=e^{sT}$ and using the 2% settling-time estimate $4/\sigma$, what settling time in seconds does this give? Give 4 significant figures.
````

## Response

**Settling time ≈ 1.793 s**

1. Map the pole with $z = e^{sT}$, so $s = \dfrac{\ln z}{T}$:
$$s = \frac{\ln(0.8)}{0.1} = \frac{-0.223144}{0.1} = -2.23144 \text{ s}^{-1}$$
This gives $\sigma = 2.23144$.

2. Apply the 2% settling-time estimate:
$$t_s \approx \frac{4}{\sigma} = \frac{4}{2.23144} \approx 1.793 \text{ s}$$
