"""Stable plants with different zero structures, relative degrees and transient moments."""

import sympy as sp
from common import item, s, tex

PLANTS = [
    1 / (s + 1),
    1 / (s + 1) ** 2,
    1 / (s**2 + 2 * s + 4),
    (1 - s) / (s + 1) ** 2,
    (s + 1) / (s**2 + 2 * s + 5),
    (1 - s) ** 2 / (s + 2) ** 3,
    (s**2 + 4) / (s + 1) ** 3,
    (1 - s) * (s + 2) / ((s + 1) * (s**2 + 2 * s + 2)),
    (s**2 + 2 * s + 3) / ((s + 1) ** 2 * (s + 3)),
    (1 - s) * (s**2 + 1) / ((s + 2) ** 2 * (s**2 + 2 * s + 5)),
]


def generate():
    for raw in PLANTS:
        P = sp.factor(raw / raw.subs(s, 0))
        num, den = sp.fraction(P)
        Q = 1 / (1 + s)
        T = sp.factor(P * Q)
        S = sp.factor(1 - T)
        b = sp.diff(P, s).subs(s, 0)
        second = sp.diff(P, s, 2).subs(s, 0)
        slope = sp.diff(T, s).subs(s, 0)
        r = sp.degree(den, s) - sp.degree(num, s)
        lead = sp.LC(sp.Poly(num, s)) / sp.LC(sp.Poly(den, s))
        assert sp.gcd(num, den) == 1 and P.subs(s, 0) == 1 and sp.cancel(T + S) == 1
        C = sp.factor(Q / S)
        assert sp.cancel(C / (1 + P * C) - Q) == 0 and sp.cancel(P * C / (1 + P * C) - T) == 0
        setup = rf"The normalized continuous-time SISO plant is $P(s)={tex(P)}$. Use causal real-rational transfers, zero initial state and unity negative feedback $u=C(r-y-n)$, $y=P(u+d)$. Signals $r,n,d$ are the command, measurement noise and plant-input disturbance. Set unspecified external inputs to zero. Tracking error means $r-y$. Controller uniqueness is up to equality of transfer functions."

        def add(topic, labels, q, p, setup=setup):
            return item(setup, topic, labels + " D1", q, p)

        identity = r"Set $Q=C/(1+PC)$. Then $T=PQ$, $S=1-PQ$, and $C=Q/(1-PQ)$. "
        yield add(
            "Exact command-model matching",
            "A8 B5 C3",
            r"Design the unique proper controller yielding command map $y/r=P(s)/(1+s)$ with other inputs zero. Prove internal stability using all four standard internal maps, including the actuator response.",
            identity
            + rf"Matching forces $Q=1/(1+s)$ and $C={tex(C)}$. It is proper since $PQ$ tends to zero at infinity. The four maps are $S=1-PQ$, $T=PQ$, $CS=Q$ and $PS=P(1-PQ)$. Each is stable and proper because $P,Q$ are. The interconnection is well posed since $P$ is strictly proper. Solving the rational identity fixes the controller uniquely as a transfer function.",
        )
        yield add(
            "Signed area of tracking error",
            "A3 B1 C2",
            r"Choose the loop so $C/(1+PC)=1/(1+s)$. For a unit command step with other inputs zero, find the signed area $\int_0^\infty(r-y)\,dt$. Prove convergence and explain why sign changes in the error do not invalidate the result.",
            identity
            + rf"Here $PQ(0)=1$, so the transform $E(s)=(1-PQ)/s$ has a removable origin singularity; all other poles lie strictly left. The transient is integrable and its signed area is $E(0)=-(PQ)'(0)=1-P'(0)={tex(-slope)}$. Evaluation of the transform at zero integrates the signed signal regardless of zero crossings.",
        )
        yield add(
            "Achievable first command moment",
            "A8 B4 C2",
            r"Restrict $C/(1+PC)=1/(1+\tau s)$ to $\tau>0$. Determine exactly the possible values of $M=\int_0^\infty t\,g(t)dt$ for the command impulse response $g$. Prove every claimed value is attained by an internally stabilizing controller.",
            identity
            + rf"Stability gives $M=-T'(0)=\tau-P'(0)=\tau-({tex(b)})$ by differentiating the Laplace integral. Thus the exact open interval is $({tex(-b)},\infty)$. For each such $M$ choose $\tau=M+P'(0)>0$ and $C=Q/(1-PQ)$. All four internal maps are products or sums of the stable proper $P,Q$. The endpoint would require zero time constant outside the class.",
        )
        yield add(
            "Reference prefilter for moment matching",
            "A8 B5 C3",
            r"Fix $C/(1+PC)=1/(1+s)$. Apply a command prefilter $F=(1+a s)/(1+s)$ only to $r$. Find the unique real $a$ making the signed unit-step tracking-error area zero for the original command. Prove the prefilter preserves internal stability.",
            rf"The filtered command map is $H=FP/(1+s)$ with unit DC gain. The error transform $(1-H)/s$ is stable and its value at zero is $-H'(0)$. Logarithmic differentiation at zero gives $H'(0)=a+P'(0)-2$, hence $a={tex(2 - b)}$ uniquely. The proper prefilter has only the stable pole $-1$; cascading it on the exogenous command multiplies stable internal maps by another stable map.",
        )
        # Stable approximate inversion of the plant: roll-off controls properness only.
        bad = [v for v in sp.roots(num, s) if sp.re(v) >= 0]
        conclusion = (
            rf"Impossible for every $m$: numerator zero ${tex(bad[0])}$ becomes an uncancelled nonstable pole."
            if bad
            else rf"The zeros are all strictly stable (including the case of no zeros), so the minimum is $m={r}$."
        )
        yield add(
            "Stable inversion with roll-off",
            "A2 B3 C3",
            r"Can a stable proper feedforward block $F$ satisfy $PF=(1+s)^{-m}$ for some nonnegative integer $m$? Give the least such integer if it exists, or prove impossibility for all orders. Disable feedback in part (a).",
            rf"The rational identity forces $F=1/[P(s)(1+s)^m]$. At infinity properness requires $m\ge {r}$, the plant relative degree. At finite points the zeros of reduced $P$ become inverse poles; the target has no finite zeros to cancel any nonstable one. Factoring $P$ as in the question gives the classification. {conclusion}",
        )
        yield add(
            "Measurement-noise onset",
            "A6 B2 C2",
            r"For $C/(1+PC)=1/(1+s)$ derive the leading high-frequency term of the noise-to-output map and its asymptotic Bode magnitude slope in dB per decade. Explain the sign of the transfer directly from the summing convention.",
            rf"Solving with $r=d=0$ gives $y/n=-PC/(1+PC)=-P/(1+s)$. Since $P(s)\sim ({tex(lead)})s^{{-{r}}}$, the leading term at $s=j\omega$ is $-({tex(lead)})(j\omega)^{{-{r + 1}}}$. Taking $20\log_{{10}}$ of the magnitude gives slope ${-20 * (r + 1)}$ dB/decade. The minus sign comes from subtracting the sensor noise in the actuator law.",
        )
        yield add(
            "Input-disturbance ramp residual",
            "A3 B1 C3",
            r"Use $C/(1+PC)=1/(1+s)$. Apply a unit-slope ramp plant-input disturbance from rest, with zero command and noise. Determine the limiting output and justify application of the final-value theorem despite the double pole of the input.",
            rf"The disturbance map is $PS=P(1-P/(1+s))$, giving $Y=PS/s^2$. Since $P(0)=1$, $PS$ vanishes at zero. Thus $sY$ has only stable poles after cancellation and its origin value equals $(PS)'(0)=1-P'(0)={tex(1 - b)}$. The ramp alone has a double pole, but the closed-loop zero supplies precisely the cancellation required for this limit (or more if the derivative vanishes).",
        )
        yield add(
            "Low-frequency command curvature",
            "A6 B2 C2",
            r"With $C/(1+PC)=1/(1+s)$, derive the exact coefficient of $\omega^2$ in $|y(j\omega)/r(j\omega)|^2$ near zero, other inputs zero. Explain why the linear term vanishes and how both plant derivatives enter the coefficient.",
            rf"Write $T=1+a s+b_2 s^2/2+O(s^3)$. Here $a=P'(0)-1={tex(slope)}$ and $b_2=P''(0)-2P'(0)+2={tex(second - 2 * b + 2)}$. Multiplication at $s=\pm j\omega$ cancels all odd powers by real coefficients. The requested coefficient is $a^2-b_2={tex(slope**2 - second + 2 * b - 2)}$; dropping either the curvature or the squared slope would generally change it.",
        )
        yield add(
            "Stable inverse of the sensitivity",
            "A4 B3 C2",
            r"With $C/(1+PC)=1/(1+s)$, decide whether a stable causal rational equalizer can recover an arbitrary command from its tracking error exactly. Compute the multiplicity of any origin obstruction and prove your conclusion.",
            rf"The error transfer is $S={tex(S)}$. Its reduced numerator has an origin zero of order ${sp.Poly(sp.fraction(S)[0], s).terms()[-1][0][0]}$, while its reduced denominator is nonzero there. Recovery for all inputs forces the equalizer to be $1/S$. Its uncancelled origin pole prevents BIBO stability, so exact stable recovery is impossible.",
        )
        w = sp.Integer(2)
        pj = P.subs(s, sp.I * w)
        tn = sp.simplify(pj / (1 + sp.I * w))
        dist = sp.sqrt(sp.simplify((1 - tn) * sp.conjugate(1 - tn)))
        yield add(
            "Sensitivity under multiplicative gain error",
            "A6 B1 C3",
            r"Choose $C/(1+PC)=1/(1+s)$ nominally and hold that controller fixed. At $\omega=2$ find the magnitude of the relative first-order change of the command transfer per unit relative plant gain perturbation, using its continuous frequency limit if the nominal transfer vanishes. Derive the limit from the perturbed rational map.",
            rf"Scaling the plant by $1+\epsilon$ yields $T_\epsilon=(1+\epsilon)T/(1+\epsilon T)$. Dividing its derivative at zero by $T$ gives $1-T$ wherever $T\ne0$, extending continuously to any zero. At $s=2j$, $T={tex(tn)}$, giving $|1-T|={tex(dist)}$. The perturbation is applied with fixed controller; redesign under the perturbation would give a different derivative.",
        )
