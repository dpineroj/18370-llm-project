# Ball on a pivoting beam: equation of motion and transfer function from motor angle to ball position

## Effective rolling radius

Each rail sits $w/2$ from the plane of motion. So the distance from the ball centre to the line joining the contact points is

$$\rho=\sqrt{R^2-(w/2)^2}=\sqrt{0.0004-0.000144}=0.016\ \text{m}.$$

## (a) Equation of motion

**Rolling constraint.** The contact points are fixed in the beam. In the beam frame, the ball rolls with relative angular velocity $-\dot r/\rho$. Rolling toward $+r$ on top of the rails means clockwise rotation, which is negative. The beam itself rotates at $\dot\theta$, so the ball's absolute angular velocity is

$$\omega=\dot\theta-\frac{\dot r}{\rho}.$$

**Energies.**
$$T=\tfrac12 m(\dot r^2+r^2\dot\theta^2)+\tfrac12 J\Big(\dot\theta-\frac{\dot r}{\rho}\Big)^2,\qquad V=mgr\sin\theta$$

**Lagrange's equation in $r$.** This gives

$$\boxed{\Big(m+\frac{J}{\rho^2}\Big)\ddot r-\frac{J}{\rho}\,\ddot\theta-m r\dot\theta^2+mg\sin\theta=0}$$

**Numerical coefficients.**
- $J/\rho^2=\tfrac25\cdot\tfrac{0.0004}{0.000256}\,m=0.625\,m$
- $J/\rho=\tfrac25\cdot\tfrac{0.0004}{0.016}\,m=0.01\,m$

Dividing through by $m$:

$$1.625\,\ddot r-0.01\,\ddot\theta-r\dot\theta^2+9.81\sin\theta=0$$

## (b) Linearization and transfer function

Linearizing about $r=0$, $\theta=0$ removes the $r\dot\theta^2$ term and sets $\sin\theta\approx\theta$:

$$1.625\,\ddot r=0.01\,\ddot\theta-9.81\,\theta$$

The actuation gives $\theta=(d/L)\alpha=0.03\,\alpha$. Taking Laplace transforms with zero initial conditions:

$$G(s)=\frac{R(s)}{A(s)}=\frac{0.03\,(0.01s^2-9.81)}{1.625\,s^2}$$

In exact rational form:

$$\boxed{G(s)=\frac{3s^2-2943}{16250\,s^2}}$$

## (c) Zeros

The numerator $3s^2-2943$ vanishes when $s^2=981$:

$$s=\pm\sqrt{981}=\pm 31.32\ \text{s}^{-1}$$

One of these zeros lies in the right half-plane, so the system is non-minimum-phase. This comes from the $\ddot\theta$ coupling through the ball's rotational inertia.

## (d) Low-frequency gain

$$K=\lim_{s\to0}s^2G(s)=-\frac{2943}{16250}=-0.1811\ \text{m/(rad·s}^2)$$

The sign is negative because a positive $\alpha$ raises the right-hand end of the beam, so the ball accelerates toward negative $r$.
