# Blind second-model solve: q2 d474

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
The plant $P(s)=\dfrac{2}{(s+1)(s+3)}$ is controlled by a proportional gain $K$ in unity negative feedback. Find the gain $K>0$ for which the steady-state error $r-y$ to a unit step reference is exactly 0.04. Give $K$ exactly.
````

## Response

**K = 36**

1. The closed loop is type 0, so the steady-state step error is $e_{ss} = \dfrac{1}{1+K_p}$, where $K_p = \lim_{s\to 0} K\,P(s) = K\cdot\dfrac{2}{3} = \dfrac{2K}{3}$.

2. Set the error to 0.04:
$$\frac{1}{1+\frac{2K}{3}} = 0.04 \;\Rightarrow\; 1+\frac{2K}{3} = 25 \;\Rightarrow\; K = 36$$

3. The final value theorem only applies if the closed loop is stable. The characteristic polynomial is $s^2+4s+3+2K = s^2+4s+75$. All its coefficients are positive, so this second-order system is stable for every $K>0$, including $K=36$.
