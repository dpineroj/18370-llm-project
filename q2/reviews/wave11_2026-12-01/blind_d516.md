# Blind second-model solve: q2 d516

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
The plant $P(s)=\dfrac{5}{s(s+1)}$ is in a unity negative-feedback loop. Which of the following is the simplest controller that gives zero steady-state error to a unit step reference, assuming its gains are chosen so that the loop is stable? Answer with exactly one of: P, PD, PI.
````

## Response

Type 1 plant already has an integrator; P control gives zero step error.

**P**
