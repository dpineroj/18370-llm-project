# Blind second-model solve: q2 d556

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
The plant $\dot x=-ax+u$, $y=x$ is augmented with an integrator state $z$ obeying $\dot z=r-y$, and the control is $u=-kx+k_{i}z$. Give the closed-loop transfer function $Y(s)/R(s)$ as a simplified rational expression in $s$, $a$, $k$ and $k_{i}$.
````

## Response

$$\frac{Y(s)}{R(s)}=\frac{k_i}{s^2+(a+k)\,s+k_i}$$

**Derivation:** take Laplace transforms with zero initial conditions.

- Plant: $sX = -aX + U$
- Integrator: $sZ = R - Y = R - X$, so $Z = \dfrac{R - X}{s}$
- Control law: $U = -kX + k_i Z$

Substitute the control law into the plant equation:

$$(s + a + k)\,X = k_i\,\frac{R - X}{s}$$

Multiply both sides by $s$ and collect the $X$ terms:

$$\big[s^2 + (a+k)s + k_i\big]X = k_i R$$

Since $Y = X$, dividing by $R$ gives the transfer function above.

At $s=0$ the transfer function equals 1. This means there is zero steady-state error for a step reference, which is what the integral action is for.
