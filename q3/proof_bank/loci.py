"""Polynomial pencils with distinct pole/zero configurations, including confluent roots."""

import sympy as sp
from common import item, s, tex

PLANTS = [
    (s * (s + 2), s + 1),
    (s * (s + 1) ** 2, s - 1),
    (s**2 * (s + 3), s + 2),
    (s * (s**2 + 2 * s + 5), s - 2),
    (s * (s - 1) * (s + 3), (s + 1) ** 2),
    (s**2 * (s**2 + 4), s + 1),
    (s * (s + 2) ** 3, (s - 1) * (s + 1)),
    (s * (s + 1) * (s**2 + 4 * s + 8), (s - 2) ** 2),
    (s**3 * (s - 2) * (s + 1), (s + 3) * (s**2 + 1)),
    (s * (s**2 + 1) * (s**2 + 4), (s + 1) * (s - 1)),
]


def generate():
    for D, N in PLANTS:
        D, N = sp.expand(D), sp.expand(N)
        d, n = sp.degree(D, s), sp.degree(N, s)
        roots = sp.roots(D, s)
        zeros = sp.roots(N, s)
        setup = rf"A continuous-time plant $P(s)=N(s)/D(s)$ has $N(s)={tex(sp.factor(N))}$ and $D(s)={tex(sp.factor(D))}$. Unity negative feedback with scalar real gain $K$ gives the characteristic polynomial $D+KN$, counting all roots with multiplicity."

        def add(topic, labels, q, p, setup=setup):
            return item(setup, topic, labels + " D1", q, p)

        assert sp.gcd(D, N) == 1 and d > n
        poles_at_zero = roots[0]
        b0 = sp.expand(D).coeff(s, poles_at_zero)
        ratio = -N.subs(s, 0) / b0
        yield add(
            "Branches departing an integrator",
            "A5 B2 C3",
            "As positive gain tends to zero, determine the full set of leading coefficients and the common exponent of the characteristic roots issuing from the origin. Justify that every coefficient corresponds to a branch.",
            rf"Write $m={poles_at_zero}$. The first nonzero term of $D$ is ${tex(b0)}s^m$, while $N(0)={tex(N.subs(s, 0))}$. Set $s=K^{{1/m}}u$ and divide by $K$. The limiting equation is $u^m={tex(ratio)}$. Every root is simple and persists by the implicit function theorem in $K^{{1/m}}$. Thus each such $u$ is a leading coefficient with exponent $1/{poles_at_zero}$, and continuity of polynomial roots accounts for the whole origin cluster.",
        )
        real_pts = sorted({v for v in list(roots) + list(zeros) if v.is_real})
        points = [-sp.oo] + real_pts + [sp.oo]
        good = []
        for a, b in zip(points[:-1], points[1:], strict=True):
            test = b - 1 if a == -sp.oo else a + 1 if b == sp.oo else (a + b) / 2
            if (-D / N).subs(s, test) > 0:
                good.append(rf"({tex(a)},{tex(b)})")
        intervals = r"\cup".join(good) or r"\varnothing"
        yield add(
            "Positive-gain real-axis locus",
            "A5 B4 C2",
            "Find every real location that is a closed-loop root for some finite strictly positive gain. Give the union of intervals, account for repeated factors, and justify all excluded endpoints.",
            rf"At any point with $N\ne0$ the unique gain is $-D/N={tex(sp.factor(-D / N))}$. Its sign is constant between real roots and poles and changes across odd multiplicities only. Testing each interval gives ${intervals}$. A zero of $D$ requires zero gain and a zero of $N$ cannot solve the pencil because the polynomials are coprime.",
        )
        ell = d - n
        leadD = D.coeff(s, d - 1)
        leadN = N.coeff(s, n - 1)
        centroid = (leadN - leadD) / ell
        yield add(
            "Unbounded root-locus branches",
            "A5 B2 C3",
            r"Derive the common constant displacement and all leading directions in the large-gain expansion $s=c+K^{1/(\deg D-\deg N)}u+o(1)$ of the unbounded branches as $K\to+\infty$. Give the constant $c$ and every possible $u$, and justify the remainder $o(1)$.",
            rf"At infinity $D/N=s^{{{ell}}}(1+({tex(leadD - leadN)})/s+O(s^{{-2}}))$. In $D/N=-K$ set $s=K^{{1/{ell}}}u+c+o(1)$. Leading balance gives $u^{{{ell}}}=-1$, hence angles $(2j+1)\pi/{ell}$ for $0\le j<{ell}$. The next coefficient forces $c={tex(centroid)}$. The scaled roots are simple, so the expansions follow locally for all these directions.",
        )
        point = sp.Rational(-1, 2)
        K = sp.factor((-D / N).subs(s, point))
        deriv = sp.diff(D + K * N, s).subs(s, point)
        assert deriv != 0
        slope = -N.subs(s, point) / deriv
        yield add(
            "Pole sensitivity at a prescribed point",
            "A5 B1 C2",
            r"Allow either sign of gain. At the gain placing a root at $s=-1/2$, compute the signed derivative $ds/dK$ of that branch. Prove the branch is locally unique and the derivative finite.",
            rf"The location forces $K={tex(K)}$ by $K=-D/N$. At that pair $D'+KN'={tex(deriv)}\ne0$. Implicit differentiation of the characteristic equation gives $ds/dK=-N/(D'+KN')={tex(slope)}$. The nonzero denominator gives local existence and uniqueness by the implicit function theorem.",
        )
        z0 = next(v for v in zeros if v.is_real)
        mult = zeros[z0]
        lead = sp.diff(N, s, mult).subs(s, z0) / sp.factorial(mult)
        coef = -D.subs(s, z0) / lead
        yield add(
            "Finite high-gain cluster",
            "A5 B2 C3",
            rf"Focus on roots converging to $a={tex(z0)}$ as $K\to+\infty$. Determine their number, convergence exponent and complete set of leading displacement coefficients. Explain why other branches cannot enter this cluster.",
            rf"The zero has multiplicity $m={mult}$ and first Taylor coefficient ${tex(lead)}$ in $N$. Divide by $K$ and put $s=a+K^{{-1/m}}u$. Multiplying by $K$ gives at leading order $u^m={tex(coef)}$. Its $m$ distinct roots yield the coefficients and exponent $1/m$ by simple-root continuation. On a small circle enclosing only $a$, $D/K$ converges uniformly to zero and $N$ stays bounded away from zero; the root count there remains $m$.",
        )
        # Feedback K plus adjustable slope in the numerator of the feedback law.
        h = sp.cancel(D / N)
        kd = -sp.diff(h, s).subs(s, point)
        kp = -h.subs(s, point) - kd * point
        test = sp.Poly(D + (kp + kd * s) * N, s)
        assert test.eval(point) == 0 and test.diff().eval(point) == 0
        yield add(
            "Derivative feedback interpolation",
            "A8 B5 C3",
            r"Replace the scalar gain by a formal PD law $k_p+k_d s$ with unrestricted real coefficients. Choose the unique pair that makes $-1/2$ a root of multiplicity at least two of the resulting polynomial. Verify both conditions.",
            rf"Near $a=-1/2$, $N(a)\ne0$. Dividing by $N$ reduces the two conditions to value and slope matching for $D/N+k_p+k_ds$. Thus $k_d=-(D/N)'(a)={tex(kd)}$ and $k_p=-(D/N)(a)-ak_d={tex(kp)}$. Substitution sets both Taylor coefficients to zero. The slope equation fixes $k_d$ and then the value fixes $k_p$ uniquely.",
        )
        val = sp.simplify(N.subs(s, 3 * sp.I) / D.subs(s, 3 * sp.I))
        a, b = val.as_real_imag()
        square = sp.simplify(a * a + b * b)
        opt = sp.Max(0, -a / square)
        distance = sp.sqrt(sp.factor(1 + 2 * a * opt + square * opt**2))
        yield add(
            "Nearest critical-point approach at fixed frequency",
            "A6 B5 C2",
            r"At $\omega=3$ rad/s choose $K\ge0$ minimizing the Nyquist distance $|1+KP(j\omega)|$. Find both the minimizing gain and the exact distance and prove global uniqueness.",
            rf"At this frequency $P(3j)={tex(val)}$. Squaring the distance gives $1+2({tex(a)})K+({tex(square)})K^2$. Its leading coefficient is positive, so projecting the unconstrained minimizer onto the nonnegative axis gives $K_*={tex(opt)}$. Substitution gives distance ${tex(distance)}$. Strict convexity of the square proves uniqueness.",
        )
        sign = sp.sign(N.subs(s, 0))
        side = "negative" if sign > 0 else "positive"
        yield add(
            "Positive real instability witness",
            "A4 B3 C2",
            rf"For every strictly {side} gain, decide whether the closed loop must have a strictly positive real pole. Prove your decision using the polynomial and explain whether pole-zero cancellation can hide that root in $KP/(1+KP)$.",
            rf"The constant term is $K N(0)=K({tex(N.subs(s, 0))})<0$. On the positive real axis the monic polynomial tends to positive infinity. Continuity forces a positive real root. A common zero with the closed-loop numerator $KN$ would also have to annihilate $D$, impossible by coprimeness and $K\ne0$. The unstable mode is visible.",
        )
        coeff = sp.expand(D + s * 0).coeff(s, d - 1)
        kn = N.coeff(s, d - 1)
        yield add(
            "Centroid of the complete pole multiset",
            "A2 B2 C2",
            "Derive the arithmetic mean of all closed-loop poles as a function of gain. Decide whether moving the gain can move this mean, and explain why complex pole pairs cause no ambiguity.",
            rf"The monic characteristic polynomial has degree ${d}$ at every finite gain. Its next coefficient is ${tex(coeff)}+({tex(kn)})K$. Vieta therefore gives mean $-({tex(coeff)}+({tex(kn)})K)/{d}$; the mean {'varies with gain' if kn else 'is invariant'}. All roots are counted with multiplicity and nonreal roots occur in conjugate pairs, so the mean is real.",
        )
        p = sp.Integer(4)
        bound = sp.factor(abs(D.subs(s, p) / N.subs(s, p)))
        yield add(
            "Robust exclusion of a prescribed pole",
            "A4 B4 C2",
            r"The gain may take any real value in $[-r,r]$. Find all $r\ge0$ guaranteeing $s=4$ is excluded as a pole for every admissible gain. Establish sharpness at the endpoint.",
            rf"At the target point $N(4)={tex(N.subs(s, p))}$ is nonzero, so exactly one gain gives this pole: $K=-D(4)/N(4)={tex(-D.subs(s, p) / N.subs(s, p))}$. A symmetric closed uncertainty interval avoids that gain precisely for $0\le r<{tex(bound)}$. At equality the offending gain is included; for larger radii it remains admissible.",
        )
