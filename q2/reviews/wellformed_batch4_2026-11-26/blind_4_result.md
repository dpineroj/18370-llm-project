### q2-d081
Final answer: True
Confidence: high
Method: Perturbation up -> measured up (sensor gain +6) -> command up -> reverse-acting valve lowers pressure; net loop sign negative, so it opposes.
Ambiguity: none

### q2-d085
Final answer: {0}
Confidence: high
Method: Y=T/s; residue at s=-6 is -k/6, zero only for k=0 (equivalently numerator (1+k)s+6+2k vanishes at -6 iff k=0).
Ambiguity: none

### q2-d089
Final answer: $e(t)=t e^{-6t}$
Confidence: high
Method: Resonant forcing; integrating factor e^{6t} gives d/dt(e^{6t}e)=1.
Ambiguity: none

### q2-d093
Final answer: 6
Confidence: high
Method: Spectral abscissa = max Re = -6 (pair dominates -8); margin 6.
Ambiguity: none

### q2-d097
Final answer: False
Confidence: high
Method: Monodromy e^{A2}e^{A1} = e^{-2}[[1,6],[6,37]]; trace 38e^{-2}, det e^{-4}; spectral radius (19+sqrt(360))e^{-2} ~ 5.14 > 1, so unstable.
Ambiguity: none

### q2-d101
Final answer: True
Confidence: high
Method: Near s=-6, (s+6)^2 ~ -K/2 -> s+6 = ±j sqrt(K/2); angle condition 2θ+0=180° gives θ=±90°.
Ambiguity: none

### q2-d105
Final answer: True
Confidence: high
Method: N_cw = -6 = Z - P with P=6, so Z=0.
Ambiguity: none

### q2-d109
Final answer: $x_3=2x_1+6x_2$
Confidence: high
Method: d/dt(x3-2x1-6x2)=0 with zero initial state; x1,x2 independently reachable (controllable pair).
Ambiguity: none

### q2-d113
Final answer: 12
Confidence: high
Method: |k_i/(j6)| = k_i/6 = 2.
Ambiguity: none

### q2-d117
Final answer: $C(s)=\frac{3s+6}{3s+1}$
Confidence: high
Method: HF gain k=1; DC 2k/p=6 -> p=1/3; C=(s+2)/(s+1/3).
Ambiguity: none (equivalently (s+2)/(s+1/3)).

### q2-d121
Final answer: {0,1,2,3,4,5}
Confidence: high
Method: Reception multiplies by 2-(2-1/64)=1/64, each loss by 2; cycle factor 2^m/64 < 1 iff m<=5 (m=6 gives exactly 1, not convergent).
Ambiguity: none

### q2-d125
Final answer: True
Confidence: high
Method: sat(u)/u = 1 for |u|<=6, = 6/|u| in (0,1) otherwise; all within [0,1].
Ambiguity: none

### q3-d034
Final answer: $\Delta v(t)=\frac{216}{(6+t)^3}$
Confidence: high
Method: Difference δ obeys d/dt((6+t)δ)=-2δ -> (6+t)δ' = -3δ -> δ=(6/(6+t))^3.
Ambiguity: none (trap: ignoring J' term gives e^{-t/3}-type answer).

### q3-d038
Final answer: -6
Confidence: high
Method: Jump of r/2 - y = (+2) - (+3) = -1 (measured y used); impulse area 6*(-1) = -6.
Ambiguity: If one used true (continuous) plant position instead of measured y, jump would be +2 -> 12; but the controller acts on measured y, so -6.

### q3-d042
Final answer: -6
Confidence: high
Method: Controller 1/L = conj(2-6j) = 2+6j; L(1+Δ)=-1 -> Δ = -(2+6j) - 1 = -3-6j; Im = -6.
Ambiguity: none

### q3-d046
Final answer: False
Confidence: high
Method: Observer ignores feedthrough 6u: e=h-x obeys e' = -3e + 12u = -3e + 12, e(0)=0 -> e -> 4, not zero.
Ambiguity: none
