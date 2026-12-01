# Blind second-model solve: q3 d119

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
A discrete-time loop with unity negative feedback has the loop transfer function
$$
L(z)=\dfrac{0.3z}{(z-1.2)(z^{2}-1.2z+0.64)}
$$
The table lists $L(e^{j\omega})$ for selected $\omega$ in $[0,\pi]$, including $\omega=0$, $\omega=\pi$ and every $\omega$ in $(0,\pi)$ at which the locus crosses the negative real axis; entries are rounded to 4 decimal places, and $L(e^{-j\omega})$ is the complex conjugate of $L(e^{j\omega})$.

| $\omega$ (rad/sample) | Re $L(e^{j\omega})$ | Im $L(e^{j\omega})$ |
|---|---|---|
| 0.0000 | -3.4091 | 0.0000 |
| 0.0500 | -3.2333 | -0.6634 |
| 0.3100 | -1.6731 | -1.1304 |
| 0.5400 | -1.6951 | -0.4382 |
| 0.6163 | -1.7303 | 0.0000 |
| 0.8700 | -0.4594 | 0.9161 |
| 1.1300 | 0.0550 | 0.4188 |
| 1.3600 | 0.0911 | 0.2141 |
| 1.6100 | 0.0827 | 0.1171 |
| 1.8700 | 0.0706 | 0.0685 |
| 2.1000 | 0.0622 | 0.0445 |
| 2.3600 | 0.0555 | 0.0275 |
| 2.6100 | 0.0513 | 0.0165 |
| 2.8400 | 0.0491 | 0.0087 |
| 3.1000 | 0.0480 | 0.0012 |
| 3.1416 | 0.0480 | 0.0000 |

Use the discrete-time Nyquist criterion $Z=N+P$, where $P$ is the number of poles of $L(z)$ with $|z|>1$ and $N$ is the net number of clockwise encirclements of $-1$ by $L(e^{j\omega})$ as $\omega$ increases from $-\pi$ to $\pi$. Find $Z$, the number of closed-loop poles (roots of $1+L(z)=0$) with $|z|>1$. Give $Z$ as a single integer.
````

## Response

**Z = 2**

1. **Open-loop poles outside the unit circle (P).** The pole at z = 1.2 is outside the unit circle. The quadratic z² − 1.2z + 0.64 has roots 0.6 ± j0.529, with |z| = √0.64 = 0.8, so both are inside. Therefore P = 1.

2. **Encirclements of −1 (N).** Only crossings of the negative real axis to the left of −1 matter. From the table and conjugate symmetry, there are three:
   - At ω = 0 the locus is at −3.4091. Im L goes from +0.6634 (ω = −0.05) to −0.6634 (ω = 0.05). This is a downward crossing, which is counter-clockwise around −1.
   - At ω = +0.6163 the locus is at −1.7303. Im L goes from − to +. This is an upward crossing, which is clockwise.
   - At ω = −0.6163 the locus is at −1.7303. Im L goes from −0.9161 (ω = −0.87) to +0.4382 (ω = −0.54). This is also upward, so clockwise.

   The net count is 2 clockwise − 1 counter-clockwise, so N = +1.

3. **Apply the criterion.** Z = N + P = 1 + 1 = 2.

**Check by solving the closed-loop polynomial directly.**
- Clearing denominators in 1 + L(z) = 0 gives z³ − 2.4z² + 2.38z − 0.768 = 0.
- This has a real root at z ≈ 0.58, which is inside the unit circle.
- The other two roots are a complex pair whose product is 0.768 / 0.58 ≈ 1.32. Each therefore has |z| ≈ 1.15, which is outside the unit circle.
- That gives two closed-loop poles outside, confirming Z = 2.
