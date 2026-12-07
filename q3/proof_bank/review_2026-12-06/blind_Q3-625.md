# Settling time of $e(t)=4e^{-2t}-3e^{-t}$

**Answer:**

$$
T(\delta)=\begin{cases}
\ln\dfrac{3+\sqrt{9-16\delta}}{2\delta}, & 0<\delta<\tfrac{9}{16},\\[3mm]
\ln\dfrac{\sqrt{9+16\delta}-3}{2\delta}, & \tfrac{9}{16}\le\delta<1.
\end{cases}
$$

The critical tolerance is $\delta^*=9/16$. At that value the later negative-side contact stops determining settling, and $T$ jumps down from $\ln(8/3)\approx0.981$ to $\ln\frac{8}{3+3\sqrt2}\approx0.0995$.

## Shape of the response

Substitute $x=e^{-t}$, so $x$ runs from 1 down to 0 as $t$ goes from 0 to ∞. Then

$$e=4x^2-3x=x(4x-3).$$

- $e(0)=1$.
- $e$ crosses zero at $x=3/4$, which is $t=\ln(4/3)$.
- $e$ reaches its minimum at $x=3/8$, which is $t=\ln(8/3)$. The minimum value is $e_{\min}=4\cdot\frac{9}{64}-\frac98=-\frac{9}{16}$.
- After that, $e$ rises monotonically toward $0^-$.

So the response has two parts: an initial positive decay from 1 through 0, and an undershoot of depth $9/16$.

## Least settling time

$T(\delta)$ is the last time at which $|e(t)|=\delta$.

**Case $0<\delta<9/16$.** The undershoot exceeds the tolerance. The last contact is on the rising tail, where $e=-\delta$. Solve $4x^2-3x+\delta=0$ and take the smaller root:

$$x=\frac{3-\sqrt{9-16\delta}}{8}.$$

This gives

$$T(\delta)=\ln\frac{8}{3-\sqrt{9-16\delta}}=\ln\frac{3+\sqrt{9-16\delta}}{2\delta}.$$

**Case $9/16\le\delta<1$.** The undershoot never violates the band. At $\delta=9/16$ it only touches the boundary, and $|e|\le\delta$ is still satisfied there. The only contact that matters is the first descent through $e=+\delta$. Solve $4x^2-3x-\delta=0$ and take the root in $(3/4,1)$:

$$x=\frac{3+\sqrt{9+16\delta}}{8}.$$

This gives

$$T(\delta)=\ln\frac{8}{3+\sqrt{9+16\delta}}=\ln\frac{\sqrt{9+16\delta}-3}{2\delta}.$$

## The transition at $\delta^*=9/16$

$\delta^*=9/16$ equals the undershoot magnitude $|e_{\min}|$.

- As $\delta\to(9/16)^-$, the tail formula gives $T\to\ln(8/3)\approx 0.981$. Here the settling time is set by the boundary contact at the bottom of the undershoot.
- At $\delta=9/16$ and above, the tangential touch no longer violates the band. Settling is then fixed by the early positive crossing: $T(9/16)=\ln\dfrac{8}{3+3\sqrt2}\approx 0.0995$.

$T(\delta)$ is nonincreasing and right-continuous. Its only discontinuity is a downward jump of about 0.88 at $\delta=9/16$.
