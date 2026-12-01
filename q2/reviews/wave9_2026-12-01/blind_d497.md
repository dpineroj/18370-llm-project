# Blind second-model solve: q2 d497

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
What is the system type of the unity-feedback loop with $L(s)=\dfrac{2s(s+1)}{s^{3}(s+3)}$? Answer with exactly one of: 0, 1, 2, 3.
````

## Response

**2**

The type is the number of free integrators (poles at the origin) left in L(s) once common factors cancel. The s in the numerator cancels one power of s in the denominator:

$$L(s)=\frac{2s(s+1)}{s^{3}(s+3)}=\frac{2(s+1)}{s^{2}(s+3)}$$

That leaves two poles at the origin, so the unity-feedback loop is type 2.
