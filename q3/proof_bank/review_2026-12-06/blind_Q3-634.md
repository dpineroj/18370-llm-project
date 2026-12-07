# Stability range of the mixing parameter η for the delayed-feedback plant

**Result:** the loop is asymptotically stable exactly when aη < 1. At the boundary aη = 1, every nonzero trajectory is bounded and periodic with minimal period 6, and no trajectory is unbounded.

## Closed-loop recursion

Substitute u_k into the plant:

$$x_{k+1} = a x_k - a(1-\eta)x_k - a\eta\,x_{k-1} = a\eta\,(x_k - x_{k-1}).$$

Let c = aη ≥ 0. The characteristic polynomial is

$$p(z) = z^2 - c\,z + c.$$

## Stability range

For a monic quadratic z² + b₁z + b₀, the Schur (Jury) conditions are |b₀| < 1 and |b₁| < 1 + b₀. Here b₀ = c and b₁ = −c.

- The first condition gives c < 1.
- The second condition, c < 1 + c, always holds.

So the loop is asymptotically stable if and only if

$$a\eta < 1 \iff 0 \le \eta < \tfrac{1}{a} \quad (\text{intersected with } [0,1]).$$

This depends on the size of a:

- **0 < a < 1:** every η ∈ [0, 1] is stable, and no boundary is reached.
- **a = 1:** η ∈ [0, 1) is stable, and the boundary is the endpoint η = 1.
- **a > 1:** η ∈ [0, 1/a) is stable.
  - For η > 1/a the product of the roots is c > 1, so at least one root lies outside the unit circle and the loop is unstable.
  - For 1 < c < 4 the roots are complex with modulus √c, giving a growing oscillation.
  - For c ≥ 4 the roots are real and the growth is monotone or alternating.
- **η = 0:** the recursion is x_{k+1} = 0, a deadbeat response that settles in one step.

## First boundary: η = 1/a (requires a ≥ 1)

At this boundary the recursion becomes

$$x_{k+1} = x_k - x_{k-1}, \qquad z^2 - z + 1 = 0 \;\Rightarrow\; z = e^{\pm i\pi/3}.$$

The two roots are distinct and lie on the unit circle. The general solution is x_k = A cos(πk/3) + B sin(πk/3).

**Classification:** all trajectories are bounded. Every nonzero trajectory is periodic with minimal period exactly 6. The system is Lyapunov (marginally) stable but not asymptotically stable. No unbounded trajectory exists, because the roots are simple, so there is no secular term of the form k·z^k.

**Justification for an arbitrary initial history (x₋₁, x₀):**

1. **Explicit orbit.** Writing p = x₋₁ and q = x₀, the sequence from x₋₁ onward is
   p, q, q−p, −p, −q, p−q, p, q, …
   It repeats after 6 steps for every initial history.

2. **Minimal period is 6.** The period must divide 6, so only periods 1, 2 and 3 need ruling out.
   - Period 1 or 2 would require x₁ = x₋₁, so q − p = p, which means q = 2p. It would also require x₂ = x₀, so −p = q. Together these force p = q = 0.
   - Period 3 would require x₂ = x₋₁, so −p = p, which means p = 0. It would also require x₃ = x₀, so −q = q, which means q = 0.

   So any nonzero history has minimal period exactly 6.

3. **Conserved quantity.** Define

   $$V_k = x_k^2 - x_k x_{k-1} + x_{k-1}^2.$$

   Substituting x_{k+1} = x_k − x_{k-1} shows directly that V_{k+1} = V_k. V is a positive-definite quadratic form, since its discriminant is 1 − 4 < 0. Its smallest eigenvalue is ½, so V ≥ ½(x_k² + x_{k-1}²). Therefore

   $$|x_k| \le \sqrt{2V_0} \quad \text{for all } k.$$

   This bounds every trajectory by its initial energy. It also shows that no nonzero trajectory can approach zero, because V stays fixed at V₀ > 0. This is precisely the loss of asymptotic stability at the boundary.
