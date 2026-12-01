# Blind second-model solve: q2 d502

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
Claim: a linear system $\dot x=Ax$ can have at most one isolated equilibrium point, whereas a nonlinear system $\dot x=f(x)$ can have several (an isolated equilibrium is one with a neighborhood containing no other equilibrium). Is the claim true or false? Answer true or false.
````

## Response

**True.**

The equilibria of $\dot x = Ax$ are exactly the solutions of $Ax = 0$, which form the null space of $A$.

- **If $A$ is nonsingular:** the only equilibrium is $x = 0$, and it is isolated.
- **If $A$ is singular:** the equilibria form a subspace of dimension at least 1. Every neighborhood of any equilibrium then contains other equilibria, so none of them is isolated.

So a linear system has at most one isolated equilibrium. A nonlinear system can have several. For example, $\dot x = x - x^3$ has isolated equilibria at $x = 0$, $x = 1$ and $x = -1$.
