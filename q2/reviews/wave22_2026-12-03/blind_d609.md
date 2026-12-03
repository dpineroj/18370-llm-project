# Blind second-model solve: q2 d609

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
For the unity negative-feedback loop with $L(s)=\dfrac{K}{s(s+2)}$, $K>0$, the 2% settling time of the closed-loop step response is estimated by $4/\sigma$, where $-\sigma$ is the real part of the slowest closed-loop pole. Let $a=2$. Claim: for $0<K<a^{2}/4$, increasing $K$ lengthens the estimate. Is the claim true or false?
````

## Response

**The claim is false.** Increasing $K$ shortens the estimate.

**Closed-loop poles**

The characteristic equation is $1+L(s)=0$, which gives

$$s^2 + 2s + K = 0 \quad\Rightarrow\quad s = -1 \pm \sqrt{1-K}.$$

**Overdamped range**

For $0<K<a^2/4 = 1$, both poles are real and distinct. The slowest pole is the one closer to the imaginary axis:

$$s_{\text{slow}} = -1 + \sqrt{1-K}, \qquad \sigma = 1 - \sqrt{1-K}.$$

**Effect of $K$**

$$\frac{d\sigma}{dK} = \frac{1}{2\sqrt{1-K}} > 0.$$

So $\sigma$ grows as $K$ grows, from $\sigma \to 0^+$ as $K\to 0^+$ up to $\sigma = 1$ at $K=1$. The estimate therefore falls:

$$T_s \approx \frac{4}{\sigma} = \frac{4}{1-\sqrt{1-K}},$$

which decreases monotonically from $\infty$ toward $4$ s.

Intuitively, raising $K$ moves the dominant pole left, away from the open-loop pole at the origin, until the two poles meet at $s=-1$. Beyond $K=1$ the poles are complex with real part fixed at $-1$, so $T_s \approx 4$ s stays constant.
