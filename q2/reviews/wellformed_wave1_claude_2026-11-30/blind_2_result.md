### q2-d226
Final answer: $4$ rad/s
Confidence: high
Method: Relative coordinate obeys $\ddot\delta=-k(1/J_1+1/J_2)\delta$, so $\omega^2=12\cdot 4/3=16$. Cross-check: $\det(K-\omega^2 M)=0$ gives $\omega^2\in\{0,16\}$.
Ambiguity: none

### q2-d242
Final answer: $(1,\,3)$
Confidence: high
Method: $y(0^+)=\lim_{s\to\infty}G(s)=1$ (initial value theorem), $y(\infty)=G(0)=3$. Cross-check: $y=3-2e^{-t}$.
Ambiguity: none

### q2-d246
Final answer: $1-2e^{-1/2}$ (about $-0.2131$)
Confidence: high
Method: $y=1-e^{-t}-2te^{-t}$; $\dot y=e^{-t}(2t-1)=0$ at $t=1/2$. Cross-check: partial fractions recomputed, $y(0)=0$, $\dot y(0)=-1=$ the sign of the RHP zero's initial undershoot.
Ambiguity: none

### q2-d250
Final answer: $t=\dfrac{\pi-\arctan 2}{2}$ s (about $1.0172$ s)
Confidence: high
Method: $\sigma=1$, $\omega_d=2$, $y=1-e^{-t}(\cos 2t+\tfrac12\sin 2t)$; first zero of the bracket is where $\tan 2t=-2$. Cross-check: lies before the peak time $\pi/2$, so it is the first crossing (rise time 0-100%).
Ambiguity: none

### q2-d254
Final answer: $\dfrac{1}{5}$
Confidence: high
Method: $K_v=\lim_{z\to1}(z-1)L(z)/T=5$, $e_{ss}=1/K_v$. Cross-check: final value theorem on $E(z)=\frac{Tz}{(z-1)^2}\cdot\frac{z-1}{z-0.5}$ gives $T/0.5=0.2$; closed-loop pole at $0.5$ is stable.
Ambiguity: none

### q2-d258
Final answer: $5.730^\circ$
Confidence: high
Method: Lag $=\omega T/2=0.1$ rad $=18/\pi^\circ=5.7296^\circ$.
Ambiguity: none

### q2-d262
Final answer: $(2,\,\tfrac12)$
Confidence: high
Method: Divide numerator and denominator by 4: $2/(0.5s+1)$.
Ambiguity: none

### q2-d266
Final answer: false
Confidence: high
Method: The zero at $s=+2$ is in the RHP, so by the stated definition it is not minimum phase.
Ambiguity: none

### q2-d270
Final answer: $\dfrac{3s+5}{s(s+1)(s+3)}=\dfrac{3s+5}{s^3+4s^2+3s}$
Confidence: high
Method: $G_1+G_2=\frac{3s+5}{(s+1)(s+3)}$, times $1/s$. No cancellation (root $-5/3$ is not a pole).
Ambiguity: none

### q2-d274
Final answer: $\dfrac12$
Confidence: high
Method: $-CA^{-1}B=1/2$. Cross-check: cascade $G(s)=\frac{1}{(s+1)(s+2)}$, $G(0)=1/2$.
Ambiguity: none

### q2-d278
Final answer: $3$
Confidence: high
Method: Closed loop $s^2+2s+(k-3)$; stable iff $k>3$, so infimum $3$ (not attained).
Ambiguity: none

### q2-d282
Final answer: $\dfrac{3}{5}$ N m
Confidence: high
Method: Steady state with $\omega=0$: $i=V/R=6$ A, $\tau=Ki=0.6$. Inductance irrelevant in steady state.
Ambiguity: none

### q2-d286
Final answer: $3$
Confidence: high
Method: $x(1-x^2)=0$ gives $x\in\{-1,0,1\}$.
Ambiguity: none

### q2-d290
Final answer: $-2$
Confidence: high
Method: Similarity preserves determinant: $\det A=4-6=-2$.
Ambiguity: none

### q2-d294
Final answer: $10$
Confidence: high
Method: $|C(j\omega)|\to 10\cdot|j\omega|/|j\omega|=10$.
Ambiguity: none

### q2-d298
Final answer: $-90^\circ$
Confidence: high
Method: Angle condition: $\phi+90^\circ-135^\circ-45^\circ=180^\circ$ (mod 360) gives $\phi=-90^\circ$. Cross-check: closed-loop roots $s=-2\pm j\sqrt{4-8/(1+K)}$, so the upper branch approaches $-2+2j$ from directly below.
Ambiguity: none (the problem defines the angle as that of $s-z_0$, which removes the usual sign-convention ambiguity)

### q2-d302
Final answer: true
Confidence: high
Method: Negative-gain real-axis rule: an even number (2: the pole at 0 and zero at $-1$) of real singularities lie to the right of $-2$. Cross-check: $K=-s(s+3)/(s+1)$ at $s=-2$ gives $K=-2<0$.
Ambiguity: none

### q2-d306
Final answer: true
Confidence: high
Method: Characteristic polynomial $s^2+(2+K)s+K$ has all positive coefficients for $K>0$; second order, so stable.
Ambiguity: none

### q2-d310
Final answer: $20$
Confidence: high
Method: $K_v=C(0)\cdot\lim sP=10\cdot 2=20$.
Ambiguity: none

### q3-d082
Final answer: $(10,\,2)$
Confidence: high
Method: $|G(j\omega)|=K/(\omega\sqrt{\omega^2+a^2})$; ratio of the two readings gives $(4+a^2)/(1+a^2)=8/5$, so $a^2=4$, then $K=2\sqrt5\cdot\sqrt5=10$. Cross-check: $10/(2\sqrt8)=5\sqrt2/4$.
Ambiguity: none

### q3-d086
Final answer: $\left(\tfrac{25}{4},\,\tfrac{\sqrt5}{2}\right)$
Confidence: high
Method: Characteristic polynomial $s^4+10s^3+Ks^2+2Ks+K$; Routh row $s^1$: $2K-12.5>0$, so $K^*=25/4$; auxiliary $0.8Ks^2+K=0$ gives $\omega^2=5/4$. Cross-check: substituting $s=j\sqrt5/2$ makes real part $25/16-K/4$ and imaginary part $\sqrt5(K-25/4)$ both zero at $K=25/4$.
Ambiguity: none
