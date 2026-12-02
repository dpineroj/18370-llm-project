# Blind second-model solve: q2 d539

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
Claim: if a continuous-time unity-feedback loop with a proportional controller $k$ around a first-order plant $P(s)=\dfrac{1}{s+1}$ is stable for some $k>0$, then implementing the same gain digitally (sampler, gain $k$, zero-order hold) keeps the loop stable for every sampling period $T>0$. Is the claim true or false? Answer true or false.
````

## Response

**False.**

With a zero-order hold, the plant discretizes exactly to

$$P_d(z) = \frac{1-a}{z-a}, \qquad a = e^{-T}.$$

With gain $k$ in unity feedback, the closed-loop pole is at

$$z = a - k(1-a).$$

For $k>0$, this pole lies inside the unit circle only when

$$k < \frac{1+a}{1-a} = \coth\!\left(\frac{T}{2}\right).$$

In continuous time the loop is stable for every $k>0$, since the pole is at $s=-(1+k)$. The sampled loop has a bound that depends on $T$.

**Counterexample:** take $k=5$. Then $\coth(T/2) < 5$ when $T > 2\,\text{artanh}(1/5) \approx 0.405$. For any such sampling period the closed-loop pole sits outside the unit circle, so the digital loop is unstable.
