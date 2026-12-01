# Blind second-model solve: q2 d510

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
Claim: the zero-order-hold discretization $G(z)$ of every minimum-phase continuous-time plant $G(s)$ is minimum phase (all zeros of $G(z)$ strictly inside the unit circle) for every sampling period $T>0$. Is the claim true or false? Answer true or false.
````

## Response

False. Sampling zeros (Åström, Hagander, Sternby 1984): for relative degree ≥3, as T→0 the ZOH discretization has zeros approaching roots of Euler polynomials, some outside unit circle. E.g., G(s)=1/s^3 gives zeros at -2±√3, so -3.73 outside. Counterexample.

**False.**

**Counterexample:** take $G(s) = 1/s^3$. It has no finite zeros, so it is trivially minimum phase.

Its zero-order-hold discretization is

$$G(z) = \frac{T^3}{6}\,\frac{z^2 + 4z + 1}{(z-1)^3}.$$

The zeros are the roots of $z^2 + 4z + 1 = 0$, which are $z = -2 \pm \sqrt{3}$. One of them is $z \approx -3.73$, which lies outside the unit circle. So $G(z)$ is non-minimum phase for every $T > 0$.

**General result (Åström, Hagander & Sternby, 1984):** take a continuous-time plant with relative degree $r \ge 3$. As $T \to 0$, ZOH sampling creates $r-1$ extra "sampling zeros." These approach the roots of the Euler–Frobenius polynomials, and some of those roots always lie outside the unit circle. So any minimum-phase plant with relative degree ≥ 3 has a non-minimum-phase ZOH discretization for small enough $T$.
