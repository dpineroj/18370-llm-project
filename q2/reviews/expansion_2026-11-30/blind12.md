**d368.** Let \(V(t)=x(t)^TWx(t)\). Along a trajectory,
\[
\dot V=x^T(A^TW+WA)x=-x^TC^TCx=-y^Ty.
\]
Thus \(\int_0^T y^Ty\,dt=V(0)-V(T)\). Asymptotic stability gives \(x(T)\to0\), hence \(V(T)\to0\) and \(\boxed{\int_0^\infty y^Ty\,dt=x(0)^TWx(0)}\).

**d369.** No. Substitution gives \((1+kP)y=kbP\,r+P\,d\). Setting \(r=0\) yields the disturbance transfer \(P/(1+kP)\), which is independent of \(b\).

**d370.** Reset \(\boxed{z(t_0)=S\bar x}\) and use output row \(\boxed{CS^{-1}}\). The transformed dynamics are \(\dot z=SAS^{-1}z+SBu\). With this reset and the same input, uniqueness gives \(z(t)=Sx(t)\) for the original model initialized at \(\bar x\). Its predicted output is therefore \(CS^{-1}z(t)=Cx(t)\).

**d371.** Exactly \(\boxed{n\ge m}\). The identity forces \(F=M/P=(s+a)^m/(s+b)^n\), which is proper precisely when \(m\le n\). Common-factor cancellation preserves the degree difference, and \(n=m\) permits direct feedthrough.

**d372.** No. At the switch \(t_0\),
\[
\dot y(t_0+\varepsilon)-\dot y(t_0-\varepsilon)
=\int_{t_0-\varepsilon}^{t_0+\varepsilon}u(t)\,dt\longrightarrow0
\]
because the force is locally bounded. Exact tracking on the adjacent intervals would require the two velocity limits to differ by the reference’s nonzero derivative jump.

**d373.** Substituting \(u[k]=u[k-1]+v[k]\) into the plant update and storing \(u[k]\) as the next lower state gives
\[
\boxed{z[k+1]=
\begin{bmatrix}A&B\\0&I\end{bmatrix}z[k]
+\begin{bmatrix}B\\I\end{bmatrix}v[k].}
\]
Here \(I\) has the input dimension.

**d374.** At any equilibrium, \(e=0\). Replace \((z_1,z_2)\) by \((z_1+\delta,z_2-\delta)\) and keep the plant state fixed. The sum \(u\) is unchanged, so the plant remains at equilibrium and \(e=0\) keeps both controller states stationary. Arbitrarily small nonzero \(\delta\) thus give neighboring equilibria whose trajectories never approach the original one, ruling out asymptotic stability.

**d375.** The gains are \(\boxed{0<k<2/h_+}\). Over an interval of length \(h\), the held input gives \(x_{j+1}=(1-kh)x_j\). Necessity follows from \(|1-kh_+|<1\). Conversely, for every gain in the stated range,
\[
q=\max\{|1-kh_-|,\ |1-kh_+|\}<1
\]
bounds \(|1-kh|\) throughout the interval by convexity.

**d376.** No. For every \(0<t<1\), the positive pair
\[
a=\frac{tu}{\sqrt h},\qquad b=\frac{(1-t)u}{h}
\]
gives \(a\sqrt h+bh=tu+(1-t)u=u\). Distinct \(t\) give distinct pairs at the same operating point.

**d377.** Real coefficients give \(L(-j\omega)=\overline{L(j\omega)}\). Thus for a continuous unwrapped phase \(\phi\), the sum \(\phi(-\omega)+\phi(\omega)\) belongs to \(2\pi\mathbb Z\). Continuity makes that sum constant on the interval. Since \(L(0)>0\), the anchor \(\phi(0)=0\) is valid and fixes the constant to zero, giving \(\phi(-\omega)=-\phi(\omega)\).

**d378.** Exactly \(\boxed{R\ge D/a}\). If \(|e(0)|\le R\), variation of constants gives
\[
|e(t)|\le e^{-at}R+(1-e^{-at})D/a\le R
\]
whenever \(R\ge D/a\), including equality. If \(R<D/a\), starting at \(e(0)=R\) with \(d(t)=D\) gives \(\dot e(0)=D-aR>0\), so the trajectory leaves the interval.

**d379.** Neither branch has a finite right derivative. The roots are \(s_\pm(K)=-a\pm i\sqrt K\), so for \(K>0\),
\[
\frac{s_\pm(K)-s_\pm(0)}{K}=\frac{\pm i}{\sqrt K}.
\]
Both quotients have unbounded magnitude as \(K\downarrow0\).