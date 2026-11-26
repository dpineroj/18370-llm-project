### q2-d005
Final answer: $U=250$
Confidence: high
Method: Char. poly s^3+(5+p)s^2+5p s+K; Routh gives 0<K<5p(5+p), minimized at p=5 -> 250. Numeric root check at p=5,6,7 confirms.
Ambiguity: none

### q2-d010
Final answer: $h=5/3$ m/s^2
Confidence: high
Method: After 3 s at +h: v=3h, x=4.5h; after 3 s at -h: v=0, x=9h=15 -> h=5/3.
Ambiguity: none

### q2-d014
Final answer: $k=48$ N s/m
Confidence: high
Method: 5s^2+(2+k)s+125 has a repeated root when (2+k)^2=2500 -> k=48 (root s=-5).
Ambiguity: none

### q2-d018
Final answer: 50 degrees
Confidence: high
Method: PM = 180 + (-130) = 50 deg.
Ambiguity: The prompt asks both "what additional phase lag" and "give the phase margin"; both equal 50 deg, so no conflict.

### q2-d022
Final answer: $F(t)=10e^{-2t}$ N
Confidence: high
Method: Maxwell element: at t=0+ the dashpot cannot move, spring carries 1 m -> F=10 N; relaxation with time constant c/k=0.5 s.
Ambiguity: none

### q2-d026
Final answer: $\dfrac{w^2+25}{w^2+49}$
Confidence: high
Method: |G(jw)|^2 = (w^2+25)/(w^2+49).
Ambiguity: none

### q2-d030
Final answer: C
Confidence: high
Method: Y(s)=1/[s(s-5)] - 2/[(s+5)(s-5)]; residue at s=5 is 1/5-1/5=0, so the output is bounded, but e.g. a step excites e^{5t}; system is not BIBO stable.
Ambiguity: none

### q2-d034
Final answer: $U=\dfrac{2\sqrt{3}\,\pi}{45}$ s (about 0.2418 s)
Confidence: high
Method: |L(jw)|=1 gives w=5*sqrt(3); phase -wT - atan(sqrt 3) = -pi gives wT=2pi/3, T=2pi/(15 sqrt 3). Numerically L(jw)=-1 at that T; T=0 closed loop pole at -15.
Ambiguity: none

### q3-d004
Final answer: 1
Confidence: high
Method: S=(z-2)^2/(z^2+2), S-1=(2-4z)/(z^2+2): one zero (z=1/2) inside unit circle, no poles inside -> winding +1. Numeric unwrap of arg(S-1) gives 1.0.
Ambiguity: none

### q3-d010
Final answer: 8
Confidence: high
Method: Jury on z^2-(K/5)z+4/5: |a0|=0.8<1, 1-K/5+4/5>0 -> K<9; K=9 puts a pole at z=1. Numeric root check K=0..10 confirms max K=8.
Ambiguity: none

### q3-d015
Final answer: $y(t)=(1-5t)e^{-5t}$ for $t>0$
Confidence: high
Method: H(s)=s/(s+5)^2 = 1/(s+5) - 5/(s+5)^2, inverse Laplace. (No impulse at t=0 since H is strictly proper; y(0+)=1.)
Ambiguity: none
