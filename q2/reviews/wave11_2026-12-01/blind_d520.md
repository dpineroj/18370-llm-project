# Blind second-model solve: q2 d520

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
A PI controller is written in parallel form $C(s)=k_{p}+\dfrac{k_{i}}{s}$ and, equivalently, in ideal form $C(s)=K\left(1+\dfrac{1}{T_{i}s}\right)$, with all gains positive. Give $T_{i}$ as an expression in $k_{p}$ and $k_{i}$.
````

## Response

**$T_i = \dfrac{k_p}{k_i}$**

Expanding the ideal form gives $C(s) = K + \dfrac{K}{T_i s}$.

Matching terms with the parallel form gives $K = k_p$ and $K/T_i = k_i$.

So $T_i = K/k_i = k_p/k_i$.
