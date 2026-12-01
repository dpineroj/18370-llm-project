# Blind second-model solve: q2 d450

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
The loop $L(s)=\dfrac{K(s+4)}{s(s+3)}$ with $K>0$ is closed with unity negative feedback. The closed-loop poles are a complex-conjugate (non-real) pair exactly when $K_{1}<K<K_{2}$. Give the exact ordered pair $(K_{1},K_{2})$.
````

## Response

$(K_1, K_2) = (1, 9)$

**Characteristic equation**

$$s(s+3) + K(s+4) = s^2 + (3+K)s + 4K = 0$$

**Discriminant**

$$\Delta = (3+K)^2 - 16K = K^2 - 10K + 9 = (K-1)(K-9)$$

The closed-loop poles form a non-real complex-conjugate pair exactly when $\Delta < 0$. That happens when $(K-1)(K-9) < 0$, which means $1 < K < 9$.

At $K = 1$ and $K = 9$ the poles are a repeated real pair, at $s = -2$ and $s = -6$ respectively.
