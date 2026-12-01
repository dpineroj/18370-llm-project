# Blind second-model solve: q2 d454

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
The plant $P(s)=\dfrac{1}{s+1}$ (time in seconds) is driven through a zero-order hold and sampled every $T=0.1$ s. A discrete proportional controller $u[k]=K\,e[k]$ with $e[k]=r[k]-y[k]$ closes the loop. Find the gain $K$ that places the closed-loop pole at $z=0.4$. Give $K$ as an exact expression.
````

## Response

$$K=\frac{e^{-0.1}-0.4}{1-e^{-0.1}}\approx 5.305$$

**1. Discretize the plant with a zero-order hold.**

$$G(z)=\frac{1-e^{-T}}{z-e^{-T}}=\frac{1-e^{-0.1}}{z-e^{-0.1}}$$

**2. Find the closed-loop characteristic equation.**

$$1+K\,G(z)=0 \;\Rightarrow\; z-e^{-0.1}+K\,(1-e^{-0.1})=0$$

This gives a single closed-loop pole at

$$z=e^{-0.1}-K\,(1-e^{-0.1})$$

**3. Set the pole equal to 0.4 and solve for K.**

$$e^{-0.1}-K(1-e^{-0.1})=0.4$$

$$K=\frac{e^{-0.1}-0.4}{1-e^{-0.1}}$$

**Numerically:** $e^{-0.1}\approx 0.904837$, so $K\approx \dfrac{0.504837}{0.095163}\approx 5.305$.
