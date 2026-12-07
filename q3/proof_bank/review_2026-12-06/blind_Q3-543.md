# The three measurements are incompatible, so no triple of time constants exists

## Write the magnitude in terms of symmetric functions

For $G(s)=\dfrac{1}{(1+\tau_1 s)(1+\tau_2 s)(1+\tau_3 s)}$ with unit DC gain, the inverse squared magnitude is

$$
|G(j\omega)|^{-2}=\prod_{i=1}^{3}(1+\omega^2\tau_i^2)=1+e_1\omega^2+e_2\omega^4+e_3\omega^6 ,
$$

where:

- $e_1=\tau_1^2+\tau_2^2+\tau_3^2$
- $e_2=\tau_1^2\tau_2^2+\tau_1^2\tau_3^2+\tau_2^2\tau_3^2$
- $e_3=(\tau_1\tau_2\tau_3)^2$

These are the elementary symmetric functions of the $\tau_i^2$. Because every $\tau_i>0$, each of them must be strictly positive.

## Apply the measurements

1. **Product of time constants.** $\tau_1\tau_2\tau_3=6$, so $e_3=36$.
2. **At $\omega=1$ rad/s.** $1+e_1+e_2+36=100$, so $e_1+e_2=63$.
3. **At $\omega=2$ rad/s.** $1+4e_1+16e_2+64(36)=8500$. Since $64\cdot 36=2304$, this gives $4e_1+16e_2=6195$.

Substitute $e_1=63-e_2$ into the third equation:

$$
252+12e_2=6195 \;\Rightarrow\; e_2=\frac{5943}{12}=495.25,\qquad e_1=63-495.25=-432.25 .
$$

## Conclusion

The measurements force $e_1=\sum\tau_i^2=-432.25<0$. A sum of squares of real time constants cannot be negative, so no positive real triple fits all three measurements. They are incompatible.

The conflict is large. Even with $e_1=0$, the $\omega=1$ reading would require $e_2=63$. The $\omega=2$ reading then gives $1+16(63)+2304=3313$, far short of the stated 8500. At least one measurement must be wrong, for example a mistyped value or a model that is not really three real first-order lags.

## Does the ordering of the time constants matter?

No. Both the magnitude $\prod_i(1+\omega^2\tau_i^2)$ and the product $\tau_1\tau_2\tau_3$ are symmetric in the $\tau_i$. Permuting the lags in the cascade therefore leaves both the Bode magnitude readings and the product measurement unchanged. This holds for any feasible triple.

It also means these measurements could only ever determine the time constants as an unordered set. For that, you would solve for the $e_k$, then find the $\tau_i^2$ as the roots of $x^3-e_1x^2+e_2x-e_3=0$. In this case there is no valid set to recover.
