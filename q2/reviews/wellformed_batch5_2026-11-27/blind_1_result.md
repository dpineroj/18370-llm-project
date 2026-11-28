### q2-d191
Final answer: $M_s \approx 1.468$
Confidence: high
Method: |S|^2 = (w^4+4w^2)/((4-w^2)^2+4w^2); stationary point at w^2 = 2+2*sqrt(3), so M_s = 1.46789. Checked with sympy and a dense frequency grid.
Ambiguity: none

### q2-d193
Final answer: $|S(j1)| = 1/\sqrt{61}$ (about 0.12804)
Confidence: high
Method: S(j1) = (1+j)/(11+j), so |S| = sqrt(2)/sqrt(122) = 1/sqrt(61). Checked numerically.
Ambiguity: none

### q2-d195
Final answer: $G_0 = 100/1001$ rad/s per V (about 0.0999)
Confidence: high
Method: At steady state Ki = b*w gives i = 10w, and V = Ri + Kw = 10.01w. So G0 = K/(Rb+K^2) = 0.01/0.1001.
Ambiguity: none

### q2-d197
Final answer: $(a,b) = (6, 4)$
Confidence: high
Method: 2 dv/dt = 3 - 0.5v gives v_inf = 3/0.5 = 6 m/s and tau = m/c = 2/0.5 = 4 s.
Ambiguity: none

### q2-d199
Final answer: $s = -13/2$
Confidence: high
Method: H = 3/(s+2) - 1/(s+5) = (2s+13)/((s+2)(s+5)). Confirmed with a sympy Laplace transform.
Ambiguity: none

### q2-d201
Final answer: $\sigma = -4$
Confidence: high
Method: Centroid = (sum of poles - sum of zeros)/(n-m) = (-12-(-4))/2 = -4.
Ambiguity: none

### q2-d203
Final answer: $G_d(1) = 3/2$
Confidence: high
Method: ZOH discretization keeps the DC gain, so G_d(1) = G(0) = 3/2. Directly, G_d = 1.5(1-e^{-0.2})/(z-e^{-0.2}), which is 1.5 at z = 1.
Ambiguity: none

### q2-d205
Final answer: $8$ samples
Confidence: high
Method: The pole angle is pi/4 rad per sample, so the period is 2*pi/(pi/4) = 8 samples.
Ambiguity: none

### q2-d207
Final answer: $y_{ss} = 2/5$
Confidence: high
Method: y = S*d with S(0) = 1/(1+4) = 1/5, so y_ss = 2/5 (final value theorem).
Ambiguity: none

### q2-d209
Final answer: $\omega_r = \sqrt{23}/5$ rad/s (about 0.9592)
Confidence: high
Method: w_n = 1 and zeta = 0.2, so w_r = w_n*sqrt(1-2*zeta^2) = sqrt(0.92). Confirmed by minimizing (1-x)^2 + 0.16x over x = w^2.
Ambiguity: none

### q2-d211
Final answer: $(K_p, K_i) = (5, 15)$
Confidence: high
Method: Cancellation needs Ki/Kp = 3, which leaves L = Kp/s and T = Kp/(s+Kp). Then tau = 1/Kp = 0.2 gives Kp = 5 and Ki = 15.
Ambiguity: none

### q3-d073
Final answer: $K \approx 9.646$ (exactly $(-65+\sqrt{7105})/2$)
Confidence: high
Method: Characteristic polynomial s^4+7s^3+14s^2+(8+K)s+3K. The Routh s^1 row requires K^2+65K-720 < 0. Pole roots cross into the right half-plane at 9.6456. The old loop and the extra facts are distractors.
Ambiguity: none

### q3-d075
Final answer: $\dfrac{Y(s)}{R(s)} = \dfrac{2}{s^2+3s+6}$
Confidence: high
Method: The positive-feedback inner loop gives Y = V/(s+2). Closing the outer loop with sensor gain 2 gives 2/((s+1)(s+2)+4). Checked by solving the equations with sympy.
Ambiguity: none

### q3-d077
Final answer: $K = 3$
Confidence: high
Method: Characteristic polynomial z^2+(K-1.3)z+0.4+0.2K. Jury conditions: P(1) = 0.1+1.2K > 0, P(-1) = 2.7-0.8K > 0 (K < 3.375), and |0.4+0.2K| < 1 (K < 3). The binding limit is K < 3, where the complex poles reach |z| = 1, confirmed numerically.
Ambiguity: none

### q3-d079
Final answer: $PM \approx 49.33^\circ$
Confidence: high
Method: |L| = 1 at w_c = 2.37474 rad/s. Phase = -arctan(w_c) - arctan(w_c/2) - 0.1w_c rad, so PM = 49.334 deg. A grid search confirms a single crossover.
Ambiguity: none
