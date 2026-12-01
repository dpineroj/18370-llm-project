# Blind second-model solve: q2 d448

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
The loop $L(s)=\dfrac{K}{s(s+8)}$ is closed with unity negative feedback. The unit step response must overshoot its final value by at most 5 percent. The admissible gains form an interval $0<K\leq K_{\max}$. Find $K_{\max}$ to 4 significant figures.
````

## Response

$$K_{\max} \approx 33.60$$

**1. Closed-loop characteristic equation**

$$s^2 + 8s + K = 0$$

Comparing with $s^2 + 2\zeta\omega_n s + \omega_n^2$ gives $\omega_n = \sqrt{K}$ and $2\zeta\omega_n = 8$. Therefore

$$\zeta = \frac{4}{\sqrt{K}}$$

The closed loop has no zeros, so the standard second-order overshoot formula applies exactly.

**2. Overshoot limit**

The overshoot is $M_p = e^{-\pi\zeta/\sqrt{1-\zeta^2}}$. Setting $M_p = 0.05$ and solving for $\zeta$:

$$\zeta^2 = \frac{\ln^2(0.05)}{\pi^2 + \ln^2(0.05)} = \frac{8.97441}{9.86960 + 8.97441} \approx 0.476247$$

This gives $\zeta \approx 0.6901$.

**3. Maximum gain**

Overshoot rises as $\zeta$ falls, and $\zeta$ falls as $K$ grows. So the overshoot condition $\zeta \ge 0.6901$ sets an upper limit on $K$:

$$K_{\max} = \frac{16}{\zeta^2} = 16\left(1 + \frac{\pi^2}{\ln^2(0.05)}\right) \approx 33.596$$

Overshoot is at most 5% for $0 < K \le 33.60$.
