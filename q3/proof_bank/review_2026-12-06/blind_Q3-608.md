**Answer:** kinetic energy is nonincreasing at every instant exactly when **0 < k ≤ 1/h**. Energy decreases strictly from tick to tick (for v_n ≠ 0) on the wider range **0 < k < 2/h**.

## Setup

On the interval [t_n, t_n + h], let s = t − t_n ∈ [0, h]. The force is constant, u = −k v_n, and the mass is 1, so v̇ = −k v_n. Therefore

$$v(s) = v_n(1 - ks), \qquad E(s) = \tfrac12 v_n^2 (1 - ks)^2 .$$

At the next tick, v_{n+1} = (1 − kh) v_n.

## 1. Energy nonincreasing at every instant

Differentiate the energy:

$$\dot E(s) = v(s)\,\dot v(s) = -k v_n^2 (1 - ks).$$

If v_n = 0, then E stays at 0 and there is nothing to check. Otherwise, since k > 0, we have Ė(s) ≤ 0 for all s ∈ [0, h] if and only if 1 − ks ≥ 0 on [0, h]. That is equivalent to **kh ≤ 1**.

- **Sufficiency.** If kh ≤ 1, then 1 − ks ≥ 1 − kh ≥ 0, so Ė ≤ 0 throughout the interval. This holds on every interval and for every v_n, so energy is nonincreasing for all time.
- **Necessity.** If kh > 1, the velocity reaches zero at s* = 1/k < h. For s ∈ (1/k, h] we have 1 − ks < 0, so Ė > 0. The velocity reverses sign and the energy grows from 0 to E(h) = ½(kh − 1)² v_n² > 0. Energy therefore increases on a subinterval for every v_n ≠ 0.
- **Boundary k = 1/h.** Here Ė < 0 on [0, h) and Ė(h) = 0. The velocity reaches zero exactly at the next tick, so v_{n+1} = 0. This is the deadbeat case: energy decreases monotonically to zero and stays there. It is included in the admissible set.

## 2. Strict decrease between ticks

The tick energies satisfy

$$E_{n+1} = (1 - kh)^2 E_n .$$

So E_{n+1} < E_n for v_n ≠ 0 if and only if |1 − kh| < 1. That is −1 < 1 − kh < 1, which gives **0 < kh < 2**, i.e. 0 < k < 2/h.

The two boundaries behave as follows:

- **k = 2/h.** Then 1 − kh = −1, so v_{n+1} = −v_n and E_{n+1} = E_n. Strict decrease fails. The sampled velocity oscillates forever with constant amplitude ±|v_n|. Within each interval the energy falls to 0 at s = h/2 and climbs back to its original value.
- **k > 2/h.** Then |1 − kh| > 1, so E_n grows geometrically. The sampled system is unstable.
- **k → 0⁺.** The factor (1 − kh)² tends to 1. Decrease is still strict for every k > 0, so no positive lower boundary arises.

## Contrast

| Range | Tick energy E_n | Instantaneous energy E(t) |
|---|---|---|
| 0 < k < 1/h | strictly decreasing | strictly decreasing |
| k = 1/h | drops to 0 in one step (deadbeat) | nonincreasing |
| 1/h < k < 2/h | strictly decreasing | **not monotone**: overshoots through v = 0 at s = 1/k, then rises to ½(kh − 1)² v_n² |
| k = 2/h | constant (sign-flipping oscillation) | dips to 0 and returns to E_n each interval |
| k > 2/h | grows | grows |

The tick-to-tick test allows gains up to 2/h. On the band (1/h, 2/h) that test hides intersample energy growth caused by the velocity overshooting zero. Requiring energy to be nonincreasing at every instant halves the admissible range, to (0, 1/h].
