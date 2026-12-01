# Blind second-model solve: q2 d522

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
A unity negative-feedback loop with $L(s)=\dfrac{10(s+2)}{s^{2}(s+5)}$ is driven by the unit step $r(t)=1$, for $t\geq0$. Is the steady-state tracking error zero, finite and nonzero, or unbounded? Answer with exactly one of: zero, finite nonzero, unbounded.
````

## Response

**zero**

The loop is **closed-loop stable**, so the final-value theorem applies:

- Characteristic equation: $s^2(s+5) + 10(s+2) = s^3 + 5s^2 + 10s + 20 = 0$
- Routh test for a cubic: all coefficients are positive, and $5\cdot10 = 50 > 20$. So all closed-loop poles are in the left half-plane.

The **steady-state error is zero** because $L(s)$ has two integrators (a type-2 system):

$$e_{ss} = \lim_{s\to0}\frac{1}{1+L(s)} = 0, \qquad \text{since } K_p = \lim_{s\to 0} L(s) = \infty.$$
