# Blind second-model solve: q2 d521

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
Can the discrete-time transfer function $H(z)=\dfrac{z^{2}-z}{z-0.3}$ be implemented by a causal system, one whose output at step $k$ depends only on inputs up to step $k$? Answer true or false.
````

## Response

**False.** A causal implementation is not possible.

For a rational discrete-time transfer function to be causal, it must be proper: the numerator degree cannot exceed the denominator degree. Here the numerator has degree 2 and the denominator has degree 1, so $H(z)$ is improper.

You can see this directly from the difference equation:

$$Y(z)(z-0.3) = (z^2 - z)U(z) \;\Rightarrow\; y(k+1) - 0.3\,y(k) = u(k+2) - u(k+1)$$

Shifting the index back by one step gives

$$y(k) = 0.3\,y(k-1) + u(k+1) - u(k).$$

The output at step $k$ needs the future input $u(k+1)$. Equivalently, $H(z) \approx z$ as $z\to\infty$, so the impulse response is nonzero at $k=-1$.
