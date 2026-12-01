# Blind second-model solve: q2 d485

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
The plant $P(s)=\dfrac{K}{s}$ is driven through a zero-order hold, and its output is sampled every $T$ seconds by a sampler synchronized with the hold. Give the pulse transfer function $P(z)$ from the hold input sequence to the sampled output as a simplified expression in $z$, $K$ and $T$.
````

## Response

$$P(z)=\frac{KT}{z-1}$$

**Derivation.** The zero-order-hold equivalent of the plant is

$$P(z)=(1-z^{-1})\,\mathcal{Z}\!\left\{\frac{P(s)}{s}\right\}=(1-z^{-1})\,\mathcal{Z}\!\left\{\frac{K}{s^2}\right\}.$$

The term $\dfrac{K}{s^2}$ is the transform of the ramp $Kt$. Sampled every $T$ seconds it gives

$$\mathcal{Z}\{KkT\}=\frac{KTz}{(z-1)^2}.$$

Substituting this into the first expression:

$$P(z)=\frac{z-1}{z}\cdot\frac{KTz}{(z-1)^2}=\frac{KT}{z-1}.$$

**Check.** In the time domain this is $y[k+1]=y[k]+KT\,u[k]$. That matches integrating a constant input $u[k]$ over one sampling period.
