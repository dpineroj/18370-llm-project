### q3-d062
Final answer: $(16, 2\sqrt{2})$
Confidence: high
Method: Char. poly s^3+2s^2+(K-8)s+K; Routh needs 2(K-8)>K, so K>16. At K=16 it factors as (s+2)(s^2+8), giving jw-axis poles at +/- j2sqrt2. Numeric root check at K=15.99/16/16.01 confirms the crossing.
Ambiguity: none (motor data are explicitly irrelevant; the K=4 trial being unstable is consistent with K*=16).

### q3-d064
Final answer: $(9, 20)$
Confidence: high
Method: det(sI-(A-LC)) = s^2 + l1 s + l2 = (s+4)(s+5) = s^2+9s+20. Eigenvalues of A-LC checked numerically as -4 and -5.
Ambiguity: none

### q3-d066
Final answer: $3$
Confidence: high
Method: The denominator at jw has real part 6-6w^2 and imaginary part w(11-w^2). Phase is -180 deg at w^2=11, where the denominator is -60, so |L|=1/3 and GM=3. Numeric evaluation confirms.
Ambiguity: none

### q3-d068
Final answer: $0.325$
Confidence: high
Method: L=40/(s(s+5)) gives Kv=8, so the ramp error is 3/8=0.375. Load contribution to e is -[4/(s^2+5s+40)](0)*0.5 = -0.05. Total 0.325. Confirmed by simulating to t=30 s (lsim).
Ambiguity: none (a sign slip on the disturbance would give 0.425; the requested signed value with e=r-y is 0.325)
