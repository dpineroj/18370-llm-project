# Blind second-model solve: q3 d281

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
The plant $G(s)=\dfrac{1}{(s+1)(s+3)}$ (time in seconds) is driven through a zero-order hold, and its output is sampled by an ideal sampler synchronized with the hold, with sampling period $T=0.2$ s. The resulting pulse transfer function $G(z)$ from the hold input sequence to the sampled output has exactly one finite zero. Find that zero. Give it as a single real number to 4 significant figures.
````

## Response

**z ≈ −0.7661**

**Step 1 – ZOH pulse transfer function.** With a zero-order hold,

$$G(z) = (1-z^{-1})\,\mathcal{Z}\!\left\{\frac{G(s)}{s}\right\}.$$

**Step 2 – Partial fractions.**

$$\frac{1}{s(s+1)(s+3)} = \frac{1/3}{s} - \frac{1/2}{s+1} + \frac{1/6}{s+3}$$

**Step 3 – Z-transform.** Let $a = e^{-T} = e^{-0.2}$ and $b = e^{-3T} = e^{-0.6}$. Then

$$G(z) = \frac13 - \frac12\,\frac{z-1}{z-a} + \frac16\,\frac{z-1}{z-b}.$$

**Step 4 – Combine over the common denominator $(z-a)(z-b)$.** Multiplying the numerator by 6 gives

$$2(z-a)(z-b) - 3(z-1)(z-b) + (z-1)(z-a).$$

- The $z^2$ terms cancel, since $2 - 3 + 1 = 0$.
- The coefficient of $z$ is $2 - 3a + b$.
- The constant term is $2ab - 3b + a$.

So the numerator is first order and

$$z_0 = -\frac{2ab - 3b + a}{2 - 3a + b}.$$

**Step 5 – Numerical values.**

- $a = 0.818731$
- $b = 0.548812$
- $ab = e^{-0.8} = 0.449329$

The numerator is $2ab - 3b + a = 0.0709538$.

The denominator is $2 - 3a + b = 0.0926194$.

$$z_0 = -\frac{0.0709538}{0.0926194} \approx -0.7661$$
