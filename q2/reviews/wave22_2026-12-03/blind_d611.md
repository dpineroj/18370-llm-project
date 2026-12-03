# Blind second-model solve: q2 d611

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
Two state-space realizations of the same single-input, single-output system are related by the similarity transformation $x=Tz$ with $T$ invertible. Claim: the two realizations have the same characteristic polynomial and the same input matrix $B$. Is the claim true or false?
````

## Response

**False.**

With $x = Tz$, the original system $\dot{x} = Ax + Bu,\; y = Cx + Du$ becomes

$$
\dot{z} = T^{-1}AT\,z + T^{-1}B\,u, \qquad y = CT\,z + D\,u
$$

so $\bar A = T^{-1}AT$, $\bar B = T^{-1}B$, $\bar C = CT$, and $\bar D = D$.

- **Characteristic polynomial: same.**
  $\det(sI - T^{-1}AT) = \det\!\big(T^{-1}(sI - A)T\big) = \det(sI - A)$. So the eigenvalues are unchanged, and so is the transfer function $\bar C(sI-\bar A)^{-1}\bar B + \bar D = C(sI-A)^{-1}B + D$.
- **Input matrix: generally different.**
  $\bar B = T^{-1}B$, which equals $B$ only in special cases, such as $T = I$ or $B$ being an eigenvector of $T$ with eigenvalue 1. For example, if $T = 2I$, then $\bar B = \tfrac12 B \neq B$.

The first half of the claim holds, but the second half does not, so the claim as a whole is false.
