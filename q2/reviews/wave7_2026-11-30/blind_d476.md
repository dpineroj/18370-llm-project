# Blind second-model solve: q2 d476

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
Consider $\dot x=f(x)$ with $f$ continuously differentiable and an equilibrium $x^{*}$ with $f(x^{*})=0$. Claim: if every eigenvalue of the Jacobian at the equilibrium has negative real part, the equilibrium is locally asymptotically stable. Is the claim true or false? Answer true or false.
````

## Response

True. This is Lyapunov's indirect method (linearization). If every eigenvalue of the Jacobian $Df(x^*)$ has negative real part, the equilibrium $x^*$ is locally asymptotically stable. In fact it is locally exponentially stable.
