**Answer:** the loop is γ-robust exactly for

$$\gamma\in\Big(0,\ \tfrac{1}{\sqrt6}\Big] = \Big(0,\ \tfrac{\sqrt6}{6}\Big].$$

The left endpoint 0 is excluded because γ > 0 is required. The right endpoint 1/√6 ≈ 0.408 is **included**.

The approach is to reduce the perturbed loop to a feedback loop between Δ and a fixed stable transfer function M. Small gain then gives sufficiency, and an explicit all-pass Δ gives necessity.

## Setup

The nominal sensitivity is S = 1/(1+CP). The transfer function seen by the additive uncertainty is

$$M(s)=C S=\frac{2}{1+\frac{2}{(s+1)^2}}=\frac{2(s+1)^2}{s^2+2s+3}.$$

The poles of M are the roots of s² + 2s + 3, which are −1 ± j√2. So the nominal loop is internally stable, and M is stable and proper.

With the perturbation,

$$1+CP_\Delta = (1+CP)\,(1+M\Delta).$$

So the perturbed loop is the feedback interconnection of the stable systems M and Δ.

**Peak of |M|.** At s = jω, the numerator has |(1+jω)²| = 1+ω². The denominator has |3−ω²+2jω|² = ω⁴ − 2ω² + 9. With x = ω²,

$$|M(j\omega)|^2 = \frac{4(1+x)^2}{x^2-2x+9}.$$

Setting the derivative to zero gives 2(x² − 2x + 9) − (1+x)(2x − 2) = 0. This simplifies to 20 − 4x = 0, so x = 5.

At x = 5, |M|² = 4·36/24 = 6. For comparison, |M| = 2/3 at ω = 0 and |M| → 2 as ω → ∞. Therefore

$$\|M\|_\infty=\sqrt6, \text{ attained at } \omega_0=\sqrt5,\qquad M(j\sqrt5)=\frac{7+j\sqrt5}{3}.$$

## Sufficiency: every γ ≤ 1/√6 works

Let ‖Δ‖∞ < γ ≤ 1/√6. For every ω, including ω = ∞,

$$|M(j\omega)\Delta(j\omega)| \le \sqrt6\,\|\Delta\|_\infty < \sqrt6\,\gamma \le 1.$$

The inequality is strict because ‖Δ‖∞ < γ is strict. This is why γ = 1/√6 itself is admissible.

Two consequences follow:
- **Well-posedness:** 1 + 2Δ(∞) ≠ 0.
- **No closed-loop poles in the closed right half-plane:** Consider the scaled perturbation τΔ for τ ∈ [0, 1]. Then 1 + τMΔ never vanishes on the extended imaginary axis. Hence the Nyquist plot of MΔ cannot encircle or touch −1. Since M and Δ are stable, the small-gain theorem applies.

Therefore the loop is internally asymptotically stable for every admissible Δ.

## Necessity: every γ > 1/√6 fails

Choose Δ so that 1 + M(j√5)Δ(j√5) = 0. This requires

$$\Delta(j\sqrt5) = -\frac{1}{M(j\sqrt5)} = \frac{-7+j\sqrt5}{18},\qquad |\Delta(j\sqrt5)| = \frac{1}{\sqrt6}.$$

A real-rational, stable, all-pass perturbation with this value is

$$\Delta(s) = -\frac{1}{\sqrt6}\cdot\frac{a-s}{a+s},\qquad a = 7+3\sqrt6>0.$$

To check the phase: the all-pass factor (a − jω)/(a + jω) has phase −2·arctan(√5/a) at ω = √5. With a = 7 + 3√6 = 7 + √54, half-angle identities give exactly the phase −arctan(√5/7) that is required.

This Δ has the following properties:
- It is proper and stable.
- Its norm is ‖Δ‖∞ = 1/√6 < γ, so it is admissible.
- The loop is well-posed, since 1 + 2Δ(∞) = 1 + 2/√6 ≠ 0.

Now 1 + CP_Δ vanishes at s = ±j√5. P_Δ = P + Δ has all its poles in the open left half-plane, so nothing can cancel these zeros. Hence S_Δ = 1/(1+CP_Δ) has poles at ±j√5. These imaginary-axis poles count as unstable, so the loop is not γ-robust for any γ > 1/√6.

## Conclusion

The robustness margin is 1/‖CS‖∞ = 1/√6, and it is attained. The set of all valid γ is

$$\boxed{\left(0,\ \tfrac{1}{\sqrt6}\right]}$$

It is open at 0 and closed at 1/√6.
