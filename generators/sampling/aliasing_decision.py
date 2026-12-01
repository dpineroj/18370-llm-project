"""Decide whether sampling a sinusoid at a given rate avoids aliasing.

Conventions: config/conventions.md.

A sinusoid of frequency f Hz sampled at f_s Hz is reconstructed at its own frequency (no
aliasing) iff f < f_s / 2. Seeds include rates on both sides, never exactly at f_s / 2.
"""

from random import Random

META = {
    "target_section": "q2",
    "topic": "Sampling and aliasing",
    "family": "sinusoid-aliasing-decision",
    "axis_a": "A9",
    "axis_b": "B3",
    "axis_c": "C1",
    "axis_d": "D4",
}
CONVENTIONS = {"apparent frequency": "apparent frequency"}


def render(seed):
    assert isinstance(seed, int)
    rng = Random(seed)
    want = seed % 2 == 0
    while True:
        f = rng.choice([15, 40, 60, 120, 250, 400, 900])
        fs = rng.choice([50, 100, 200, 500, 1000, 2000])
        if 2 * f == fs or (2 * f < fs) != want:
            continue
        break
    prompt = (
        f"A sensor signal contains a pure sinusoid of {f} Hz. It is sampled ideally at {fs} "
        "samples per second. Will the sampled sequence show the sinusoid at its true frequency, "
        "rather than at a different (aliased) apparent frequency? Answer true or false."
    )
    return prompt, (f, fs)


def solve_symbolic(params):
    import sympy as sp

    f, fs = params
    return bool(sp.Integer(f) < sp.Rational(fs, 2))


def solve_numeric(params):
    import numpy as np

    from verify._lib.answer import numbers_match

    f, fs = params
    # Independent route: dominant frequency of the sampled sequence by FFT.
    n = fs * 20
    x = np.cos(2 * np.pi * f * np.arange(n) / fs + 0.3)
    spec = np.abs(np.fft.rfft(x))
    apparent = float(np.argmax(spec)) * fs / n
    return bool(numbers_match(apparent, float(f), rtol=0, atol=0.5))
