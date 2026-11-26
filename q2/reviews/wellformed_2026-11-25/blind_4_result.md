### q2-d006
Final answer: $s=-9$ s$^{-1}$
Confidence: high
Method: Breakaway from dK/ds=0 with K=-(s+7)(s+10)/(s+11): s^2+22s+117=0 gives s=-9 or -13; -9 lies in [-10,-7] with K=1>0 (-13 is the break-in point).
Ambiguity: none

### q2-d011
Final answer: false
Confidence: high
Method: G=(s-2)/(s+8) (biproper, gain 1 at high frequency); the inverse (s+8)/(s-2) has a pole at +2, so it is not BIBO stable.
Ambiguity: none

### q2-d015
Final answer: $t_s=\ln(50)/10\approx0.3912$ s
Confidence: high
Method: T=6/(s+10), y=0.6(1-e^{-10t}); 0.6e^{-10t}<=0.012 gives e^{-10t}<=0.02, the error decreases monotonically, so t_s=ln50/10.
Ambiguity: none

### q2-d019
Final answer: $y(0^+)=-12$
Confidence: high
Method: The state is continuous, so x(0+)=0 and y=x-6u=-12.
Ambiguity: none

### q2-d023
Final answer: $e_{ss}=2/5$
Confidence: high
Method: Type-1 loop with Kv=lim sL=25/10=2.5, so e_ss=1/Kv=0.4. The closed loop s^2+10s+25 is stable.
Ambiguity: none

### q2-d027
Final answer: $g=4$
Confidence: high
Method: B=[1,g], AB=[g-5,-g]; det[B AB]=-g-g(g-5)=-g(g-4), which is zero at g=4 for positive g.
Ambiguity: none

### q2-d031
Final answer: $U=5/4$
Confidence: high
Method: The equilibria satisfy q=f(x)=5x/(1+x)^2, with f(0)=0, f->0 as x->infinity and a single maximum f(1)=5/4. Two positive roots exist exactly when 0<q<5/4.
Ambiguity: none

### q2-d035
Final answer: B
Confidence: high
Method: dE/dt=2x1(-5x1+15x2)-10x2^2 at (1,1) is 2*10-10=10>0. The eigenvalues are both -5, so trajectories decay.
Ambiguity: none

### q3-d005
Final answer: 4
Confidence: high
Method: The polynomial factors exactly as (s-1)(s+2)^2(s^2+1)^2, checked by multiplying back. The bounded modes are e^{-2t}, te^{-2t}, cos t and sin t; t cos t, t sin t and e^t are unbounded. That gives a 4-dimensional subspace of initial data.
Ambiguity: none

### q3-d011
Final answer: $g=5$
Confidence: high
Method: The next prior error is 6e(1-g/5); setting it to zero for every e gives g=5.
Ambiguity: none

### q3-d016
Final answer: {1,5,7,11}
Confidence: high
Method: In steady state, the output at tick 0 is cos(omega d). cos(2 pi d/3)=-1/2 means d is not divisible by 3, and cos(pi d/2)=0 means d is odd. The residues mod 12 that are odd and coprime to 3 are 1, 5, 7 and 11, and all occur in 0..59.
Ambiguity: none
