**Answer:** $\{b : \text{undershoot}\} = (-\infty,\,0)\ \cup\ (0,\ 0.2429)$

- $b=0$ is **excluded**, because $y_{ss}=0$.
- $b\approx 0.2429$ is **excluded**, because at this value the response only touches zero and does not cross it.
- The left end is unbounded, so there is no endpoint to include.
- There are no isolated points.

**Step response**

The poles are $-1\pm 2j$, and the final value is $y_{ss}=b/5$.

The derivative of the step response is the impulse response:
$$y'(t)=g(t)=e^{-t}\Big[\cos 2t+\tfrac{b-1}{2}\sin 2t\Big],\qquad y'(0)=1 .$$

Integrating with $y(0)=0$ gives
$$y(t)=\tfrac{b}{5}\big(1-e^{-t}\cos 2t\big)+\tfrac{5-b}{10}\,e^{-t}\sin 2t .$$

**Case $b<0$:** Here $y_{ss}<0$. Since $y(0)=0$ and $y'(0)=1>0$, $y$ is positive just after $t=0$. So there is always undershoot.

**Case $b=0$:** $y_{ss}=0$, so by the definition there is no undershoot.

**Case $b>0$:** Here $y_{ss}>0$, so undershoot means $y$ goes negative.

1. Write $\theta=2t$ and $k=(b-1)/2$, so that $y'\propto\cos\theta+k\sin\theta = R\cos(\theta-\varphi)$ with $\tan\varphi=k$.
2. The first local maximum is at $\theta=\varphi+\pi/2$. The first local minimum is at $\theta_2=\varphi+3\pi/2$.
3. Later minima are scaled by an extra factor $e^{-\pi}$ per period, so the first minimum is the deepest.
4. At $\theta_2$ we have $\cos\theta_2=\sin\varphi$ and $\sin\theta_2=-\cos\varphi$. Substituting and simplifying gives
$$y_{\min}\ \propto\ b\,e^{\theta_2/2}-\sqrt{b^2-2b+5},\qquad \theta_2=\tfrac{3\pi}{2}+\arctan\tfrac{b-1}{2}.$$
5. So undershoot occurs exactly when
$$b\,e^{3\pi/4+\frac12\arctan\frac{b-1}{2}}<\sqrt{b^2-2b+5}.$$

The left-hand side minus the right-hand side increases with $b$. I solved for the root by hand numerically:

| $b$ | difference |
|---|---|
| 0.24 | −0.0275 |
| 0.25 | +0.0686 |
| 0.2429 | about +0.0001 |

This gives the boundary $b^*\approx 0.2429$.

So for $0<b<0.2429$ there is undershoot. At $b=b^*$ the minimum is exactly zero, so the response touches zero without crossing. For $b>b^*$ there is no undershoot.
