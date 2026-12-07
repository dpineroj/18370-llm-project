# Servo identification: step trace and disturbance response

**Short answer:** The step trace fixes the gain K = 4 and one plant pole at 4. The controller zero must exactly cancel the other plant pole, and the trace gives no information about where that pole is. That pole appears in the disturbance response, so **the step trace alone cannot predict the disturbance response.**

## 1. Closed-loop transfer from the step trace

Take the Laplace transform of the step response:

$$
Y(s)=\frac1s-\frac1{s+2}-\frac{2}{(s+2)^2}=\frac{4}{s(s+2)^2}
\quad\Rightarrow\quad T(s)=\frac{4}{(s+2)^2}.
$$

## 2. Matching the loop structure

With $L = CP = \dfrac{K(s+z)}{s(s+a)(s+b)}$:

$$
T(s)=\frac{K(s+z)}{s(s+a)(s+b)+K(s+z)}.
$$

This is a cubic with a zero, but the measured T is second order with no zero.

- The factor $(s+z)$ must therefore cancel from the denominator.
- Evaluating the denominator at $s=-z$ gives $-z(a-z)(b-z)$.
- Since z > 0, this vanishes only if $z=a$ or $z=b$. So the controller zero cancels a plant pole.

After cancellation, with c the remaining plant pole:

$$
T=\frac{K}{s^2+cs+K}.
$$

Matching this to $\dfrac{4}{s^2+4s+4}$ gives K = 4 and c = 4.

## 3. All compatible quadruples (K, z, a, b)

There are two cases:

- **z = a:** the quadruple is $(4,\;p,\;p,\;4)$ with $0<p\le 4$.
- **z = b:** the quadruple is $(4,\;p,\;4,\;p)$ with $p\ge 4$.

The two cases meet at (4, 4, 4, 4). Together they form a one-parameter family: the cancelled pole p can be any value p > 0.

## 4. Disturbance-to-output transfer

The characteristic polynomial factors as $s(s+a)(s+b)+4(s+p)=(s+p)(s+2)^2$. So:

$$
G_d(s)=\frac{Y}{D}=\frac{P}{1+CP}=\frac{s}{(s+p)(s+2)^2},\qquad p>0 \text{ (the cancelled pole)}.
$$

For a unit step disturbance with p ≠ 2:

$$
y_d(t)=\frac{e^{-pt}-e^{-2t}}{(p-2)^2}+\frac{t\,e^{-2t}}{p-2}.
$$

For p = 2:

$$
y_d(t)=\tfrac12 t^2e^{-2t}.
$$

## 5. Is the step trace enough?

**No.**

- The mode $e^{-pt}$ is a pole–zero cancellation. It is unobservable from the reference-to-output channel, so the step trace gives no information about p.
- That same mode is fully present in the path from the plant-input disturbance to the output.
- All members of the family are internally stable, since every closed-loop pole is at −2, −2, or −p.
- Their disturbance rejection can still differ greatly. As p → 0, $y_d(t)\approx \tfrac14 e^{-pt}$, an arbitrarily slow tail. For large p, the disturbance is rejected quickly.

To predict the disturbance response, you need extra information beyond the step trace, such as knowing p (equivalently a or b), or measuring the disturbance channel directly.
