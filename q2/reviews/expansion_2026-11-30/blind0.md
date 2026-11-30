**d318.** \(\boxed{u_f(t)=C\dot r(t)+h(r(t)-T_a(t))}\). On \(T=r\), the feedback term vanishes, so the plant equation uniquely fixes \(u_f\). With this choice, \(e=T-r\) obeys \(C\dot e=-(h+k)e\), so \(e(0)=0\) implies \(e(t)=0\).

**d319.** \(\boxed{\tau_m=-k\theta_m/n^2}\). In the motor coordinate, the stored energy is \(V=\tfrac12 k(\theta_m/n)^2\). The restoring torque is \(-dV/d\theta_m\).

**d320.** \(\boxed{\tau=2Au_0/c^2}\). The equilibrium level is \(h_0=(u_0/c)^2\). Linearization gives \(A\,\delta\dot h+\frac{c}{2\sqrt{h_0}}\delta h=\delta u\), so the time constant is \(2A\sqrt{h_0}/c\).

**d321.** \(\boxed{e\in[(-F-d)/K,\,(F-d)/K]}\). Static friction can balance the applied torque \(Ke+d\) exactly when \(-F\le Ke+d\le F\).

**d322.** \(\boxed{F\in[P-2M,\,2M-P]}\). Since \(t_2=P-t_1\), the cable limits give \(P-M\le t_1\le M\). The net force \(F=2t_1-P\) spans the stated interval.

**d323.** \(\boxed{(u_1,u_2)=\left(\frac{bv}{a+b},\,\frac{av}{a+b}\right)}\). Substituting \(u_2=v-u_1\) gives the strictly convex cost \(a u_1^2+b(v-u_1)^2\). Its derivative vanishes at \((a+b)u_1=bv\), yielding the unique minimum.

**d324.** \(\boxed{(w_1,w_2)=\left(\frac{-1}{\alpha-1},\,\frac{1}{\alpha-1}\right)}\). Canceling drift requires \(w_1+w_2=0\), and reproducing \(x\) requires \(w_1+\alpha w_2=1\). Since \(\alpha\ne1\), these equations have a unique solution.

**d325.** \(\boxed{y(t)<0\text{ for some }t}\). The step-response transform is \(Y(s)=\frac{P(s)C(s)}{s[1+P(s)C(s)]}\). Since \(P(z)=0\) and \(C(z)\) is finite, \(Y(z)=\int_0^\infty e^{-zt}y(t)\,dt=0\). The positive limit makes \(y(t)\) positive for all sufficiently large \(t\), so earlier negative values must offset that positive contribution.

**d326.** \(\boxed{(A-LC)v=Av-L(Cv)=\lambda v}\) for every \(L\), so \(v\ne0\) retains eigenvalue \(\lambda\).

**d327.** \(\boxed{\text{No}}\). The scalar \(q=w^Tx\) satisfies \(\dot q=w^TAx+w^TBu=\lambda q\) with \(q(0)=0\). Hence \(q(t)=0\) for every input and can never reach \(w^Tx_f=1\).