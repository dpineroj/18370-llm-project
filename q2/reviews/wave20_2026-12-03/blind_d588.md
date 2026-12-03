# Blind second-model solve: q2 d588

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
A closed loop has the standard second-order transfer function $\dfrac{\omega_{n}^{2}}{s^{2}+2\zeta\omega_{n}s+\omega_{n}^{2}}$ with $0<\zeta<1/\sqrt{2}$. The peak of its frequency-response magnitude is $M_{r}=\dfrac{8}{\sqrt{15}}$. What is the percent overshoot of its unit step response? Give the exact value.
````

## Response

**Percent overshoot = 100·e^(−π/√15) % ≈ 44.4 %**

**Step 1: Find ζ from the resonant peak.**

For $0<\zeta<1/\sqrt2$, the resonant peak is

$$M_r=\frac{1}{2\zeta\sqrt{1-\zeta^2}}=\frac{8}{\sqrt{15}}
\;\Rightarrow\; 4\zeta^2(1-\zeta^2)=\frac{15}{64}.$$

Let $x=\zeta^2$. Then $x^2 - x + \tfrac{15}{256}=0$, so

$$x=\frac{1\pm\sqrt{1-\tfrac{60}{256}}}{2}=\frac{1\pm\tfrac{14}{16}}{2}
\;\Rightarrow\; x=\tfrac{1}{16}\ \text{or}\ \tfrac{15}{16}.$$

The condition $\zeta<1/\sqrt2$ requires $\zeta^2<\tfrac12$, so $\zeta^2=\tfrac1{16}$ and $\zeta=\tfrac14$.

**Step 2: Compute the overshoot.**

With $\zeta=\tfrac14$, we have $\sqrt{1-\zeta^2}=\tfrac{\sqrt{15}}{4}$, so

$$\%OS = 100\,e^{-\pi\zeta/\sqrt{1-\zeta^2}} = 100\,e^{-\pi/\sqrt{15}}\ \% \approx 44.4\%.$$
