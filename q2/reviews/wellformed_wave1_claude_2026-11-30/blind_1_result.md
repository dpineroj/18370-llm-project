### q2-d225
Final answer: $F=1196$ N
Confidence: high
Method: Steady state: F = 50*20 + 1000*9.8*0.02 = 1000 + 196.
Ambiguity: none

### q2-d238
Final answer: $\omega_n = 2$ rad/s
Confidence: high
Method: Series k_eq = 6*3/9 = 2 N/m; sqrt(2/0.5) = 2.
Ambiguity: none

### q2-d245
Final answer: $K=4$
Confidence: high
Method: 3 atan(w) = 180 deg gives w = sqrt(3); |L| = K/8; GM = 8/K = 2.
Ambiguity: none

### q2-d249
Final answer: $\frac{1}{3}$
Confidence: high
Method: Y/D = P/(1+PC) = s/(s^2+3s+3); Y(s) = 1/(s^2+3s+3); integral = Y(0) = 1/3 (stable loop). Checked by the final-value form.
Ambiguity: none

### q2-d253
Final answer: $\frac{1}{4}$
Confidence: high
Method: y = 1 - 2e^{-t} + e^{-2t}, so 1 - 1 + 1/4; scipy step simulation gives 0.25.
Ambiguity: none

### q2-d257
Final answer: $\frac{5}{2}$
Confidence: high
Method: 5*2/(1*4).
Ambiguity: none

### q2-d261
Final answer: $K=30$
Confidence: high
Method: K = -s(s+1)(s+5) at s=-6 = 30; the real axis left of -5 is on the locus.
Ambiguity: none

### q2-d265
Final answer: $s=5$
Confidence: high
Method: 1 - 0.2s = 0.
Ambiguity: none

### q2-d269
Final answer: $-\frac{1}{6}$
Confidence: high
Method: F = -(s+1)/(2(s+3)), so F(0) = -1/6.
Ambiguity: none

### q2-d273
Final answer: $M=1$
Confidence: high
Method: The L1 norm of g(t) = t e^{-t} is 1 (g >= 0, so it also equals the DC gain).
Ambiguity: none

### q2-d277
Final answer: $\frac{1}{s^2+6s+9}$
Confidence: high
Method: Each inner loop gives 1/(s+3); the cascade is 1/(s+3)^2.
Ambiguity: The form (expanded or factored) is a matter of formatting only.

### q2-d281
Final answer: $P_{11}=\frac{5}{4}$
Confidence: high
Method: Solved the 3 linear equations by hand (b=1/4, c=1/4, a=5/4); confirmed with scipy solve_continuous_lyapunov.
Ambiguity: none

### q2-d285
Final answer: $\frac{1}{4}$
Confidence: high
Method: Rest requires |2e| <= 0.5, so |e| <= 0.25.
Ambiguity: none

### q2-d289
Final answer: $y[3]=\frac{7}{8}$
Confidence: high
Method: y[k+1] = 0.5y[k] + 0.5u[k], y[0] = 0: 0, 0.5, 0.75, 0.875.
Ambiguity: none

### q2-d293
Final answer: $-40$ dB/decade
Confidence: high
Method: Relative degree 2 gives -20*2.
Ambiguity: none

### q2-d297
Final answer: $1.747$
Confidence: high
Method: Mr = 1/(2 zeta sqrt(1-zeta^2)) = 1.74714; a frequency sweep agrees.
Ambiguity: none

### q2-d301
Final answer: $-45^\circ$
Confidence: high
Method: Angle condition: theta + 135 (from the pole at 0) + 90 (from -1-j) = 180, so theta = -45 deg.
Ambiguity: none

### q2-d305
Final answer: $45^\circ$
Confidence: high
Method: n-m = 4; asymptotes at (2k+1)180/4 = 45, 135, ...
Ambiguity: none

### q2-d309
Final answer: True
Confidence: high
Method: The matrix is upper triangular, so its eigenvalues are -1 and -2.
Ambiguity: none

### q3-d081
Final answer: $\frac{4s^2+4s+8}{s^3+7s^2+10s+12}$
Confidence: high
Method: Solved the node equations with sympy (n2=R-n6, n3=n2/(s+1)-2n5, n4=(2/s)n3+n2, n5=n4/(s+2), n6=4n5); the result is irreducible.
Ambiguity: none (equivalently 4(s^2+s+2)/(s^3+7s^2+10s+12))

### q3-d085
Final answer: $-1$
Confidence: high
Method: P=1 (pole at s=1; s=0 is excluded by the indentation); closed-loop s^2+s+6 is stable, so Z=0 and N=Z-P=-1. Numeric winding of L+1 along the contour gives one counterclockwise turn.
Ambiguity: none
