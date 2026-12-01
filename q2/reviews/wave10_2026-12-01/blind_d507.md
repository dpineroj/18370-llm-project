# Blind second-model solve: q2 d507

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
For the plant $\dot x_{1}=x_{2}$, $\dot x_{2}=-ax_{1}+u$ (with constant $a$) and measurement $y=x_{1}$, a full-order observer $\dot{\hat x}=A\hat x+Bu+L(y-C\hat x)$ uses the gain $L=(\ell_{1},\ell_{2})^{T}$. Give the characteristic polynomial $\det(sI-A+LC)$ of the estimation-error dynamics, expanded as a polynomial in $s$ with coefficients in $a$, $\ell_{1}$ and $\ell_{2}$.
````

## Response

$$\det(sI-A+LC)=s^2+\ell_1 s+(a+\ell_2)$$

**System matrices**

$$A=\begin{pmatrix}0&1\\-a&0\end{pmatrix},\quad B=\begin{pmatrix}0\\1\end{pmatrix},\quad C=\begin{pmatrix}1&0\end{pmatrix}$$

**Form $sI-A+LC$**

Since $LC=\begin{pmatrix}\ell_1&0\\ \ell_2&0\end{pmatrix}$,

$$sI-A+LC=\begin{pmatrix}s+\ell_1&-1\\ a+\ell_2&s\end{pmatrix}$$

**Take the determinant**

$$\det(sI-A+LC)=(s+\ell_1)s-(-1)(a+\ell_2)=s^2+\ell_1 s+(a+\ell_2)$$

**Placing the poles**

To match a desired error polynomial $s^2+\alpha_1 s+\alpha_0$, choose $\ell_1=\alpha_1$ and $\ell_2=\alpha_0-a$.
