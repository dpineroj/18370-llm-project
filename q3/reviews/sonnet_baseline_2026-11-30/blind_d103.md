# Blind second-model solve: q3 d103

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
A loop transfer function used in unity negative feedback is
$$
L(s)=\dfrac{30(s+1.5)e^{-\tau s}}{(s+0.5)(s+1)(s+10)}
$$
where time is in seconds and $\tau\geq 0$ is a transport delay in seconds. The closed loop is called stable when every root of $1+L(s)=0$ has negative real part; it is stable for $\tau=0$. Find the supremum $\tau_{\max}$ of the delays such that the closed loop is stable for every $\tau$ with $0\leq\tau<\tau_{\max}$. Give $\tau_{\max}$ in seconds as a single number to 4 significant figures.
````

## Response

$$\tau_{\max}\approx \mathbf{0.4332\ s}$$

The delay leaves |L(jω)| unchanged and adds a phase lag of ωτ. The loop is stable at τ = 0, so it first loses stability when the delay lag at the gain crossover uses up the phase margin. That gives τ_max = PM/ω_c.

**1. Gain crossover, |L(jω)| = 1**

Let x = ω². The magnitude condition is

$$900(x+2.25) = (x+0.25)(x+1)(x+100).$$

Expanding gives

$$x^3+101.25x^2-774.75x-2000=0.$$

This cubic has exactly one positive root, x ≈ 9.03282. So there is a single crossover at

$$\omega_c\approx 3.00547 \text{ rad/s}.$$

**2. Phase at the crossover (delay-free part)**

$$\angle L_0(j\omega_c)=\arctan\frac{\omega_c}{1.5}-\arctan\frac{\omega_c}{0.5}-\arctan\omega_c-\arctan\frac{\omega_c}{10}$$

$$=1.107875-1.405942-1.249591-0.291958=-1.839616\text{ rad}.$$

The phase margin is PM = π − 1.839616 ≈ 1.301977 rad (about 74.6°).

**3. Maximum delay**

Instability first occurs when ω_c·τ = PM:

$$\tau_{\max}=\frac{1.301977}{3.005465}\approx 0.4332\ \text{s}.$$

Because there is only one crossover, this is the first delay at which a pair of closed-loop roots reaches the imaginary axis.
