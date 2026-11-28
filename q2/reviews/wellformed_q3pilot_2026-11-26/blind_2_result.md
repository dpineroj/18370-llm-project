### q3-d050
Final answer: $K \approx 2.150$
Confidence: high
Method: Phase crossover: atan(w)+0.5w = pi/2 gives w = 1.30654 rad/s; K = w*sqrt(1+w^2) = 2.14967 (mpmath findroot; |L(jw)|=1 cross-check).
Ambiguity: none

### q3-d052
Final answer: $K \approx 4.362$
Confidence: high
Method: ZOH discretization (scipy cont2discrete and closed form): G(z) = (0.10653 z + 0.09020)/((z-1)(z-e^{-0.5})). Binding Jury condition is constant term = 1: K = (1-e^{-1/2})/(1-1.5e^{-1/2}) = 4.36199; confirmed by root-magnitude brentq. z=-1 condition only binds at K~197.
Ambiguity: none

### q3-d054
Final answer: $(k_1,k_2,N) = \left(\tfrac{1}{2}, \tfrac{3}{2}, 2\right)$
Confidence: high
Method: A-BK = [[1,2],[-k1,0.5-k2]]; trace=0 gives k2=3/2, det = 0.5-k2+2k1 = 0 gives k1=1/2. Acl = [[1,2],[-1/2,-1]] is nonzero with Acl^2 = 0 (sympy), so N = 2.
Ambiguity: none

### q3-d056
Final answer: $(K_u,\omega_u,G_0) = \left(32, \sqrt{7}, \tfrac{8}{11}\right)$
Confidence: high
Method: Char poly s^3+5s^2+7s+3+K; Routh 5*7 = 3+K gives K=32; factor (s+5)(s^2+7) gives w=sqrt(7). G0 = 8/(3+8) = 8/11.
Ambiguity: none

### q3-d058
Final answer: $y(2) \approx 0.2169$
Confidence: high
Method: Sympy inverse Laplace: y(t) = e^{-t}(2t + 1 - sqrt(2) sin(2t+pi/4))/4, y(2) = 0.216890; mpmath Talbot numeric inversion agrees (0.2168899).
Ambiguity: none

### q3-d060
Final answer: $s \approx -0.5225$
Confidence: high
Method: dK/ds = 0 with K = -s(s+1)(s+5)/(s+3); real root in (-1,0) is s = -0.522491 (other roots complex, -3.489 +/- 1.477j).
Ambiguity: none
