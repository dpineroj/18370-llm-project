# Blind second-model solve: q3 d125

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
The plant $P(s)=\dfrac{-8}{s(s-1)}$ is controlled by a PD controller $C(s)=k_p+k_d s$ in unity negative feedback, with error $e=r-y$. Choose the real gains $k_p$ and $k_d$ so that the closed-loop poles are exactly $s=-3\pm j3$. Give the answer as the exact ordered pair $(k_p,k_d)$.
````

## Response

$$(k_p,k_d)=\left(-\tfrac{9}{4},\,-\tfrac{7}{8}\right)$$

**Closed-loop characteristic equation**

With unity negative feedback, the closed-loop poles satisfy $1 + C(s)P(s) = 0$:

$$1 + (k_p + k_d s)\cdot\frac{-8}{s(s-1)} = 0 \;\Longrightarrow\; s^2 - s - 8k_d s - 8k_p = 0$$

$$s^2 + (-1 - 8k_d)\,s - 8k_p = 0$$

**Desired characteristic polynomial**

The target poles are $-3 \pm j3$:

$$(s+3)^2 + 9 = s^2 + 6s + 18$$

**Match coefficients**

- $s^1$ term: $-1 - 8k_d = 6 \;\Rightarrow\; k_d = -\tfrac{7}{8}$
- $s^0$ term: $-8k_p = 18 \;\Rightarrow\; k_p = -\tfrac{9}{4}$

Both gains are negative because the plant has a negative gain of $-8$.
