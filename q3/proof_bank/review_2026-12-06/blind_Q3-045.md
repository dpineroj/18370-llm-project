**Answers:** (a) $M = \tfrac12 + \tau$, so the set of possible values is exactly the open interval $(\tfrac12, \infty)$, and every value is attained by an internally stabilizing controller. (b) The open-loop final output minus the closed-loop final output is $0$.

## Setup

- The plant $P(s)=\dfrac{4}{s^2+2s+4}$ has poles $-1\pm j\sqrt3$, so it is stable, and $P(0)=1$.
- Define $Q := C/(1+PC)$, the transfer from $r$ to $u$.
- The command impulse response $g$ is the inverse Laplace transform of the $r\to y$ map: $T = PC/(1+PC) = PQ$.

## (a)

**Computing $M$.** With $Q=1/(1+\tau s)$:

$$G(s)=T(s)=\frac{4}{(s^2+2s+4)(1+\tau s)}.$$

This $G$ is strictly proper and stable, so $g$ decays exponentially. Therefore $\int_0^\infty t\,g(t)\,dt = -G'(0)$.

Since $G(0)=1$, we have $-G'(0) = -\left.\frac{d}{ds}\ln G\right|_{s=0}$. Differentiating:

$$\frac{d}{ds}\ln G = -\frac{2s+2}{s^2+2s+4}-\frac{\tau}{1+\tau s}.$$

At $s=0$ this equals $-\tfrac12-\tau$. Hence

$$M=\tau+\tfrac12 .$$

As $\tau$ ranges over $(0,\infty)$, $M$ ranges exactly over $(\tfrac12,\infty)$. Each value $M=m>\tfrac12$ corresponds to the unique choice $\tau=m-\tfrac12$.

**The controller is determined.** From $Q = C/(1+PC)$ we get $C = Q/(1-PQ)$. Compute:

$$1-PQ=\frac{(s^2+2s+4)(1+\tau s)-4}{(s^2+2s+4)(1+\tau s)}=\frac{s\,\big(\tau s^2+(2\tau+1)s+4\tau+2\big)}{(s^2+2s+4)(1+\tau s)}.$$

Therefore

$$C(s)=\frac{s^2+2s+4}{s\,\big(\tau s^2+(2\tau+1)s+4\tau+2\big)}.$$

This $C$ is real-rational and strictly proper, hence causal. It is unique as a transfer function. Also $1+PC = 1/(1-PQ)\not\equiv 0$, so the loop is well-posed.

**Internal stability.** The closed-loop maps from $(r,n,d)$ to $(u,y)$ are built from four transfers:

- $C/(1+PC)=Q$
- $PC/(1+PC)=PQ$
- $1/(1+PC)=1-PQ$
- $P/(1+PC)=P(1-PQ)$

Each of these is a product or sum of the stable proper functions $P$ and $Q$. Since $\tau>0$, $Q$ has its only pole at $-1/\tau<0$. So all four transfers are stable and proper.

The loop is therefore internally stable for every $\tau>0$. This means every $M\in(\tfrac12,\infty)$ is attained by an internally stabilizing controller. Values $M\le\tfrac12$ are impossible because they would require $\tau\le 0$.

## (b)

Here $Q=1/(1+s)$, which is the case $\tau=1$, so the loop is internally stable by part (a).

- **Open loop:** a unit step applied at the plant input gives final output $P(0)=1$, by the final value theorem since $P$ is stable.
- **Closed loop:** a unit step applied to the command gives final output $T(0)=P(0)\,Q(0)=1\cdot 1=1$.

The open-loop final output minus the closed-loop final output is therefore $1 - 1 = \mathbf{0}$.
