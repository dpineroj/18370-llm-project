"""Continuous-time proper SISO negative-feedback stability checks."""

import control as ct
import numpy as np


def assert_internally_stable(P, C, *, tol=1e-9):
    """Check retained state modes AND minimal S, PS, CS, T.

    Pass physical StateSpace objects when hidden modes matter. A transfer
    function cannot reveal states already discarded before this call.
    Improper, discrete-time and MIMO inputs are deliberately rejected.
    Returns the four reduced transfer functions after all checks pass.
    """
    p, c = ct.ss(P), ct.ss(C)
    for system in (p, c):
        static_unspecified = system.nstates == 0 and system.dt is None
        if system.ninputs != 1 or system.noutputs != 1 or not (
            ct.isctime(system, strict=True) or static_unspecified
        ):
            raise ValueError("requires continuous-time proper SISO systems")
    dp, dc = p.D.item(), c.D.item()
    d = 1 + dp * dc
    if not np.isfinite(d) or abs(d) <= tol:
        raise AssertionError("feedback algebraic loop is singular or numerically near singular")
    acl = np.block(
        [
            [p.A - p.B @ (dc * p.C) / d, p.B @ c.C / d],
            [-c.B @ p.C / d, c.A - c.B @ (dp * c.C) / d],
        ]
    )
    poles = np.linalg.eigvals(acl)
    if not np.all(np.isfinite(poles)) or not np.all(poles.real < -tol):
        raise AssertionError(f"retained closed-loop modes are not strictly stable: {poles}")
    pt, ctf = ct.tf(P), ct.tf(C)
    sensitivity = ct.feedback(ct.tf([1], [1]), pt * ctf)
    gang = {
        "S": sensitivity,
        "PS": pt * sensitivity,
        "CS": ctf * sensitivity,
        "T": pt * ctf * sensitivity,
    }
    for name, transfer in gang.items():
        reduced = ct.minreal(transfer, tol=tol, verbose=False)
        roots = ct.poles(reduced)
        if not np.all(np.isfinite(roots)) or not np.all(roots.real < -tol):
            raise AssertionError(f"{name} has unstable/boundary poles: {roots}")
        gang[name] = reduced
    return gang
