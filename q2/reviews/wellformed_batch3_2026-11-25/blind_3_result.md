### q2-d038
Final answer: $u = 5$ N m
Confidence: high
Method: At rest, 10 sin(pi/6) = u, so u = 5.
Ambiguity: none

### q2-d042
Final answer: $u(t) = 4e^{-6t}$
Confidence: high
Method: y=0 gives b=-6; x2 = z x1 gives z=-6; second equation 36 = -10+42+c gives c=4. This matches the transmission zero of (s+6)/(s^2+7s+10).
Ambiguity: none (any scalar multiple would also work, but the stated normalization x1=1 fixes it)

### q2-d046
Final answer: $\{-5,-4,-3,-2,-1,0\}$
Confidence: high
Method: x=(1+(v+5)t)e^{-5t} and x'=e^{-5t}[v-5(v+5)t]. Nonnegativity needs v>=-5; monotone decrease needs v<=0 and v+5>=0. Both endpoints are admissible: v=0 gives x'=-25t e^{-5t}<=0, and v=-5 gives x=e^{-5t}.
Ambiguity: none

### q2-d050
Final answer: true
Confidence: high
Method: Simple, so diagonalizable, purely imaginary eigenvalues give bounded oscillations (a center). This is Lyapunov stable but not asymptotically stable.
Ambiguity: none

### q2-d055
Final answer: true
Confidence: high
Method: Characteristic polynomial s^3+15s^2+50s+K. Routh gives instability for K>750 with crossing at omega^2=50. Also ds/dK = -1/(3s^2+30s+50) at s=j sqrt(50) = (100+j30sqrt50)/(...), whose real part is >0.
Ambiguity: none

### q2-d059
Final answer: false
Confidence: high
Method: |jw+5|=|jw-5| for all w. The candidates K(s+5)/(s+7) with K>0 and -K(s-5)/(s+7) both have positive DC gain 5K/7 and identical magnitude at every frequency (a minimum-phase vs non-minimum-phase pair), so the sign of the zero cannot be determined.
Ambiguity: none

### q2-d063
Final answer: $m = 7$
Confidence: high
Method: Invariant lines are eigenvector directions (1,lambda). Since lambda^2-5lambda-14=(lambda-7)(lambda+2), the positive slope is m=7.
Ambiguity: none

### q2-d067
Final answer: $k = 25$ N/m
Confidence: high
Method: Tuned absorber condition k = m2 w^2 = 1*25. With x1=0 the primary balance gives k x2 = -F, which is nonzero. The primary spring of 3 N/m and the 2 kg mass are distractors.
Ambiguity: none

### q2-d072
Final answer: $\dfrac{s}{s+10}$
Confidence: high
Method: T=a/(s+2a) and dT/da = s/(s+2a)^2, so (a/T)dT/da = s/(s+2a). At a=5 this is s/(s+10).
Ambiguity: none (if a were varied only in the numerator the answer would be 1, but the problem rules that out)

### q2-d076
Final answer: $z = \dfrac{15}{2}$
Confidence: high
Method: The closed-loop denominator is s^2+20s+10z. At s=-5, 25-100+10z=0 gives z=7.5. The closed-loop zero at -7.5 does not cancel the pole; the other pole is -15.
Ambiguity: none

### q3-d020
Final answer: false
Confidence: high
Method: y(t)=1+sin(5t) has no limit. The final value theorem does not apply because of the poles at +-5j.
Ambiguity: none

### q3-d024
Final answer: $\{-5,-4,-3,-2,-1,0\}$
Confidence: high
Method: Re Z(jw) = 1 + 5k/(w^2+25). For k<=0 this is smallest at w=0, where it is 1+k/5 >= 0, so k >= -5.
Ambiguity: none

### q3-d028
Final answer: $K = 2$
Confidence: high
Method: The noise-to-u transfer is -(5 + K s/(1+s/5)), which tends to -(5+5K) as s goes to infinity. Setting 5+5K=15 gives K=2.
Ambiguity: none (the sign of the transfer does not matter because only its magnitude is asked)

### q3-d032
Final answer: $\dfrac{8}{s}$
Confidence: high
Method: The sensor gain is 2, so T = P/(1+2P) and P = T/(1-2T) = 8/(s+16-16) = 8/s. Check: (8/s)/(1+16/s) = 8/(s+16).
Ambiguity: none
