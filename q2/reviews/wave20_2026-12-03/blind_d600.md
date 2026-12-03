# Blind second-model solve: q2 d600

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
A discrete-time unity negative-feedback loop has open-loop transfer function $L(z)=\dfrac{K(z+1)}{(z-1)(z-0.5)}$ with sample period $T=0.1$ s, and $K>0$ is small enough that the loop is stable. Give the steady-state error $e[k]=r[k]-y[k]$ to the unit ramp $r[k]=kT$ as an expression in $K$.
````

## Response

$$e_{ss}=\frac{T}{K_v}=\frac{0.1}{4K}=\boxed{\dfrac{1}{40K}=\dfrac{0.025}{K}}$$

This holds for $0<K<0.5$, which is the range where the loop is stable.

**Error transform.** With $R(z)=\dfrac{Tz}{(z-1)^2}$ for the ramp $r[k]=kT$, the error is

$$E(z)=\frac{R(z)}{1+L(z)}$$

**Final value theorem.**

$$e_{ss}=\lim_{z\to1}(z-1)E(z)=\lim_{z\to1}\frac{Tz}{(z-1)\big(1+L(z)\big)}=\frac{T}{\lim_{z\to1}(z-1)L(z)}=\frac{T}{K_v}$$

**Velocity constant.**

$$K_v=\lim_{z\to1}(z-1)L(z)=\lim_{z\to1}\frac{K(z+1)}{z-0.5}=\frac{2K}{0.5}=4K$$

Substituting $T=0.1$ gives the result above.

**Stability check.** The characteristic polynomial is $z^2+(K-1.5)z+(0.5+K)$. The Jury conditions are:
- $P(1)=2K>0$
- $P(-1)=3>0$
- $|0.5+K|<1$

Together these give $0<K<0.5$.
