# Blind second-model solve: q2 d582

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
A stable first-order plant, initially at rest, has unit step response $y(t)=3(1-e^{-t})$ for $t\geq0$. The plant is then placed in a unity negative-feedback loop with no controller (controller gain 1). What is the time constant of the closed loop, in seconds? Give the exact value.
````

## Response

The closed-loop time constant is **τ = 1/4 s = 0.25 s**.

**Plant transfer function:** For a first-order step response $y(t)=K(1-e^{-t/\tau})$, read off $K = 3$ and $\tau = 1$ s. So

$$G(s) = \frac{3}{s+1}$$

**Closed loop with unity negative feedback:**

$$T(s) = \frac{G(s)}{1+G(s)} = \frac{3}{s+1+3} = \frac{3}{s+4} = \frac{3/4}{\tfrac{1}{4}s + 1}$$

The closed-loop pole is at $s=-4$, which gives $\tau_{cl} = \tfrac{1}{4}$ s. In general, feedback divides the time constant by $(1+K)$, so here $1/(1+3) = 1/4$ s.
