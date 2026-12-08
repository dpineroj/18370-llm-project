$$A=\begin{bmatrix}0&0&1&0\\0&0&0&1\\-3&-2&-1&-0.5\\-3&-6&-1&-1.5\end{bmatrix},\qquad B=\begin{bmatrix}0\\0\\0\\-1\end{bmatrix}$$

**Equations of motion**

When $z = x_1 - x_2 > 0$, spring 2 is compressed. It then pushes cart 1 to the left and cart 2 to the right. Damper 2 behaves the same way with $\dot z$.

$$m_1\ddot x_1 = -k_1x_1 - c_1\dot x_1 - k_2 z - c_2\dot z$$
$$m_2\ddot x_2 = k_2 z + c_2\dot z + u$$

**Substitute the numbers**

$$\ddot x_1 = \tfrac{1}{2}(-6x_1 - 2\dot x_1 - 4z - \dot z) = -3x_1 - 2z - \dot x_1 - 0.5\,\dot z$$
$$\ddot x_2 = 4z + \dot z + u$$

**Relative acceleration**

$$\ddot z = \ddot x_1 - \ddot x_2 = -3x_1 - 6z - \dot x_1 - 1.5\,\dot z - u$$

**State-space form**

The first two rows of $A$ follow directly from $\dot x_1 = \dot x_1$ and $\dot z = \dot z$. The last two rows are the expressions for $\ddot x_1$ and $\ddot z$ above. The input reaches only the $\ddot z$ equation, through the $-u$ term, which gives the $-1$ in $B$.
