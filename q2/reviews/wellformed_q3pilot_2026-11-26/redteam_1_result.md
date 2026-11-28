### q3-d049
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (wc = 1.2270638838 rad/s, PM = 25.389823263 deg -> 25.39; single crossing confirmed on log grid 1e-3..1e3)
Labels: ok
Defects: none (25.3898 is far from the 25.385/25.395 rounding boundaries; |L| strictly decreasing so the crossover is unique)
Severity: none

### q3-d051
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (y(t) = 1 + e^{-t}(cos3t - 3 sin3t - 10)/9, y_inf = 1; last exit from the 2% band at t_s = 3.662065961 s -> 3.66; max |y-1| afterwards is 0.019999 < 0.02)
Labels: ok
Defects: none. A near-boundary check: the error after t_s peaks at 0.019999, just under the band, so a later re-exit does not happen (checked at high precision). The value 3.6621 is not near a 3-s.f. rounding boundary.
Severity: none

### q3-d053
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (char. poly s^3+5s^2+(K-6)s+2K; Routh 5(K-6)>2K -> K>10; at K=10, (s+5)(s^2+4) -> omega=2; Kv = 2K/(-6) = -20/3 at K=20, so e_ss = 1/Kv = -3/20; the closed loop is stable at K=20)
Labels: ok
Defects: none
Severity: none

### q3-d055
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (s^3+(2+p)s^2+(2p+K)s+K = (s^2+4s+8)(s+r) gives r=2/3, K=16/3, p=8/3, s3=-2/3; linear system, unique solution)
Labels: ok
Defects: none
Severity: none

### q3-d057
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (p = (s-1)(s+2)(s^2+4)(s^2-s+3); roots 1, 0.5±1.6583j | ±2j | -2 -> (3,2,1))
Labels: ok
Defects: none
Severity: none

### q3-d059
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (Y(1+2G2+G1G2) = G2(G1+1/2)R gives 3(s+4)/(2(s^2+9s+17)); denominator at s=-4 is -3, so the fraction is reduced)
Labels: ok
Defects: none
Severity: none
