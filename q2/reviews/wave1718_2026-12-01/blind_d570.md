# Blind second-model solve: q2 d570

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
A plant $G$ is in a negative-feedback loop with sensor $H$ in the feedback path: the plant input is $r$ minus the sensor output. In addition, the reference $r$ is passed through a block $F$ and added directly to the plant output; the sensor measures the overall output $y$. Give $Y/R$ as a simplified expression in $G$, $H$ and $F$.
````

## Response

$$\frac{Y}{R} = \frac{G + F}{1 + GH}$$

**Derivation**

1. The plant input is the error $e = r - Hy$.
2. The output is the plant output plus the feedforward term:
$$y = G(r - Hy) + Fr$$
3. Collect the $y$ terms on the left:
$$y(1 + GH) = (G + F)\,r$$
4. Divide through:
$$\frac{Y}{R} = \frac{G + F}{1 + GH}$$
