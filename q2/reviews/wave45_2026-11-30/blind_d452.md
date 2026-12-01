# Blind second-model solve: q2 d452

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
A plant obeys $\dot x_{1}=x_{2}$, $\dot x_{2}=+2x_{1}+x_{2}+u$ with measurement $y=x_{1}$. A full-order observer $\dot{\hat x}=A\hat x+Bu+L(y-\hat y)$ with $\hat y=\hat x_{1}$ and gain $L=(\ell_{1},\ell_{2})^{T}$ is to have its estimation error poles at $s=-4$ and $s=-8$. Give the exact ordered pair $(\ell_{1},\ell_{2})$.
````

## Response

$(\ell_1, \ell_2) = (13,\ 47)$

**Setup**

$$A=\begin{pmatrix}0&1\\2&1\end{pmatrix},\quad C=\begin{pmatrix}1&0\end{pmatrix},\quad A-LC=\begin{pmatrix}-\ell_1&1\\2-\ell_2&1\end{pmatrix}$$

**Error characteristic polynomial**

$$\det\big(sI-(A-LC)\big)=(s+\ell_1)(s-1)-(2-\ell_2)=s^2+(\ell_1-1)s+(\ell_2-\ell_1-2)$$

**Desired polynomial**

$$(s+4)(s+8)=s^2+12s+32$$

**Match coefficients**

- From the $s$ term: $\ell_1-1=12$, so $\ell_1=13$.
- From the constant term: $\ell_2-13-2=32$, so $\ell_2=47$.

**Check:** With these gains, $A-LC=\begin{pmatrix}-13&1\\-45&1\end{pmatrix}$. Its trace is $-12$ and its determinant is $-13+45=32$, which gives poles at $-4$ and $-8$.
