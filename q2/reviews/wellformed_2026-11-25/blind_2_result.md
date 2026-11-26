### q2-d003
Final answer: $\dfrac{s+10}{(s+2)(s+8)} = \dfrac{s+10}{s^2+10s+16}$
Confidence: high
Method: X1=U/(s+2), X2=X1/(s+8), Y=X1(1+2/(s+8)); cross-checked with C(sI-A)^{-1}B.
Ambiguity: none

### q2-d008
Final answer: true
Confidence: high
Method: [B AB] has rank 1; uncontrollable mode (left eigvec [1,-1]) has eigenvalue -2 (stable). Closed-loop eigenvalues are -2 and 5-k1-k2, so k1+k2>5 stabilizes.
Ambiguity: none

### q2-d013
Final answer: $N=3$
Confidence: high
Method: Y(s+15)=5N R, DC gain 5N/15 = N/3 = 1.
Ambiguity: none

### q2-d017
Final answer: true
Confidence: high
Method: Real-axis rule for K>0: segments with an odd number of poles to the right are (-7,-5) and (-inf,-9); -6 lies in (-7,-5).
Ambiguity: none

### q2-d021
Final answer: $h[k]=\delta[k-5]$
Confidence: high
Method: z^{-5} is a pure 5-sample delay of the unit sample.
Ambiguity: none

### q2-d025
Final answer: $K=100$
Confidence: high
Method: s^2+10s+K, complex poles -5±j sqrt(K-25), |p|=sqrt(K), zeta=5/sqrt(K)=1/2.
Ambiguity: none

### q2-d029
Final answer: B
Confidence: high
Method: G(s)=(5-s)/(s+5)^3; y(0+)=0, y'(0+)=lim sG=0, y''(0+)=lim s^2 G=-1, final value 5/125=1/25>0, so the output must go negative then positive (RHP zero).
Ambiguity: none

### q2-d033
Final answer: $k_p=\tfrac{15}{2}$
Confidence: high
Method: Kv=ki/5, ramp error 5/ki=1/5 so ki=25; char poly s^2+(5+kp)s+25 at s=-10 gives kp=7.5 (other pole -2.5).
Ambiguity: none

### q3-d003
Final answer: 2
Confidence: high
Method: y=x2+2x3, y'=x3+2x4, y''=x4, y'''=0; x2=y-2y'+4y'' needs m=2. With m=1 the direction (dx2,dx3,dx4)=(4,-2,1) leaves y,y' unchanged but changes x2.
Ambiguity: none

### q3-d009
Final answer: false
Confidence: high
Method: Vdot=-10x^4=-10x^2 V; -10x^2 V <= -cV requires 10x^2>=c, which fails as x->0.
Ambiguity: none

### q3-d014
Final answer: $\dfrac{s-5}{(s+5)^2}$
Confidence: high
Method: y=G2 d-10 G1 G2 y, G1G2=1/(s-5), so 1+10G1G2=(s+5)/(s-5) and Y/D=(s-5)/(s+5)^2. Same result with or without cancelling first.
Ambiguity: none
