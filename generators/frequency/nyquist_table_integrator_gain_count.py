"""Number of stabilizing integer gains for a type-1 plant with one RHP pole, from a Nyquist table.

Conventions: config/conventions.md (unity negative feedback around K P(s); Nyquist criterion
Z = N + P on the contour indented to the right of the pole at s = 0, N counted clockwise).

P(s) has a pole at the origin, one open right-half-plane pole and lightly damped pole pairs,
so P(jw) starts at infinity and the small indentation maps to a large arc that is part of
every encirclement count. The loop K P is stable exactly when N(K) = -1.

Anti-shortcut guards applied in render(seed):
- P(jw) crosses the negative real axis at least twice for w > 0, in both directions;
- every critical gain -1/x (x a crossing value) is at least 0.05 from an integer and at most M,
  and |x| >= 0.02, so the 4-decimal table cannot change the count;
- the count lies in [2, M - 2] and differs from the counts obtained by forgetting P
  (stable iff Z = 1) and by reversing every direction (stable iff Z = 2);
- the exact Routh first column has no zero entry for any integer K in [1, M].
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q3",
    "topic": "Stabilizing gains for a type-1 unstable plant from a Nyquist table",
    "family": "nyquist-table-integrator-gain-count",
    "axis_a": "A6",
    "axis_b": "B1",
    "axis_c": "C3",
    "axis_d": "D1",
}
CONVENTIONS = {
    "unity negative feedback": "unity negative feedback",
    "open left half-plane": "open left half-plane",
}

UNSTABLE = 1
LIMITS = (10, 20, 25, 30, 40, 50, 60, 80, 100)


def _sample(rng):
    zeros = rng.sample(["0.2", "0.5", "1", "2", "3", "4", "5", "8"], rng.choice([1, 2, 3]))
    rhp = rng.choice(["0.5", "1", "2"])
    freqs = rng.sample(["1.5", "2", "3", "4", "5", "8", "10"], rng.choice([1, 2]))
    res = tuple((rng.choice(["0.02", "0.05", "0.1"]), w) for w in sorted(freqs, key=Fraction))
    extra = tuple(sorted((rng.choice(["0.5", "1", "2", "5", "10"])
                          for _ in range(rng.choice([0, 1]))), key=Fraction))
    gain = rng.choice(["0.5", "1", "2", "3", "5", "8", "10", "20", "30", "50", "100", "200"])
    return gain, tuple(sorted(zeros, key=Fraction)), rhp, res, extra


def _dec(x):
    return format(float(Fraction(x)), "g")


def _coef(x):
    return "" if Fraction(x) == 1 else _dec(x)


def _float_polys(params):
    import numpy as np

    gain, zeros, rhp, res, extra = params
    f = lambda x: float(Fraction(x))  # noqa: E731
    num = f(gain) * np.poly([-f(z) for z in zeros])
    den = np.poly([0.0] + ([f(rhp)] if rhp else []) + [-f(p) for p in extra])
    for z, w in res:
        den = np.polymul(den, [1.0, 2 * f(z) * f(w), f(w) ** 2])
    return num, den


def _polys(params):
    import sympy as sp

    gain, zeros, rhp, res, extra = params
    s = sp.Symbol("s")
    q = sp.Rational
    num = q(gain) * sp.prod([s + q(z) for z in zeros])
    den = s * (s - q(rhp) if rhp else 1) * sp.prod([s + q(p) for p in extra])
    den *= sp.prod([s**2 + 2 * q(z) * q(w) * s + q(w) ** 2 for z, w in res])
    return sp.Poly(num, s).all_coeffs(), sp.Poly(sp.expand(den), s).all_coeffs()


def _routh_first_column(coeffs):
    rows = [list(coeffs[0::2]), list(coeffs[1::2])]
    width = len(rows[0])
    rows = [r + [0] * (width - len(r)) for r in rows]
    while len(rows) < len(coeffs):
        a, b = rows[-2], rows[-1]
        if b[0] == 0:
            return None
        rows.append([(b[0] * a[i + 1] - a[0] * b[i + 1]) / b[0] for i in range(width - 1)] + [0])
    return [r[0] for r in rows]


def _crossings(num, den):
    """Negative-real-axis crossings (w > 0) of N(jw)/D(jw): (w, Re, dIm/dw sign)."""
    import numpy as np

    def split(p):
        # Coefficients (in powers of w) of Re p(jw) and Im p(jw).
        p = np.asarray(p, dtype=float)
        e = np.arange(len(p) - 1, -1, -1) % 4
        re = np.where(e == 0, p, np.where(e == 2, -p, 0.0))
        im = np.where(e == 1, p, np.where(e == 3, -p, 0.0))
        return re, im

    nr, ni = split(num)
    dr, di = split(den)
    mul, add, sub = np.polymul, np.polyadd, np.polysub
    imag_c = sub(mul(ni, dr), mul(nr, di))
    real_c, mag_c = add(mul(nr, dr), mul(ni, di)), add(mul(dr, dr), mul(di, di))

    def imag(w):
        return np.polyval(imag_c, w)

    def real(w):
        return np.polyval(real_c, w)

    def mag(w):
        return np.polyval(mag_c, w)

    out = []
    for r in sorted(r.real for r in np.roots(np.trim_zeros(imag_c, "f"))
                    if abs(r.imag) < 1e-9 and r.real > 1e-9):
        re = real(r) / mag(r)
        if re < 0:
            out.append((r, re, float(np.sign(np.polyval(np.polyder(imag_c), r)))))
    return out


def _table(params, xs):
    import numpy as np

    num, den = _float_polys(params)
    marks = {x[0] for x in xs}
    low = 0.25 * min(x[0] for x in xs)
    top = 3 * max(x[0] for x in xs)
    pool = []
    for w in np.geomspace(low, top, 80):
        w = float(f"{w:.2g}")
        if w > 0 and w not in pool and all(abs(w - m) > 0.03 * max(w, 0.05) for m in marks):
            pool.append(w)
    need = 16 - len(marks)
    if need > 0:
        if len(pool) < need:
            raise AssertionError("not enough distinct table frequencies")
        marks |= {pool[int(i)] for i in np.round(np.linspace(0, len(pool) - 1, need))}
    lines = ["| $\\omega$ (rad/s) | Re $L(j\\omega)$ | Im $L(j\\omega)$ |", "|---|---|---|"]
    for w in sorted(marks):
        val = np.polyval(num, 1j * w) / np.polyval(den, 1j * w)
        cells = [f"{v:.4f}" for v in (val.real, val.imag)]
        cells = ["0.0000" if c == "-0.0000" else c for c in cells]
        lines.append(f"| {w:.4f} | {cells[0]} | {cells[1]} |")
    assert 14 <= len(lines) - 2 <= 18
    return "\n".join(lines)


def _factored(params):
    gain, zeros, rhp, res, extra = params
    q = Fraction
    num = _dec(gain) + "".join(f"(s+{_dec(z)})" for z in zeros)
    den = "s" + (f"(s-{_dec(rhp)})" if rhp else "")
    for z, w in res:
        den += f"(s^{{2}}+{_coef(2 * q(z) * q(w))}s+{_dec(q(w) ** 2)})"
    den += "".join(f"(s+{_dec(p)})" for p in extra)
    return num, den


def _scaled(params, k):
    gain, zeros, rhp, res, extra = params
    return (str(Fraction(gain) * k), zeros, rhp, res, extra)


def _closed_loop(params):
    num, den = _polys(params)
    num = [0] * (len(den) - len(num)) + list(num)
    return [a + b for a, b in zip(den, num, strict=True)]


def _rhp_counts(params, limit):
    import numpy as np

    num, den = _float_polys(params)
    out = []
    for k in range(1, limit + 1):
        roots = np.roots(np.polyadd(den, k * num))
        if np.min(np.abs(roots.real)) < 0.02:
            return None
        out.append(int(np.sum(roots.real > 0)))
    return out


def _admissible(params):
    num, den = _float_polys(params)
    if len(num) >= len(den):
        return None
    xs = _crossings(num, den)
    if len(xs) < 2 or {x[2] for x in xs} != {-1.0, 1.0}:
        return None
    if min(abs(x[1]) for x in xs) < 0.02:
        return None
    crit = [-1.0 / x[1] for x in xs]
    limit = next((m for m in LIMITS if m >= 1.25 * max(crit)), None)
    if limit is None or any(abs(c - round(c)) < 0.05 for c in crit):
        return None
    z = _rhp_counts(params, limit)
    if z is None:
        return None
    stable = z.count(0)
    if not 2 <= stable <= limit - 2 or stable in (z.count(UNSTABLE), z.count(2 * UNSTABLE)):
        return None
    for k in range(1, limit + 1):
        if _routh_first_column([Fraction(c) for c in _closed_loop(_scaled(params, k))]) is None:
            return None
    return xs, limit


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    while True:
        params = _sample(rng)
        got = _admissible(params)
        if got:
            xs, limit = got
            try:
                table = _table(params, xs).replace("L(j", "P(j")
            except AssertionError:
                continue
            break
    num, den = _factored(params)
    prompt = (
        "A plant\n"
        "$$\n"
        f"P(s)=\\dfrac{{{num}}}{{{den}}}\n"
        "$$\n"
        "is controlled by a constant gain $K>0$ in a loop with unity negative feedback, so "
        r"the loop transfer function is $K\,P(s)$. The table lists $P(j\omega)$ at selected "
        r"frequencies $\omega>0$, including every frequency at which $P(j\omega)$ crosses the "
        r"negative real axis; entries are rounded to 4 decimal places, and $P(-j\omega)$ is "
        "the complex conjugate of $P(j\\omega)$.\n\n"
        f"{table}\n\n"
        rf"For how many integers $K$ with $1\leq K\leq {limit}$ are all closed-loop poles "
        r"(roots of $1+K\,P(s)=0$) in the open left half-plane? Give one integer."
    )
    return prompt, (params, limit)


def solve_symbolic(params):
    import sympy as sp

    plant, limit = params
    count = 0
    for k in range(1, limit + 1):
        column = _routh_first_column([sp.Rational(c) for c in _closed_loop(_scaled(plant, k))])
        if all(c > 0 for c in column) or all(c < 0 for c in column):
            count += 1
    return sp.Integer(count)


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    plant, limit = params
    num, den = (np.array([float(c) for c in p]) for p in _polys(plant))
    assert int(np.sum(np.roots(den).real > 0)) == UNSTABLE
    # Independent route: winding of 1 + K P along the indented contour: -j inf to -j eps,
    # the right half-circle of radius eps, +j eps to +j inf (P(s) -> 0 on the large arc).
    eps = 1e-5
    w = np.concatenate([np.geomspace(eps, 60.0, 200001), np.geomspace(60.0, 1e6, 40001)[1:]])
    theta = np.linspace(-np.pi / 2, np.pi / 2, 20001)
    s = np.concatenate([-1j * w[::-1], eps * np.exp(1j * theta), 1j * w])
    ps = np.polyval(num, s) / np.polyval(den, s)
    count = 0
    for k in range(1, limit + 1):
        ret = 1 + k * ps
        turns = (np.unwrap(np.angle(ret))[-1] - np.angle(ret[0])) / (2 * np.pi)
        clockwise = round(-turns)
        assert numbers_match(-turns, clockwise, rtol=0, atol=1e-2)
        if clockwise + UNSTABLE == 0:
            count += 1
    return count
