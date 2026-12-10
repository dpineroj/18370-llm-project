# Nyquist Analysis of $L(s) = K\dfrac{s+1}{(s^2+4)(s+0.5)}$

**Results:** the arc in (a) runs clockwise from $-12.53^\circ$ to $167.5^\circ$. For $K=1$, $N = Z = 2$. For $K=-3$, $N = Z = 1$. The closed loop is stable exactly for $K \in (-2, 0)$.

## (a) Image of the indentation at $s = +2j$

On the indentation write $s = 2j + \varepsilon e^{j\varphi}$. Traversed with increasing $\omega$ and bulging into the right half-plane, $\varphi$ goes from $-90^\circ$ through $0^\circ$ to $+90^\circ$. This is counterclockwise in the $s$-plane.

Near the pole:

$$G_0(s) \approx \frac{C}{\varepsilon e^{j\varphi}}, \qquad C = \frac{1+2j}{(4j)(0.5+2j)} = \frac{1+2j}{-8+2j}$$

The angle of $C$ is:

$$\arg C = \arctan 2 - (180^\circ - \arctan 0.25) = 63.435^\circ - 165.964^\circ = -102.529^\circ$$

The image angle is $\arg C - \varphi$. It has magnitude $|C|/\varepsilon \to \infty$.

- **Starting angle** ($\varphi = -90^\circ$): $-102.529^\circ + 90^\circ = \mathbf{-12.53^\circ}$
- **Ending angle** ($\varphi = +90^\circ$): $-192.529^\circ$, which equals $\mathbf{167.5^\circ}$ in $(-180^\circ, 180^\circ]$
- **Direction:** the arc passes through $-102.53^\circ$ at $\varphi = 0$. It sweeps $180^\circ$ **clockwise**.

## (b) Encirclements and closed-loop RHP poles

There are no open-loop poles in the open right half-plane, and $\pm 2j$ are excluded by the indentations. So $P = 0$ and $N = Z$.

The characteristic polynomial is:

$$s^3 + 0.5s^2 + (4+K)s + (2+K)$$

Its Routh first column is:

$$1,\quad 0.5,\quad \frac{0.5(4+K) - (2+K)}{0.5} = -K,\quad 2+K$$

- **$K = 1$:** the column is $1, 0.5, -1, 3$. There are 2 sign changes, so $\mathbf{N = 2,\ Z = 2}$.
- **$K = -3$:** the column is $1, 0.5, 3, -1$. There is 1 sign change, so $\mathbf{N = 1,\ Z = 1}$.

## (c) Stability set and $Z$ on each interval

All first-column entries must be positive. This requires $-K > 0$ and $2 + K > 0$.

$$\boxed{\{K \in \mathbb{R} : -2 < K < 0\} = (-2,\,0)}$$

Behaviour at the boundaries:
- At $K = -2$ there is a closed-loop pole at $s = 0$.
- At $K = 0$ the poles at $\pm 2j$ remain. That value is also excluded by assumption.

| Interval | Routh sign pattern | $Z$ (= $N$) |
|---|---|---|
| $K < -2$ | $+,+,+,-$ | **1** |
| $-2 < K < 0$ | $+,+,+,+$ | **0** (stable) |
| $K > 0$ | $+,+,-,+$ | **2** |
