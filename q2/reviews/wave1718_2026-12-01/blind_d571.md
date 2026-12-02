# Blind second-model solve: q2 d571

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
The system $G(s)=\dfrac{3}{s+3}$, initially at rest, receives a unit step applied at $t=1$ s ($u(t)=1$ for $t\geq1$ and $0$ before). Give the exact value of the output at $t=2$ s.
````

## Response

y(t) = 1 - e^{-3(t-1)} for t≥1. At t=2: 1 - e^{-3} ≈ 0.9502.

**y(2) = 1 − e^{−3} ≈ 0.9502**

The step response of G(s) = 3/(s+3) is 1 − e^{−3t}. Because the step starts at t = 1, the output is shifted by 1 s: y(t) = 1 − e^{−3(t−1)} for t ≥ 1. Setting t = 2 gives the value above.
