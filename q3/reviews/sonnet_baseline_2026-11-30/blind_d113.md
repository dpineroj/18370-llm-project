# Blind second-model solve: q3 d113

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
A plant with transfer function $G(s)=\dfrac{12}{s(s+2)}$ is placed in a negative feedback loop. The controller acts on $r-y_m$, where the measured output $y_m$ comes from a sensor with transfer function $H(s)=\dfrac{1}{0.1s+1}$ driven by the true output $y$, so $Y(s)=G(s)\left(R(s)-H(s)Y(s)\right)$. Time is in seconds. For the unit ramp reference $r(t)=t$ (for $t\geq 0$) and zero initial conditions, find the steady-state value of the true tracking error $e(t)=r(t)-y(t)$. Give it as a single number to 4 significant figures.
````

## Response

The steady-state true tracking error is **e_ss ≈ 0.06667** (exactly 1/15).

**Error transfer function**

From Y = G(R − HY), the closed loop is Y/R = G/(1 + GH). So

E/R = 1 − G/(1 + GH) = (1 + GH − G)/(1 + GH)

Substitute G = 12/(s(s+2)) and H = 10/(s+10), then multiply through by s(s+2)(s+10):

E/R = [s(s+2)(s+10) + 120 − 12(s+10)] / [s(s+2)(s+10) + 120]
  = [s(s+2)(s+10) − 12s] / [s³ + 12s² + 20s + 120]

**Stability check (Routh)**

The characteristic polynomial is s³ + 12s² + 20s + 120. All coefficients are positive, and 12·20 = 240 > 120. The loop is therefore stable, so the final value theorem applies.

**Final value for the unit ramp, R = 1/s²**

e_ss = lim(s→0) sE(s)
  = lim(s→0) [(s+2)(s+10) − 12] / [s³ + 12s² + 20s + 120]
  = (20 − 12)/120
  = 1/15

The error on the true output is larger than the error the controller sees (1/6 · … would apply to r − y_m). This is because the sensor lag makes the measured output trail the true output.
