# Blind second-model solve: q2 d562

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
The stable discrete-time system $H(z)=\dfrac{0.5}{z-0.5}$ is driven by $u[k]=\cos(\pi k/4)$ for $k\geq0$. What is the amplitude of the steady-state output sinusoid? Give 4 significant figures.
````

## Response

The steady-state output amplitude is **0.6786**.

For a stable linear system driven by a sinusoid, the steady-state output is a sinusoid at the same frequency, with its amplitude scaled by $|H(e^{j\omega})|$.

**Step 1: Find the input frequency.** The input $\cos(\pi k/4)$ has $\omega = \pi/4$ and amplitude 1.

**Step 2: Evaluate the magnitude of the frequency response at $\omega = \pi/4$.**

$$
|H(e^{j\pi/4})| = \frac{0.5}{|e^{j\pi/4} - 0.5|}
$$

**Step 3: Compute the denominator.** Using $|e^{j\omega} - 0.5|^2 = 1 - \cos\omega + 0.25$:

$$
|e^{j\pi/4} - 0.5|^2 = 1.25 - \cos(\pi/4) = 1.25 - 0.70711 = 0.54289
$$

$$
|e^{j\pi/4} - 0.5| = \sqrt{0.54289} = 0.73682
$$

**Step 4: Compute the amplitude.** Since the input amplitude is 1:

$$
A = \frac{0.5}{0.73682} \approx \mathbf{0.6786}
$$
