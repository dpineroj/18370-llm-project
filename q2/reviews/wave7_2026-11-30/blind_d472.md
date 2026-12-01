# Blind second-model solve: q2 d472

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
Is the equilibrium $x=0$ of the scalar system $\dot x=-x^{3}$ asymptotically stable? Answer true or false.
````

## Response

**True.** The equilibrium $x=0$ is globally asymptotically stable, but not exponentially stable.

- **Lyapunov argument:** Take $V(x)=\tfrac12 x^2$. Then $\dot V = x\dot x = -x^4 < 0$ for all $x\neq 0$.
- **Explicit solution:** $x(t)=\dfrac{x_0}{\sqrt{1+2x_0^2 t}}$, which goes to $0$ for every $x_0$.

Linearization doesn't settle it, because the Jacobian at $0$ is $0$. The decay rate is $\sim 1/\sqrt{t}$, which is why the stability is not exponential.
