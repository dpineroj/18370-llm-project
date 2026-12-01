# Blind second-model solve: q3 d124

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
A discrete-time system obeys the difference equation
$$
y[k]=-0.5\,y[k-1]+0.4\,y[k-2]+2\,u[k-1]-2\,u[k-2],\qquad k\geq 0
$$
with initial values $y[-1]=2$ and $y[-2]=-2$. The input is $u[k]=(-1)^{k}$ for $k\geq 0$, and $u[k]=0$ for $k<0$. Find $y[5]$. Give it as a single number to 4 significant figures.
````

## Response

**y[5] ≈ 13.01**

I found this by applying the difference equation recursively from k = 0.

**Inputs:** u[−1] = u[−2] = 0 and u[k] = (−1)^k for k ≥ 0. So u[0] = 1, u[1] = −1, u[2] = 1, u[3] = −1 and u[4] = 1.

| k | −0.5·y[k−1] | 0.4·y[k−2] | 2u[k−1] − 2u[k−2] | y[k] |
|---|---|---|---|---|
| 0 | −0.5(2) = −1 | 0.4(−2) = −0.8 | 0 − 0 = 0 | −1.8 |
| 1 | −0.5(−1.8) = 0.9 | 0.4(2) = 0.8 | 2 − 0 = 2 | 3.7 |
| 2 | −0.5(3.7) = −1.85 | 0.4(−1.8) = −0.72 | −2 − 2 = −4 | −6.57 |
| 3 | −0.5(−6.57) = 3.285 | 0.4(3.7) = 1.48 | 2 + 2 = 4 | 8.765 |
| 4 | −0.5(8.765) = −4.3825 | 0.4(−6.57) = −2.628 | −2 − 2 = −4 | −11.0105 |
| 5 | −0.5(−11.0105) = 5.50525 | 0.4(8.765) = 3.506 | 2 + 2 = 4 | **13.01125** |

The exact value is y[5] = 13.01125, which rounds to 13.01.
