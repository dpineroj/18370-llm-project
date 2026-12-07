$$-\frac{a}{b}<K\le \frac{a\,e^{-aT}}{b\,(1-e^{-aT})}=\frac{a}{b\,(e^{aT}-1)}$$

The upper endpoint $K=p/g$ gives deadbeat convergence.

**Exact discretization.** With $u$ held constant over each interval,

$$x_{k+1}=p\,x_k+g\,u_k,\qquad p=e^{-aT}\in(0,1),\quad g=\frac{b(1-p)}{a}>0.$$

**Closed loop.** With $u_k=-Kx_k$,

$$x_{k+1}=\lambda\,x_k,\qquad \lambda=p-gK,$$

so $x_k=\lambda^k x_0$.

**Conditions on $\lambda$.**
- No sign reversals requires $\lambda\ge 0$. A negative $\lambda$ makes $x_k$ alternate in sign.
- Decay in magnitude to zero requires $\lambda<1$.
- The case $\lambda=0$ is allowed. It is the deadbeat case: $x_1=0$, and the state stays at zero afterwards.

So we need $0\le p-gK<1$.

**Solving for $K$** (using $g>0$):
- $p-gK<1$ gives $K>-\dfrac{1-p}{g}=-\dfrac{a}{b}$.
- $p-gK\ge 0$ gives $K\le \dfrac{p}{g}$, which is the upper bound stated above.

**Remarks**
- Inside this range, $|x_k|$ decreases monotonically at the geometric rate $\lambda=p-gK$.
- Choosing $K>0$ speeds convergence beyond the open-loop rate $p$.
- Choosing $-a/b<K<0$ is still admissible but slows convergence. At $K=-a/b$ the pole reaches $1$ and the state no longer decays.
- Gains above $p/g$ make $\lambda<0$, which causes sign reversals (oscillation).
- Gains above $(1+p)/g$ make $\lambda<-1$, and the loop becomes unstable.
