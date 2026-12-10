$$\boxed{\;z\in(-\infty,\,-1]\;}$$

**Approach.** The step response is $y(t)=\int_0^t g(\tau)\,d\tau$, where $g$ is the impulse response. So $y$ is monotone exactly when $g(t)$ never changes sign on $(0,\infty)$.

**Impulse response.** Partial fractions give

$$G(s)=\frac{-(1+z)/3}{s+1}+\frac{(2+z)/2}{s+2}+\frac{-(4+z)/6}{s+4},$$

so

$$6\,g(t)= -2(1+z)e^{-t}+3(2+z)e^{-2t}-(4+z)e^{-4t}.$$

**Reduce to a polynomial.** Substitute $x=e^{-t}$. As $t$ runs over $(0,\infty)$, $x$ runs over $(0,1)$. Then

$$6g = x\,h(x),\qquad h(x)= -(4+z)x^3+3(2+z)x-2(1+z).$$

$h(1)=0$, which matches $g(0)=0$ for relative degree 2. Dividing out the root at $x=1$:

$$h(x)=(x-1)\,q(x),\qquad q(x)=-(4+z)x^2-(4+z)x+2(1+z).$$

On $(0,1)$ both $x>0$ and $x-1<0$. So $g$ keeps one sign exactly when $q$ keeps one sign on $(0,1)$.

**Sign analysis of $q$.**
- At the right end, $q(1)=-6<0$ for every $z$. So we need $q\le 0$ on the whole interval.
- The vertex of $q$ is at $x=-\tfrac12$, so $q$ is monotone on $(0,1)$. Its maximum on $[0,1]$ is therefore at an endpoint.
- **Case $z>-4$:** $q$ is decreasing on $(0,1)$, so the maximum is $q(0)=2(1+z)$. We need $2(1+z)\le 0$, i.e. $z\le -1$.
- **Case $z=-4$:** $q\equiv -6$, which is fine.
- **Case $z<-4$:** $q$ is increasing on $(0,1)$, so its maximum is $q(1)=-6<0$, which is fine.
- **Case $z>-1$:** $q(0)>0>q(1)$, so $q$ changes sign. The response then has an undershoot (non-minimum phase) or an overshoot.

**Cancellation cases.** These are consistent with the result:
- $z=-1$ gives $\frac{1}{(s+2)(s+4)}$, which has a monotone response.
- $z=-2$ and $z=-4$ also give monotone responses.

In all monotone cases $g\ge 0$, so $y(t)$ is nondecreasing.
