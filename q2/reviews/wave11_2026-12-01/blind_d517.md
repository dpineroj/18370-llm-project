# Blind second-model solve: q2 d517

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
Find the sequence $x[k]$, $k\geq0$, whose z-transform is $X(z)=\dfrac{z}{(z-1)(z-0.5)}$. Give $x[k]$ as a closed-form expression in $k$.
````

## Response

$$x[k] = 2\left(1 - 0.5^{k}\right), \qquad k \ge 0$$

**Partial fractions on $X(z)/z$:**

$$\frac{X(z)}{z} = \frac{1}{(z-1)(z-0.5)} = \frac{A}{z-1} + \frac{B}{z-0.5}$$

- $A = \left.\dfrac{1}{z-0.5}\right|_{z=1} = 2$
- $B = \left.\dfrac{1}{z-1}\right|_{z=0.5} = -2$

Multiplying back by $z$:

$$X(z) = \frac{2z}{z-1} - \frac{2z}{z-0.5}$$

**Inverse transform:** Use $\dfrac{z}{z-a} \leftrightarrow a^k u[k]$ term by term:

$$x[k] = 2\left(1 - 0.5^{k}\right)u[k]$$

**Check:**
- $x[0] = 0$, which matches the initial value theorem, since $\lim_{z\to\infty} X(z) = 0$.
- $x[1] = 1$, which matches long division, since $X(z) = z^{-1} + 1.5z^{-2} + \dots$
- $x[k] \to 2$ as $k \to \infty$, which matches the final value theorem.
