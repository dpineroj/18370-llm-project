# Blind second-model solve: q2 d422

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
A closed loop with gain $K$ has characteristic polynomial
$$
s^{3}+2s^{2}+(5+K)s+(3K-4)
$$
It is called stable when every root has negative real part. The set of real $K$ giving a stable closed loop is an open interval $(K_{1},K_{2})$. Give the exact ordered pair $(K_{1},K_{2})$.
````

## Response

$$(K_1, K_2) = \left(\tfrac{4}{3},\ 14\right)$$

**Approach:** apply the Routh–Hurwitz criterion. For a cubic $s^3 + a_2 s^2 + a_1 s + a_0$, every root has negative real part exactly when $a_2 > 0$, $a_1 > 0$, $a_0 > 0$ and $a_2 a_1 > a_0$.

Here $a_2 = 2$, $a_1 = 5 + K$ and $a_0 = 3K - 4$.

1. $a_2 = 2 > 0$ holds for every $K$.
2. $a_0 > 0$ requires $3K - 4 > 0$, so $K > \tfrac{4}{3}$.
3. $a_1 > 0$ requires $K > -5$. Condition 2 already implies this.
4. $a_2 a_1 > a_0$ requires $2(5 + K) > 3K - 4$, which gives $10 + 2K > 3K - 4$, so $K < 14$.

Combining conditions 2 and 4 gives the stable range $\tfrac{4}{3} < K < 14$.
