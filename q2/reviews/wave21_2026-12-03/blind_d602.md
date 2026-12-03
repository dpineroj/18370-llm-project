# Blind second-model solve: q2 d602

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
A stable unity negative-feedback loop has peak sensitivity $M_{s}=\max_{\omega}|1/(1+L(i\omega))|=2$. Using only this value, give the guaranteed lower bounds on the gain margin (as a ratio, not in dB) and on the phase margin (in degrees) as an ordered pair (gain margin bound, phase margin bound). Give exact values.
````

## Response

**Answer: (2, 2·arcsin(1/4) ≈ 28.96°)**

Since $|1+L(i\omega)| \ge 1/M_s$ at every frequency, the Nyquist curve of $L$ never enters the disk of radius $1/M_s = 1/2$ centred at $-1$. Both margins follow from this.

**Gain margin.** At the phase crossover, $L$ lies on the negative real axis at $-1/g_m$. Staying outside the disk requires $1 - 1/g_m \ge 1/M_s$. Therefore

$$g_m \ge \frac{M_s}{M_s-1} = 2.$$

**Phase margin.** At the gain crossover, $|L| = 1$ and $L = -e^{i\varphi_m}$. Then $|1+L| = 2\sin(\varphi_m/2)$, and this must be at least $1/M_s$. Therefore

$$\varphi_m \ge 2\arcsin\!\left(\frac{1}{2M_s}\right) = 2\arcsin\!\left(\tfrac14\right) = \frac{360}{\pi}\arcsin\!\left(\tfrac14\right)^\circ \approx 28.96^\circ.$$

These bounds are guaranteed, not exact margins: the actual margins can be larger.
