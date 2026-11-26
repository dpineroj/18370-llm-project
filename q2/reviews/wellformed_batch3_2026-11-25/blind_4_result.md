### q2-d039
Final answer: $dv/d\tau = u - 10v$
Confidence: high
Method: t = 5tau so dv/dtau = 5 dv/dt = 5*(u-10v)/5 = u - 10v.
Ambiguity: none

### q2-d043
Final answer: 12 s
Confidence: high
Method: int t (h1*h2)(t) dt = int int (tau+sigma) h1(tau) h2(sigma) dtau dsigma = m1*A2 + m2*A1 = 5 + 7 = 12 (unit areas).
Ambiguity: none

### q2-d047
Final answer: 7 s
Confidence: high
Method: e = 1 on [0,5) (area 5), then e = exp(-(t-5)/2) for t >= 5 (area 2); error never negative, so IAE = 5 + 2 = 7.
Ambiguity: none

### q2-d051
Final answer: 5 rad/s
Confidence: high
Method: s^2 row is 2, 50, and the s^1 row is zero. Auxiliary 2s^2 + 50 = 0 gives s = ±5j. Check: (s+2)(s^2+25) is the given cubic.
Ambiguity: none

### q2-d056
Final answer: 5 s
Confidence: high
Method: tau_g = -dphi/domega = -(-5) = 5 s. The 4 rad/s value plays no role.
Ambiguity: none

### q2-d060
Final answer: $y = 3z_1 - 2z_2$
Confidence: high
Method: x1 = (z1+z2)/2 and x2 = (z1-z2)/2, so y = (z1+z2)/2 + 5(z1-z2)/2 = 3z1 - 2z2. Check: x=(1,0) gives z=(1,1) and y=1; x=(0,1) gives z=(1,-1) and y=5.
Ambiguity: none

### q2-d064
Final answer: 10 N/m
Confidence: high
Method: 2s^2 + 3s + (5+k) is stable for every k >= 0, and the final value is x_ss = 15/(5+k) <= 1, which holds iff k >= 10. Because the bound is inclusive, k = 10 is admissible.
Ambiguity: none

### q2-d068
Final answer: 5
Confidence: high
Method: cos(2*pi*15*n/20) = cos(2*pi*(15-20)*n/20) = cos(2*pi*5*n/20), so the alias is |15-20| = 5 Hz, which lies inside [0,10].
Ambiguity: none

### q2-d073
Final answer: true
Confidence: high
Method: The command (6 V) is above the upper limit (5 V). The error is negative, so the increment is negative and moves the command down toward the limit, not farther beyond it. The integrator does not freeze.
Ambiguity: none

### q2-d077
Final answer: true
Confidence: high
Method: By the initial value theorem, y[0] = lim_{z->inf} H(z) z/(z-1) = 2. The final value is H(1) = 1/(5/6) = 6/5. Since 2 > 1.2, the answer is true. The pole at 1/6 is stable, so the final value theorem applies.
Ambiguity: none

### q3-d021
Final answer: true
Confidence: high
Method: x(t) = x(t0) exp(-(t-t0) + 5(sin t - sin t0)), so |x(t)| <= e^{10} e^{-(t-t0)} |x(t0)|, uniformly in t0 (M = e^10, alpha = 1).
Ambiguity: none (the frozen-time coefficient -1+5cos t is positive at times, but that does not matter for the exact solution).

### q3-d025
Final answer: false
Confidence: high
Method: The second model has A = -5I. Any similarity gives T^{-1}(-5I)T = -5I, so the first model's nontrivial Jordan block [[-5,1],[0,-5]] cannot be similar to it.
Ambiguity: none

### q3-d029
Final answer: $\tfrac14 z^2 + \tfrac12 z + \tfrac14$
Confidence: high
Method: s+5 = 5(z-1)/(z+1) + 5 = 10z/(z+1). So G = 25(z+1)^2/(100z^2) = (z+1)^2/(4z^2). With the monic denominator z^2, the numerator is (z^2+2z+1)/4. No common factors cancel.
Ambiguity: none
