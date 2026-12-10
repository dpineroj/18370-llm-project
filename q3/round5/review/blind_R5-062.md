**Answer:** $H(z)$ has exactly **one** finite zero,

$$z_1=-\frac{e^{-0.3}-e^{-0.5}}{1-e^{-0.3}}=-\frac{e^{-0.3}\left(1-e^{-0.2}\right)}{1-e^{-0.3}}\approx -0.5181 .$$

It comes from the 0.2 s fractional part of the delay.

**1. Split the delay into whole and fractional periods**

$$\tau = 1.2 = 2h + 0.2.$$

**2. Find which inputs act within one sample interval**

The plant input at time $t$ is $u(t-1.2)$. It switches value at $t = jh + 1.2 = (j+2)h + 0.2$. So over the interval $[kh,(k+1)h)$:

- for $t\in[kh,\;kh+0.2)$ the input is $u_{k-3}$, which lasts 0.2 s;
- for $t\in[kh+0.2,\;kh+0.5)$ the input is $u_{k-2}$, which lasts 0.3 s.

**3. Integrate the first-order plant over one period**

The plant is $\dot y = -y + 2u(t-1.2)$. Integrating from $kh$ to $(k+1)h$ gives:

$$y_{k+1}=e^{-0.5}y_k+2e^{-0.3}\left(1-e^{-0.2}\right)u_{k-3}+2\left(1-e^{-0.3}\right)u_{k-2}.$$

**4. Write the pulse transfer function**

$$H(z)=\frac{2\left(1-e^{-0.3}\right)z+2e^{-0.3}\left(1-e^{-0.2}\right)}{z^{3}\left(z-e^{-0.5}\right)}$$

There are no common factors to cancel. The numerator is nonzero at $z=0$, and its root is not equal to the pole $e^{-0.5}$.

**5. Solve for the finite zero**

The numerator is first order, so there is exactly one finite zero. Setting it to zero gives the expression for $z_1$ above.

Numerically, $e^{-0.3}=0.740818$ and $e^{-0.5}=0.606531$. The ratio is $0.134288/0.259182=0.51812$, so $z_1 \approx -0.5181$.

This zero lies inside the unit circle on the negative real axis.
