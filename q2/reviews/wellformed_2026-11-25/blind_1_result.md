### q2-d002
Final answer: 65
Confidence: high
Method: 5x+5x^3=50 gives x^3+x-10=0, unique real root x=2; dF/dx=5+15x^2=65.
Ambiguity: none

### q2-d007
Final answer: 256
Confidence: high
Method: Phase -180 deg when omega^2=4*16, omega=8; |L(j8)|=5/(8*sqrt(80)*sqrt(320))=1/256. Cross-check by Routh on s^3+20s^2+64s+5K: K_crit=1280/5=256.
Ambiguity: none

### q2-d012
Final answer: 8/41
Confidence: high
Method: Eigenvalues -4+-5j; need |1+T(-4+5j)|<1, i.e. 1-8T+41T^2<1, so 0<T<8/41.
Ambiguity: none

### q2-d016
Final answer: -1/5
Confidence: high
Method: Deviation decays as e^{-t/5}, so the pole is s=-1/tau=-1/5 s^-1.
Ambiguity: Minor: a reader could report the magnitude 1/5 (decay rate) rather than the signed pole -1/5; "pole" standardly means -1/5.

### q2-d020
Final answer: 2
Confidence: high
Method: Two sign changes in the first column (5 to -6, -6 to 5), no zero entries.
Ambiguity: none

### q2-d024
Final answer: 5
Confidence: high
Method: Lead phase atan(w/z)-atan(w/20) peaks at w=sqrt(20z); set sqrt(20z)=10 gives z=5.
Ambiguity: Alternative reading "choose z to maximize the lead evaluated at w=10" has no maximizer on 0<z<20 (lead increases as z->0, supremum not attained); the intended reading (frequency of maximum lead is 10 rad/s) gives 5.

### q2-d028
Final answer: 1/\sqrt{26}
Confidence: high
Method: Overshoot exp(-pi zeta/sqrt(1-zeta^2)) <= exp(-pi/5) iff zeta/sqrt(1-zeta^2) >= 1/5 iff zeta >= 1/sqrt(26) (= sqrt(26)/26). Natural frequency irrelevant.
Ambiguity: none

### q2-d032
Final answer: -25/4
Confidence: high
Method: x1=(-5-g)x0, x2=-5x1-g x0=(25+4g)x0; zero for all x0 iff g=-25/4.
Ambiguity: none

### q3-d002
Final answer: 4
Confidence: high
Method: Two-step map A_odd*A_even=[[1/4,5/8],[-5/8,-21/16]] has eigenvalues -1 and -1/16; initial state excites the -1 mode, so the trajectory converges to a period-4 cycle ((1/3,-2/3),(-2/3,-1/3),(-1/3,2/3),(2/3,1/3)). Exact-rational simulation confirms differences vanish only for m multiple of 4.
Ambiguity: none

### q3-d008
Final answer: false
Confidence: high
Method: Characteristic polynomial s^3+15s^2+75s+K=(s+5)^3+(K-125). K=124: (s+5)^3=1, one real root (-4) plus a complex pair; K=126: one real root (-6) plus a complex pair. One distinct real pole at both gains; no decrease. The s=-5 point at K=125 is a triple root (not a breakaway between real branches).
Ambiguity: none

### q3-d013
Final answer: NONE
Confidence: high
Method: Characteristic polynomial (s+10)(s+15)+K(s+5) evaluates to 5*10=50 at s=-5 for every K; s=-5 is the open-loop zero, reached only as K->infinity.
Ambiguity: none (only "infinite gain" would place it, excluded by "finite").
