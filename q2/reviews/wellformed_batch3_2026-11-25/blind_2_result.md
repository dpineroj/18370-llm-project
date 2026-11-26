### q2-d037
Final answer: $b=5/6$
Confidence: high
Method: 2 dT1/dt = -3(T1-T2), 10 dT2/dt = 3(T1-T2), so 2T1+10T2 is conserved; normalize a+b=1 to get a=1/6, b=5/6.
Ambiguity: none (the 3 W/K conductance does not affect the invariant)

### q2-d041
Final answer: $3/2$
Confidence: high
Method: Residue of (s+8)/((s+5)(s+7)) at s=-5 is 3/2. Check: the e^{-7t} coefficient is -1/2, and the sum 1 = y(0+) matches the high-frequency gain.
Ambiguity: none

### q2-d045
Final answer: $y=(1-e^{-10})e^{-5h}$
Confidence: high
Method: During the pulse, y=1-e^{-5t}, so y(2)=1-e^{-10}; after that the response is a free decay at rate 5.
Ambiguity: none

### q2-d049
Final answer: $x(0)=0$
Confidence: high
Method: dE/dt=0 means only that xdot=0 at that instant. For it to stay zero, xdot must be zero for all time, so xddot=0, and the equation of motion then forces 7x=0, giving x=0 (equilibrium).
Ambiguity: none (the initial velocity must also be zero; the question asks only for displacement)

### q2-d053
Final answer: True
Confidence: high
Method: Near p=-5+j, (p+7)(2j) delta = -K gives delta = K(2+4j)/20, so the real part rises. Departure angle = 180-90-26.57 = 63.43 deg.
Ambiguity: none

### q2-d058
Final answer: $p=5$
Confidence: high
Method: p^2/(225+p^2) <= 1/10 gives p^2 <= 25; equality is allowed, so p=5.
Ambiguity: none

### q2-d062
Final answer: True
Confidence: high
Method: The only unobservable mode is at -5, which is stable, so the pair is detectable.
Ambiguity: none

### q2-d066
Final answer: $3$
Confidence: high
Method: A parabolic reference 5t^2 (R=10/s^3) gives zero steady-state error only for type >= 3; type 2 leaves a finite constant error.
Ambiguity: none

### q2-d071
Final answer: $30$
Confidence: high
Method: An N-tap equal-weight moving average nulls exactly the frequencies 2*pi*k/N, k != 0 mod N. Period 5 (k=1 or 2) needs 5|N and period 6 needs 6|N, so N = lcm = 30.
Ambiguity: none

### q2-d075
Final answer: $10$
Confidence: high
Method: The nominal point is |15j| = 15 from -1. The worst perturbation points straight toward -1 (direction -j), so 15 - r >= 5, giving r <= 10 (closed).
Ambiguity: none

### q3-d018
Final answer: False
Confidence: high
Method: u = r + (x+5u)/5 = r + x/5 + u reduces to 0 = r + x/5 = 1 at t=0, a contradiction, so no finite solution exists (algebraic loop with loop gain 1).
Ambiguity: none

### q3-d023
Final answer: $-270$
Confidence: high
Method: The phase is -6*atan(omega/5); at omega=5 it is -6*45 = -270 deg (unwrapped).
Ambiguity: none (the wrapped value would be +90)

### q3-d027
Final answer: $20$
Confidence: high
Method: u = 2(5/2 - 5) + I = -5 + I = 15, so I = 20.
Ambiguity: none

### q3-d031
Final answer: $10$
Confidence: high
Method: On the way up the output trails the input by 5, ending at 10. On reversal the input goes to 9, which stays within 5 of the output 10, so the output holds at 10.
Ambiguity: none
