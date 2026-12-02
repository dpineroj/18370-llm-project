# Blind second-model solve: q2 d552

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
Claim: in a PID loop around a strictly proper plant, applying the derivative term to the measured output $y$ instead of to the error $e=r-y$ (with the same gains) removes the impulse-like spike (derivative kick) in the control signal at the moment of the step. Is the claim true or false? Answer true or false.
````

## Response

**True.**

With derivative on error, the derivative term is $K_d\,\dot e = K_d(\dot r - \dot y)$. A step in $r$ makes $\dot r$ an impulse, so the control signal gets an impulse-like spike. This is the derivative kick.

With derivative on measurement, the term becomes $-K_d\,\dot y$, and the reference no longer passes through the derivative. Because the plant is strictly proper, $y$ is continuous and cannot jump in response to a step in $u$. So $\dot y$ contains no impulse, and the spike disappears.

The proportional term $K_p(r-y)$ still causes a finite step change in $u$ at the moment of the step, but that is a jump, not an impulse.
