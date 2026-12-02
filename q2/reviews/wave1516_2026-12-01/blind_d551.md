# Blind second-model solve: q2 d551

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
Claim: for a full-order Luenberger observer $\dot{\hat x}=A\hat x+Bu+L(y-C\hat x)$ of the exactly known plant $\dot x=Ax+Bu$, $y=Cx$, the estimation error $e=x-\hat x$ obeys $\dot e=(A-LC)e$ whatever the input $u(t)$ is. Is the claim true or false? Answer true or false.
````

## Response

**True.**

Subtract the observer equation from the plant equation:

$$\dot e = \dot x - \dot{\hat x} = (Ax + Bu) - \big(A\hat x + Bu + L(Cx - C\hat x)\big) = (A - LC)e.$$

The $Bu$ terms cancel exactly because the plant is known exactly and the observer receives the same input. So the error dynamics do not depend on $u(t)$.

If $(A, C)$ is observable, $L$ can be chosen to place the eigenvalues of $A - LC$ anywhere. The error then decays at the chosen rate for any input.
