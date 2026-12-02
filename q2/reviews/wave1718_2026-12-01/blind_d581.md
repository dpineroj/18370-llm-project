# Blind second-model solve: q2 d581

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
A mass $m$ moves on a line with viscous damping $b$ (friction force $-b\dot x$) and no spring. Initially at rest at $x=0$, it receives a force impulse of strength $I$ (units N$\cdot$s) at $t=0$. Give its final position $\lim_{t\to\infty}x(t)$ as an expression in $m$, $b$ and $I$.
````

## Response

**Final position:** $\displaystyle \lim_{t\to\infty} x(t) = \frac{I}{b}$

**Derivation**

1. The impulse gives the mass an initial velocity $v_0 = I/m$.
2. After $t=0$ the equation of motion is $m\dot v = -bv$. Its solution is $v(t) = \frac{I}{m}e^{-bt/m}$.
3. Integrating from rest at $x=0$:
$$x(t) = \frac{I}{b}\left(1 - e^{-bt/m}\right) \;\longrightarrow\; \frac{I}{b}.$$

The result does not depend on $m$. You can also see this directly: integrate $m\dot v + bv = I\delta(t)$ over all time. The change in momentum is zero, since the mass starts and ends at rest. That leaves $b\,\Delta x = I$.
