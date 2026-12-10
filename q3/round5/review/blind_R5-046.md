$$\boxed{\;a\in(-\infty,\,0)\,\cup\,(0,\,1)\;}$$

That is, all $a<1$ except $a=0$. The endpoint $a=1$ is excluded, and $a=0$ is an isolated excluded point.

The approach is to find the eigenvalues of $A$, then use the PBH (Popov–Belevitch–Hautus) eigenvector test to see which modes the input cannot reach.

**Eigenstructure.** $A$ is symmetric with:
- $\lambda_1=a+1$, eigenvector $v_1=(1,1,0)^T$
- $\lambda_2=a-1$, eigenvector $v_2=(1,-1,0)^T$
- $\lambda_3=1$, eigenvector $v_3=(0,0,1)^T$

**Controllability.** Because $A$ is symmetric, $v_2$ is also a left eigenvector, and $v_2^T B = 1-1+0 = 0$. By PBH, the mode $\lambda_2=a-1$ is uncontrollable for every $a$. So $(A,B)$ is **never controllable**. You can confirm this directly with the controllability matrix:
$$W_c=\begin{pmatrix}1&a+1&(a+1)^2\\1&a+1&(a+1)^2\\1&1&1\end{pmatrix},$$
whose first two rows are identical, so $\operatorname{rank}W_c\le 2$.

**Stabilizability.** $(A,B)$ is stabilizable exactly when every uncontrollable mode has negative real part.

- **The mode $a-1$:** it is always uncontrollable, so we need $a-1<0$, i.e. $a<1$.
- **The other modes, $a+1$ and $1$:** $B = v_1 + v_3$ has nonzero components along both eigenvectors. So when $a+1\neq 1$, both modes are controllable and feedback can place them anywhere.
- **The case $a=0$:** here $a+1=1$, so the eigenvalue $1$ has a 2-dimensional eigenspace $\text{span}\{v_1,v_3\}$, which contains $B$. The PBH test at $\lambda=1$ gives
$$\operatorname{rank}[A-I\;\;B]=\operatorname{rank}\begin{pmatrix}-1&1&0&1\\1&-1&0&1\\0&0&0&1\end{pmatrix}=2<3.$$
So an unstable mode at $\lambda=1$ is uncontrollable, and $a=0$ is not stabilizable.
- **The case $a=2$:** the eigenvalues $a-1$ and $1$ coincide, but this is already excluded by $a<1$.

Putting these together: since $(A,B)$ is never controllable, the answer is simply the set where it is stabilizable, which is $a<1$ with $a\neq 0$.
