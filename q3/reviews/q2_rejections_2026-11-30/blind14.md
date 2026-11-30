**d087 — No.** The unit step gives \(\dot x=26-27x\), so \(u(t)=1-x(t)=(1+26e^{-27t})/27\ge 1/27\). Thus \(w(t)=e^t\int_0^t e^{-\tau}u(\tau)\,d\tau\ge (e^t-1)/27\), which diverges.

**d088 — \(\displaystyle g=\tfrac18\).** The error just after update \(k\) is \(e_k-ge_{k-1}\). It halves before the next update, giving \(e_{k+1}=(e_k-ge_{k-1})/2\). The characteristic polynomial \(\lambda^2-\lambda/2+g/2\) has a repeated root when its discriminant \(1/4-2g\) vanishes.

**d089 — \(\displaystyle k>-\tfrac{131}{6}\).** The internal characteristic polynomial is
\[
(s+1)(5s^2+s+125)+ks=5s^3+6s^2+(126+k)s+125.
\]
The cubic Hurwitz conditions require \(126+k>0\) and \(6(126+k)>5\cdot125\). The latter implies the former and gives the stated strict bound.

**d090 — \(6\ \mathrm{s}\).** For the cascade \(G=G_1G_2\), the unit DC gains and first moments give \(G(0)=1\) and \(G'(0)=-5-7=-12\ \mathrm{s}\). With \(T=G/(1+G)\), we get \(T(0)=1/2\) and \(T'(0)=G'(0)/(1+G(0))^2=-3\ \mathrm{s}\). The normalized mean lag is \(-T'(0)/T(0)=6\ \mathrm{s}\).

**d091 — \(\displaystyle (K,z)=(6,\tfrac{32}{3})\).** Matching \(s(s+10)+K(s+z)\) to \((s+8)^2=s^2+16s+64\) gives \(10+K=16\) and \(Kz=64\).

**d092 — \(4\ \mathrm{s}\).** Using primes for derivatives with respect to \(\omega\), the given slope and phase derivative give \(L'/L=3-5j\). Then
\[
\frac{T'}{T}=\frac{L'/L}{1+L}=\frac{3-5j}{1+j}=-1-4j.
\]
The group delay is \(-\operatorname{Im}(T'/T)=4\ \mathrm{s}\).

**d093 — \(\displaystyle 0<p\le\tfrac54\ \mathrm{rad/s}\).** At \(r=0\), \(Y/N=-3P/(1+3P)=-3p/(s+4p)\). Its squared magnitude at \(15\ \mathrm{rad/s}\), divided by its squared DC magnitude, is \(16p^2/(225+16p^2)\). Requiring this ratio to be at most \(1/10\) gives \(144p^2\le225\).

**d094 — \(k=25\).** Eliminating \(Z\) using \((s^2+k)Z=(k-2s)X\) gives
\[
\frac XF=\frac{s^2+k}{(2s^2+s+3+k)(s^2+k)-k(k-2s)}.
\]
The numerator vanishes at \(s=5j\) only for \(k=25\). There the denominator is \(-25(25-10j)\ne0\), so the zero survives reduction.

**d095 — No real \(\ell\).** The trace and determinant of \(A-LC\) are \(12+\ell\) and \(35+3\ell\). If both eigenvalues lie strictly inside the unit disk, their sum has modulus less than 2 and their product has modulus less than 1. The trace therefore requires \(-14<\ell<-10\), and the determinant requires \(-12<\ell<-34/3\). On their intersection, the characteristic polynomial evaluated at \(-1\) is \(1+(12+\ell)+(35+3\ell)=48+4\ell\). A sharper test comes from evaluating at \(+1\), which gives \(1-(12+\ell)+(35+3\ell)=24+2\ell\). In fact, **both tests are positive throughout \(-12<\ell<-34/3\)**. By the quadratic Jury criterion these two inequalities and \(|35+3\ell|<1\) are sufficient. Thus the admissible range is **\(\boxed{-12<\ell<-34/3}\)**.

**d096 — \(\displaystyle e^{-2}\).** Linearization gives \(\delta\dot h=2u\,\delta u-\delta h=(-4u-1)\delta h\). The rates are \(-25\) for the first second and \(23\) for the second. Continuity at the switch gives the multiplier \(e^{-25}e^{23}=e^{-2}\).

**d097 — No.** Adding the two disk equations gives \(\ddot\theta_1+3\ddot\theta_2=0\). Starting with zero angles and equal arbitrarily small nonzero velocities \(v\) produces the rigid rotation \(\theta_1(t)=\theta_2(t)=vt\). This trajectory leaves every bounded neighborhood of the origin.

**d098 — \(k<6\).** Force balance at the massless junction gives \(-6z+3(x-z)+kx=0\), so \(z=(3+k)x/9\). Substitution into the mass equation gives \(\tfrac12\ddot x+\dot x+(2-k/3)x=0\). With positive mass and damping, asymptotic stability requires and suffices that \(2-k/3>0\).

**d099 — \(\displaystyle k=\sqrt5-2\).** Stability requires \(k>-2\). The impulse gives \(y(t)=e^{-(2+k)t}\) and \(u=-ky\), so the cost is \(J(k)=(1+k^2)/[2(2+k)]\). Its derivative is \((k^2+4k-1)/[2(2+k)^2]\), which changes from negative to positive at the unique admissible root \(\sqrt5-2\).

**d100 — No.** The closed-loop transfer is \(T(z)=(z+1)/(z^2+z/2+1)\). Its distinct conjugate poles have product 1, hence both have modulus 1, and neither cancels the numerator. The impulse response therefore contains an undamped sinusoid and fails to tend to zero, a necessary condition for ordinary series convergence.