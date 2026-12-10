**Results:**

$$G^{(E)}_{yr}(s)=\frac{\tfrac12 s^2+3s+4}{s^3+\tfrac92 s^2+6s+4},\qquad G^{(M)}_{yr}(s)=\frac{3s+4}{s^3+\tfrac92 s^2+6s+4}$$

Finite zeros: $\{-2,\,-4\}$ for Structure E, and $\{-\tfrac43\}$ for Structure M.

**Setup**

$P(s) = \dfrac{-2}{(s+1)(s+3)}$

The full PID controller is

$$C(s)=k_p+\frac{k_i}{s}+k_d s=\frac{0.25s^2+1.5s+2}{s}=\frac{(s+2)(s+4)}{4s}.$$

The PI part alone is $C_{PI}(s)=\dfrac{1.5s+2}{s}=\dfrac{3s+4}{2s}$.

Multiplying the plant and controller gives

$$P(s)C(s) = -\frac{(s+2)(s+4)}{2s(s+1)(s+3)}.$$

**(a) Closed-loop transfer functions**

*Structure E.* The controller acts on the error, so $U=C(Y-R)$ and $Y=PU$. Then $Y(1-PC)=-PC\,R$, which gives

$$G^{(E)}_{yr}=\frac{-PC}{1-PC}=\frac{(s+2)(s+4)}{2s(s+1)(s+3)+(s+2)(s+4)}=\frac{s^2+6s+8}{2s^3+9s^2+12s+8}.$$

Making the denominator monic:

$$\boxed{G^{(E)}_{yr}(s)=\frac{\tfrac12 s^2+3s+4}{s^3+\tfrac92 s^2+6s+4}}$$

*Structure M.* The derivative acts on the measurement, so $U=C_{PI}(Y-R)+k_d sY$. Since $C_{PI}+k_d s = C$, this gives $Y(1-PC)=-P\,C_{PI}\,R$. The characteristic polynomial is therefore the same as in Structure E.

$$G^{(M)}_{yr}=\frac{-PC_{PI}}{1-PC}=\frac{2(3s+4)}{2s^3+9s^2+12s+8}$$

Making the denominator monic:

$$\boxed{G^{(M)}_{yr}(s)=\frac{3s+4}{s^3+\tfrac92 s^2+6s+4}}$$

**Checks**

- **Lowest terms.** The denominator $D(s)=s^3+\tfrac92 s^2+6s+4$ is nonzero at each candidate zero:
  - $D(-2)=2$
  - $D(-4)=-12$
  - $D(-4/3)=44/27$

  So no factors cancel in either transfer function.
- **DC gain.** Both transfer functions have DC gain $4/4=1$. This matches the expected zero steady-state error from the integral action.

**(b) Finite zeros**

- $G^{(E)}_{yr}$: the zeros are $\{-2,\,-4\}$. These are the zeros of the full PID controller.
- $G^{(M)}_{yr}$: the only zero is $\{-\tfrac43\}$. This is the zero of the PI part, $k_p s + k_i = 0$.

Both structures share the same closed-loop poles, which are the roots of $s^3+\tfrac92 s^2+6s+4$.
