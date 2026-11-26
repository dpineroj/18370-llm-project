### q2-d080
Final answer: {-2, -1, 0, 1, 2}
Confidence: high
Method: Equilibrium needs qdot=qddot=0 so u = 6 sin q = m; feasible iff |m| <= 2 (inclusive limits).
Ambiguity: none

### q2-d084
Final answer: U(s)/R(s) = 2(s+6)/(s^2+6s+2)
Confidence: high
Method: U/R = C/(1+PC) = (2/s)/(1+2/(s(s+6))), multiply through by s(s+6).
Ambiguity: none

### q2-d088
Final answer: 6 ln 9 = 12 ln 3 s (about 13.18 s)
Confidence: high
Method: y = 1 - e^{-t/6}; t90 - t10 = 6[ln 10 - ln(10/9)] = 6 ln 9.
Ambiguity: none

### q2-d092
Final answer: true
Confidence: high
Method: Zero initial state + linearity: whole response scales by 6, so peak excess and final change both scale by 6; ratio unchanged.
Ambiguity: none

### q2-d096
Final answer: {2, 3, 4, 5, 6}
Confidence: high
Method: Vdot = -2x^2 + 4xy - 2k y^2; negative definite iff x^2 - 2xy + k y^2 positive definite iff k > 1 (k = 1 gives -2(x-y)^2, only semidefinite).
Ambiguity: none

### q2-d100
Final answer: {36, 37, 38, 39, 40}
Confidence: high
Method: s^2+12s+K=0. K<=36: roots -6 +/- sqrt(36-K), inside strict strip iff K>35 (K=35 gives -5,-7 on boundary, excluded). K>=36: Re = -6.
Ambiguity: none

### q2-d104
Final answer: omega_c = sqrt(6g) rad/s
Confidence: high
Method: |L(j w)| = 6g/w^2 = 1.
Ambiguity: none

### q2-d108
Final answer: 6
Confidence: high
Method: n - p = 8 - 2 unmeasured coordinates, one observer state each.
Ambiguity: none

### q2-d112
Final answer: false
Confidence: high
Method: Joint matrix [[a-bk, bk],[0, a-l]] = [[-6, a+6],[0,-6]]; off-diagonal bk = a+6 is nonzero unless a = -6 (k = 0), giving a Jordan block with one eigenvector. Not guaranteed.
Ambiguity: none (only the degenerate open-loop pole at -6 case gives two eigenvectors)

### q2-d116
Final answer: u_ff(t) = t^2 + 12t + 4
Confidence: high
Method: Substitute x = t^2, xdot = 2t, xddot = 2: 2*2 + 6*2t + t^2.
Ambiguity: none

### q2-d120
Final answer: false
Confidence: high
Method: 13 half-sample periods = 6.5 samples, not a whole-sample delay; an integer shift register cannot realize it exactly for arbitrary continuous waveforms.
Ambiguity: none

### q2-d124
Final answer: M(s) = 6/(s+6)
Confidence: high
Method: (1+L(1+d))/(1+L) = 1 + d L/(1+L); L/(1+L) = 6/(s+6).
Ambiguity: none

### q3-d033
Final answer: 6g
Confidence: high
Method: y = x(x+r) = (6+h)(-h) = -6h - h^2; u = -g y = 6g h + g h^2.
Ambiguity: none

### q3-d037
Final answer: {1, 2, 3, 5}
Confidence: high
Method: Band endpoints 0.9(-60) = -54, 1.05(-60) = -63, sorted to [-63, -54]; samples -63, -60, -54, -61 (indices 1,2,3,5) are inside, -64 and -53 outside.
Ambiguity: none

### q3-d041
Final answer: -90
Confidence: medium
Method: K<0 so KL=-1 means L must be positive real: angle condition 0 deg (mod 360). At s=-6+6j: angle(s+6)=90, angle(s)=135, angle(s+12)=45, so angle L = -90. The network must add +90 deg counterclockwise (phase lead), which is -90 with clockwise positive.
Ambiguity: Sign convention trap: in ordinary counterclockwise-positive terms the answer is +90; under the stated clockwise-positive convention it is -90. If a solver missed the negative-K (0-degree locus) condition, they would get 180 - (-90) ... i.e. a required +/-90 in the opposite sense (counterclockwise -90, reported as +90 clockwise-positive).

### q3-d045
Final answer: {3, 4, 5}
Confidence: high
Method: r[k] = c F^k e0; cF = (0,0,6) (nonzero), cF^2 = 0. So r[0], r[1] not guaranteed zero; r[k]=0 for k>=2, i.e. stamps j = k+1 >= 3.
Ambiguity: none
