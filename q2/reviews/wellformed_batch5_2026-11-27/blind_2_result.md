### q2-d192
Final answer: 4 rad/s
Confidence: high
Method: |T|^2 = 256/(w^4+256) (zeta=1/sqrt2, wn=4); = 1/2 at w=4. Numeric sweep confirms 4.000.
Ambiguity: none

### q2-d194
Final answer: 1/2
Confidence: high
Method: ||G||inf = 2 at w=0; small gain needs ||G|| ||Delta|| < 1, so gamma = 1/2.
Ambiguity: none

### q2-d196
Final answer: (-3+sqrt5)/2
Confidence: high
Method: Nodal equations give 1/(s^2+3s+1); roots (-3 +/- sqrt5)/2, slower is (-3+sqrt5)/2 ~ -0.382.
Ambiguity: none

### q2-d198
Final answer: -1
Confidence: high
Method: ydot(0+) = lim s*[s G(s)/s] = lim sG(s) = -1 (relative degree 1, leading coeff -1).
Ambiguity: none

### q2-d200
Final answer: 1/(s+3)
Confidence: high
Method: Companion form: (s+2)/(s^2+5s+6) = (s+2)/((s+2)(s+3)), cancel.
Ambiguity: none

### q2-d202
Final answer: 3
Confidence: high
Method: Poles 0,-1,-5; zero -3. Locus on [-1,0] and [-5,-3]; lengths 1+2 = 3. Left of -5 not on locus anyway.
Ambiguity: none

### q2-d204
Final answer: 5/7
Confidence: high
Method: Closed-loop pole 0.65 (stable); T(1) = 2.5/(1+2.5) = 5/7.
Ambiguity: none

### q2-d206
Final answer: (ln 3)/2 s
Confidence: high
Method: g(t) = (e^{-t}-e^{-3t})/2; g'=0 gives e^{2t}=3.
Ambiguity: none

### q2-d208
Final answer: 5*sqrt2
Confidence: high
Method: 100/|10+10j| = 100/(10 sqrt2).
Ambiguity: none

### q2-d210
Final answer: 53.13 degrees
Confidence: high
Method: sin(phi_max) = (9-1)/(9+1) = 0.8, phi = arcsin 0.8 = 53.130 deg at w=3.
Ambiguity: none

### q2-d212
Final answer: 4/pi
Confidence: high
Method: Phase -180 at w=sqrt2 where G(j sqrt2) = -1; N(A)=1 gives A = 4/pi.
Ambiguity: none

### q3-d074
Final answer: 0.0500
Confidence: high
Method: Kv=20 gives ramp error 2/20=0.1; load contributes -d/Kp = -0.4/8 = -0.05; total 0.05. lsim simulation confirms 0.0500.
Ambiguity: none (PI and the hardware details are distractors)

### q3-d076
Final answer: (26, 28/13, -7)
Confidence: high
Method: s^3+11s^2+(10+K)s+Kz = (s^2+4s+8)(s+7); K=26, Kz=56. Roots checked numerically.
Ambiguity: none

### q3-d078
Final answer: (8, 12, 4)
Confidence: high
Method: Companion form; closed-loop char s^3+(2+k3)s^2+(k2-1)s+(k1-2) = s^3+6s^2+11s+6. Eigenvalues checked numerically.
Ambiguity: none

### q3-d080
Final answer: (1792/27, -4/3)
Confidence: high
Method: Match s^3+12s^2+32s+K to (s^2-2 sigma s+4 sigma^2)(s-r): sigma=-4/3, r=-28/3, K=1792/27. Roots checked numerically; third pole -9.33 < -8, consistent.
Ambiguity: none
