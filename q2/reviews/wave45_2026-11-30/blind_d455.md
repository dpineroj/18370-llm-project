# Blind second-model solve: q2 d455

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
A point mass $m=0.2$ kg on a massless rod of length $\ell=0.3$ m pivots about a fixed point and is balanced upright by a motor torque $\tau=-k_{p}\theta-k_{d}\dot\theta$ with $k_{d}=3$ N m s/rad, where $\theta$ is the angle from upright. Use small angles and $g=9.8\,\mathrm{m/s^{2}}$. The linearized closed loop is asymptotically stable exactly when $k_{p}$ exceeds a threshold. Find that threshold in N m/rad as an exact number.
````

## Response

**Threshold: $k_p > 0.588$ N·m/rad**

**Equation of motion.** Take moments about the pivot. The inertia is $I = m\ell^2$. Gravity tips the mass away from upright, which gives a destabilizing torque $mg\ell\sin\theta \approx mg\ell\,\theta$ for small angles. So:

$$
m\ell^2\ddot\theta = mg\ell\,\theta - k_p\theta - k_d\dot\theta
$$

$$
m\ell^2\ddot\theta + k_d\dot\theta + (k_p - mg\ell)\,\theta = 0
$$

**Stability condition.** The characteristic polynomial is second order:

$$
m\ell^2 s^2 + k_d s + (k_p - mg\ell) = 0
$$

A second-order polynomial has both roots in the left half-plane exactly when all its coefficients have the same sign. Here $m\ell^2 > 0$ and $k_d = 3 > 0$, so the only remaining condition is

$$
k_p > mg\ell = (0.2)(9.8)(0.3) = 0.588 \ \text{N·m/rad}.
$$

At exactly $k_p = 0.588$, one root sits at $s = 0$. That is only marginally stable, so the inequality must be strict.
