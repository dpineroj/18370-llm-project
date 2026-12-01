# Blind second-model solve: q2 d470

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
The continuous controller $C(s)=\dfrac{2}{s+1}$ is discretized with the backward-Euler substitution $s=\dfrac{z-1}{Tz}$, where $T>0$ is the sampling period. Give the resulting $C(z)$ as a single simplified rational expression in $z$ and $T$.
````

## Response

$$C(z)=\frac{2Tz}{(1+T)z-1}$$

Substitute $s=\dfrac{z-1}{Tz}$ into $C(s)$:

$$C(z)=\frac{2}{\frac{z-1}{Tz}+1}$$

Write the denominator over $Tz$:

$$\frac{z-1}{Tz}+1=\frac{z-1+Tz}{Tz}=\frac{(1+T)z-1}{Tz}$$

Then invert and multiply by 2:

$$C(z)=\frac{2Tz}{(1+T)z-1}$$

The equivalent form in $z^{-1}$ is $C(z)=\dfrac{2T}{(1+T)-z^{-1}}$.
