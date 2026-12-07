**(a) a = 5. (b) Final true output −1; final measured output 0.**

## Setup

The plant is $P(s)=\dfrac{1-s}{(s+1)^2}$. It is stable and has a right-half-plane zero at $s=1$.

Write $Q=\dfrac{C}{1+PC}=\dfrac{1}{1+s}$. Then:

- Complementary sensitivity: $T = PQ = \dfrac{1-s}{(s+1)^3}$.
- Sensitivity: $S = 1-PQ = \dfrac{(s+1)^3-(1-s)}{(s+1)^3} = \dfrac{s(s^2+3s+4)}{(s+1)^3}$.
- Controller: $C = \dfrac{Q}{1-PQ} = \dfrac{(s+1)^2}{s(s^2+3s+4)}$. It is strictly proper, real-rational and contains an integrator.

**Internal stability of the loop without the prefilter.** The four closed-loop maps are:

- $S$, which takes $r$ to $e$.
- $T$.
- $Q = CS$, which takes $r$ or $n$ to $u$.
- $PS = \dfrac{s(1-s)(s^2+3s+4)}{(s+1)^5}$, which takes $d$ to $y$.

All four have poles only at $s=-1$. Equivalently, $P$ and $Q$ are both stable, so the Youla parametrization for a stable plant guarantees internal stability.

## (a) Zero-area prefilter

With the prefilter, $y = TF\,r$ and $e = r - y = (1-TF)\,r$. For a unit step $r$:

$$E(s)=\frac{1-T(s)F(s)}{s}.$$

Since $T(0)=F(0)=1$, $1-TF$ has a zero at $s=0$. So $E(s)$ is stable, $e(t)$ decays exponentially and $\int_0^\infty e\,dt$ is finite. The area is

$$\int_0^\infty e\,dt = E(0) = -\frac{d}{ds}(TF)\Big|_{0} = -\big(T'(0)+F'(0)\big),$$

using $T(0)=F(0)=1$.

The derivatives follow from logarithmic differentiation:

- $T'(0) = \dfrac{d}{ds}\big[\ln(1-s)-3\ln(1+s)\big]_{0} = -1-3 = -4$.
- $F'(0) = \dfrac{d}{ds}\big[\ln(1+as)-\ln(1+s)\big]_{0} = a-1$.

So the area is $5-a$. This is affine in $a$ with nonzero slope, so the unique zero is

$$\boxed{a=5},\qquad F=\frac{1+5s}{1+s}=5-\frac{4}{s+1}.$$

As a check, without the prefilter ($a=1$) the area is $4$, which matches $S(s)/s\,\big|_{0} = 4/1 = 4$.

**The prefilter preserves internal stability.**

1. $F$ is causal (biproper), real-rational and stable, with its only pole at $-1$. A minimal first-order realization of $F$ has state matrix $-1$, so its internal state is stable.
2. $F$ sits outside the feedback loop and acts only on $r$. The loop equations and the closed-loop characteristic polynomial are therefore unchanged.
3. Consider every signal pair, including an extra disturbance injected at the output of $F$. Each map is either one of the original stable maps $\{S, T, CS, PS\}$, or such a map multiplied by $F$, or $F$ itself. Products of stable proper transfers are stable and proper.
4. There is no pole–zero cancellation between $F$ and the loop. The pole of $F$ at $-1$ is in the left half-plane anyway.

Hence the system with the prefilter is internally stable.

## (b) Unit sensor bias, zero command

Set $r=0$, $d=0$ and $n(t)=1(t)$. The measured output is $y_m = y+n$.

From $u=-C(y+n)$ and $y=Pu$:

$$y = -\frac{PC}{1+PC}\,n = -T\,n, \qquad y_m = y+n = (1-T)\,n = S\,n.$$

$T$ and $S$ are stable, so the final value theorem applies:

- **Final true output:** $y(\infty) = -T(0) = \boxed{-1}$.
- **Final measured output:** $y_m(\infty) = S(0) = \boxed{0}$.

The integral action drives the measured signal to zero. To do so, it pushes the true output to exactly cancel the bias, so the plant ends up offset by $-1$.
