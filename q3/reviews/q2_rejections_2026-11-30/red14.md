All 14 questions pass the mathematical audit. Each is self-contained, has a unique answer in the requested form, and can be solved from the text alone. All are relevant to a general feedback-control or dynamical-systems course. Alignment with a particular course is unverified because no syllabus was supplied.

| ID | Verdict and answer | Reason |
|---|---|---|
| d087 | Pass. **No.** | The step gives \(u(t)=(1+26e^{-27t})/27\). Since \(u(t)\ge 1/27\), the initially zero state satisfies \(w(t)\ge (e^t-1)/27\). |
| d088 | Pass. **\(g=1/8\).** | The pre-update convention gives \(e_{k+1}=(e_k-ge_{k-1})/2\). The characteristic polynomial \(\lambda^2-\lambda/2+g/2\) has discriminant \(1/4-2g\), which vanishes at exactly one gain. |
| d089 | Pass. **\(k>-131/6\).** | The full characteristic polynomial is \(5s^3+6s^2+(126+k)s+125\). The cubic Hurwitz test requires \(6(126+k)>625\), which also ensures \(126+k>0\). |
| d090 | Pass. **\(6\ \mathrm{s}\).** | The cascade \(G\) has \(G(0)=1\) and \(G'(0)=-12\ \mathrm{s}\). For \(T=G/(1+G)\), this gives \(T(0)=1/2\) and \(T'(0)=-3\ \mathrm{s}\). The requested ratio is \(-T'(0)/T(0)\). |
| d091 | Pass. **\((K,z)=(6,32/3)\).** | Matching \(s^2+(10+K)s+Kz\) to \((s+8)^2\) fixes both parameters uniquely. |
| d092 | Pass. **\(4\ \mathrm{s}\).** | With primes denoting frequency derivatives, \(T'/T=(L'/L)/(1+L)=(3-5j)/(1+j)=-1-4j\) in seconds. Group delay is the negative imaginary part. |
| d093 | Pass. **\(0<p\le 5/4\ \mathrm{rad/s}\)**, with \(p\) expressed in rad/s. | The noise transfer is \(-3p/(s+4p)\). The squared magnitude at 15 rad/s divided by its DC value is \(16p^2/(225+16p^2)\). The bound includes equality. |
| d094 | Pass. **\(k=25\).** | The transfer numerator is \(s^2+k\), so only \(k=25\) can work. At that gain and \(s=5j\), the denominator equals \(-25(25-10j)\ne0\), so the zero survives reduction. |
| d095 | Pass. **\(-12<\ell<-34/3\).** | The error matrix has trace \(12+\ell\) and determinant \(35+3\ell\). The quadratic Jury conditions reduce to \(24+2\ell>0\), \(48+4\ell>0\), and \(-34-3\ell>0\). |
| d096 | Pass. **\(e^{-2}\).** | The linearized rate is \(-1-4u_{\rm nom}\), giving rates of \(-25\) and \(23\) for one second each. Fixed switching times and continuous level give the multiplier \(e^{-25}e^{23}\). |
| d097 | Pass. **No.** | Arbitrarily small equal initial velocities with both angles initially zero produce \(\theta_1(t)=\theta_2(t)=vt\). This trajectory eventually leaves any fixed neighborhood of the origin. |
| d098 | Pass. **\(k<6\).** | Junction force balance gives \(9z=(3+k)x\). Substitution gives \(\tfrac12\ddot x+\dot x+(2-k/3)x=0\), which is asymptotically stable exactly when the effective stiffness is positive. |
| d099 | Pass. **\(k=\sqrt5-2\).** | Stability requires \(k>-2\). The impulse cost is \(J=(1+k^2)/[2(k+2)]\). Its derivative has the sign of \(k^2+4k-1\), changing from negative to positive exactly once in the stable range. |
| d100 | Pass. **No.** | The closed-loop transfer is \((z+1)/(z^2+z/2+1)\). Its two distinct conjugate poles have unit modulus and neither cancels. The impulse response therefore contains a persistent oscillation and fails the necessary condition \(t[k]\to0\) for ordinary convergence. |