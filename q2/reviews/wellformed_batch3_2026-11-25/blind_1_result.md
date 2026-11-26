### q2-d036
Final answer: $5$
Confidence: high
Method: J_eq = J_m + J_L/N^2 = 2 + 75/25 = 5 (from (1/2)J_L(w_m/5)^2).
Ambiguity: none

### q2-d040
Final answer: false
Confidence: high
Method: 7 poles > 5 zeros means strictly proper, so G(inf)=0 and D=0 in any realization.
Ambiguity: none

### q2-d044
Final answer: $t_p=\pi/5$
Confidence: high
Method: t_p = pi/omega_d for a standard zero-free underdamped second-order step response.
Ambiguity: none

### q2-d048
Final answer: $U=1$
Confidence: high
Method: The new energy is g^2 y^2 + x^2/25. It is less than x^2+y^2 for every nonzero state iff g^2<1. At g=1, the state (0,y) keeps equal energy, so the decrease is not strict and 1 is excluded.
Ambiguity: none

### q2-d052
Final answer: $-8$
Confidence: high
Method: sigma = (sum poles - sum zeros)/(n-m) = (-21-(-5))/2 = -8.
Ambiguity: none

### q2-d057
Final answer: $y(t)=15\cos(2t)+6\sin(2t)$
Confidence: high
Method: y = Re(3 G(j2) e^{j2t}) with G(j2)=5-2j, which gives 15cos + 6sin. Checked numerically.
Ambiguity: The convention "Im part -2 with cosine reference" is the standard one, so there is none in practice. If the quadrature sign were taken the other way the answer would be 15cos(2t)-6sin(2t), but the stated convention fixes the answer above.

### q2-d061
Final answer: $u[0]=5$
Confidence: high
Method: Constraints 2u0+u1=10 and u0+u1+u2=0. The minimum-norm solution u = M^T(MM^T)^{-1}b = (5,0,-5), cross-checked with pinv.
Ambiguity: none

### q2-d065
Final answer: false
Confidence: high
Method: The derivative acts only on the measurement, which is continuous with a bounded derivative, so the reference step never reaches the differentiator.
Ambiguity: none

### q2-d069
Final answer: $\dfrac{1-e^{-5T}}{5}$
Confidence: high
Method: ZOH exact discretization gives Gamma = integral from 0 to T of e^{-5s} ds.
Ambiguity: none

### q2-d074
Final answer: $k=\dfrac{5\pi}{2}$
Confidence: high
Method: N(A) peaks at A=d*sqrt(2) with value 2/(pi d) = 2/(5pi). A solution needs k >= 1/N_max, and tangency counts. Confirmed with a numeric sweep.
Ambiguity: none

### q3-d017
Final answer: $5e^{t}$
Confidence: high
Method: The partial of (u x) with respect to u is x_0(t), and the nominal x_0 = 5e^t for t>0.
Ambiguity: none

### q3-d022
Final answer: $\{-2,-1,0,1,2,3,4\}$
Confidence: high
Method: x(t) = m/(1-mt) escapes at t=1/m for m>0. Finite on [0,1/5] needs 1/m > 1/5, so m=5 is excluded because it escapes exactly at the endpoint.
Ambiguity: none

### q3-d026
Final answer: $5$
Confidence: high
Method: y0 = p0 + 10 = 11 gives p0=1. p1 = 1+v0+5 and y1 = p1 = 11 give v0=5.
Ambiguity: none

### q3-d030
Final answer: false
Confidence: high
Method: Under u=1 from rest, x(t) = (1-cos5t)/25. It is zero at both sample instants but positive inside the interval (peak 2/25 at t=pi/5).
Ambiguity: none
