**Answers:** $k_1 = 7/2$, $k_2 = 13/2$, $G_{ed}(s) = -\dfrac{2s}{s^2+6s+13}$, and the peak error is $\max|e| = \frac{2}{\sqrt{13}}\,e^{-\frac32\arctan(2/3)} \approx 0.2296$.

## (a) Gains

Substitute the control law into the plant. The augmented system is

$$
\begin{bmatrix}\dot x\\ \dot z\end{bmatrix}=
\begin{bmatrix}1-2k_1 & -2k_2\\ 1 & 0\end{bmatrix}
\begin{bmatrix}x\\ z\end{bmatrix}+
\begin{bmatrix}2\\0\end{bmatrix}d .
$$

Its characteristic polynomial is

$$s^2 + (2k_1-1)s + 2k_2.$$

The desired polynomial is $(s+3)^2+4 = s^2+6s+13$. Matching coefficients:

- $2k_1 - 1 = 6$, so $k_1 = 3.5$.
- $2k_2 = 13$, so $k_2 = 6.5$.

## (b) Disturbance-to-error transfer function

Take Laplace transforms with zero initial conditions. The integrator gives $Z = X/s$. The plant equation becomes

$$sX = -6X - \frac{13}{s}X + 2D.$$

Multiplying through by $s$ gives $X(s^2+6s+13) = 2sD$. Since $e = -x$:

$$G_{ed}(s) = \frac{E(s)}{D(s)} = -\frac{2s}{s^2+6s+13}.$$

The zero at $s=0$ means a constant load disturbance is fully rejected in steady state.

## (c) Peak error for a unit step disturbance

For $D(s) = 1/s$:

$$E(s) = -\frac{2}{(s+3)^2+4}.$$

Inverting gives

$$e(t) = -e^{-3t}\sin 2t.$$

So $|e(t)| = e^{-3t}\sin 2t$ on the first lobe.

To find the peak, set the derivative to zero:

$$e^{-3t}\,(2\cos 2t - 3\sin 2t) = 0.$$

This gives $\tan 2t^* = 2/3$, so $t^* = \tfrac12\arctan(2/3) \approx 0.2940$ s. At this point $\sin 2t^* = 2/\sqrt{13}$.

Later local maxima are smaller, because each is reduced by a further factor of $e^{-3\pi/2}$.

$$\max_{t\ge0}|e(t)| = \frac{2}{\sqrt{13}}\;e^{-\frac{3}{2}\arctan(2/3)} \approx 0.2296.$$

This peak value of the error is $e(t^*) \approx -0.2296$.
