**Answers:** (a) **2** sign changes. (b) $t_1 = \ln(4-\sqrt6) \approx 0.4386$.

**Step response.** The Laplace transform of the step response is

$$Y(s)=\frac{(s-1)(s-2)}{s(s+1)(s+2)(s+3)}.$$

Partial fractions give these residues:

- At $s=0$: $\tfrac{2}{6}=\tfrac13$
- At $s=-1$: $\tfrac{(-2)(-3)}{(-1)(1)(2)}=-3$
- At $s=-2$: $\tfrac{(-3)(-4)}{(-2)(-1)(1)}=6$
- At $s=-3$: $\tfrac{(-4)(-5)}{(-3)(-2)(-1)}=-\tfrac{10}{3}$

Therefore

$$y(t)=\tfrac13-3e^{-t}+6e^{-2t}-\tfrac{10}{3}e^{-3t}.$$

**Zeros.** Let $x=e^{-t}$. For $t>0$, $x$ lies in $(0,1)$. Then

$$3y=-10x^3+18x^2-9x+1=(x-1)(-10x^2+8x-1).$$

- The root $x=1$ corresponds to $t=0$, which is not counted.
- The other roots solve $10x^2-8x+1=0$, so $x=\dfrac{4\pm\sqrt6}{10}$.
- Both roots, about $0.6449$ and $0.1551$, lie in $(0,1)$. They are simple roots, so $y$ changes sign at each.

**Sign pattern.** The relative degree is 1, so $y'(0^+)=1>0$ and $y$ starts positive. It crosses to negative, then back to positive, and settles at $y(\infty)=G(0)=\tfrac13$. This matches the two real right-half-plane zeros.

**Crossing times.** Since $\dfrac{10}{4\pm\sqrt6}=4\mp\sqrt6$, the crossings occur at:

- $t_1=\ln\dfrac{10}{4+\sqrt6}=\ln(4-\sqrt6)\approx 0.4386$
- $t_2=\ln(4+\sqrt6)\approx 1.864$
