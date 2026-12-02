# Blind second-model solve: q2 d534

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
The plant $G(s)=\dfrac{K}{s+a}$ is placed in a positive-feedback loop with constant feedback gain $h$: the plant input is the reference $r$ plus $h\,y$. Give $Y(s)/R(s)$ as a simplified rational expression in $s$, $K$, $a$ and $h$.
````

## Response

Y = G(R + hY) ⇒ Y/R = G/(1 − hG) = K/(s + a − hK).

$$\frac{Y(s)}{R(s)}=\frac{K}{s+a-hK}$$

**Derivation:**

1. The plant input is $R + hY$, so $Y = G(s)\,(R + hY)$.
2. Collecting the $Y$ terms gives $Y\,(1 - hG) = G\,R$.
3. So $\dfrac{Y}{R} = \dfrac{G}{1 - hG}$.
4. Substituting $G(s) = \dfrac{K}{s+a}$ and multiplying numerator and denominator by $(s+a)$:

$$\frac{Y}{R} = \frac{\dfrac{K}{s+a}}{1 - \dfrac{hK}{s+a}} = \frac{K}{s+a-hK}$$

The closed-loop pole is at $s = hK - a$. The loop is stable only if $hK < a$.
