# Blind second-model solve: q2 d501

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
For the root locus of $L(s)=\dfrac{K}{(s+a)(s+b)}$ with $b>a>0$ and $K>0$, give the gain $K$ at the breakaway point on the real axis as an expression in $a$ and $b$.
````

## Response

$$K_{\text{breakaway}} = \frac{(b-a)^2}{4}$$

**Breakaway point.** The closed-loop characteristic equation is $1 + L(s) = 0$, which gives

$$K = -(s+a)(s+b) = -\left(s^2 + (a+b)s + ab\right).$$

Setting $\dfrac{dK}{ds} = -(2s + a + b) = 0$ gives

$$s_b = -\frac{a+b}{2},$$

which is the midpoint between the two poles.

**Gain at that point.** At $s_b$:

- $s_b + a = \dfrac{a-b}{2}$
- $s_b + b = \dfrac{b-a}{2}$

Substituting into $K = -(s+a)(s+b)$:

$$K = -\left(\frac{a-b}{2}\right)\left(\frac{b-a}{2}\right) = \frac{(b-a)^2}{4}.$$
