**d338.** The displacements from \(-a/2\) are \(\boxed{+i\sqrt{\epsilon},\;-i\sqrt{\epsilon}}\). Completing the square in \(s^2+as+K=0\) gives \((s+a/2)^2=a^2/4-K=-\epsilon\).

**d339.** **No.** A real point \(s<-a\) requires \(K=-(s+a)^2<0\) to satisfy the characteristic equation.

**d340.** \(\displaystyle \boxed{\left.\frac{ds}{dK}\right|_{K_0}=-\frac{N(s_0)}{D'(s_0)+K_0N'(s_0)}}\). Differentiating \(D(s)+KN(s)=0\) with respect to \(K\) gives \((D'+KN')\,ds/dK+N=0\). The simple-root assumption makes the denominator nonzero.

**d341.** \(\displaystyle \boxed{\gamma_{\max}=\lambda_{\min}\!\left(P^{-1/2}QP^{-1/2}\right)}\). Since \(\dot V=-x^TQx\), the largest admissible \(\gamma\) is the minimum of \(x^TQx/(x^TPx)\) over nonzero \(x\). Substituting \(y=P^{1/2}x\) gives the Rayleigh quotient of the stated symmetric matrix.

**d342.** **No.** The identity \(FG=1\) forces \(F(s)=(s+a)/(s-z)\). Its uncanceled pole at \(\boxed{s=z>0}\) precludes causal BIBO stability.

**d343.** \(\boxed{\dot y=CAx+CBu+D\dot u}\). Differentiate \(y=Cx+Du\) and substitute \(\dot x=Ax+Bu\).

**d344.** \(\boxed{\dot e=(A-LC)e-Ew+Lv}\). For \(e=\hat x-x\), the observer residual is \(y-C\hat x=-Ce+v\). Subtracting the plant dynamics from the observer dynamics cancels \(Bu\).

**d345.** \(\boxed{W_{\mathrm{new}}=\beta^2W}\). Replacing \(B\) by \(\beta B\) changes \(BB^T\) to \(\beta^2BB^T\) throughout the Gramian integral.

**d346.** The weights in the requested order are \(\displaystyle \boxed{\frac{1}{2T}(3,-4,1)}\). With \(\tau=t-kT\), exactness on \(1,\tau,\tau^2\) requires \(w_0+w_1+w_2=0\), \(-T(w_1+2w_2)=1\), and \(T^2(w_1+4w_2)=0\). These equations uniquely determine the weights.

**d347.** \(\boxed{X[m+1]=A^2X[m]+(AB-B)v[m]}\). The first step gives \(x[2m+1]=AX[m]+Bv[m]\). The second applies \(A\) to that state and adds \(-Bv[m]\).