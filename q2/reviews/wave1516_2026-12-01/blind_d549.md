# Blind second-model solve: q2 d549

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
Give the unit-step response $y(t)$, $t\geq0$, of $G(s)=\dfrac{1}{(s+a)^{2}}$ with $a>0$ (initially at rest) as an expression in $t$ and $a$.
````

## Response

$$y(t)=\frac{1}{a^{2}}\Big[\,1-(1+at)\,e^{-at}\Big],\qquad t\ge 0$$

**Derivation**

With a unit-step input $U(s)=1/s$, the output is

$$Y(s)=\frac{1}{s\,(s+a)^2}=\frac{A}{s}+\frac{B}{s+a}+\frac{C}{(s+a)^2}$$

The coefficients are:

- $A = \left.\dfrac{1}{(s+a)^2}\right|_{s=0} = \dfrac{1}{a^2}$
- $C = \left.\dfrac{1}{s}\right|_{s=-a} = -\dfrac{1}{a}$
- $B = \left.\dfrac{d}{ds}\dfrac{1}{s}\right|_{s=-a} = -\dfrac{1}{s^2}\Big|_{s=-a} = -\dfrac{1}{a^2}$

Taking the inverse Laplace transform term by term:

$$y(t)=\frac{1}{a^2}-\frac{1}{a^2}e^{-at}-\frac{t}{a}e^{-at}$$

This rearranges to the result above.

**Checks**

- $y(0)=0$, as expected for a system initially at rest.
- $y(\infty)=1/a^2=G(0)$, which matches the DC gain.
