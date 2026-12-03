# Blind second-model solve: q2 d608

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
For the unity negative-feedback loop with $L(s)=\dfrac{K}{s(s+3)^{2}}$, one value $K>0$ places two of the closed-loop poles at $s=-\frac{1}{2}\pm i\frac{\sqrt{15}}{2}$. Give the third closed-loop pole and that value of $K$ as an ordered pair (pole, $K$). Give exact values.
````

## Response

**(−5, 20)**

The closed-loop characteristic equation is $1 + L(s) = 0$:

$$s(s+3)^2 + K = s^3 + 6s^2 + 9s + K = 0.$$

The two given poles $s=-\tfrac12 \pm i\tfrac{\sqrt{15}}{2}$ have sum $-1$ and product $\tfrac14 + \tfrac{15}{4} = 4$. So they are the roots of the quadratic factor

$$s^2 + s + 4.$$

Let the third pole be $p$. Matching

$$(s^2 + s + 4)(s - p) = s^3 + 6s^2 + 9s + K$$

term by term:

- $s^2$: $1 - p = 6$, so $p = -5$.
- $s^1$: $4 - p = 9$. With $p=-5$ this gives $9$, which is consistent.
- $s^0$: $K = -4p = 20$.

As a direct check, $(s^2+s+4)(s+5) = s^3 + 6s^2 + 9s + 20$.

So the third closed-loop pole is $s = -5$ and $K = 20$.
