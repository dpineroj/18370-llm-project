**d302.** The characteristic polynomial is \(p(s)=s^2+(3+K)s+K\). Since \(p(0)=K<0\) and \(p(s)\to+\infty\) as \(s\to\pm\infty\), the intermediate value theorem gives one root on each side of zero. These exhaust the two roots of the quadratic. The positive pole makes the closed loop unstable for every \(K<0\).

**d305.** Since \(N\) is linear and \(N(z)=0\), we have \(N(s)=N'(z)(s-z)\), with \(N'(z)\ne0\). Substitution into the root equation gives
\[
K[s(K)-z]=-\frac{D(s(K))}{N'(z)}.
\]
As \(s(K)\to z\), continuity of \(D\) gives the signed limit \(\boxed{-D(z)/N'(z)}\).

**d315.** The parallel sum is \(G_1+G_2=(s+a)/(s+a)=1\), so its magnitude is exactly \(0\) dB at every frequency, with no corner at \(a\). Parallel paths add their complex responses, including phase. Adding their dB magnitudes instead gives \(20\log_{10}|G_1|+20\log_{10}|G_2|=20\log_{10}|G_1G_2|\), which represents a cascade.

**d316.** Substituting \(s=\epsilon e^{j\theta}\) gives
\[
\epsilon L(\epsilon e^{j\theta})
=\frac{2(\epsilon e^{j\theta}+3)}{e^{j\theta}(\epsilon e^{j\theta}-1)}
\longrightarrow -6e^{-j\theta}=6e^{j(\pi-\theta)}.
\]
A continuous choice of argument is \(\pi-\theta\), which **decreases** from \(3\pi/2\) to \(\pi/2\). The limiting curve traces the left semicircle of radius \(6\) clockwise, from \(-6j\) through \(-6\) to \(6j\).