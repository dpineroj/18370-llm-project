# Blind second-model solve: q2 d464

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
A plant $P(s)=\dfrac{3}{s^{2}+2s+4}$ is controlled in unity negative feedback by a controller $C(s)$, and the gains are such that the closed loop is stable. Claim: with $C(s)=k_{p}+k_{i}/s$ and $k_{i}\neq 0$, a constant disturbance added at the plant input causes zero steady-state change in the output. Is the claim true or false? Answer true or false.
````

## Response

**True.**

The transfer function from a plant-input disturbance $D(s)$ to the output $Y(s)$ is

$$\frac{Y(s)}{D(s)} = \frac{P(s)}{1+P(s)C(s)}, \qquad C(s)=\frac{k_p s + k_i}{s}.$$

Substituting $P(s)$ and $C(s)$ and simplifying gives

$$\frac{Y(s)}{D(s)} = \frac{3s}{s(s^2+2s+4) + 3(k_p s + k_i)}.$$

For a step disturbance $D(s)=d/s$, the closed loop is stable, so the Final Value Theorem applies:

$$y_{ss} = \lim_{s\to 0} s\cdot\frac{3s}{s(s^2+2s+4)+3(k_p s+k_i)}\cdot\frac{d}{s} = \frac{0}{3k_i} = 0 \quad (k_i \neq 0).$$

The integrator places a zero at $s=0$ in the disturbance-to-output transfer function. This rejects any constant input disturbance completely in steady state.
