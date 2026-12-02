# Blind second-model solve: q2 d574

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
A proportional controller $k_{p}$ is placed in unity negative feedback around $P(s)=\dfrac{1}{s+4}$ and chosen so that the closed-loop time constant is $0.1$ s. What is the resulting steady-state error to a unit step reference? Give the exact value.
````

## Response

**e_ss = 2/5 = 0.4**

1. **Closed-loop transfer function.** With unity negative feedback around $k_pP(s)$:
$$T(s)=\frac{k_p}{s+4+k_p}$$

2. **Choose $k_p$.** The closed-loop pole is at $s=-(4+k_p)$, so the time constant is $\tau = 1/(4+k_p)$. Setting $\tau = 0.1$ s gives $4+k_p = 10$, so $k_p = 6$.

3. **Steady-state error.** The system is type 0, with position constant $K_p = \lim_{s\to0}k_pP(s) = 6/4 = 3/2$. For a unit step:
$$e_{ss}=\frac{1}{1+K_p}=\frac{1}{1+3/2}=\frac{2}{5}$$

   As a check, $e_{ss} = 1 - T(0) = 1 - 6/10 = 2/5$.
