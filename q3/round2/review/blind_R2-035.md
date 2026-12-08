$$\boxed{\,k \in \left\{-\tfrac{7}{5},\; -1\right\}\,}$$

- For $k = -\tfrac75$, the mode at $\lambda = -1$ cannot be influenced by the input, and $\operatorname{rank} W_c = 2$.
- For $k = -1$, **two** modes, $\lambda = -2$ and $\lambda = -3$, cannot be influenced, and $\operatorname{rank} W_c = 1$.

I use the PBH (left-eigenvector) test: $(A,B)$ fails to be controllable exactly when some left eigenvector $w$ of $A$ satisfies $w^TB = 0$.

**Eigenvalues.** $A$ is in companion form, so its characteristic polynomial is
$$s^3 + 6s^2 + 11s + 6 = (s+1)(s+2)(s+3).$$
The eigenvalues are $\lambda \in \{-1,-2,-3\}$, and they are distinct.

**Left eigenvectors.** Write $w = (w_1, w_2, w_3)$. The condition $w^TA = \lambda w^T$ gives three equations:
$$-6w_3 = \lambda w_1,\qquad w_1 - 11w_3 = \lambda w_2,\qquad w_2 - 6w_3 = \lambda w_3.$$
Setting $w_3 = 1$ gives
$$w = (\lambda^2 + 6\lambda + 11,\; \lambda + 6,\; 1).$$

**PBH condition.**
$$w^TB = (\lambda^2+6\lambda+11) + k(\lambda+6) + 1 = \lambda^2 + 6\lambda + 12 + k(\lambda+6) = 0.$$

Substituting each eigenvalue:

| $\lambda$ | Condition | $k$ |
|---|---|---|
| $-1$ | $7 + 5k = 0$ | $-\tfrac{7}{5}$ |
| $-2$ | $4 + 4k = 0$ | $-1$ |
| $-3$ | $3 + 3k = 0$ | $-1$ |

**Why $k=-1$ loses two modes.** At $k=-1$, $B = (1,-1,1)^T$. The right eigenvector of this companion matrix for $\lambda$ is $(1,\lambda,\lambda^2)^T$, so for $\lambda=-1$ it is $(1,-1,1)^T$. That means $B$ is itself an eigenvector of $A$ for $\lambda=-1$. As a result, $AB = -B$ and $A^2B = B$, so $W_c = [\,B,\,-B,\,B\,]$ has rank 1. Only the $\lambda=-1$ mode is excited, and the modes at $-2$ and $-3$ are both uncontrollable.
