### q3-d061
a: pass  b: pass  c: pass  d: pass  e: pass
Reference correct: yes (t_s = 3.252932418 s)
Labels: ok
Defects: none. y(t) = 1 - e^{-2t} - (sqrt3/3) e^{-t} sin(2 sqrt3 t), y_inf = T(0) = 1. Last band crossing (40-digit root, after a full sign-change sweep of the error on (0,20]) at t = 3.2529324 s: e = +0.02, falling. That is the descending side of the overshoot peak 0.02313 at t = 3.1055. Later extrema: -0.01050 (t = 3.995), +0.00405, -0.00167, ... all well inside the band (the nearest is about 48% below 0.02), so the result does not hinge on a later excursion. Distance to the 3-s.f. rounding boundary 3.255 is 0.0021 s (about 0.07%). That is adequate for an exact computation, but a coarse fixed-step simulation (dt >= 0.01 s, taking the next grid point) could report 3.26. This is a note, not a defect.
Severity: none
