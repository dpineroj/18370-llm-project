# Blind second-model solve: q2 d601

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
The system $\dot{x}=Ax+Bu$, $y=Cx+Du$ has $A$ with rows $(0,1)$ and $(-2,-3)$, $B=(0,1)^{T}$, $C=(10,4)$ and $D=1$. Give the zeros of its transfer function from $u$ to $y$ as an ordered pair $(z_{1},z_{2})$ with $z_{1}<z_{2}$.
````

## Response

The zeros are **$(z_1, z_2) = (-4, -3)$**.

The transfer function is $G(s) = C(sI-A)^{-1}B + D$.

**Step 1: compute $(sI-A)^{-1}B$.**

$$sI - A = \begin{pmatrix} s & -1 \\ 2 & s+3 \end{pmatrix}, \qquad \det(sI-A) = s^2 + 3s + 2.$$

$$(sI-A)^{-1}B = \frac{1}{s^2+3s+2}\begin{pmatrix} s+3 & 1 \\ -2 & s \end{pmatrix}\begin{pmatrix}0\\1\end{pmatrix} = \frac{1}{s^2+3s+2}\begin{pmatrix}1\\ s\end{pmatrix}.$$

**Step 2: apply $C$ and add $D$.**

$$G(s) = \frac{10 + 4s}{s^2+3s+2} + 1 = \frac{s^2 + 7s + 12}{s^2 + 3s + 2} = \frac{(s+3)(s+4)}{(s+1)(s+2)}.$$

**Step 3: find the zeros.**

The numerator vanishes at $s = -4$ and $s = -3$. The poles are $-1$ and $-2$, so nothing cancels and both zeros remain.
