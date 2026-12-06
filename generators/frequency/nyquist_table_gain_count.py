"""Number of stabilizing integer gains read from a tabulated Nyquist locus (one RHP pole).

Conventions: config/conventions.md (unity negative feedback around K P(s); Nyquist criterion
Z = N + P, N the net clockwise encirclements of -1 by K P(jw), equivalently of -1/K by P(jw)).

The plant has one open right-half-plane pole, so the loop K P is stable exactly when -1/K lies
in a region of the plane that P(jw) encircles once counterclockwise. The regions are cut
by the negative-real-axis crossings of P(jw), including w = 0 (P(0) < 0).

Anti-shortcut guards applied in render(seed):
- P(jw) crosses the negative real axis at least twice for w > 0 with opposite directions,
  so the stable gains are not simply "K above one critical gain";
- every critical gain -1/x (x a crossing value or P(0)) is at least 0.05 from an integer
  and at most M, and |x| >= 0.02, so the 4-decimal table cannot change the count;
- the count differs from the counts obtained by forgetting P (stable iff N = 0) and by
  reversing every crossing direction (stable iff N = +1), and lies in [2, M - 2];
- the exact Routh first column has no zero entry for any integer K in [1, M].
"""

from fractions import Fraction
from random import Random

META = {
    "target_section": "q3",
    "topic": "Stabilizing gains from a Nyquist table",
    "family": "nyquist-table-gain-count",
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


def _dec(x):
    return format(float(Fraction(x)), "g")


def _sample(rng):
    zeros = rng.sample(["0.5", "1", "2", "3", "4", "5", "6", "8", "10"], rng.choice([1, 2, 3]))
    rhp = rng.choice(["0.5", "1", "2", "3"])
    zeta = rng.choice(["0.05", "0.1", "0.15", "0.2"])
    wn = rng.choice(["2", "3", "4", "5", "6", "8", "10"])
    extra = [rng.choice(["0.5", "1", "2", "5", "10", "20"]) for _ in range(rng.choice([0, 1, 2]))]
    gain = rng.choice(["1", "2", "3", "5", "8", "10", "15", "20", "30", "50", "80", "100"])
    zeros, extra = tuple(sorted(zeros, key=Fraction)), tuple(sorted(extra, key=Fraction))
    return gain, zeros, rhp, zeta, wn, extra


def _polys(params):
    """Exact (numerator, denominator) coefficient lists, highest power first."""
    import sympy as sp

    gain, zeros, rhp, zeta, wn, extra = params
    s = sp.Symbol("s")
    q = sp.Rational
    num = q(gain) * sp.prod([s + q(z) for z in zeros])
    den = (s - q(rhp)) * (s**2 + 2 * q(zeta) * q(wn) * s + q(wn) ** 2)
    den *= sp.prod([s + q(p) for p in extra])
    return sp.Poly(num, s).all_coeffs(), sp.Poly(sp.expand(den), s).all_coeffs()


def _routh_first_column(coeffs):
    rows = [list(coeffs[0::2]), list(coeffs[1::2])]
    width = len(rows[0])
    rows = [r + [0] * (width - len(r)) for r in rows]
    while len(rows) < len(coeffs):
        a, b = rows[-2], rows[-1]
        if b[0] == 0:
            return None
        new = [(b[0] * a[i + 1] - a[0] * b[i + 1]) / b[0] for i in range(width - 1)] + [0]
        rows.append(new)
    return [r[0] for r in rows]


def _crossings(num, den):
    """Negative-real-axis crossings (w > 0) of N(jw)/D(jw): (w, Re, dIm/dw sign)."""
    import numpy as np

    def split(p):
        n = len(p) - 1
        re, im = np.poly1d([0.0]), np.poly1d([0.0])
        for k, c in enumerate(p):
            e = n - k
            term = float(c) * np.poly1d([1.0] + [0.0] * e)
            re += [1, 0, -1, 0][e % 4] * term
            im += [0, 1, 0, -1][e % 4] * term
        return re, im

    nr, ni = split(num)
    dr, di = split(den)
    imag, real, mag = ni * dr - nr * di, nr * dr + ni * di, dr * dr + di * di
    out = []
    for r in sorted(r.real for r in imag.r if abs(r.imag) < 1e-9 and r.real > 1e-9):
        re = real(r) / mag(r)
        if re < 0:
            out.append((r, re, float(np.sign(np.polyder(imag)(r)))))
    return out


def _float_polys(params):
    import numpy as np

    gain, zeros, rhp, zeta, wn, extra = params
    f = lambda x: float(Fraction(x))  # noqa: E731
    num = f(gain) * np.poly([-f(z) for z in zeros])
    den = np.polymul(np.poly([f(rhp)] + [-f(p) for p in extra]),
                     [1.0, 2 * f(zeta) * f(wn), f(wn) ** 2])
    return num, den


def _table(params, xs):
    import numpy as np

    num, den = _polys(params)
    marks = {0.0} | {x[0] for x in xs}
    top = 3 * max(x[0] for x in xs)
    pool = []
    for w in np.geomspace(0.02 * top, top, 80):
        w = float(f"{w:.2g}")
        if w not in pool and all(abs(w - m) > 0.03 * max(w, 0.1) for m in marks):
            pool.append(w)
    need = 16 - len(marks)
    if need > 0:
        if len(pool) < need:
            raise AssertionError("not enough distinct table frequencies")
        marks |= {pool[int(i)] for i in np.round(np.linspace(0, len(pool) - 1, need))}
    lines = ["| $\\omega$ (rad/s) | Re $L(j\\omega)$ | Im $L(j\\omega)$ |", "|---|---|---|"]
    for w in sorted(marks):
        val = np.polyval([float(c) for c in num], 1j * w) / np.polyval(
            [float(c) for c in den], 1j * w)
        cells = [f"{v:.4f}" for v in (val.real, val.imag)]
        cells = ["0.0000" if c == "-0.0000" else c for c in cells]
        lines.append(f"| {w:.4f} | {cells[0]} | {cells[1]} |")
    assert 14 <= len(lines) - 2 <= 18
    return "\n".join(lines)


def _factored(params):
    gain, zeros, rhp, zeta, wn, extra = params
    q = Fraction
    num = _dec(gain) + "".join(f"(s+{_dec(z)})" for z in zeros)
    lin = "" if 2 * q(zeta) * q(wn) == 1 else _dec(2 * q(zeta) * q(wn))
    den = f"(s-{_dec(rhp)})(s^{{2}}+{lin}s+{_dec(q(wn) ** 2)})"
    den += "".join(f"(s+{_dec(p)})" for p in extra)
    return num, den


def _scaled(params, k):
    gain, zeros, rhp, zeta, wn, extra = params
    return (str(Fraction(gain) * k), zeros, rhp, zeta, wn, extra)


def _stable_gains(params, limit):
    """Integers K in [1, limit] with all roots of D + K N in the open LHP (numpy roots)."""
    import numpy as np

    num, den = _float_polys(params)
    out = []
    for k in range(1, limit + 1):
        roots = np.roots(np.polyadd(den, k * num))
        if np.max(roots.real) < 0:
            out.append(k)
    return out


def _admissible(params):
    import numpy as np

    num, den = _float_polys(params)
    if len(num) >= len(den):
        return None
    xs = _crossings(num, den)
    if len(xs) < 2 or {x[2] for x in xs} != {-1.0, 1.0}:
        return None
    l0 = float(num[-1] / den[-1])
    values = [l0] + [x[1] for x in xs]
    if min(abs(v) for v in values) < 0.02:
        return None
    crit = [-1.0 / v for v in values]
    limit = next((m for m in LIMITS if m >= 1.25 * max(crit)), None)
    if limit is None or any(abs(c - round(c)) < 0.05 for c in crit):
        return None
    stable = _stable_gains(params, limit)
    if not 2 <= len(stable) <= limit - 2:
        return None
    # winding of -1/K by P(jw): count each crossing to the left of -1/K with its direction
    up_at_zero = np.polyder(_imag(num, den))(0.0) > 0

    def n_cw(k):
        # An upward crossing (dIm/dw > 0) to the left of -1/K is clockwise. A crossing at
        # w0 > 0 and its mirror at -w0 have the same direction; w = 0 is counted once.
        point = -1.0 / k
        total = 2 * sum(x[2] for x in xs if x[1] < point)
        if l0 < point:
            total += 1 if up_at_zero else -1
        return total
    counts = [n_cw(k) for k in range(1, limit + 1)]
    truth = [k for k in range(1, limit + 1) if counts[k - 1] + UNSTABLE == 0]
    if truth != stable:
        return None
    forgot = sum(1 for c in counts if c == 0)
    flipped = sum(1 for c in counts if -c + UNSTABLE == 0)
    if len(stable) in (forgot, flipped):
        return None
    for k in range(1, limit + 1):
        if _routh_first_column([Fraction(c) for c in _closed_loop(_scaled(params, k))]) is None:
            return None
    return xs, limit


def _imag(num, den):
    import numpy as np

    def split(p):
        n = len(p) - 1
        re, im = np.poly1d([0.0]), np.poly1d([0.0])
        for k, c in enumerate(p):
            e = n - k
            term = float(c) * np.poly1d([1.0] + [0.0] * e)
            re += [1, 0, -1, 0][e % 4] * term
            im += [0, 1, 0, -1][e % 4] * term
        return re, im

    nr, ni = split(num)
    dr, di = split(den)
    return ni * dr - nr * di


def _closed_loop(params):
    num, den = _polys(params)
    num = [0] * (len(den) - len(num)) + list(num)
    return [a + b for a, b in zip(den, num, strict=True)]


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
        "the loop transfer function is $K\\,P(s)$. The table lists $P(j\\omega)$ at selected "
        "frequencies, including every frequency $\\omega>0$ at which $P(j\\omega)$ crosses the "
        "negative real axis; entries are rounded to 4 decimal places, and $P(-j\\omega)$ is the "
        "complex conjugate of $P(j\\omega)$.\n\n"
        f"{table}\n\n"
        f"For how many integers $K$ with $1\\leq K\\leq {limit}$ are all closed-loop poles "
        "(roots of $1+K\\,P(s)=0$) in the open left half-plane? Give one integer."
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
    # Independent route: winding of 1 + K P(jw) over the full axis, Z = N + P, per K.
    w = np.concatenate([np.linspace(0.0, 60.0, 120001), np.geomspace(60.0, 1e6, 40001)[1:]])
    pw = np.polyval(num, 1j * w) / np.polyval(den, 1j * w)
    count = 0
    for k in range(1, limit + 1):
        ret = 1 + k * pw
        turns = 2 * (np.unwrap(np.angle(ret))[-1] - np.angle(ret[0])) / (2 * np.pi)
        clockwise = round(-turns)
        assert numbers_match(-turns, clockwise, rtol=0, atol=1e-3)
        if clockwise + UNSTABLE == 0:
            count += 1
    return count
