"""Return to stability across exact transport delays (config/conventions.md)."""

from random import Random

META = dict(
    target_section="q3", topic="Return to stability across exact transport delays",
    family="delay-restabilization-intervals", axis_a="A6", axis_b="B1",
    axis_c="C3", axis_d="D1",
)
CONVENTIONS = {"exact transport delay": "exponential delay model"}


def render(seed):
    n = Random(seed).randint(3, 10)
    return (
        r"A unity negative-feedback loop uses the exact transport delay "
        rf"$L_\tau(s)=\sqrt{{2}}s e^{{-\tau s}}/(s^2+s+{n*(n+1)})$. "
        r"Vary $\tau$ continuously over $[0,2\pi]$ seconds. Call a delay stable "
        r"when all roots of $s^2+s+" + str(n*(n+1)) +
        r"+\sqrt{2}s e^{-\tau s}=0$ have strictly negative real part. "
        "How many connected intervals of stable delays occur in this range? "
        "Count the interval containing zero. Give one integer.", n
    )


def solve_symbolic(n):
    from fractions import Fraction
    from math import ceil

    assert n >= 3
    # |L|=1 at n and n+1, with undelayed phases +pi/4 and -pi/4.
    # As delay grows the upper crossing adds two unstable poles and the
    # lower removes two (the magnitude slopes are negative and positive).
    # The kth return must precede the (k+1)st loss. For zero-based k this
    # requires (5+8k)(n+1)<(11+8k)n. Such returns all precede 2*pi.
    return 1+ceil(Fraction(6*n-5, 8))


def solve_numeric(n):
    import numpy as np
    from scipy.optimize import brentq
    from verify._lib.answer import numbers_match

    def base(w):
        s = 1j*w
        return np.sqrt(2)*s/(s*s+s+n*(n+1))

    def intervals(scale):
        end = 2*np.pi
        resonance = np.sqrt(n*(n+1))
        cuts = [0., end]
        if abs(scale*base(resonance)) > 1:
            for bracket in [(0, resonance), (resonance, 2*resonance)]:
                wc = brentq(lambda w: abs(scale*base(w))-1, *bracket)
                first = (np.pi+np.angle(base(wc)))/wc
                cuts.extend(np.arange(first, end, 2*np.pi/wc))
        cuts.sort()
        # Above 2*resonance the loop stays inside the unit disk. Closing
        # the return difference there in the right half-plane adds no turns.
        w = np.linspace(-2*resonance, 2*resonance, 8193)
        undelayed = scale*base(w)
        total = 0
        for left, right in zip(cuts, cuts[1:]):
            midpoint = (left+right)/2
            image = np.r_[1, 1+undelayed*np.exp(-1j*w*midpoint), 1]
            steps = np.angle(image[1:]/image[:-1])
            assert max(abs(steps)) < np.pi*0.99
            total += int(abs(steps.sum()) < np.pi)
        return total

    result = intervals(1)
    assert not numbers_match(result, intervals(0.5), rtol=0, atol=0)
    return result
