**This loop has three phase crossover frequencies.**

$$\omega_{1}=\sqrt{10-\sqrt{46}}\approx 1.794\ \text{rad/s},\qquad 
\omega_{2}=\sqrt{10+\sqrt{46}}\approx 4.097\ \text{rad/s},\qquad 
\omega_{3}=\sqrt{24}=2\sqrt6\approx 4.899\ \text{rad/s}$$

The method is to split the numerator and denominator into real and imaginary parts, find where $L(j\omega)$ is real, then check the sign at each point.

**1. Numerator and denominator on the jω-axis**

- Numerator: $N=(j\omega+6)^2=(36-\omega^2)+j\,12\omega$
- Partial denominator: $j\omega(j\omega+1)^2 = -2\omega^2 + j\omega(1-\omega^2)$
- Multiplying by $(36-\omega^2)+j\,0.5\omega$ gives the full denominator:

$$D=2.5\,\omega^2(\omega^2-29)\;+\;j\,\omega(\omega^4-38\omega^2+36)$$

**2. Condition for $L(j\omega)$ to be real**

$L$ is real when $\operatorname{Im}(N\bar D)=0$:

$$12\omega\cdot 2.5\omega^2(\omega^2-29)-(36-\omega^2)\,\omega(\omega^4-38\omega^2+36)=0$$

Divide by $\omega$ and set $x=\omega^2$:

$$x^3-44x^2+534x-1296=0 \;\Longrightarrow\; (x-24)(x^2-20x+54)=0$$

The roots are $x=24$ and $x=10\pm\sqrt{46}$. All three are positive, so each gives a real $\omega>0$.

**3. Sign of $L$ at each candidate**

When $L$ is real, $L=\operatorname{Im}N/\operatorname{Im}D = \dfrac{12}{x^2-38x+36}$.

- **At $x=24$:** $L=\dfrac{12}{-300}=-0.04$, which is negative.
- **At $x=10\pm\sqrt{46}$:** using $x^2=20x-54$ gives $x^2-38x+36=-18(x+1)$, so

$$L=-\frac{2}{3(x+1)}=-\frac{2(11\pm\sqrt{46})}{225}$$

  - This is $\approx -0.158$ at $\omega_1$.
  - It is $\approx -0.0375$ at $\omega_2$.

Both are negative. All three real-axis crossings are therefore on the negative real axis.

**Summary**

| ω (rad/s) | exact | $L(j\omega)$ |
|---|---|---|
| ≈ 1.794 | $\sqrt{10-\sqrt{46}}$ | $-2(11+\sqrt{46})/225 \approx -0.158$ |
| ≈ 4.097 | $\sqrt{10+\sqrt{46}}$ | $-2(11-\sqrt{46})/225 \approx -0.0375$ |
| ≈ 4.899 | $2\sqrt6$ | $-1/25 = -0.04$ |
