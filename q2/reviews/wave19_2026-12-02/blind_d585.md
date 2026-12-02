# Blind second-model solve: q2 d585

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
The plant $G(s)=\dfrac{K}{s+a}$ (with $K,a>0$) is in a negative-feedback loop whose sensor has constant gain $h>0$, and the reference passes through a constant prefilter $N$ before the summing junction (plant input $=Nr-hy$). Assuming the loop is stable, give the value of $N$ that makes the closed-loop DC gain from $r$ to $y$ equal to 1, as an expression in $K$, $a$ and $h$.
````

## Response

$$N=\frac{a+hK}{K}=h+\frac{a}{K}$$

**Closed-loop transfer function.** The plant input is $u = Nr - hy$ and $y = G(s)\,u$. Substituting gives $y = G(Nr - hy)$, so

$$\frac{Y(s)}{R(s)} = \frac{N\,G(s)}{1+h\,G(s)} = \frac{NK}{s+a+hK}.$$

**DC gain.** Setting $s=0$ gives

$$\frac{Y}{R}\Big|_{s=0} = \frac{NK}{a+hK}.$$

**Condition.** Setting this DC gain equal to 1 gives $NK = a + hK$, which yields the value of $N$ above.
