# Answer: $b=\ln 2$, and $a\approx 1.8244$ is the unique root of $(a-4)e^{-a}=2a-4$ in $(9/5,\,2)$

Take the cycle as $[0,2)$. The forcing phase is $[0,1)$ and the decay phase is $[1,2)$. The steady ripple has $e(0)=e(2)=\tfrac14$ at the cycle start and $e(1)=\tfrac12$ at the midpoint.

## 1. Finding $b$

During the decay phase, $e(t)=e(1)\,e^{-b(t-1)}$. Periodicity requires $e(2)=\tfrac14$:

$$\tfrac12 e^{-b}=\tfrac14 \;\Longrightarrow\; e^{-b}=\tfrac12 \;\Longrightarrow\; \boxed{b=\ln 2}.$$

## 2. The scalar equation for $a$

During the forcing phase, $e(t)=\tfrac1a+\left(e(0)-\tfrac1a\right)e^{-at}$. Setting $e(1)=\tfrac12$ with $e(0)=\tfrac14$:

$$\tfrac1a+\left(\tfrac14-\tfrac1a\right)e^{-a}=\tfrac12.$$

Multiplying by $4a$ and rearranging gives

$$\boxed{f(a):=2a-4-(a-4)e^{-a}=0,\qquad a>0.}$$

Note that $f(0)=-4+4=0$. This root is excluded because $a>0$ is required.

## 3. Exactly one $a>0$ satisfies the equation

The derivatives are:

- $f'(a)=2+(a-5)e^{-a}$
- $f''(a)=(6-a)e^{-a}$

**On $(0,6]$:**
- $f''>0$, so $f$ is strictly convex.
- $f(0)=0$ and $f'(0)=-3<0$, so $f<0$ just to the right of $0$.
- A strictly convex function that starts at $0$ and goes negative can cross zero at most once more.
- $f(6)=8-2e^{-6}>0$, so it does cross exactly once in $(0,6)$.

**On $[6,\infty)$:**
- $f'(a)=2+(a-5)e^{-a}>0$, so $f$ is increasing there.
- Since $f(6)>0$, there are no zeros.

Therefore there is exactly one root $a^*>0$.

## 4. A rational isolating interval

The interval $[9/5,\,2]$ isolates the root:

- **At $a=2$:** $f(2)=2e^{-2}>0$.
- **At $a=9/5$:** $f(9/5)=-\tfrac25+\tfrac{11}{5}e^{-9/5}$. This is negative exactly when $e^{9/5}>\tfrac{11}{2}=5.5$.
  - Truncating the Taylor series gives $e^{1.8}\ge 1+1.8+1.62+0.972+0.4374=5.8294>5.5$.
  - All omitted terms are positive, so this lower bound is rigorous. Hence $f(9/5)<0$.

By uniqueness from Section 3, $a^*\in(9/5,\,2)$.

A tighter interval is $(91/50,\,73/40)=(1.82,\,1.825)$:
- $f(1.82)\approx-0.0068$
- $f(1.825)\approx+0.00065$

This gives $a^*\approx 1.8244$.

**Sanity check on the ripple shape.** The forcing-phase equilibrium is $1/a^*\approx0.548>\tfrac12$. So $e$ rises monotonically from $\tfrac14$ to $\tfrac12$ during the first second, then halves during the second second.

## 5. The ripple is uniquely and globally attracting

Let $\lambda=\tfrac12 e^{-a}$ and $c=\tfrac{1-e^{-a}}{2a}$. Sampling at cycle starts gives the period map

$$P(e_0)=e^{-b}\left[e^{-a}e_0+\tfrac{1-e^{-a}}{a}\right]=\lambda e_0+c.$$

**Unique fixed point.** $P$ is affine with $0<\lambda<\tfrac12$, so it has exactly one fixed point $e^*=c/(1-\lambda)$. By the construction in Section 2, $e^*=\tfrac14$. So the periodic orbit is unique.

**Global convergence at cycle starts.** For any initial value,

$$e(2k)-\tfrac14=\lambda^k\left(e(0)-\tfrac14\right)\to0.$$

The Floquet multiplier is $\lambda=e^{-(a+b)}\approx0.081$.

**Convergence within each cycle.** Let $\delta=e-e_{\text{per}}$ be the difference between any solution and the periodic solution. It satisfies $\dot\delta=-a\delta$ or $\dot\delta=-b\delta$, depending on the phase. Hence $|\delta(t)|\le|\delta(0)|\,e^{-\min(a,b)\,t}$, and every trajectory converges uniformly and exponentially to the ripple.
