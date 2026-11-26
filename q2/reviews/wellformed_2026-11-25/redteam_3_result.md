### q2-d005
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (char. poly s^3+(5+p)s^2+5ps+K; Routh K<5p(5+p), minimized at p=5 -> 250; numeric check at p=5,6,7 confirms)
Labels: ok
Defects: none (tried: K<0 or K=0 excluded by stated form; worst case at endpoint p=5 is included in the closed interval, so U=250 is attained as the boundary, open endpoint as stated)
Severity: none

### q2-d010
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (x(3)=4.5h, v(3)=3h; x(6)=9h=15, v(6)=0 -> h=5/3)
Labels: ok
Defects: none (sign of h fixed by +h then -h toward x=15; "zero-order hold" plus "for one interval" makes the profile unambiguous)
Severity: none

### q2-d014
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (5s^2+(2+k)s+125; (2+k)^2=2500 -> k=48, double pole at -5; k=-52 excluded by nonnegativity)
Labels: ok
Defects: none
Severity: none

### q2-d018
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (PM = 180-130 = 50 deg)
Labels: ok
Defects: Two named quantities ("additional phase lag" question, then "Give the phase margin"). Both are 50 deg by definition here, and the final instruction names a single deliverable, so the answer is unique and (d) is met; still sloppy wording, since a reader may wonder whether two numbers are wanted. Suggest one sentence: "Give the phase margin, the additional phase lag at crossover that would bring the phase to -180 deg, in degrees."
Severity: minor (wording, still unique)

### q2-d022
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (Maxwell element: at 0+ dashpot has not moved so F=10; dF/dt=-(k/c)F -> 10e^{-2t})
Labels: ok
Defects: none (impulsive dashpot motion would need infinite force; standard reading gives F(0+)=k)
Severity: none

### q2-d026
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes
Labels: C1 fits better than C2 (one step: |G(jw)|^2 = (w^2+25)/(w^2+49)); minor
Defects: none
Severity: none

### q2-d030
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (U(s)=(5-s)/(s(s+5)), Y(s)=-1/(s(s+5)): input zero at s=5 cancels the unstable mode, y=-(1-e^{-5t})/5 bounded; a step excites e^{5t})
Labels: B3 (choose among options) fits better than B6, though B6 is defensible since the options are justifications; minor
Defects: none (A and B both clearly false; C is the only correct one)
Severity: none

### q2-d034
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (|L|=1 at w=5sqrt3; phase -atan(sqrt3)-wT=-pi -> T=2pi/(15sqrt3)=2sqrt3 pi/45; numeric check |L|=1, angle=-pi)
Labels: ok
Defects: none (single crossover frequency, |L(inf)|=0 so no neutral-type issue; T=0 closed loop pole at -15 stable)
Severity: none

### q3-d004
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (S-1 = -4(z-1/2)/(z^2+2): one zero inside, poles +-j sqrt2 outside -> winding +1; numeric unwrap gives 1.0; curve never passes through +1 since that needs z=1/2)
Labels: ok
Defects: none
Severity: none

### q3-d010
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (Jury: a0=4/5<1, 1-K/5+4/5>0 -> K<9; K=9 puts a pole at z=1; numeric K=0..8 stable, 9 not)
Labels: ok (note: trap content is light for a q3 item, only the strict-vs-integer endpoint; not a well-formedness issue)
Defects: none
Severity: none

### q3-d015
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (H(s)=s/(s+5)^2 -> (1-5t)e^{-5t}; sympy inverse Laplace agrees)
Labels: ok
Defects: none (y jumps to 1 at 0+, but only t>0 is asked)
Severity: none
