# Blind second-model solve: q2 d438

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
The plant $P(s)=\dfrac{3}{s}$ (time in seconds) is driven through a zero-order hold and its output is sampled every $T$ seconds by a sampler synchronized with the hold. A discrete proportional controller $u[k]=1.5\,e[k]$ with $e[k]=r[k]-y[k]$ closes the loop. Find the supremum of the sampling periods $T>0$ for which the sampled closed loop is stable. Give it in seconds as an exact number.
````

## Response

**$T_{\sup} = \dfrac{4}{9}\ \text{s}$**

1. **Discretize the plant with the zero-order hold.** Over one period the hold keeps $u$ constant, and the plant is an integrator with gain 3. So the output grows by $3T\,u[k]$:
$$y[k+1] = y[k] + 3T\,u[k] \quad\Longrightarrow\quad G(z) = \frac{3T}{z-1}.$$

2. **Close the loop.** Substitute $u[k] = 1.5\,(r[k]-y[k])$:
$$y[k+1] = (1 - 4.5T)\,y[k] + 4.5T\,r[k].$$
The characteristic equation is $z - 1 + 4.5T = 0$, so the single closed-loop pole is
$$z = 1 - 4.5T.$$

3. **Apply the stability condition.** The loop is stable when the pole is strictly inside the unit circle:
$$|1 - 4.5T| < 1 \;\Longrightarrow\; 0 < T < \frac{2}{4.5} = \frac{4}{9}.$$

At $T = 4/9$ s the pole reaches $z = -1$ and the loop is marginally stable, so $4/9$ s is the supremum.
