# Blind second-model solve: q2 d587

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
A stable plant $P(s)=\dfrac{3}{s+2}$ is in unity negative feedback with the PI controller $C(s)=k_{p}+\dfrac{k_{i}}{s}$, and the gains $k_{p},k_{i}>0$ make the loop stable. With the reference held at zero, a unit step load disturbance is added at the plant input. Give $\int_{0}^{\infty}e(t)\,dt$, where $e=r-y$, as an expression in $k_{p}$ and $k_{i}$.
````

## Response

$$\int_0^\infty e(t)\,dt=-\frac{1}{k_i}$$

The integral depends only on $k_i$, not on $k_p$.

**Derivation**

With $r=0$, $e=-y$. A disturbance $d$ at the plant input gives

$$Y(s)=\frac{P(s)}{1+P(s)C(s)}\,D(s),\qquad D(s)=\frac1s.$$

So

$$E(s)=-\frac{P(s)}{s\,\big(1+P(s)C(s)\big)}=-\frac{P(s)}{s+P(s)\,(k_p s+k_i)}.$$

Since $E(s)=\int_0^\infty e(t)\,e^{-st}\,dt$, the integral we want is $E(0)$. This is valid because the closed loop is stable and the integral action drives $e(t)\to 0$, so the integral converges.

At $s=0$, $P(0)=3/2$, so

$$E(0)=-\frac{P(0)}{P(0)\,k_i}=-\frac{1}{k_i}.$$

**Interpretation:** At steady state the integrator must output $-1$ to cancel the unit disturbance. Since that output equals $k_i\int e\,dt$, we need $\int_0^\infty e\,dt=-1/k_i$.
