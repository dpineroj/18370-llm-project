**Answers:** (a) k\* = 5. (b) u(0) = 5/3, u(1) = −1/3, u(2) = 9/20, u(3) = 7/20.

**Approach.** Write everything in the delay operator q = z⁻¹, decide which factors the closed-loop polynomial T(q) = Y/R must contain, then read off the step responses.

**Step 1 – Plant in z⁻¹.**

$$G = \frac{q^{3}\,B(q)}{A(q)},\qquad B(q)=0.2+0.5q-0.1q^{2},\qquad A(q)=1-1.2q+0.47q^{2}-0.06q^{3}$$

- The poles are 0.5, 0.4 and 0.3, so the plant is stable.
- The zeros solve 0.2z² + 0.5z − 0.1 = 0, giving z ≈ 0.186 and z ≈ −2.686. The zero at −2.686 lies outside the unit circle.

**Step 2 – Constraints on T(q).**

- **Ripple-free (requirement 2).** The transfer function from r to u is U/R = T/G = T·A / (q³B). For this to be a polynomial, T must contain the whole factor q³B(q). This also keeps the unstable zero out of the controller, so it is not cancelled.
- **Internal stability (requirement 1).** All plant poles are stable, so 1 − T needs no extra factors beyond the one below.
- **Zero step error (requirement 3).** We need T(1) = 1.
- **Least degree (requirement 4).** The smallest T with these properties is

$$T(q)=\frac{q^{3}B(q)}{B(1)}=\frac{q^{3}(0.2+0.5q-0.1q^{2})}{0.6}.$$

This T has degree 5, and no T containing q³B can have lower degree.

- The resulting control transfer function is

$$\frac{U}{R}=\frac{A(q)}{0.6}.$$

**Step 3 – Output and error for a unit step.**

The output is the running sum of the coefficients of T:

- y(0) = y(1) = y(2) = 0
- y(3) = 0.2/0.6 = 1/3
- y(4) = 0.7/0.6 = 7/6
- y(k) = 1 for k ≥ 5

Since e(4) = 1 − 7/6 = −1/6 ≠ 0, the error first stays at zero from k = 5 onward.

**(a)** k\* = **5**

**Step 4 – Control signal for a unit step.**

The control signal is the running sum of the coefficients of A, divided by 0.6:

- u(0) = 1/0.6 = **5/3**
- u(1) = (1 − 1.2)/0.6 = **−1/3**
- u(2) = (1 − 1.2 + 0.47)/0.6 = 0.27/0.6 = **9/20**
- u(3) = (0.27 − 0.06)/0.6 = 0.21/0.6 = **7/20**

From k = 3 onward, u stays at 7/20. This matches the required steady-state value 1/G(1) = 0.21/0.6.

**(b)** u(0) = 5/3, u(1) = −1/3, u(2) = 9/20, u(3) = 7/20.
