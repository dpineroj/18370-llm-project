# Draining Time for a Tank with Square-Root Outflow

## Setting up the drain problem

With the inflow shut off ($q=0$), the model becomes

$$A\dot h = -b\sqrt{h}, \qquad h(0)=h_0>0.$$

Substitute $u=\sqrt{h}$, so $h=u^2$ and $\dot h = 2u\dot u$. For $h>0$ (so $u>0$):

$$2Au\,\dot u = -b\,u \quad\Longrightarrow\quad \dot u = -\frac{b}{2A}.$$

So $\sqrt h$ falls **linearly** in time:

$$\sqrt{h(t)} = \sqrt{h_0} - \frac{b}{2A}\,t, \qquad h(t) = \left(\sqrt{h_0} - \frac{b}{2A}\,t\right)^2.$$

## First time the tank is empty

Setting $\sqrt{h}=0$ gives

$$\boxed{\,T = \frac{2A\sqrt{h_0}}{b}\,}$$

This is a **finite** time, unlike linear outflow, which only decays exponentially.

The sensor reading is $y(t)=\alpha h(t)=\alpha\left(\sqrt{h_0}-\tfrac{b}{2A}t\right)^2$. It also reaches zero at $T$. The gain $\alpha$ scales the reading but does not affect $T$.

## Why the formula must not be extended past $T$

For $t>T$ the expression $\left(\sqrt{h_0}-\tfrac{b}{2A}t\right)^2$ becomes positive and grows again. Read literally, the tank would refill with no inflow. This is wrong for three reasons.

1. **The substitution breaks.** The step $u=\sqrt h$ assumes $u\ge 0$. After $T$, the extended $u$ is negative, so $\sqrt{h}=|u|=-u\neq u$.
   - Differentiating the extended formula gives $A\dot h = +b\sqrt h$.
   - That is a different equation, describing outflow running backwards. It is not the tank model.

2. **The model is only valid for $h>0$.**
   - It was stated only for $h>0$, and $\sqrt h$ is undefined for $h<0$.
   - At $h=0$ the right-hand side $-b\sqrt h$ is not Lipschitz, since its slope becomes infinite.
   - So the usual uniqueness theorem does not apply there. This lack of Lipschitz continuity is exactly what allows the tank to empty in finite time.
   - Uniqueness also fails backward in time: from $h=0$, you cannot tell when the tank emptied.

3. **Physics.** Once empty, with $q=0$, there is nothing left to drain and nothing flowing in. The physically correct continuation is

$$h(t)=0,\quad y(t)=0 \qquad \text{for } t\ge T,$$

which satisfies $A\dot h = -b\sqrt{h}$ trivially, since both sides are zero.

So the complete solution is

$$h(t)=\begin{cases}\left(\sqrt{h_0}-\dfrac{b}{2A}t\right)^2, & 0\le t\le T,\\[2mm] 0, & t\ge T.\end{cases}$$
