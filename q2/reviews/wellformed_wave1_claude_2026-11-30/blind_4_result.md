### q2-d237
Final answer: $(2, \tfrac{1}{2})$
Confidence: high
Method: Vc/Vs = 1/(LCs^2+RCs+1) = 4/(s^2+2s+4); wn=2, 2*zeta*wn=2.
Ambiguity: none

### q2-d244
Final answer: $\tfrac{1}{4}$
Confidence: high
Method: h=e^{-2t}, integral of e^{-4t} = 1/4; check via Parseval/H2 norm 1/(2a).
Ambiguity: none

### q2-d248
Final answer: $s=-2$
Confidence: high
Method: C = Kp(Ti s+1)/(Ti s), zero at -1/Ti = -2 (Kp irrelevant).
Ambiguity: none

### q2-d252
Final answer: $T=0.1$ s
Confidence: high
Method: e^{-2T}=e^{-0.2}.
Ambiguity: none

### q2-d256
Final answer: $\tfrac{1}{50}$ (0.02)
Confidence: high
Method: ZOH double integrator B_d=[T^2/2, T]^T; T=0.2 gives 0.02.
Ambiguity: none

### q2-d260
Final answer: $4$
Confidence: high
Method: poles 0, 0.5 (stable); sum = H(1) = 2/0.5 = 4.
Ambiguity: none

### q2-d264
Final answer: $\dfrac{s}{s^2+2s+4}$
Confidence: high
Method: Y/D = P/(1+PC) = (1/(s+2))/(1+4/(s(s+2))).
Ambiguity: none (sign convention for disturbance assumed +, standard)

### q2-d268
Final answer: $s=-4$
Confidence: high
Method: G = (s+4)/(s^2+3s+2).
Ambiguity: none

### q2-d272
Final answer: $s^3+7s^2+10s+10$
Confidence: high
Method: s(s+2)(s+5)+10.
Ambiguity: none

### q2-d276
Final answer: $\tfrac{4}{3}$
Confidence: high
Method: P/4 - P = -1 => P = 4/3; check: series sum of (1/4)^k = 4/3.
Ambiguity: none

### q2-d280
Final answer: false
Confidence: high
Method: BIBO needs absolutely integrable impulse response; integral of 1 diverges (step input gives ramp).
Ambiguity: none

### q2-d284
Final answer: $G(s)=\dfrac{20}{s+2}$
Confidence: high
Method: 20 dB -> DC gain 10, corner 2 rad/s: 10/(s/2+1).
Ambiguity: none

### q2-d288
Final answer: $\dfrac{0.2z+0.4}{z-0.6}$
Confidence: high
Method: Z-transform: Y(1-0.6z^{-1}) = U(0.2+0.4z^{-1}), multiply by z.
Ambiguity: none (equivalent forms e.g. (z+2)/(5z-3))

### q2-d292
Final answer: $-57.30^\circ$
Confidence: high
Method: phase = -0.1*10 rad = -1 rad = -57.2958 deg.
Ambiguity: none

### q2-d296
Final answer: $2$
Confidence: high
Method: closed-loop poly s^3+6s^2+11s+106; Routh 66<106 -> 2 RHP roots (numeric roots 0.357±3.958j); N = Z - P = 2 clockwise.
Ambiguity: none

### q2-d300
Final answer: $120^\circ$
Confidence: high
Method: K<0 asymptote angles 360k/n = 0,120,240; smallest positive is 120.
Ambiguity: minor: 0 deg is an asymptote but not "positive"; 120 under the stated wording.

### q2-d304
Final answer: $-7$
Confidence: high
Method: char poly s^3+7s^2+10s+10; sum of roots = -7 (independent of K).
Ambiguity: none

### q2-d308
Final answer: $(1, 2)$
Confidence: high
Method: second-order Hurwitz: k-1>0 and 2-k>0.
Ambiguity: none

### q2-d312
Final answer: $K=10$
Confidence: high
Method: |K/(j10)| = K/10 = 1.
Ambiguity: none

### q3-d084
Final answer: $\omega_n \approx 6.868$ rad/s
Confidence: high
Method: Mp=0.25 -> sigma = ln4/tp = 2.7726; wd = pi/tp = 2pi; wn = sqrt(sigma^2+wd^2) = 6.8677. Cross-check via zeta=0.4037, wn=wd/sqrt(1-zeta^2).
Ambiguity: none
