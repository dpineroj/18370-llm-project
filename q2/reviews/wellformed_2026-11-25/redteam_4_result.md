### q2-d006
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes
Labels: ok
Defects: none. Tried: breakaway condition D'N - DN' = s^2+22s+117 = 0 gives s = -9 or -13; only -9 lies on the real-axis segment [-10,-7]; K at -9 is +1 > 0, so it is reached with positive gain. -13 is the break-in point (on the segment left of -11), not "between the two open-loop poles", so no ambiguity.
Severity: none

### q2-d011
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes
Labels: ok
Defects: none. Biproper + pole -8 + zero 2 + HF gain 1 fixes G=(s-2)/(s+8); inverse (s+8)/(s-2) has pole at +2, not BIBO stable -> false. "Minimal" excludes cancellations; the yes/no question with "answer true or false" is slightly awkward but unambiguous.
Severity: none

### q2-d015
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes
Labels: ok
Defects: none. T=6/(s+10), y=0.6(1-e^{-10t}), |y-y_inf|=0.6e^{-10t} <= 0.012 iff t >= ln(50)/10 (~0.391 s). Monotone response, so the "for all t>=t_s" definition gives exactly this value; error definition relative to |y_inf| is stated.
Severity: none

### q2-d019
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes
Labels: ok
Defects: none. x is continuous under a finite step (no impulse), x(0+)=0, y(0+)=0-6*2=-12.
Severity: none

### q2-d023
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes
Labels: ok
Defects: none. Closed loop s^2+10s+25 (double pole -5) is stable, type 1, Kv=2.5, e_ss=1/Kv=2/5. Sign of e=r-y stated.
Severity: none

### q2-d027
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes
Labels: minor: B4 is a stretch; it asks for one exceptional value (B1 compute value, or B3), though the "for which g" phrasing makes B4 defensible.
Defects: none. det[B, AB] = det[[1, g-5],[g, -g]] = -g(g-4); zero at g=0 (excluded by "positive") and g=4. At g=4 the reachable subspace is span{(1,4)}, dimension 1. Unique.
Severity: none

### q2-d031
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes
Labels: ok
Defects: none. Equilibria solve q=f(x)=5x/(1+x)^2; f(0)=0, f increases to max f(1)=5/4, then decreases to 0. Two distinct positive roots exactly for 0<q<5/4; at q=5/4 one double root (endpoint excluded, consistent). U=5/4.
Severity: none

### q2-d035
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes
Labels: ok
Defects: none. A=[[-5,15],[0,-5]], eigenvalues -5,-5 (so C is false, A's inference invalid). dE/dt at (1,1) = 2(1)(10)+2(1)(-5)=10>0 so energy grows initially while all trajectories decay: B. Minor stylistic point: option B is a statement of fact rather than a "reasoning", but it is clearly the only valid option.
Severity: none

### q3-d005
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes
Labels: ok
Defects: none. Characteristic polynomial factors exactly as (s+2)^2 (s-1) (s^2+1)^2 (checked by expansion and numeric roots). Bounded modes: e^{-2t}, t e^{-2t}, cos t, sin t; t cos t, t sin t (repeated imaginary roots) and e^{t} are unbounded. Bounded solution subspace has dimension 4, and initial-data map is an isomorphism, so the data subspace also has dimension 4. Trap (double imaginary root) is legitimate and the "bounded oscillations count" clause removes ambiguity.
Severity: none

### q3-d011
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes
Labels: ok
Defects: none. Error e=x-xhat: corrected error e(1-g/5), next prior error 6(1-g/5)e; zero for every e iff g=5. Correction-before-prediction and innovation scaling are spelled out, so no alternative reading (e.g. the predictor-form gain 6g=30) applies. Discrete-time observer is slightly beyond A&M 1st ed. (mostly continuous), but deadbeat observer concept is in course scope.
Severity: none

### q3-d016
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes
Labels: ok
Defects: minor wording only. Output at tick 0 is cos(w d): cos(2 pi d/3) = -1/2 iff d not divisible by 3; cos(pi d/2)=0 iff d odd. So d = 1 or 5 mod 6, i.e. {1,5,7,11} mod 12, all of which occur in 0..59. Alternative reading checked: if "apply ... at tick zero" were read as the cosine being switched on at tick zero (causal start), the output at tick zero would be 0 for every d>=1 and 1 for d=0, so the -1/2 datum would be impossible; "steady runs" rules this out, but "apply ... at tick zero" is mildly misleading and could say "a cosine applied for all time, with phase zero at tick zero". Discrete-time setting is marginal for A&M 1st ed. but frequency response of a delay is in scope.
Severity: minor (wording, still unique)
