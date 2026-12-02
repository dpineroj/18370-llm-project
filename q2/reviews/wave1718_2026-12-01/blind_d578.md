# Blind second-model solve: q2 d578

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
The plant $P(s)=\dfrac{3}{(s+4)(s+1)}$ has no zeros. What is the smallest number of integrators (poles at $s=0$) that a controller $C(s)$ must contain so that the unity-feedback loop, if stable, tracks a unit step with zero steady-state error? Answer with exactly one of: 0, 1, 2, 3.
````

## Response

**1**

The plant is type 0, since it has no poles at $s=0$. For a unit step, the steady-state error is $e_{ss} = \dfrac{1}{1+K_p}$.

- With no integrator in $C(s)$, $K_p = \lim_{s\to 0} C(s)P(s)$ is finite. For example, if $C(s)=K$, then $K_p = 3K/4$, so the error is $\dfrac{1}{1+3K/4} \neq 0$.
- With one integrator in $C(s)$, the loop $L(s)=C(s)P(s)$ becomes type 1. Then $K_p \to \infty$ and $e_{ss}=0$, provided the closed loop is stable. The plant has no zero at $s=0$ to cancel the integrator, so a single integrator is enough.
