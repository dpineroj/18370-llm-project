**Result**

$$
A=\begin{bmatrix}
0 & 1 & 0 & 0\\
-16.2 & -0.2 & 6.4 & 0\\
0 & 0 & 0 & 1\\
6.4 & 0 & -16.2 & -0.2
\end{bmatrix},\qquad
B=\begin{bmatrix}0\\ 2\\ 0\\ 0\end{bmatrix}
$$

The state is $x=[\theta_1,\ \dot\theta_1,\ \theta_2,\ \dot\theta_2]^T$.

**Moment of inertia about each pivot:** $I = mL^2 = 0.5\cdot 1^2 = 0.5$ kg·m².

**Gravity torque:** $-mgL\sin\theta_i \approx -mgL\,\theta_i = -4.9\,\theta_i$.

**Spring torque:**
- For small angles, each attachment point moves horizontally by $a\theta_i$.
- The spring extension is therefore $a(\theta_2-\theta_1)$.
- On the left rod, the spring force is $k a(\theta_2-\theta_1)$ to the right. Its moment arm is $a$, so the torque is $k a^2(\theta_2-\theta_1)$.
- On the right rod, the torque is equal and opposite.
- The coupling constant is $k a^2 = 20\cdot 0.16 = 3.2$ N·m/rad.

**Equations of motion:**

$$0.5\,\ddot\theta_1 = -4.9\theta_1 - 3.2(\theta_1-\theta_2) - 0.1\dot\theta_1 + u$$

$$0.5\,\ddot\theta_2 = -4.9\theta_2 - 3.2(\theta_2-\theta_1) - 0.1\dot\theta_2$$

**Dividing by 0.5:**

$$\ddot\theta_1 = -16.2\,\theta_1 - 0.2\,\dot\theta_1 + 6.4\,\theta_2 + 2u$$

$$\ddot\theta_2 = 6.4\,\theta_1 - 16.2\,\theta_2 - 0.2\,\dot\theta_2$$

These two lines give the second and fourth rows of $A$ and $B$ above.
