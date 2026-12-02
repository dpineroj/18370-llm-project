# Blind second-model solve: q2 d545

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
The scalar system $\dot x=-x^{2}+u$ is held at the equilibrium produced by the constant input $u_{0}>0$, with $x_{0}>0$. Give the coefficient $a$ of the linearized model $\delta\dot x=a\,\delta x+\delta u$ as an expression in $u_{0}$.
````

## Response

Equilibrium: $0 = -x_0^2 + u_0 \Rightarrow x_0 = \sqrt{u_0}$ (positive root).

Linearize: $\dfrac{\partial}{\partial x}(-x^2+u)\big|_{x_0} = -2x_0$, so

$$a = -2\sqrt{u_0}$$

(The input coefficient is $\partial f/\partial u = 1$, matching the given form; since $a<0$, the equilibrium is locally stable.)
