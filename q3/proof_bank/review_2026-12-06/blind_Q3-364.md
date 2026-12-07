# Monotone step response of $G(s)=\dfrac{s+z}{(s+a)(s+b)}$, $0<a<b$

**Answer: the resting unit-step response is monotone nondecreasing exactly when $z \ge a$.**

## 1. Reduce monotonicity to the sign of the impulse response

For a causal zero-state system, $y_{\text{step}}(t)=\int_0^t g(\tau)\,d\tau$, so $\dot y(t)=g(t)$. The step response is therefore monotone nondecreasing if and only if $g(t)\ge 0$ for all $t\ge 0$.

## 2. Impulse response from partial fractions

The residues of $G$ are:

$$
G(s)=\frac{A}{s+a}+\frac{B}{s+b},\qquad
A=\frac{z-a}{b-a},\qquad B=\frac{b-z}{b-a}.
$$

This gives

$$
g(t)=\frac{(z-a)e^{-at}+(b-z)e^{-bt}}{b-a},\qquad t\ge 0.
$$

As a check, $A+B=1=g(0^+)$, which matches relative degree 1 with unit leading coefficient.

Multiply by the positive factor $(b-a)e^{bt}$ to get a function with the same sign as $g$:

$$
h(t)=(z-a)\,e^{(b-a)t}+(b-z).
$$

Since $b-a>0$, the factor $e^{(b-a)t}$ starts at 1 and grows without bound.

## 3. The exact condition

**Necessity.** Suppose $z<a$. Then $h(t)\to-\infty$ as $t\to\infty$, so $g$ eventually becomes negative. Because $g(0^+)=1>0$, the step response first rises and later falls, so it is not monotone. This covers every case with $z<a$:
- $z<0$ (nonminimum phase): initial rise, then undershoot toward a negative final value $z/(ab)$.
- $z=0$: the response rises, then decays back to 0.
- $0<z<a$: the response overshoots the final value $z/(ab)$ and comes back down.

**Sufficiency.** Suppose $z\ge a$. Since $e^{(b-a)t}\ge 1$,

$$
h(t)\ \ge\ (z-a)+(b-z)=b-a>0 .
$$

So $g(t)>0$ for all $t\ge0$, and the step response is in fact strictly increasing.

The boundary cases are pole-zero cancellations. At $z=a$, $G=1/(s+b)$; at $z=b$, $G=1/(s+a)$. Both are clearly monotone.

## 4. Nonnegative residues: sufficient but not necessary

**Sufficient.** If $A\ge0$ and $B\ge0$, then $g$ is a nonnegative combination of positive exponentials, so $g\ge0$. This corresponds to $a\le z\le b$, where the zero lies between the poles.

**Not necessary.** For $z>b$, the fast residue $B=(b-z)/(b-a)$ is negative, yet $g>0$ for all $t$. The reasons are:
- the positive term rides on the slow mode $e^{-at}$;
- the negative term rides on the fast mode $e^{-bt}$;
- at $t=0$ the positive term already wins, since $A+B=1>0$;
- the ratio $|B|e^{-bt}/(Ae^{-at})=|B|/A\cdot e^{-(b-a)t}$ only decreases after that, so the negative term can never catch up.

Example: $a=1$, $b=2$, $z=5$:

$$
g(t)=4e^{-t}-3e^{-2t}=e^{-t}\,(4-3e^{-t})\ \ge\ e^{-t}>0 .
$$

The step response is strictly increasing even though one residue is negative.

The sign condition that matters is on the **dominant (slowest) mode's residue**, $A\ge0$, which is the same as $z\ge a$. The fast residue may have either sign, because $g(0^+)=A+B=1>0$ guarantees that the fast mode can never pull $g$ below zero.
