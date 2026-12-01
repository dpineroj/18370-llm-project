# Blind second-model solve: q2 d471

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
Claim: discretizing any stable continuous-time rational transfer function (all poles with negative real part) with the forward-Euler substitution $s=\dfrac{z-1}{T}$ gives a stable discrete-time transfer function (all poles strictly inside the unit circle) for every sampling period $T>0$. Is the claim true or false? Answer true or false.
````

## Response

**False.**

Forward Euler maps each continuous pole $p$ to the discrete pole $z = 1 + pT$. That pole is stable only if $|1 + pT| < 1$, which means $p$ must lie inside a disk of radius $1/T$ centred at $-1/T$. This is a strict subset of the left half-plane.

Counterexamples:
- **Real pole:** $G(s) = \dfrac{1}{s+1}$ with $T = 3$ gives a pole at $z = 1 - 3 = -2$, which is outside the unit circle.
- **Imaginary-axis-near poles:** lightly damped poles $p = -\sigma \pm j\omega$ with $\sigma$ small give $|1+pT|^2 = (1-\sigma T)^2 + \omega^2 T^2 > 1$ for many $T$. Such poles can be unstable for every $T > 0$.

So stability is not preserved for all $T$.
