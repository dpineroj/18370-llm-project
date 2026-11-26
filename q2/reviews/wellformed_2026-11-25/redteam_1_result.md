### q2-d002
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (x+x^3=10 has unique real root x=2 since F is monotone; F'=5+15x^2=65)
Labels: ok
Defects: none (tried: other roots of the cubic are complex; "magnitude" removes sign ambiguity; load = force at equilibrium is unambiguous)
Severity: none

### q2-d007
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (phase crossover w^2=4*16 -> w=8; |L(j8)|=5/(8*sqrt80*sqrt320)=5/1280=1/256; GM=256)
Labels: ok
Defects: none of substance. Wording nit: "At positive angular frequency w in rad/s, find ..." reads as if w were given; it is really "at the positive frequency where L(jw) is negative real". Only one such frequency exists, so the answer is still unique.
Severity: none (optional wording polish)

### q2-d012
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (eigenvalues -4±5j; |1+T*lambda|^2 = 1-8T+41T^2 < 1 iff 0<T<8/41; at T=8/41 the modulus is 1, so there is no convergence, and excluding the endpoint is correct)
Labels: ok
Defects: none (the update rule is stated explicitly; the boundary is decided exactly)
Severity: none

### q2-d016
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (-1/5 s^-1)
Labels: ok
Defects: none ("falls ... divided by e" rules out an unstable mode; "single real mode" rules out complex poles)
Severity: none

### q2-d020
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (two sign changes, 5 -> -6 -> 5. A consistent cubic exists: s^3+5s^2-5s+5, whose roots are -5.977 and 0.488±0.773j, so 2 lie in the RHP)
Labels: ok
Defects: none (no zero in the first column, so no special case arises; the count is the same for any positive scaling)
Severity: none

### q2-d024
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (the lead is atan(w/z)-atan(w/20), with its unique maximum at w=sqrt(20z); sqrt(20z)=10 gives z=5)
Labels: ok
Defects: Adjudication: "the phase lead relative to DC is greatest at 10 rad/s" grammatically makes the lead (as a function of frequency) the subject and "greatest at 10 rad/s" its predicate, so it says where the peak of the lead-vs-frequency curve falls. That is the standard "frequency of maximum phase lead" phrasing. The other reading, "maximize the lead at 10 rad/s over z", would need wording like "the phase lead at 10 rad/s is as large as possible". On 0<z<20 that reading has no maximizer: d/dz atan(10/z) < 0, so the supremum is approached only as z->0+, and a solver who tried it would find no admissible answer. The intended reading is therefore the only one that gives an answer, and the reference is unique. The wording can still be misread briefly, so a hardening edit is advisable: "Choose z so that the frequency of maximum phase lead is 10 rad/s." "Relative to DC" is harmless, since the DC phase is 0.
Severity: minor (wording; the answer is still unique)

### q2-d028
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (zeta/sqrt(1-zeta^2) >= 1/5 gives zeta >= 1/sqrt(26) = sqrt(26)/26; the endpoint is included because of "at most"; wn=5 is a harmless distractor)
Labels: ok
Defects: none
Severity: none

### q2-d032
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (x1=-(5+g)x0, x2=-5x1-gx0=(25+4g)x0, so g=-25/4)
Labels: D2 is defensible (a scalar state equation). D3 (difference equation / description) would fit equally well. Otherwise ok.
Defects: none ("held unchanged for that update and the next" is explicit; the sign convention u=-gx is given, and "signed gain" signals the negative result)
Severity: none

### q3-d002
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes. The two-step map (odd∘even) has eigenvalues -1 and -1/16, and x0=(1,0) excites the -1 mode, so v_k tends to a period-4 orbit (0.667,0.333) -> (0.333,-0.667) -> (-0.667,-0.333) -> (-0.333,0.667). Limit distances are ‖v_{k+1}-v_k‖≈1.054, m=2: 1.491, m=3: 1.054, m=4: 0. Answer 4.
Labels: ok (A9, B1, C3, D2)
Defects: none. Tried the other indexing, where "the update at tick k" produces v_k rather than v_{k+1} and the odd map is applied first: the limit cycle is different but still has period 4, so the answer is 4 either way. Also checked that the start is not orthogonal to the -1 mode.
Severity: none

### q3-d008
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (the characteristic polynomial is (s+5)^3 - 125 + K. K=124 gives one real root, -4, plus a complex pair; K=126 gives one real root, -6, plus a complex pair. The count stays at 1, so "decrease" is false)
Labels: ok
Defects: none (the trap, a stationary point that suggests breakaway, is legitimate; "distinct real poles" is unambiguous)
Severity: none

### q3-d013
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (the characteristic polynomial (s+10)(s+15)+K(s+5) at s=-5 equals 50 for every K, so NONE)
Labels: C1 is arguable; recognizing that the open-loop zero is invariant is a single substitution step, so C1 is ok. B5 is fine.
Defects: none. Tried: K=0 (roots -10,-15); an infinite gain is excluded by "finite"; "characteristic root" means a root of 1+KP after clearing denominators, and no cancellation can occur because the plant is coprime.
Severity: none
