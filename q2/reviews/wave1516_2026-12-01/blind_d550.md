# Blind second-model solve: q2 d550

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
Claim: for the standard second-order system $\dfrac{\omega_{n}^{2}}{s^{2}+2\zeta\omega_{n}s+\omega_{n}^{2}}$ with fixed $0<\zeta<1$, doubling $\omega_{n}$ halves the percent overshoot of the unit step response. Is the claim true or false? Answer true or false.
````

## Response

**False.** Percent overshoot depends only on the damping ratio:

$$\%OS = 100\, e^{-\zeta\pi/\sqrt{1-\zeta^2}}$$

This formula has no $\omega_n$ in it. With $\zeta$ fixed, doubling $\omega_n$ leaves the overshoot unchanged.

What doubling $\omega_n$ does change is the timing. The response becomes twice as fast: peak time, settling time and rise time are all halved.
