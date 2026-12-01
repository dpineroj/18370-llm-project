# Blind second-model solve: q2 d420

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
A three-state system with scalar input $u$ obeys
$$
\dot x_{1}=2x_{1}-3x_{2}-3x_{3}-2u,\quad \dot x_{2}=2x_{1}-x_{2}-2x_{3}+2u,\quad \dot x_{3}=-2x_{1}-2x_{2}+2x_{3}-2u
$$
Writing it as $\dot x=Ax+Bu$ with $x=(x_{1},x_{2},x_{3})$, is the pair $(A,B)$ controllable? Answer true or false.
````

## Response

**True.** The pair $(A,B)$ is controllable.

From the equations,

$$
A=\begin{pmatrix}2&-3&-3\\2&-1&-2\\-2&-2&2\end{pmatrix},\qquad B=\begin{pmatrix}-2\\2\\-2\end{pmatrix}
$$

For a 3-state system, the pair is controllable exactly when the controllability matrix $\mathcal{C}=[\,B\;\;AB\;\;A^2B\,]$ has rank 3. Equivalently, its determinant must be nonzero.

Compute the columns:

$$
AB=\begin{pmatrix}-4\\-2\\-4\end{pmatrix},\qquad A^2B=A(AB)=\begin{pmatrix}10\\2\\4\end{pmatrix}
$$

This gives

$$
\mathcal{C}=\begin{pmatrix}-2&-4&10\\2&-2&2\\-2&-4&4\end{pmatrix}
$$

Expanding along the first row:

$$
\det\mathcal{C}=-2(0)+4(12)+10(-12)=-72\neq 0
$$

So $\operatorname{rank}\mathcal{C}=3$ and $(A,B)$ is controllable.
