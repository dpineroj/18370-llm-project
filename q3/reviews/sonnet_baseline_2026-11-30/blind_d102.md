# Blind second-model solve: q3 d102

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
A process with a pure transport delay is controlled by a proportional gain $K>0$ in unity negative feedback, so the loop transfer function is
$$
L(s)=\dfrac{K e^{-1.85 s}}{(s+0.8)(s+2.5)}
$$
with time in seconds. The closed loop is called stable when every root of $1+L(s)=0$ has negative real part. Find the supremum $K_{\max}$ of the gains such that the closed loop is stable for every $K$ with $0<K<K_{\max}$. Give $K_{\max}$ as a single number to 4 significant figures.
````

## Response

$$K_{\max}\approx 3.463$$

**Approach.** The closed loop is stable at small $K$, since the open-loop poles are at $-0.8$ and $-2.5$. As $K$ increases, stability is first lost when a pair of roots crosses the imaginary axis at $s=j\omega$. That happens where $L(j\omega)=-1$.

**Phase condition.** The phase of $L(j\omega)$ must equal $-\pi$:
$$
1.85\,\omega+\arctan\frac{\omega}{0.8}+\arctan\frac{\omega}{2.5}=\pi
$$

At $\omega=1$ the left side is
$$
1.85+0.896055+0.380506=3.126562
$$
This is short of $\pi$ by $0.015031$.

The derivative of the left side at $\omega=1$ is
$$
1.85+\frac{0.8}{1.64}+\frac{2.5}{7.25}\approx 2.6826
$$
A Newton step with a second-order correction gives the phase-crossover frequency $\omega_{pc}\approx 1.00561$ rad/s, so $\omega_{pc}^2\approx 1.01125$.

**Magnitude condition.** The magnitude of $L(j\omega_{pc})$ must equal 1:
$$
K_{\max}=\sqrt{(\omega_{pc}^2+0.64)(\omega_{pc}^2+6.25)}=\sqrt{1.65125\times 7.26125}=\sqrt{11.9901}\approx 3.4627
$$

**Why this is the supremum.** This is the lowest frequency at which the phase reaches $-\pi$. The next crossing, at $-3\pi$, occurs at a higher frequency, where the required gain is larger. So the first loss of stability happens at $K\approx 3.463$, which is therefore $K_{\max}$.
