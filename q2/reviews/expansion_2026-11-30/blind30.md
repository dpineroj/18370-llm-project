**d348.** The coefficient is \(\boxed{Te^{-aT}}\). An input applied at time \(kT+t\) propagates to the next sample with factor \(e^{-a(T-t)}\), so the coefficient of \(v_k\) is \(\int_0^T e^{-a(T-t)}e^{-at}\,dt=Te^{-aT}\).

**d349.** The sampled update is \(\boxed{x[k+1]=x[k]}\). Over one full rotation, \(e^{AT}=I\) and the held-input coefficient \(\int_0^T e^{A\tau}B\,d\tau\) vanishes because the vectors half a period apart cancel. Continuous controllability allows the input to vary within the period.

**d350.** The equivalent polynomial inequality is
\[
\boxed{(2+\sigma T)(x^2+y^2)+2\sigma T x+\sigma T-2<0}.
\]
Indeed, \(\Re(s)=\frac{2}{T}\frac{x^2+y^2-1}{(x+1)^2+y^2}\), and the denominator is positive for \(z\ne-1\).

**d351.** The unique command is \(\boxed{u[k]=\dfrac{r[k+2]-a^2x[k]-ab\,u[k-1]}{b}}\). Applying the update twice gives \(x[k+2]=a^2x[k]+ab\,u[k-1]+b\,u[k]\), and \(b\ne0\) ensures uniqueness.

**d352.** The full gain range is \(\boxed{0<g\le1}\). Nonnegative, monotone decay to zero requires the multiplier to satisfy \(0\le1-g<1\). At \(g=1\), the error reaches zero in one step.

**d353.** **No.** The integrator has constant nonzero derivative \(\dot z=r-y\), so \(z(t)=z(0)+(r-y)t\). An equilibrium requires \(z\) to be constant.

**d354.** The tangential velocity is \(\boxed{\dot y=\dfrac{cb+ad}{a+c}}\). If \(\lambda\) weights the \(x<0\) mode, zero normal velocity requires \(\lambda a-(1-\lambda)c=0\). Thus \(\lambda=c/(a+c)\), giving the stated weighted average of \(b\) and \(d\).

**d355.** The asymptotic post-reset state is \(\boxed{z_*^+=\dfrac{q e_0T}{1-q}}\). Consecutive post-reset values satisfy \(z_{n+1}^+=q(z_n^++e_0T)\). Since \(|q|<1\), they converge to the fixed point of this recurrence.

**d356.** The stationary integrator state is \(\boxed{z_*=M-k_p e_0+\dfrac{k_i}{k_b}e_0}\). Setting \(\dot z=0\) gives \(k_i e_0+k_b(M-k_p e_0-z_*)=0\).

**d357.** The reverse travel distances are \(\boxed{0\le d<2b}\). The motor position after reversing is \(m=y+b-d\). It first reaches the negative flank \(m=y-b\) at \(d=2b\), which is excluded.