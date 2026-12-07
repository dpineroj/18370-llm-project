**Answer:** the only optimal blackout is $[1/3,\,2/3]$, i.e. $a^*=1/3$, and the minimum cost is $162/13\approx 12.46$. Without any blackout the minimum would be $12$.

The approach is to compute the best cost for each fixed $a$ as a closed-form function $J(a)$, then minimize over $a$.

## 1. Rewrite the problem as constraints on $u$

Starting from rest at $(0,0)$:
$$v(1)=\int_0^1 u\,dt,\qquad x(1)=\int_0^1(1-t)\,u\,dt .$$

The endpoint conditions $v(1)=0$ and $x(1)=1$ are therefore equivalent to two linear constraints:
$$\int_S u\,dt=0,\qquad \int_S t\,u\,dt=-1 .$$

Here $S=[0,a]\cup[a+\tfrac13,1]$ is where the actuator may act. The set has length $|S|=2/3$, and $u=0$ off $S$.

## 2. Optimal command for a fixed $a$

Write the moments of $S$ as $m_k=\int_S t^k\,dt$. Let $p(t)=\alpha+\beta t$ on $S$, with $\alpha,\beta$ chosen to satisfy both constraints. This means solving
$$\begin{pmatrix}m_0&m_1\\ m_1&m_2\end{pmatrix}\begin{pmatrix}\alpha\\ \beta\end{pmatrix}=\begin{pmatrix}0\\-1\end{pmatrix}.$$

The matrix is a Gram matrix with determinant $D=m_0m_2-m_1^2>0$, so it is invertible.

**Why $p$ is optimal.** Take any feasible $u$. Then $w=u-p$ satisfies $\int_S w=\int_S t\,w=0$, so $\int_S p\,w=0$. Hence
$$\int u^2=\int p^2+\int w^2\ \ge\ \int p^2,$$
with equality only when $u=p$ almost everywhere.

**The cost of $p$.** Since $\int_S p^2=\alpha\cdot 0+\beta\cdot(-1)=-\beta$, the optimal cost is
$$J(a)=-\beta=\frac{m_0}{D}.$$

## 3. Closed form for $J(a)$

Let $b=a+\tfrac16$ be the centre of the gap. Direct integration gives
$$m_0=\tfrac23,\qquad m_1=\tfrac12-\tfrac b3,\qquad m_2=\tfrac{107}{324}-\tfrac{b^2}{3}.$$

Substituting into $D$:
$$D=\frac{b(1-b)}{3}-\frac{29}{972}=\frac{52-324\,(a-\tfrac13)^2}{972}.$$

Therefore
$$\boxed{\,J(a)=\frac{162}{13-81\,(a-\tfrac13)^2}\,},\qquad 0\le a\le \tfrac23 .$$

The denominator is at least $4$ on this interval, so $J$ is finite everywhere. For example, $J(0)=J(2/3)=40.5$.

## 4. Optimum

- $J$ is minimized exactly when the denominator is maximized, which happens only at $a=1/3$.
- At that point $J(1/3)=162/13$.
- With $S=[0,\tfrac13]\cup[\tfrac23,1]$, solving the system gives $\beta=-2\alpha$ and $\alpha=81/13$. The optimal command is
$$u^*(t)=\tfrac{81}{13}(1-2t)\ \text{on } S,\qquad u^*=0 \text{ on } [\tfrac13,\tfrac23].$$
- Check: $\int (u^*)^2=(81/13)^2\cdot\tfrac{26}{81}=162/13$.

## 5. Why shifting the blackout either way cannot help

Differentiating the closed form:
$$J'(a)=\frac{162\cdot 162\,(a-\tfrac13)}{\bigl(13-81(a-\tfrac13)^2\bigr)^2}.$$

- $J'(a)<0$ for $a<1/3$ and $J'(a)>0$ for $a>1/3$.
- So $J$ is strictly decreasing up to $a=1/3$ and strictly increasing after it.
- Any shift $\delta\ne0$ gives an exact increase:
$$J(\tfrac13+\delta)-J(\tfrac13)=\frac{162\cdot81\,\delta^2}{13\,(13-81\delta^2)}>0.$$
- No other command can compensate for the shift, because step 2 shows $J(a)$ is already the best possible cost for each fixed $a$.

**Physical reading.** The cost equals $1/\bigl(|S|\cdot\mathrm{Var}_S(t)\bigr)$, where $\mathrm{Var}_S(t)$ is the variance of $t$ under the uniform distribution on $S$. A centred gap pushes the allowed actuation times as far apart as possible, toward the ends where acceleration and braking are most effective, and that maximizes the variance.

**Symmetry check.** Time reversal ($t\mapsto1-t$, $x\mapsto1-x$) maps a blackout at $a$ to one at $2/3-a$. This matches $J$ being even about $1/3$.
