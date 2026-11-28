### q3-d061
Final answer: $t_s \approx 3.25\ \text{s}$ (exact crossing 3.252932 s)
Confidence: high
Method: Exact inverse Laplace y(t)=1-e^{-2t}-(1/sqrt3)e^{-t}sin(2sqrt3 t); last crossing of |y-1|=0.02 by dense grid plus brentq/mpmath nsolve (3.2529324182); cross-checked by scipy step simulation (crossing in [3.25290, 3.25295]).
Ambiguity: none. y_inf=1. Last band-exit peak is +0.02313 at t=3.105 s (before t_s); after t_s the largest excursion is the next peak |y-1|=0.01050 at t=3.995 s (margin ~0.0095 below 0.02). Value is far from a 3-s.f. rounding boundary.
