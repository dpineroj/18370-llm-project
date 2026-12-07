The estimator matrix is

$$
\boxed{\,L=\left(O_m^T R^{-1} O_m\right)^{-1} O_m^T R^{-1}\,},\qquad \hat x_0 = LY
$$

where $Y\in\mathbb{R}^{mp}$ stacks $y_0,\dots,y_{m-1}$ and $\hat x_0$ estimates the initial state $x_0$.

## Setup

With noise $v_k$, the measurements are $y_k = CA^k x_0 + v_k$. Stacking them gives

$$
Y = O_m x_0 + V,\qquad \mathbb{E}[VV^T]=R \succ 0 .
$$

We minimize

$$
J(x) = (Y-O_m x)^T R^{-1}(Y-O_m x).
$$

## Derivation

**Expand $J$.** $R^{-1}$ is symmetric, so

$$
J(x) = Y^TR^{-1}Y - 2x^T O_m^T R^{-1} Y + x^T O_m^T R^{-1} O_m\, x .
$$

**Set the gradient to zero.**

$$
\nabla_x J = -2\,O_m^T R^{-1} Y + 2\,O_m^T R^{-1} O_m\, x = 0
\quad\Longrightarrow\quad
O_m^T R^{-1} O_m\, x = O_m^T R^{-1} Y .
$$

**Show the matrix is invertible.** Let $M = O_m^T R^{-1} O_m$. For any $z\neq 0$, full column rank gives $O_m z \neq 0$. Since $R^{-1}\succ 0$,

$$
z^T M z = (O_m z)^T R^{-1}(O_m z) > 0 .
$$

So $M \succ 0$, which means $M$ is invertible.

**Confirm it is the unique minimizer.** The Hessian is $2M \succ 0$. Therefore $J$ is strictly convex, and the stationary point is the unique global minimizer:

$$
\hat x_0 = \left(O_m^T R^{-1} O_m\right)^{-1} O_m^T R^{-1}\, Y .
$$

An equivalent route is whitening. Write $R = R^{1/2}R^{T/2}$. Then $J = \|R^{-1/2}Y - R^{-1/2}O_m x\|^2$, and the ordinary least-squares solution with the pseudoinverse $(R^{-1/2}O_m)^{+}R^{-1/2}$ gives the same $L$.

## Properties

- **Left inverse:** $L\,O_m = I_n$. With exact (noise-free) outputs, $\hat x_0 = x_0$ exactly. If the noise has zero mean, the estimator is unbiased.
- **Error covariance:** $\operatorname{Cov}(\hat x_0 - x_0) = L R L^T = \left(O_m^T R^{-1} O_m\right)^{-1}$. By the Gauss–Markov theorem, this is the smallest covariance among linear unbiased estimators.
- **White noise case:** If $R=\sigma^2 I$, then $L$ reduces to the Moore–Penrose pseudoinverse $O_m^{+}=(O_m^TO_m)^{-1}O_m^T$.
- **Current state:** The state at any later sample follows as $\hat x_k = A^k \hat x_0$.
