# Blind second-model solve: q2 d487

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
The plant $P(s)=\dfrac{2}{(s-3)(s+2)}$ is controlled by $C(s)=\dfrac{2(s-3)}{s+3}$ in unity negative feedback; the controller zero exactly cancels the plant pole at $s=3$, and $PC/(1+PC)$ has all its poles in the open left half-plane. Claim: this feedback loop is internally stable. Is the claim true or false? Answer true or false.
````

## Response

False. Unstable pole-zero cancellation means P/(1+PC) has a pole at s=3. Check: PC = 4/((s+2)(s+3)), 1+PC denominators fine, but P/(1+PC) = 2(s+3)/((s-3)[(s+2)(s+3)+4]) — unstable.

**False.** Not internally stable.

Cancelling an unstable plant pole at s = 3 with a controller zero hides that pole from the reference-to-output map. It is still present in other closed-loop transfer functions.

1. The loop gain is PC = 4/((s+2)(s+3)). So T = PC/(1+PC) = 4/(s² + 5s + 10), which is stable.
2. The transfer function from an input disturbance to the output is P/(1+PC):

  P/(1+PC) = 2(s+3) / [(s−3)(s² + 5s + 10)]

3. This has a pole at s = 3, so it is unstable.

Internal stability requires all four closed-loop transfer functions (T, S, PS, CS) to be stable. PS is not, so the loop is not internally stable.
