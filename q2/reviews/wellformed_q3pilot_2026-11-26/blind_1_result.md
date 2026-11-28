### q3-d049
Final answer: $25.39^\circ$
Confidence: high
Method: Solved w^2(w^2+1)(w^2+25)=100 (brentq and sympy nsolve): wc=1.22706 rad/s; PM = 90 - atan(wc) - atan(wc/5) = 25.3898 deg.
Ambiguity: none

### q3-d051
Final answer: $t_s \approx 3.66\ \text{s}$
Confidence: high
Method: Exact step response y(t)=1+e^{-t}(cos3t-3sin3t-10)/9 (sympy inverse Laplace); last exit from the 2% band found on a 1e-5 s grid then refined by brentq: t_s=3.66207 s. Agrees with scipy step simulation.
Ambiguity: none

### q3-d053
Final answer: $(a,b,c)=\left(10,\,2,\,-\tfrac{3}{20}\right)$
Confidence: high
Method: Char. poly s^3+5s^2+(K-6)s+2K; Routh gives K>10; at K=10 it factors (s^2+4)(s+5), so b=2. Ramp error: sE(s)|_{s=0}=(s-1)(s+6)/char at s=0 = -6/(2K) = -3/20 at K=20 (closed loop stable: roots -4, -0.5+/-3.12j).
Ambiguity: none

### q3-d055
Final answer: $(K,p,s_3)=\left(\tfrac{16}{3},\,\tfrac{8}{3},\,-\tfrac{2}{3}\right)$
Confidence: high
Method: Matched s^3+(2+p)s^2+(2p+K)s+K to (s^2+4s+8)(s+a): a=2/3; checked by sympy factoring of the resulting char. poly = (3s+2)(s^2+4s+8)/3.
Ambiguity: none

### q3-d057
Final answer: $(a,b,c)=(3,2,1)$
Confidence: high
Method: sympy factorization p=(s-1)(s+2)(s^2+4)(s^2-s+3): RHP roots 1, 0.5+/-1.658j; jw-axis +/-2j; LHP -2. Confirmed by numpy roots.
Ambiguity: none

### q3-d059
Final answer: $\dfrac{Y(s)}{R(s)}=\dfrac{3(s+4)}{2(s^2+9s+17)}=\dfrac{3s+12}{2s^2+18s+34}$
Confidence: high
Method: Y(1+2G2)=G2[G1(R-Y)+R/2] => Y/R=G2(G1+1/2)/(1+2G2+G1G2); hand algebra and sympy agree; no common factor (s=-4 is not a root of s^2+9s+17).
Ambiguity: none
