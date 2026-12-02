# Blind second-model solve: q2 d533

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
Claim: adding a left-half-plane zero at $s=-z$ ($z>0$) to the underdamped system $G(s)=\dfrac{\omega_{n}^{2}}{s^{2}+2\zeta\omega_{n}s+\omega_{n}^{2}}$ ($0<\zeta<1$), and rescaling so the DC gain stays 1, always reduces the percent overshoot of the unit step response. Is the claim true or false? Answer true or false.
````

## Response

**False.**

Adding a left-half-plane zero *increases* the percent overshoot; it does not reduce it.

With the DC gain kept at 1, the new transfer function is

$$G_z(s)=\frac{\omega_n^2}{z}\cdot\frac{s+z}{s^2+2\zeta\omega_n s+\omega_n^2}=G(s)+\frac{1}{z}\,sG(s).$$

So the new unit step response is

$$y_z(t)=y(t)+\frac{1}{z}\,\dot y(t),$$

where $y(t)$ is the original step response.

The extra term $\frac{1}{z}\dot y(t)$ is the scaled impulse response of $G$. For an underdamped system it is positive from $t=0$ up to the original peak time $t_p$. This makes the response rise faster.

At the original peak time, $\dot y(t_p)=0$, so $y_z(t_p)=y(t_p)$. The new response therefore reaches at least the original peak value. Its actual maximum comes earlier and is higher. The overshoot is larger, and the increase is greater the closer the zero is to the origin (smaller $z$). As $z\to\infty$, the zero's effect vanishes and the overshoot returns to the original value.
