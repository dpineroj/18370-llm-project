# Blind second-model solve: q2 d555

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
For the double integrator $\dot x_{1}=x_{2}$, $\dot x_{2}=u$ with measurement $y=x_{1}$, the control $u=-k_{1}\hat x_{1}-k_{2}\hat x_{2}$ uses the estimate produced by the full-order observer $\dot{\hat x}=A\hat x+Bu+L(y-\hat x_{1})$ with gain $L=(\ell_{1},\ell_{2})^{T}$. Give the characteristic polynomial of the complete four-state closed-loop system (plant plus observer), expanded in $s$, as an expression in $s$, $k_{1}$, $k_{2}$, $\ell_{1}$ and $\ell_{2}$.
````

## Response

By the separation principle, the closed-loop characteristic polynomial is the product of the controller and observer characteristic polynomials.

**Setup**

$$A=\begin{pmatrix}0&1\\0&0\end{pmatrix},\quad B=\begin{pmatrix}0\\1\end{pmatrix},\quad C=\begin{pmatrix}1&0\end{pmatrix},\quad K=\begin{pmatrix}k_1&k_2\end{pmatrix}$$

**Error coordinates**

Let the estimation error be $e = x-\hat x$. Then:

$$\begin{pmatrix}\dot x\\ \dot e\end{pmatrix}=\begin{pmatrix}A-BK & BK\\ 0 & A-LC\end{pmatrix}\begin{pmatrix}x\\ e\end{pmatrix}$$

This matrix is block triangular. Its characteristic polynomial is therefore the product of the two diagonal-block polynomials.

**Controller block**

$$A-BK=\begin{pmatrix}0&1\\-k_1&-k_2\end{pmatrix}\;\Rightarrow\; s^2+k_2s+k_1$$

**Observer block**

$$A-LC=\begin{pmatrix}-\ell_1&1\\-\ell_2&0\end{pmatrix}\;\Rightarrow\; s^2+\ell_1 s+\ell_2$$

**Result**

$$\boxed{p(s)=s^4+(k_2+\ell_1)\,s^3+(k_1+\ell_2+k_2\ell_1)\,s^2+(k_1\ell_1+k_2\ell_2)\,s+k_1\ell_2}$$

In factored form, this is $(s^2+k_2s+k_1)(s^2+\ell_1s+\ell_2)$.
