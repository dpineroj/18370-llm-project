### q2-d079
Final answer: $\dot v = \frac{r - 11v}{2}$
Confidence: high
Method: i = (r-7v)/2 from first balance; substitute into vdot = i - 2v.
Ambiguity: none

### q2-d083
Final answer: 6
Confidence: high
Method: T = n/(d+n); coprimality means no root of n is a root of d+n, so the zeros of T are the 6 zeros of L.
Ambiguity: none

### q2-d087
Final answer: false
Confidence: high
Method: e^{-6s} is irrational (infinite-dimensional); a finite lag chain only approximates it.
Ambiguity: none

### q2-d091
Final answer: false
Confidence: high
Method: v(1) = 1 - e^{-6}; after that u = 0 so v stays at 1 - e^{-6} < 1.
Ambiguity: none

### q2-d095
Final answer: false
Confidence: high
Method: Jacobian -18x^2 = 0 at the origin; the eigenvalue 0 is not strictly negative.
Ambiguity: none

### q2-d099
Final answer: $y^2 = -x^2 - 12x$
Confidence: high
Method: Imaginary part of s^2+Ks+6K=0 gives K=-2x; the real part then gives y^2 = -x^2-12x (circle centered at -6 with radius 6). Agrees with the angle condition.
Ambiguity: none

### q2-d103
Final answer: $\frac{1}{6}$
Confidence: high
Method: min|1+L| = 1/max|S| = 1/6.
Ambiguity: none

### q2-d107
Final answer: true
Confidence: high
Method: |1+L|^2 = (49+w^2)/(1+w^2) decreases monotonically: sqrt(84/36) ~ 1.53 at crossover w = sqrt(35), and it tends to 1 as w goes to infinity.
Ambiguity: none (it never gets closer than distance 1)

### q2-d111
Final answer: {3, 4, 5, 6}
Confidence: high
Method: The poles are -1 and -(2+k), so their sum -3-k < -5 when k > 2.
Ambiguity: none

### q2-d115
Final answer: $\frac{s+6}{s}$
Confidence: high
Method: Characteristic polynomial s^2+7s+6 = (s+1)(s+6), and Y/R = (7bs+6)/((s+1)(s+6)). b = 1/7 cancels s = -6, which leaves Y/R = 1/(s+1) with DC gain 1. U/R = 7b + 6/s = (s+6)/s.
Ambiguity: none

### q2-d119
Final answer: $8a - 2b$
Confidence: high
Method: Δu = 2(e[k]-e[k-1]) + 6e[k].
Ambiguity: none

### q2-d123
Final answer: -3
Confidence: high
Method: (actual - commanded)/Tt = (-6)/2 = -3 V/s, with a zero error term.
Ambiguity: none

### q2-d127
Final answer: true
Confidence: high
Method: The integral above 6 rad/s must be strictly positive, so ln|S| > 0 on a set of positive measure there.
Ambiguity: none

### q3-d036
Final answer: $-\frac{3s}{(s+2)(s+6)}$
Confidence: high
Method: Y/E = PC/(1+2P) = s/((s+6)(s+2)); multiply by -3 as defined.
Ambiguity: The wording "signal that would be subtracted" could suggest +3Y/E = 3s/((s+2)(s+6)), but the explicit definition -3Y/E fixes the sign.

### q3-d040
Final answer: {-4, -3, -2}
Confidence: high
Method: The pole is s = -(6+2K)/(1+K), and s < -6 iff -1 < K < 0. d = -1 (K = -1) is excluded because the degree drops, so d is in {-4,-3,-2}. Check: d=-2 gives s=-10 and d=-4 gives s=-7.33.
Ambiguity: none (negative K means the complementary locus, but the question asks only for the pole location)

### q3-d044
Final answer: 8
Confidence: high
Method: Δc = w·Δx/(w·v) = (3·4 + (-36)(-1))/6 = 48/6 = 8.
Ambiguity: none

### q3-d048
Final answer: $F(s) = -e^{-3s}$
Confidence: high
Method: Y(1 + e^{-3s}/(2(s+1))) = D(1 + F e^{3s})/(s+1); the D path vanishes iff F e^{3s} = -1. The result is causal (a 3 s delay).
Ambiguity: none
