# Blind second-model solve: q2 d486

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
Classify the equilibrium at the origin of $\dot x_{1}=x_{1}+2x_{2}$, $\dot x_{2}=3x_{1}+2x_{2}$ as a stable node, unstable node, saddle, stable focus, unstable focus, or center. Answer with exactly one of: stable node, unstable node, saddle, stable focus, unstable focus, center.
````

## Response

Determinant = 2 − 6 = −4 < 0, so saddle.

**saddle**
