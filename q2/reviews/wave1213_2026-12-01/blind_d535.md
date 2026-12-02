# Blind second-model solve: q2 d535

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
For the underdamped system $G(s)=\dfrac{\omega_{n}^{2}}{s^{2}+2\zeta\omega_{n}s+\omega_{n}^{2}}$ with $0<\zeta<1$ and $\omega_{n}>0$, give the time $t_{p}$ of the first peak of the unit step response, as an expression in $\zeta$ and $\omega_{n}$.
````

## Response

$$t_p = \frac{\pi}{\omega_n\sqrt{1-\zeta^2}} = \frac{\pi}{\omega_d}$$

where $\omega_d = \omega_n\sqrt{1-\zeta^2}$ is the damped natural frequency.

**Derivation:** The unit step response is

$$y(t) = 1 - \frac{e^{-\zeta\omega_n t}}{\sqrt{1-\zeta^2}}\sin(\omega_d t + \phi), \qquad \phi = \arccos\zeta.$$

Its derivative equals the impulse response:

$$\dot y(t) = \frac{\omega_n}{\sqrt{1-\zeta^2}}\, e^{-\zeta\omega_n t}\sin(\omega_d t).$$

This derivative is zero when $\sin(\omega_d t) = 0$, which gives $t = k\pi/\omega_d$. The first positive solution is $k = 1$, so $t_p = \pi/\omega_d$.
