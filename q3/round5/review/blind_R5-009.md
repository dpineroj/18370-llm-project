## Results

- **(a)**
$$G(s)=\frac{X(s)}{Q(s)}=\frac{2.25\times10^{9}}{150s^3+6825s^2+3.42\times10^{6}s}=\frac{1.5\times10^{7}}{s\,(s^2+45.5s+22800)}$$
- **(b)** The closed loop is asymptotically stable for $K\in(0,\;0.06916)$ m²/s.

## (a) Open-loop transfer function

**Mechanics:**
$$m\ddot x + b\dot x = A p$$

**Chamber pressure:**
$$\dot p = \frac{\beta}{V}\left(q - A\dot x - C_L p\right)$$

Take Laplace transforms with zero initial conditions and write $k_h=\beta/V$:
$$X(ms^2+bs)=AP,\qquad P\,(s+k_hC_L)=k_h\,(Q-AsX)$$

Substitute $P = X(ms^2+bs)/A$ into the second equation:
$$X\,s\,(ms+b)(s+k_hC_L) = Ak_hQ - A^2k_h\,sX$$

Solve for $X/Q$:
$$G(s)=\frac{Ak_h}{s\left[(ms+b)(s+k_hC_L)+A^2k_h\right]}$$

**Numbers:**
- $k_h = 1.2\times10^9 / 8\times10^{-4} = 1.5\times10^{12}$ Pa/m³
- $k_hC_L = 37.5$ s⁻¹
- $Ak_h = 2.25\times10^9$
- $A^2k_h = 3.375\times10^6$

The bracket expands as:
$$(150s+1200)(s+37.5)+3.375\times10^6 = 150s^2+6825s+3.42\times10^6$$

Dividing through by 150 gives the normalized form stated above. $G(s)$ is third order with a pure integrator.

## (b) Closed-loop stability

With $q = K(r-x)$, the closed-loop characteristic equation $1+KG(s)=0$ becomes:
$$s^3+45.5s^2+22800s+1.5\times10^7K=0$$

**Routh array:**

| Row | Column 1 | Column 2 |
|---|---|---|
| $s^3$ | 1 | 22800 |
| $s^2$ | 45.5 | $1.5\times10^7K$ |
| $s^1$ | $\dfrac{45.5\cdot22800-1.5\times10^7K}{45.5}$ | |
| $s^0$ | $1.5\times10^7K$ | |

All first-column entries must be positive:
- The $s^0$ row requires $K>0$.
- The $s^1$ row requires $1.5\times10^7K < 45.5\times22800 = 1{,}037{,}400$, so $K < 0.06916$.

The two limits behave differently at the boundary:
- At $K=0$ there is a closed-loop pole at $s=0$, which is not asymptotically stable.
- At $K=0.06916$ there is a pair of imaginary-axis poles at $s=\pm j\sqrt{22800}\approx\pm j151$ rad/s.

$$\boxed{0 < K < 0.06916\ \text{m}^2/\text{s}}$$
