# Blind second-model solve: q2 d592

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
The system $\dot{x}=Ax+Bu$, $y=Cx$ has $A$ with rows $(0,1)$ and $(-2,-3)$, $B=(0,1)^{T}$ and $C=(1,0)$. The control is $u=-Kx+Nr$ with the row vector $K=(4,2)$ and a constant scalar $N$. What value of $N$ makes the closed-loop DC gain from $r$ to $y$ equal to 1? Give the exact value.
````

## Response

**N = 6**

1. Form the closed-loop matrix:
 $$A - BK = \begin{pmatrix}0 & 1\\ -2 & -3\end{pmatrix} - \begin{pmatrix}0\\1\end{pmatrix}(4\;\;2) = \begin{pmatrix}0 & 1\\ -6 & -5\end{pmatrix}$$

2. Find the closed-loop transfer function. This matrix is in controllable canonical form with $B=(0,1)^T$ and $C=(1,0)$, so the transfer function from $r$ to $y$ is
 $$\frac{Y(s)}{R(s)} = \frac{N}{s^2 + 5s + 6}.$$

3. Evaluate the DC gain at $s=0$:
 $$G(0) = \frac{N}{6}.$$
 The formula $-C(A-BK)^{-1}B\,N = N/6$ gives the same result.

4. Setting $N/6 = 1$ gives **N = 6**.
