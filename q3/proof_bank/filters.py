"""Physical delay lines with different factorizations and memory structures."""

import sympy as sp
from common import item, tex, x

LINES = {
    "cascaded backward differences": (1 - x) ** 3,
    "averager followed by a two-sample comb": (1 + x) * (1 + x**2),
    "alternating three-tap notch": 1 - x + x**2,
    "difference across unequal delay paths": (1 - x) * (1 + x + x**3),
    "two cascaded alternating averagers": (1 + x) ** 2 * (1 - x + x**2),
    "sparse echo canceller": 1 - 2 * x**3,
    "positive binomial smoother": (1 + x) ** 4,
    "mixed causal and anticausal inverse factors": (1 - 2 * x) * (1 - x / 3),
    "four-sample differencer with repeated Nyquist zero": (1 - x**4) * (1 + x) ** 2,
    "reciprocal real echo pair": (1 - 2 * x) * (1 - x / 2) * (1 + x**2),
}


def generate():
    for name, poly in LINES.items():
        P = sp.Poly(poly.expand(), x)
        d = P.degree()
        h = [P.nth(j) for j in range(d + 1)]
        energy = sum(v * v for v in h)
        dc = sum(h)
        autoc = sum(h[j] * h[j + 1] for j in range(d))
        roots = sp.roots(poly, x)
        assert sum(roots.values()) == d
        taps = tex(tuple(h))
        setup = rf"A physical tapped delay line ({name}) sums scaled copies of a scalar input delayed by $0,1,\ldots,{d}$ sample periods. In increasing delay order its gains are ${taps}$. Write $u[k]$ for input and $y[k]$ for output. Time indices are integers; the delay line itself adds no other dynamics."

        def add(topic, labels, q, a, setup=setup):
            return item(setup, topic, labels + " D3", q, a)

        factor = rf"With $q$ denoting one sample of delay the tap polynomial factors as $P(q)={tex(sp.factor(poly)).replace('x', 'q')}$. "
        moment = next(j for j in range(d + 1) if sum(v * i**j for i, v in enumerate(h)))
        out = (-1) ** moment * sum(v * i**moment for i, v in enumerate(h))
        yield add(
            "Polynomial disturbance rejection",
            "A9 B4 C3",
            "For polynomial inputs applied for all integer time, determine the greatest degree through which every polynomial is annihilated (use $-1$ if constants survive). Compute the output to the first surviving monomial and prove the threshold is sharp.",
            factor
            + rf"Write $M_j=\sum_i h_i i^j$. The first nonzero moment occurs at $j={moment}$, with $M_j={tex((-1) ** moment * out)}$. Expanding $\sum_i h_i(k-i)^r$ by the binomial theorem eliminates all terms for $r<{moment}$. For $r={moment}$ only the constant ${tex(out)}$ survives. The greatest degree is ${moment - 1}$.",
        )
        gain = sum(abs(v) for v in h)
        signs = tuple(sp.sign(v) for v in h)
        yield add(
            "Sharp bounded-input peak",
            "A3 B1 C2",
            "For all two-sided real inputs bounded in magnitude by one, find the largest attainable magnitude of the output at sample zero. Exhibit a maximizing history and prove global optimality.",
            rf"The triangle inequality bounds the output by $\sum |h_i|={tex(gain)}$. Choose the values $(u[-i])_{{i=0}}^{{{d}}}={tex(signs)}$ and zero elsewhere. Each product now equals the magnitude of its tap. Zero taps impose no restriction, so this feasible history attains the bound exactly.",
        )
        yield add(
            "Adjacent noise correlation",
            "A3 B2 C2",
            "Drive the line by independent zero-mean inputs of unit variance at every integer. Derive the normalized lag-one output correlation. Identify precisely which pairs survive the expectation.",
            rf"The output variance is $\sum h_i^2={tex(energy)}$. In $E[y[k]y[k-1]]$ cross terms vanish unless $k-i=k-1-j$, or $i=j+1$. Thus the covariance is $\sum h_{{j+1}}h_j={tex(autoc)}$. Stationarity gives the same variance at both times, so the correlation is ${tex(autoc / energy)}$.",
        )
        # Roots of P are in the delay variable. Causal stability requires |q|>1.
        bad = [r for r in roots if sp.simplify(r * sp.conjugate(r) - 1).is_nonpositive]
        assert all(sp.simplify(r * sp.conjugate(r) - 1).is_nonpositive is not None for r in roots)
        conclusion = "does not exist" if bad else "exists"
        explanation = (
            rf"The root $q={tex(bad[0])}$ has modulus at most one, violating this condition."
            if bad
            else "All listed roots have modulus greater than one, giving exponential summability."
        )
        yield add(
            "Causal stable reconstruction",
            "A4 B3 C3",
            "Decide whether an exact causal BIBO-stable rational inverse exists for all inputs with zero prehistory. Justify the location criterion using the delay variable, including unit-modulus roots.",
            factor
            + rf"The inverse {conclusion}. Since the first tap is nonzero the unique causal formal inverse is $1/P(q)$. A rational causal impulse series is absolutely summable precisely when its uncancelled poles in the delay variable lie strictly outside the unit disk: partial fractions give geometric sequences times polynomials. {explanation}",
        )
        inv = sp.series(1 / poly, x, 0, d + 1).removeO().expand()
        assert sp.rem((poly * inv - 1).expand(), x ** (d + 1), x) == 0
        yield add(
            "Finite-horizon equalizer design",
            "A8 B5 C2",
            rf"Design the unique causal equalizer with taps indexed $0$ through ${d}$ whose cascade has unit impulse output at zero and zero output at the next ${d}$ samples. Prove uniqueness without assuming the infinite inverse is stable.",
            factor
            + rf"The equalizer polynomial is $E(q)={tex(inv).replace('x', 'q')}$. Matching coefficients of $P E=1\bmod q^{{{d + 1}}}$ yields $e_0=1/h_0$ and $e_k=-\sum_{{i=1}}^k h_i e_{{k-i}}/h_0$. Its nonzero diagonal fixes each tap in order. The identity only concerns a finite prefix.",
        )
        nonzero = [i for i, v in enumerate(h) if v]
        early = tuple(sum(h[: i + 1]) for i in range(d))
        yield add(
            "Exact settling of a held step",
            "A3 B1 C2",
            "Switch a unit input on at sample zero after zero prehistory. Find the first nonnegative sample from which the output equals its final value forever. Prove minimality even if the output visits that value earlier.",
            rf"Before sample ${d}$ the successive partial sums are ${tex(early)}$; thereafter every tap sees one and the output is ${tex(dc)}$. At sample ${d - 1}$ the last tap ${tex(h[-1])}$ is still missing, so that output differs from the final value. Therefore the earliest permanent settling index is ${nonzero[-1]}$.",
        )
        matched = tuple(v / energy for v in h)
        yield add(
            "Least-energy pulse synthesis",
            "A8 B5 C2",
            rf"Design the unique history $(u[-i])_{{i=0}}^{{{d}}}$ of least squared Euclidean norm producing $y[0]=1$. Take other samples zero. Derive both the history and its energy, proving uniqueness.",
            rf"The constraint is $h^Tu=1$. Cauchy-Schwarz gives $\|u\|^2\ge 1/(h^Th)={tex(1 / energy)}$, with equality only for a multiple of $h$. Normalization forces $u=h/(h^Th)={tex(matched)}$. Substitution attains the target, proving both feasibility and uniqueness.",
        )
        even = sum(h[::2])
        odd = sum(h[1::2])
        det = even**2 - odd**2
        rank = sp.Matrix([[even, odd], [odd, even]]).rank()
        yield add(
            "Distinguishability of periodic commands",
            "A9 B3 C3",
            "Two unknown input values repeat alternately for all integer time. Decide whether the two output phases uniquely determine both input values. Give the rank of the observation map and prove it.",
            rf"Grouping even and odd delays gives phase map $\begin{{pmatrix}}{tex(even)}&{tex(odd)}\\{tex(odd)}&{tex(even)}\end{{pmatrix}}$. Its constant and alternating eigenvectors have eigenvalues ${tex(even + odd)}$ and ${tex(even - odd)}$. Hence rank is ${rank}$, determinant ${tex(det)}$, and unique recovery is {'possible' if rank == 2 else 'impossible'}. Any zero eigenvalue hides that phase component completely.",
        )
        response = sp.expand(poly * poly.subs(x, 1 / x))
        cosines = [sum(h[j] * h[j + i] for j in range(d + 1 - i)) for i in range(1, d + 1)]
        omega = sp.Symbol("omega", real=True)
        power = energy + 2 * sum(v * sp.cos(i * omega) for i, v in enumerate(cosines, 1))
        assert response.coeff(x, 0) == energy
        yield add(
            "Frequency power and phase loss",
            "A6 B2 C2",
            r"Derive a real cosine-polynomial expression for squared frequency gain at normalized angular frequency $\omega$. Prove that reversing the tap order leaves that expression invariant.",
            rf"On the unit circle the product $P(q)P(q^{{-1}})$ groups equal and opposite lags. The constant is $\sum h_i^2$; lag $r>0$ contributes $2\sum_j h_jh_{{j+r}}\cos(r\omega)$. This gives ${tex(power)}$. For the reversed line $P_R(q)=q^{{{d}}}P(q^{{-1}})$, so the same product results identically.",
        )
        yield add(
            "Minimum delay memory",
            "A1 B1 C3",
            "Determine the minimum dimension of a causal finite-dimensional discrete-time LTI state realization, allowing direct feedthrough. Prove a lower bound and construct a realization that achieves it.",
            rf"Using the advance variable $z$, the transfer equals $z^{{-{d}}}\sum_{{i=0}}^{{{d}}}h_i z^{{{d}-i}}$. The numerator has constant term ${tex(h[-1])}\ne0$, so the denominator has exact degree ${d}$. Any $n$-state realization has denominator dividing $\det(zI-A)$. Storing the previous ${d}$ input samples in a shift register realizes the sum, including the current tap as feedthrough, so the bound is attained.",
        )
