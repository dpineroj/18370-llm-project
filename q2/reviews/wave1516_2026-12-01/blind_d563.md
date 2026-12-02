# Blind second-model solve: q2 d563

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
For the unity-feedback loop $L(s)=\dfrac{K}{(s+1)^{3}}$, the gain $K>0$ is chosen so that the gain margin is exactly $2$ (as a ratio, not in dB). What is the resulting steady-state error to a unit step reference? Give the exact value.
````

## Response

**Steady-state error = 1/5**

**1. Find the phase crossover frequency.** The phase of $L(j\omega)$ is $-3\arctan\omega$. Setting this equal to $-180^\circ$:

$$\arctan\omega = 60^\circ \;\Rightarrow\; \omega_{pc} = \sqrt{3}.$$

**2. Find the magnitude at that frequency.**

$$|L(j\sqrt{3})| = \frac{K}{(1+3)^{3/2}} = \frac{K}{8}.$$

**3. Set the gain margin to 2.** The gain margin is the reciprocal of this magnitude:

$$\text{GM} = \frac{8}{K} = 2 \;\Rightarrow\; K = 4.$$

**4. Compute the steady-state error.** The loop has no integrator (type 0), so the position error constant is $K_p = L(0) = K = 4$. For a unit step reference:

$$e_{ss} = \frac{1}{1+K_p} = \frac{1}{1+4} = \frac{1}{5}.$$
