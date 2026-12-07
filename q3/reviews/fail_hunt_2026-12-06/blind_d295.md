# Blind second-model solve: q3 d295

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
A two-degree-of-freedom control loop has plant, feedback controller and reference prefilter
$$
P(s)=\dfrac{5}{(s-0.2)(s+2)},\quad C(s)=\dfrac{1.5(s-0.2)}{s(s+6)},\quad F(s)=\dfrac{2}{s+2}
$$
The prefiltered reference is $R_f(s)=F(s)R(s)$, the error is $e=r_f-y$, the controller output is $U(s)=C(s)E(s)$, and an input disturbance $d$ adds to the controller output, so the plant input is $u+d$ and $Y(s)=P(s)(U(s)+D(s))$. Time is in seconds. With $r(t)=0$ for all $t$, zero initial conditions in every block, and $d(t)$ a unit step applied at $t=0$, find the plant output $y(t)$ at $t=3$ s. Give $y(3)$ as a single number to 4 significant figures.
````

## Response

**y(3) ≈ 5.302**

The tools returned no output, so I worked this out by hand.

**1. Disturbance-to-output transfer function.** With r = 0, the output is Y = P/(1+PC) · D.

The loop gain is PC = 7.5 / (s(s+2)(s+6)). The (s−0.2) factor cancels between C and P in the loop gain. It does not cancel in P/(1+PC):

$$\frac{Y}{D}=\frac{5s(s+6)}{(s-0.2)\,(s^3+8s^2+12s+7.5)}$$

For a unit step, D = 1/s, so

$$Y(s)=\frac{5(s+6)}{(s-0.2)(s^3+8s^2+12s+7.5)}$$

**2. Poles.**
- s = 0.2 (unstable; this is the cancelled plant pole)
- s ≈ −6.2792
- s ≈ −0.8604 ± j0.6739

**3. Residues.**
- At s = 0.2: 31/10.228 ≈ 3.0309
- At s ≈ −6.279: ≈ 0.0072. Its term at t = 3 is multiplied by e^(−18.8), so it is negligible.
- At s = −0.8604 + j0.6739: ≈ −1.5191 + j2.3557

As a check, the residues sum to about 0, as they should since the denominator degree exceeds the numerator degree by 3.

**4. Evaluate at t = 3.**
- Unstable term: 3.0309 · e^0.6 ≈ 5.5227
- Oscillatory term: 2e^(−2.581) [−1.5191 cos(2.0216) − 2.3557 sin(2.0216)] ≈ −0.2208
- Fast real-pole term: ≈ 0

Adding these gives y(3) ≈ 5.5227 − 0.2208 = **5.302**.

The controller zero cancels the unstable plant pole at 0.2, which makes the loop internally unstable. As a result, the step-disturbance response grows like e^(0.2t) without bound.
