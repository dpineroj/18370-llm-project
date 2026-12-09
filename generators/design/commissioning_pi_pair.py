"""Generate paired first-edition PI commissioning questions and exact grading keys.

Run python -m generators.design.commissioning_pi_pair --gain 5 --period 3
or use --seed N for another pair. Pass --closed-book to include the tuning data.
Source: Astrom and Murray, Feedback Systems (2008), section 10.3, table 10.1
and equation (10.11). See config/conventions.md for edition details.
"""

import argparse
import json
from fractions import Fraction
from random import Random


def generate(gain, period, *, closed_book=False):
    if gain <= 0 or period <= 0:
        raise ValueError("Critical gain and period must both be positive.")
    rules = ("original Ziegler-Nichols", "improved (equation 10.11)")
    keys = [
        f"Yes. The parallel integral gain is {Fraction(gain, 2 * period)}.",
        "No. The plant static gain K is missing. "
        f"For K=1 the integral gain is {Fraction(16 * gain + 62, 100 * period)}. "
        f"For K=2 it is {Fraction(16 * gain + 31, 100 * period)}. "
        "Accept any two distinct positive K values with their corresponding gains "
        "from (0.16 kc + 0.62/K)/Tc.",
    ]
    pair = []
    for rule, key in zip(rules, keys, strict=True):
        prompt = (
            f"A commissioning sheet records critical proportional gain {gain} and critical "
            f"period {period} s. The controller was set using the {rule} frequency-response "
            "PI tuning rule in Astrom and Murray, Feedback Systems, first edition, section "
            "10.3. The plant has finite positive static gain, whose value was not recorded. "
            "Can the parallel-form integral gain be reconstructed uniquely? Give its value "
            "if so. Otherwise identify the missing measurement and show two compatible gain settings."
        )
        if closed_book:
            prompt += (
                " The commissioning manual gives both rows in dimensionless form. Write "
                "p=kp/kc, t=Ti/Tc, i=ki*Tc/kc and g=K*kc, where K is plant static gain. "
                "The original row gives p=0.4 and t=0.8 for C(s)=kp*(1+1/(Ti*s)). "
                "The improved row gives i=0.16+0.62/g."
            )
        pair.append({"rule": rule, "question": prompt, "reference_answer": key})
    return pair


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int)
    parser.add_argument("--gain", type=int)
    parser.add_argument("--period", type=int)
    parser.add_argument("--closed-book", action="store_true")
    args = parser.parse_args()
    if args.seed is not None and (args.gain is not None or args.period is not None):
        parser.error("Choose a seed or explicit parameters.")
    rng = Random(args.seed)
    gain = args.gain if args.gain is not None else rng.randint(2, 40)
    period = args.period if args.period is not None else rng.randint(2, 25)
    if min(gain, period) <= 0:
        parser.error("Gain and period must be positive.")
    print(json.dumps(generate(gain, period, closed_book=args.closed_book), indent=2))
