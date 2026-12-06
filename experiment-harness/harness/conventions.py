"""Deterministic matched control questions; no model or filesystem access."""

from fractions import Fraction

FAMILIES = ('d133', 'nyquist', 'sampling')


def _d133(seed):
    a, b = 17 + seed % 7, 16 + seed % 5
    top = 2 * b

    def stable(sign, k):
        # Eliminate the algebraic loop, rejecting its singular setting first.
        den = b + sign * k
        return den != 0 and -a - Fraction(sign * k * b, den) < 0

    usual, changed = (sum(stable(sign, k) for k in range(top + 1))
                      for sign in (1, -1))
    # Familiar negative feedback: every nonnegative dial setting qualifies.
    # One-interval shortcut: stop at the first strict stability boundary.
    traps = {'familiar_polarity': top + 1,
             'miss_second_interval': (a * b - 1) // (a + b) + 1}

    # Independent check: the characteristic polynomial has coefficients
    # (b + sign*K, a*b + sign*(a+b)*K). For degree one they must
    # have the same nonzero sign. This also excludes the singular loop.
    checked = tuple(sum((b + sign * k) * (a * b + sign * (a + b) * k) > 0
                        for k in range(top + 1)) for sign in (1, -1))
    wording = (f'Consider xdot = -{a}x + u, y = x + u/{b}, u = K e, and r = 0. '
               'Use e = {condition}. '
               f'The dial sets K to an integer from 0 through {top}, inclusive. '
               'How many dial settings give a well-posed algebraic loop and '
               'asymptotically stable continuous-time state dynamics?')
    return (usual, changed), checked, traps, wording, ('r - y', 'y - r')


def _nyquist(seed):
    k = 9 + seed % 53
    # Phase -3 atan(w) hits the negative real axis once for w > 0,
    # at atan(w) = pi/3, where the magnitude is k/8. Reflect for w < 0.
    hit = int(k > 8)
    keys = (hit, hit + hit)
    traps = {'positive_branch_only': int(Fraction(k, 8) > 1)}
    # Independent Cartesian check: Im((1+j*w)^3) = w*(3-w*w).
    # At the resulting roots, Re((1+j*w)^3) is 1-3*w*w.
    def on_ray(w_squared):
        real_den = 1 - 3 * w_squared
        return real_den < 0 and Fraction(k, real_den) < -1

    checked = (sum(map(on_ray, (0, 3))), sum(map(on_ray, (3, 0, 3))))
    wording = (f'Evaluate L(j*w) for L(s) = {k}/(1+s)^3 on {{condition}}. '
               'How many transverse crossings of the real-axis ray strictly to '
               'the left of -1 occur? Count crossing events, not net signed '
               'crossings or distinct points in the image plane.')
    return keys, checked, traps, wording, ('0 <= w < infinity', '-infinity < w < infinity')


def _sampling(seed):
    x, d, old = 3 + seed % 7, 2 + seed % 4, seed % 9 - 3
    step = 1 + seed % 5
    new = old + step
    keys = (x + d * old, x + d * new)
    traps = {'sample_old_input': x + d * (new - step)}
    # Independent jump check: the state contributes no jump and the output
    # jumps by d times the input step. Reconstruct the left limit from the right.
    right = sum([x] + [new] * d)
    checked = (right - sum([step] * d), right)
    wording = (f'A continuous state obeys xdot = -x + u and y = x + {d}u. '
               f'At a sampling tick x = {x}, and the input changes from {old} to {new}. '
               'The sampler reads y immediately {condition} the input change, '
               'with no elapsed state evolution between the change and the sample. '
               'What integer does the sampler read?')
    return keys, checked, traps, wording, ('before', 'after')


def make_pair(family, seed):
    builders = dict(zip(FAMILIES, (_d133, _nyquist, _sampling)))
    if family not in builders or type(seed) is not int:
        raise ValueError('expected a known family and an integer seed')
    keys, checked, traps, wording, conditions = builders[family](seed)
    if (keys != checked or keys[0] == keys[1] or keys[1] in traps.values()
            or len(set(traps.values())) != len(traps)):
        raise ValueError('invalid pair: key check failed or outcomes collide')
    return {'family': family, 'seed': seed, 'primary': next(iter(traps)),
            'traps': traps, 'variants': {
                name: {'key': key, 'prompt': wording.format(condition=condition)
                       + '\nReply with only one integer.'}
                for name, key, condition in zip(('usual', 'changed'), keys, conditions)}}
