# Region of attainable final-angle pairs $(\theta_+,\theta_-)$ for the pivoting link

**Assumption:** the same constant load torque $d$ acts in both recordings.

## 1. Final angles

The motion obeys $J\ddot\theta = u(t)+d$, starting from $\theta(0)=\dot\theta(0)=0$. Integrating twice gives

$$\theta(T)=\frac1J\int_0^T (T-s)\,\big(u(s)+d\big)\,ds .$$

The three pieces of this integral are:

- On $[0,T/2)$: $\displaystyle A\int_0^{T/2}(T-s)\,ds = \frac{3AT^2}{8}$.
- On $[T/2,T]$: $\displaystyle B\int_{T/2}^{T}(T-s)\,ds = \frac{BT^2}{8}$.
- Load term: $\displaystyle d\int_0^T (T-s)\,ds = \frac{dT^2}{2}$.

Define $c:=3A+B\neq 0$ and $k:=T^2/(8J)>0$. Then

$$\theta_+ = k\,(c+4d),\qquad \theta_- = k\,(-c+4d).$$

As $J$ ranges over $(0,\infty)$, $k$ takes every value in $(0,\infty)$.

## 2. Inverting the map

Let $\Delta=\theta_+-\theta_-$ and $\sigma=\theta_++\theta_-$. From the formulas above,

$$\Delta = 2kc,\qquad \sigma = 8kd .$$

Solving for the parameters:

$$k=\frac{\Delta}{2c},\qquad d=\frac{c\,\sigma}{4\Delta}.$$

The two constraints translate as follows:

- $k>0$ holds exactly when $c\,\Delta>0$.
- $|d|\le D$ holds exactly when $|c|\,|\sigma|\le 4D\,|\Delta|$.

## 3. The region

Let $s=\operatorname{sgn}(3A+B)$ and $\rho = \dfrac{4D}{|3A+B|}$. Then

$$\boxed{\;\mathcal R=\Big\{(\theta_+,\theta_-):\ s(\theta_+-\theta_-)>0,\ \ |\theta_++\theta_-|\le \rho\, s(\theta_+-\theta_-)\Big\}\;}$$

**Geometry.** $\mathcal R$ is a closed wedge with its apex at the origin, but the apex itself is removed.

- The wedge is centred on the anti-diagonal ray $\theta_-=-\theta_+$, in the direction where $s\,\theta_+>0$.
- Its edges are the two rays $\theta_++\theta_-=\pm\rho\,(\theta_+-\theta_-)$, taken on the side $s\Delta>0$.
- Written out, the edges are $(1+\rho)\theta_-=(\rho-1)\theta_+$ and $(\rho-1)\theta_-=(1+\rho)\theta_+$.
- When $D=0$, the wedge degenerates to the open ray $\{\theta_-=-\theta_+,\ s\theta_+>0\}$.

**Which boundary points are included.**

- All points on the two edge rays except the origin are included.
- The origin is excluded. Reaching it would require $k=0$, i.e. $J=\infty$; it is only approached as $J\to\infty$.
- No point with $\Delta=0$ belongs to $\mathcal R$. For $\sigma\neq0$ this is forced by the inequality, and for $\sigma=0$ it is the excluded origin.

## 4. Attainability proof

Take any $(\theta_+,\theta_-)\in\mathcal R$. This includes every point on the edge rays apart from the origin. Choose

$$J=\frac{T^2c}{4\Delta},\qquad d=\frac{c\,\sigma}{4\Delta}.$$

Check that these are admissible:

- $c\Delta>0$ gives $J>0$, and therefore $k = T^2/(8J) = \Delta/(2c)$.
- $|d| = |c||\sigma|/(4|\Delta|)\le D$ by the defining inequality of $\mathcal R$.

Substitute into the formulas from Section 1:

$$k(c+4d)=\frac{\Delta}{2c}\Big(c+\frac{c\sigma}{\Delta}\Big)=\frac{\Delta+\sigma}{2}=\theta_+,$$

$$k(-c+4d)=\frac{\Delta}{2c}\Big(-c+\frac{c\sigma}{\Delta}\Big)=\frac{\sigma-\Delta}{2}=\theta_-.$$

So every point of $\mathcal R$ is realised by an admissible $J$ and $d$.

On the edge rays, $|\sigma|=\rho\,s\Delta$, so $d=\pm D$. The boundary points are therefore attained exactly with the extreme load $d=\pm D$, together with $J=T^2c/(4\Delta)$.

Conversely, Section 2 shows that every admissible $(J,d)$ produces a point satisfying both constraints, so the region is exactly $\mathcal R$. ∎

*(If instead the load could differ independently between the two recordings, the region becomes the union over $k>0$ of the rectangles $\big[k(c-4D),\,k(c+4D)\big]\times\big[k(-c-4D),\,k(-c+4D)\big]$.)*
