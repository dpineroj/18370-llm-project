### q2-d229
Final answer: $k=1+\sqrt{2}$
Confidence: high
Method: Scalar ARE 2p - p^2 + 1 = 0, positive root p=1+sqrt2, k=R^{-1}Bp; checked with scipy solve_continuous_are.
Ambiguity: none

### q2-d243
Final answer: $K_i=4$
Confidence: high
Method: CL char poly s^2+4s+Ki; discriminant 16-4Ki=0. Roots check: double at -2.
Ambiguity: none

### q2-d247
Final answer: $G(s)=\frac{1}{s+2}$
Confidence: high
Method: Spectral factorization of 1/(4+w^2), keep LHP pole, positive DC gain.
Ambiguity: none

### q2-d251
Final answer: $\frac{11}{21}$
Confidence: high
Method: DC: y=10(1-2y) gives y=10/21, so r-y=11/21. Closed loop 10/(s+21) stable.
Ambiguity: none

### q2-d255
Final answer: $\frac{3}{2}$
Confidence: high
Method: Jury: |0.5|<1, 1+a+0.5>0, 1-a+0.5>0 gives |a|<1.5; numeric root check at a=1.49/1.51.
Ambiguity: none

### q2-d259
Final answer: $s=-10$
Confidence: high
Method: T=(s+10)/((s+1)(s+10)+s+5) = (s+10)/(s^2+12s+15); denominator roots -10.58, -1.42, no cancellation.
Ambiguity: none

### q2-d263
Final answer: $28.65^\circ$
Confidence: high
Method: omega*T = 0.5 rad = 28.6479 deg.
Ambiguity: none

### q2-d267
Final answer: $\frac{4}{5}$
Confidence: high
Method: T(0)=4/(1+4).
Ambiguity: none

### q2-d271
Final answer: $r=1$
Confidence: high
Method: xdot = x(x^2-1) <0 for 0<x<1 and >0 for -1<x<0; equilibria at +-1 bound the basin (-1,1).
Ambiguity: none

### q2-d275
Final answer: $K=3\sqrt{11}$
Confidence: high
Method: |1+K/j|^2 = 1+K^2 >= 100, K>=sqrt(99).
Ambiguity: none

### q2-d279
Final answer: $\frac{1}{2}$
Confidence: high
Method: Routh: 4a>2; numeric root check at a=0.49/0.51 (infimum not attained; marginal at a=1/2).
Ambiguity: none

### q2-d283
Final answer: $\tau=\frac{2}{\ln 2}$
Confidence: high
Method: 8(1-e^{-2/tau})=4 gives e^{-2/tau}=1/2. (approx 2.885 s)
Ambiguity: none

### q2-d287
Final answer: $K_c=\frac{1}{2}$
Confidence: high
Method: dy/du = 3u^2 = 12 at u=2; Kc=6/12.
Ambiguity: none

### q2-d291
Final answer: $20$ dB
Confidence: high
Method: G(0)=100/10=10, 20log10(10)=20.
Ambiguity: none

### q2-d295
Final answer: $\omega=4$
Confidence: high
Method: Low-frequency asymptote (20/5)/omega = 4/omega crosses 1 at omega=4.
Ambiguity: none

### q2-d299
Final answer: $K=4$
Confidence: high
Method: dK/ds=0 for K=-s(s+4) gives s=-2, K=4 (double root s^2+4s+4).
Ambiguity: none

### q2-d303
Final answer: $K=6$
Confidence: high
Method: Char poly (s+2)(s+3)+K(s-1); at s=0: 6-K=0.
Ambiguity: none

### q2-d307
Final answer: false
Confidence: high
Method: (s^2+1)(s^2+4): poles at +-j, +-2j on imaginary axis, only marginally stable.
Ambiguity: none

### q2-d311
Final answer: $\frac{1}{2}$
Confidence: high
Method: Ka = lim s^2 L = 10/5 = 2; e_ss=1/Ka. Stability confirmed: s^3+5s^2+10s+10 roots all LHP.
Ambiguity: none

### q3-d083
Final answer: $\omega \approx 22.36$ rad/s
Confidence: high
Method: Segment 5-50: asymptote 500/omega^2 (40 dB at 1, 26.02 dB at 5); =1 at omega=sqrt(500)=22.36; check level at 50 is -13.98 dB so crossing lies in that segment.
Ambiguity: none
