# Blind second-model solve: q2 d537

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
Classify, in the Lyapunov sense, the equilibrium $\theta=\pi$ (pendulum pointing up) with $\dot\theta=0$ of the pendulum $\ddot\theta+4\sin\theta=0$. Answer with exactly one of: asymptotically stable, stable but not asymptotically stable, unstable.
````

## Response

**unstable**

Linearize about θ = π with φ = θ − π. Then sin θ = −sin φ ≈ −φ, which gives φ̈ − 4φ = 0. The eigenvalues are ±2, so one is positive and this is a saddle point. Because the equilibrium is hyperbolic, the linearization theorem shows the nonlinear equilibrium is also unstable.
