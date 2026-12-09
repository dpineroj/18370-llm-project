$$A \approx 1.776,\qquad \varphi \approx -2.545\ \text{rad}$$

These come from evaluating the frequency response $G(e^{j\omega})$ at $\omega = 0.75$ rad/sample.

**Why this works.** Both poles (0.6 and 0.8) lie inside the unit circle, so the system is stable and the transient dies out. The steady-state output is the input scaled by $|G(e^{j0.75})|$ and phase-shifted by $\angle G(e^{j0.75})$.

**Step 1: The point on the unit circle.**

$$z = e^{j0.75} = 0.731689 + j\,0.681639$$

**Step 2: Each factor's magnitude and angle.**

| Factor | Value | Magnitude | Angle (rad) |
|---|---|---|---|
| $z+0.5$ | $1.231689 + j0.681639$ | 1.407724 | 0.505462 |
| $z-0.6$ | $0.131689 + j0.681639$ | 0.694243 | 1.379954 |
| $z-0.8$ | $-0.068311 + j0.681639$ | 0.685053 | 1.670679 |

**Step 3: Combine.**

$$|G| = \frac{0.3 \times 1.407724}{0.694243 \times 0.685053} = \frac{0.422317}{0.475593} \approx 0.88798$$

$$\angle G = 0.505462 - 1.379954 - 1.670679 \approx -2.54517 \text{ rad}$$

This angle is already in $(-\pi, \pi]$, so no wrapping is needed.

**Step 4: Scale by the input amplitude.**

$$A = 2 \times 0.88798 \approx 1.776, \qquad \varphi = \angle G \approx -2.545 \text{ rad}$$

So the steady-state output is

$$y_{ss}[k] \approx 1.776\,\sin(0.75k - 2.545)$$
