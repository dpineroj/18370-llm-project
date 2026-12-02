# Blind second-model solve: q2 d564

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
For $L(s)=\dfrac{K}{s(s+8)}$ in unity negative feedback, $K$ is set so that the two closed-loop poles are critically damped. Using the 2% settling-time estimate $4/\sigma$, with $\sigma$ the distance of the closed-loop poles from the imaginary axis, what settling time does this give, in seconds? Give the exact value.
````

## Response

**Settling time = 1 s**

1. **Closed-loop characteristic equation.** With unity negative feedback, $1 + L(s) = 0$ gives
$$s^2 + 8s + K = 0.$$

2. **Critical damping.** The two poles coincide when the discriminant is zero:
$$64 - 4K = 0 \;\Rightarrow\; K = 16.$$
The closed-loop poles are then a double pole at $s = -4$.

3. **Settling time.** The poles are a distance $\sigma = 4$ from the imaginary axis, so
$$T_s \approx \frac{4}{\sigma} = \frac{4}{4} = 1\ \text{s}.$$

The $4/\sigma$ rule comes from the underdamped envelope $e^{-\sigma t}$. For a true double pole, the actual 2% settling time is about 1.46 s, because the response contains a $t\,e^{-4t}$ term. The value asked for here is the rule-of-thumb estimate, 1 s.
