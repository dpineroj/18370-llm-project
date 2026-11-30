**d358.** Exact tracking is possible for precisely
\[
0\le A\le \frac{S}{\omega\sqrt{a^2+\omega^2}}.
\]
The target forces \(u=\dot y+ay=A[\omega\cos(\omega t)+a\sin(\omega t)]\), so \(\max_t|\dot u|=A\omega\sqrt{a^2+\omega^2}\). With consistent initial conditions, the slew bound is therefore both necessary and sufficient.

**d359.** The right multiplier is \(\begin{bmatrix}I&0\\-K&I\end{bmatrix}\), since
\[
\begin{bmatrix}sI-A&-B\\ C&0\end{bmatrix}
\begin{bmatrix}I&0\\-K&I\end{bmatrix}
=
\begin{bmatrix}sI-(A-BK)&-B\\ C&0\end{bmatrix}.
\]
The multiplier is invertible for every \(s\), so it preserves both the rank at each \(s\) and the normal rank. The rank-loss values are unchanged.

**d360.** Swapping the sensors can neither create nor remove a transmission zero. Since \(J\) is invertible, \(\operatorname{rank}(JG(s_0))=\operatorname{rank}(G(s_0))\) at every pole-free \(s_0\), and both plants have normal rank two.

**d361.** The lowest-degree monic polynomial is \(p(E)=(E-1)^3\). Each application of the forward difference \(E-1\) lowers the degree of a nonconstant polynomial sequence by one, so the third difference vanishes. For minimality, write any candidate in powers of \(E-1\). Applying it successively to \(1,k,k^2\) forces its coefficients of powers \(0,1,2\) to vanish, so it must be divisible by \((E-1)^3\).

**d362.** Exponential stability holds exactly when every eigenvalue of \(M=t_1A_1+t_2A_2\) has strictly negative real part. Commutativity gives the one-period transition matrix \(\Phi=e^{t_2A_2}e^{t_1A_1}=e^M\). Its eigenvalues have moduli \(e^{\operatorname{Re}\lambda(M)}\), so the stated condition is equivalent to \(\rho(\Phi)<1\). This gives exponential decay across periods, and the transition within a single period is bounded.

**d363.** At fixed \(u\),
\[
\frac{\partial x_*}{\partial b}=-\frac{x_*}{3x_*^2+b}.
\]
Implicit differentiation of \(x_*^3+bx_*=u\) gives \((3x_*^2+b)\,\partial x_*/\partial b+x_*=0\). The denominator is positive because \(b>0\).

**d364.** The damping ratio is unchanged. For either pole \(\lambda\), \(\zeta=-\operatorname{Re}\lambda/|\lambda|\). Scaling by \(c>0\) multiplies the numerator and denominator by the same factor.

**d365.** The unique feedback is
\[
u(x,v)=\frac{v-h'(x)f(x)}{h'(x)g(x)}.
\]
The chain rule gives \(\dot y=h'(x)f(x)+h'(x)g(x)u\). The coefficient of \(u\) is nonzero throughout the interval, so solving \(\dot y=v\) determines \(u\) uniquely.

**d366.** No. At every finite \(t\), the transition matrix \(e^{At}\) has inverse \(e^{-At}\). Thus \(x(t)=0\) would imply \(x(0)=e^{-At}x(t)=0\), contradicting the initial condition. This also holds for Hurwitz \(A\), for which \(x(t)\) approaches zero asymptotically.