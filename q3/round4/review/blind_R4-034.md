# Describing-Function Analysis of a Relay Loop with Positive Feedback

The loop has one predicted oscillation: $\omega_0=\sqrt2-1\approx0.414$ rad/s with amplitude $a_0=\dfrac{8(\sqrt2+1)}{\pi}\approx 6.15$. By the stated definition, it is a stable limit cycle.

## Harmonic balance for this loop

With $u = N(a)\,y$ and $y = G\,u$, a nontrivial sinusoid requires

$$1 - N(a)\,G(j\omega) = 0 \quad\Longrightarrow\quad G(j\omega) = \frac{1}{N(a)} = \frac{\pi a}{4d} > 0.$$

So $G(j\omega)$ must be **real and positive**. A point where $G(j\omega)$ is negative real would be the condition for negative feedback, so it does not apply here.

**Phase condition.**

$$\angle G(j\omega) = 90^\circ - 4\arctan\omega.$$

- This must equal $0^\circ$ (mod $360^\circ$).
- Setting $4\arctan\omega = 90^\circ$ gives $\arctan\omega = \pi/8$.
- The next candidate, $4\arctan\omega = 450^\circ$, is impossible because $4\arctan\omega < 360^\circ$.
- So there is exactly one frequency:

$$\omega_0 = \tan\frac{\pi}{8} = \sqrt2 - 1 \ \text{rad/s} \approx 0.414\ \text{rad/s}.$$

**Magnitude condition.**

$$|G(j\omega_0)| = \frac{8\omega_0}{(1+\omega_0^2)^2} = 8\sin\tfrac{\pi}{8}\cos^3\tfrac{\pi}{8} = 2\sqrt2\cos^2\tfrac{\pi}{8} = \sqrt2+1.$$

Setting $\dfrac{4d}{\pi a_0} = \dfrac{1}{\sqrt2+1} = \sqrt2-1$ with $d=2$ gives

$$a_0 = \frac{8}{\pi(\sqrt2-1)} = \frac{8(\sqrt2+1)}{\pi} \approx 6.15.$$

## (a) Predicted oscillation

There is a single predicted oscillation:

$$\boxed{\omega_0 = \sqrt2-1\ \text{rad/s},\qquad a_0 = \frac{8(\sqrt2+1)}{\pi}}$$

## (b) Stability

Replace the relay with a constant gain $K = N(a) > 0$ in positive feedback. The closed-loop characteristic polynomial is

$$(s+1)^4 - 8Ks = s^4 + 4s^3 + 6s^2 + (4-8K)s + 1.$$

**Routh–Hurwitz conditions:**

- $4 - 8K > 0$, which means $K < \tfrac12$.
- First-column entry $b_1 = \dfrac{24-(4-8K)}{4} = 5 + 2K > 0$, which always holds.
- Next entry requires $b_1(4-8K) > 4$, that is, $f(K) = (5+2K)(4-8K) > 4$.

**Checking $f(K)$:**

- At $K_0 = \sqrt2-1$: $(5+2K_0)(4-8K_0) = (3+2\sqrt2)(12-8\sqrt2) = 4$. This is exactly the boundary, which is consistent with the harmonic-balance result.
- $f'(K) = -32 - 32K < 0$ for $K > 0$, so $f$ is decreasing.
- Therefore the loop is asymptotically stable for $0 < K < K_0$ and unstable for $K > K_0$.

**Translating to amplitude:** $N(a) = \dfrac{8}{\pi a}$ decreases as $a$ increases.

- For $a$ slightly larger than $a_0$: $K < K_0$, so the closed loop is **asymptotically stable**. The oscillation decays back toward $a_0$.
- For $a$ slightly smaller than $a_0$: $K > K_0$, so the closed loop is **unstable**. The oscillation grows toward $a_0$.

**Conclusion:** The predicted oscillation at $\omega_0 = \sqrt2-1$ rad/s, $a_0 = 8(\sqrt2+1)/\pi$, is a **stable limit cycle**.
