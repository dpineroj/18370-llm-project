# Blind second-model solve: q2 d421

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
An autonomous two-state system obeys $\dot x_{1}=-3x_{1}-3x_{2}$ and $\dot x_{2}=-3x_{1}-4x_{2}$, and it is measured through the single output $y=x_{1}+c\,x_{2}$, where $c$ is a real constant. Find the positive value of $c$ for which the system is not observable from $y$. Give $c$ exactly.
````

## Response

$$c=\frac{1+\sqrt{37}}{6}\approx 1.18$$

The system is unobservable from $y$ exactly when the observability matrix $\begin{bmatrix} C \\ CA \end{bmatrix}$ is singular, so I find where its determinant is zero.

**Set up.** The system matrices are

$$A=\begin{bmatrix}-3 & -3\\ -3 & -4\end{bmatrix},\qquad C=\begin{bmatrix}1 & c\end{bmatrix}.$$

Then

$$CA=\begin{bmatrix}-3-3c & \; -3-4c\end{bmatrix}.$$

**Determinant of the observability matrix.**

$$\det\begin{bmatrix}1 & c\\ -3-3c & -3-4c\end{bmatrix} = (-3-4c) - c(-3-3c) = 3c^2 - c - 3.$$

**Solve.** Setting $3c^2 - c - 3 = 0$ gives

$$c=\frac{1\pm\sqrt{37}}{6}.$$

The positive root is $c=\dfrac{1+\sqrt{37}}{6}$.
