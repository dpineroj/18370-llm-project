# Blind second-model solve: q2 d613

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
The system $\dot{x}_{1}=x_{2}$, $\dot{x}_{2}=-x_{1}+u$ is sampled with a zero-order hold and sample period $T=1$ s. Is the resulting discrete-time system controllable? Answer true or false.
````

## Response

**True.**

**Discretization.** With $A=\begin{bmatrix}0&1\\-1&0\end{bmatrix}$ and $B=\begin{bmatrix}0\\1\end{bmatrix}$, a zero-order hold with period $T$ gives:

$$\Phi = e^{AT} = \begin{bmatrix}\cos T & \sin T\\ -\sin T & \cos T\end{bmatrix},\qquad 
\Gamma = \int_0^T e^{A\tau}B\,d\tau = \begin{bmatrix}1-\cos T\\ \sin T\end{bmatrix}$$

**Controllability test.** The controllability matrix is $\mathcal{C} = [\Gamma \;\; \Phi\Gamma]$. Its determinant works out to:

$$\det\mathcal{C} = -2\sin T\,(1-\cos T)$$

This vanishes only when $\sin T = 0$, i.e. $T = k\pi$. This matches the general rule: sampling destroys controllability when $T = 2\pi k/|\lambda_i-\lambda_j|$, and here $\lambda = \pm j$, so $|\lambda_i-\lambda_j| = 2$.

**At $T = 1$ s:** $\sin 1 \neq 0$ and $1-\cos 1 \neq 0$, so the determinant is about $-0.77$. It is nonzero, so the sampled system is controllable.
