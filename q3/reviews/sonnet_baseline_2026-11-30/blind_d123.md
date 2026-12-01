# Blind second-model solve: q3 d123

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
A system has transfer function
$$
G(s)=\dfrac{-3(s-2)}{(s+0.5)(s+4)(s+5)}
$$
with time in seconds. Its unit step response from zero initial conditions has the form $y(t)=c_{0}+c_{1}e^{-0.5t}+c_{2}e^{-4t}+c_{3}e^{-5t}$ for $t\geq 0$. Find the coefficient $c_{2}$. Give it as a single number to 4 significant figures.
````

## Response

$$c_2 \approx 1.286$$

Here is the working.

The step response has Laplace transform
$$
Y(s)=\frac{G(s)}{s}=\frac{-3(s-2)}{s(s+0.5)(s+4)(s+5)}.
$$

The coefficient $c_2$ is the residue of $Y(s)$ at the pole $s=-4$:
$$
c_2=\left.(s+4)Y(s)\right|_{s=-4}=\left.\frac{-3(s-2)}{s(s+0.5)(s+5)}\right|_{s=-4}.
$$

Substituting $s=-4$:
- Numerator: $-3(-4-2)=18$
- Denominator: $(-4)(-3.5)(1)=14$

So
$$
c_2=\frac{18}{14}=\frac{9}{7}\approx 1.286.
$$
