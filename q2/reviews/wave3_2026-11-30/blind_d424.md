# Blind second-model solve: q2 d424

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
A designer wants a closed loop that behaves as a standard second-order system (two complex poles, no zeros, unit DC gain) and whose unit step response overshoots its final value by exactly 3 percent. What damping ratio $\zeta$ must the closed-loop poles have? Give $\zeta$ to 4 significant figures.
````

## Response

**ζ ≈ 0.7448**

For a standard second-order system with no zeros and unit DC gain, the percent overshoot depends only on ζ:

$$M_p = e^{-\zeta\pi/\sqrt{1-\zeta^2}}$$

Solving for ζ gives:

$$\zeta = \frac{-\ln M_p}{\sqrt{\pi^2 + (\ln M_p)^2}}$$

With $M_p = 0.03$:

- $\ln(0.03) = -3.506558$
- $(\ln 0.03)^2 = 12.29595$
- $\pi^2 + (\ln 0.03)^2 = 9.86960 + 12.29595 = 22.16555$
- $\sqrt{22.16555} = 4.708031$

$$\zeta = \frac{3.506558}{4.708031} \approx 0.744804$$

To 4 significant figures, **ζ = 0.7448**.
