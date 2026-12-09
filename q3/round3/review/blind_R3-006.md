$$
A=\begin{bmatrix}0&1&0&0\\-25&0&25&0\\0&0&0&1\\50&0&-50&-3\end{bmatrix},\qquad
B=\begin{bmatrix}0\\-\tfrac12\\0\\0\end{bmatrix}
$$

**Spring stretch.** The block moves a distance $x_1$ away from the pulley. Because the rope cannot stretch, raising $m_2$ by $x_2$ pulls the rope's spring end a distance $x_2$ away from the pulley as well. So the spring's extra stretch is $x_1 - x_2$, and the spring tension is

$$T = T_0 + k(x_1 - x_2).$$

**Equilibrium check (u = 0).**
- On the block: $T_0 = m_1 g\sin\theta = 2(9.81)(0.5) = 9.81$ N.
- On the hanging mass: $T_0 = m_2 g = 9.81$ N.

These agree, so the equilibrium exists. The constant gravity and tension terms cancel once coordinates are measured from it.

**Equations of motion.**

Block (positive direction is down the incline; positive $u$ pushes up the incline):
$$m_1\ddot x_1 = m_1 g\sin\theta - T - u \;\Rightarrow\; \ddot x_1 = -\tfrac{k}{m_1}(x_1-x_2) - \tfrac{1}{m_1}u = -25x_1 + 25x_2 - 0.5\,u$$

Hanging mass (positive direction is up):
$$m_2\ddot x_2 = T - m_2 g - c\dot x_2 \;\Rightarrow\; \ddot x_2 = \tfrac{k}{m_2}(x_1-x_2) - \tfrac{c}{m_2}\dot x_2 = 50x_1 - 50x_2 - 3\dot x_2$$

Writing these in first-order form with the state $x = [x_1,\ \dot x_1,\ x_2,\ \dot x_2]^T$ gives the matrices $A$ and $B$ above.
