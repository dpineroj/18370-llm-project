# Blind second-model solve: q2 d488

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
A state-space model $\dot x=Ax+Bu$, $y=Cx+Du$ is rewritten in new coordinates $z=Tx$ with an invertible matrix $T$. Claim: under this change of coordinates, the eigenvalues of the state matrix change. Is the claim true or false? Answer true or false.
````

## Response

**False.** With $z = Tx$, the new state matrix is $\tilde A = TAT^{-1}$, a similarity transform of $A$. Similar matrices have the same characteristic polynomial:

$$\det(\lambda I - TAT^{-1}) = \det\big(T(\lambda I - A)T^{-1}\big) = \det(\lambda I - A),$$

so the eigenvalues (the system poles) stay the same. The eigenvectors do change, and $B$, $C$ become $TB$ and $CT^{-1}$, while $D$ is unchanged.
