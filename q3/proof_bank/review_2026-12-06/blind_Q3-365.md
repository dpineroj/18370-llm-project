# Step-Response Extremum for $G(s)=\dfrac{s+z}{(s+a)(s+b)}$ with $z<a$

The step response peaks at
$$t^*=\frac{1}{b-a}\,\ln\!\frac{b-z}{a-z},$$
and this extremum is a **maximum**.

## 1. Slope of the step response

The zero-state unit-step response $y(t)$ has derivative equal to the impulse response:
$$\dot y(t)=g(t)=\mathcal L^{-1}\{G(s)\}.$$

Partial fractions give the residues:
$$G(s)=\frac{A}{s+a}+\frac{B}{s+b},\qquad A=\frac{z-a}{b-a},\quad B=\frac{b-z}{b-a}.$$

Note that $A+B=1$. So for $t\ge 0$:
$$\dot y(t)=\frac{(z-a)e^{-at}+(b-z)e^{-bt}}{b-a},\qquad \dot y(0^+)=1>0.$$

## 2. Time of the extremum

Setting $\dot y(t^*)=0$:
$$(b-z)e^{-bt^*}=(a-z)e^{-at^*}\;\Longrightarrow\; e^{(b-a)t^*}=\frac{b-z}{a-z}.$$

Solving for $t^*$:
$$\boxed{\,t^*=\frac{1}{b-a}\,\ln\!\frac{b-z}{a-z}\,}$$

Three facts follow when $z<a<b$:
- **It is positive.** Both $a-z>0$ and $b-z>a-z$, so the ratio exceeds 1 and $t^*>0$.
- **It is unique.** $\dot y=0$ is equivalent to $e^{(b-a)t}=\text{const}$. That expression is strictly monotone in $t$, so there is exactly one root.
- **The slope changes sign there.** At first $\dot y(0^+)=1>0$. As $t\to\infty$, the slow mode $e^{-at}$ dominates, and its coefficient $(z-a)/(b-a)$ is negative. So $\dot y>0$ on $(0,t^*)$ and $\dot y<0$ after $t^*$.

## 3. Nature of the extremum

Because the slope goes from positive to negative at $t^*$, the extremum is a **maximum**. The response rises, peaks at $t^*$, and then decreases monotonically to the steady-state value $y(\infty)=z/(ab)$.

The peak value simplifies to the following, where $r=\dfrac{a-z}{b-z}\in(0,1)$:
$$y(t^*)=\frac{z+(a-z)\,r^{a/(b-a)}}{ab}.$$

This exceeds $z/(ab)$ because $a-z>0$.

## 4. How the maximum looks for different $z$

| Range of $z$ | Zero location | What the maximum looks like |
|---|---|---|
| $0<z<a$ | LHP zero, slower than both poles | Overshoot above the positive final value $z/(ab)$ |
| $z=0$ | Zero at the origin | Positive hump that decays back to $0$ |
| $z<0$ | RHP (non-minimum-phase) zero | Initial wrong-way excursion: $y$ first goes positive, peaks at $t^*$, then settles to the negative final value $z/(ab)$ |

In the non-minimum-phase case the step response starts in the opposite direction from its final value. For $z\ge a$ the step response is monotone with no interior extremum. At $z=a$ the zero cancels the pole at $-a$.
