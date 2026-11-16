"""Verify 1.26.medium: root locus of A - kBC.

Claims: char poly s^2 + (3-k) s + k; eigenvalues ((k-3) +- sqrt((k-1)(k-9)))/2;
repeated at k=1 (s=-1) and k=9 (s=3); imaginary-axis crossing at k=3, s=+-j sqrt(3);
stable for 0 < k < 3; complex branch on circle |s-1| = 2; at k=12: (9 +- sqrt(33))/2.
"""

import pathlib
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from scipy.optimize import brentq  # noqa: E402

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _check import Checks  # noqa: E402

c = Checks("1.26.medium")
A = np.array([[0, 1], [0, -3]], float)
B = np.array([[-1], [4]], float)
C = np.array([[1, 0]], float)
eig = lambda k: np.linalg.eigvals(A - k * B @ C)  # noqa: E731

ks = np.linspace(0, 12, 120001)
ok = all(np.allclose(np.poly(A - k * B @ C), [1, 3 - k, k]) for k in ks[::997])
c.check("characteristic polynomial s^2 + (3-k)s + k (sampled k)", ok)
claim = lambda k: np.sort_complex(np.array([((k - 3) + np.sqrt(complex((k - 1) * (k - 9)))) / 2,  # noqa: E731
                                            ((k - 3) - np.sqrt(complex((k - 1) * (k - 9)))) / 2]))
c.check("closed-form eigenvalues match numeric eig on 600 k values",
        all(np.allclose(np.sort_complex(eig(k)), claim(k), atol=1e-6) for k in ks[::200]))

gap = np.array([abs(np.diff(eig(k))[0]) for k in ks])
mins = [ks[i] for i in range(1, len(ks) - 1) if gap[i] < gap[i - 1] and gap[i] <= gap[i + 1] and gap[i] < 1e-2]
c.check("repeated roots only near k = 1 and k = 9", np.allclose(sorted(set(np.round(mins, 3))), [1, 9], atol=1e-3),
        str(sorted(set(np.round(mins, 4)))))
c.check("double roots: k=1 -> s=-1, k=9 -> s=3", np.allclose(eig(1.0), -1, atol=1e-6) and np.allclose(eig(9.0), 3, atol=1e-3))

mr = np.array([eig(k).real.max() for k in ks])
idx = np.nonzero(np.sign(mr[1:-1]) != np.sign(mr[2:]))[0] + 1
cross = [brentq(lambda k: eig(k).real.max(), ks[i], ks[i + 1]) for i in idx]
c.check("exactly one sign change of max Re for k > 0, at k = 3", len(cross) == 1 and abs(cross[0] - 3) < 1e-9,
        str(cross))
c.check("crossing point s = +- j sqrt(3)", np.allclose(sorted(eig(3.0).imag), [-np.sqrt(3), np.sqrt(3)]))
c.check("stable for all sampled 0 < k < 3, unstable for 3 < k <= 12",
        (mr[(ks > 0) & (ks < 3 - 1e-6)] < 0).all() and (mr[ks > 3 + 1e-6] > 0).all())
cplx = [k for k in np.linspace(1.01, 8.99, 300)]
c.check("complex branch lies on |s - 1| = 2", all(np.allclose(abs(eig(k) - 1), 2) for k in cplx))
c.check("k = 12: eigenvalues (9 +- sqrt 33)/2", np.allclose(np.sort(eig(12.0).real), [(9 - np.sqrt(33)) / 2, (9 + np.sqrt(33)) / 2]))

out = pathlib.Path(__file__).parent / "plots"
out.mkdir(exist_ok=True)
E = np.array([eig(k) for k in ks[::20]])
plt.figure(figsize=(6, 5))
plt.plot(E.real, E.imag, ".", ms=1)
for k, lab in [(1, "k=1"), (3, "k=3"), (9, "k=9"), (12, "k=12")]:
    plt.plot(eig(k).real, eig(k).imag, "o")
    plt.annotate(lab, (eig(k).real[0], eig(k).imag[0]))
plt.axvline(0, color="k", lw=0.5)
plt.axhline(0, color="k", lw=0.5)
plt.xlabel("Re s")
plt.ylabel("Im s")
plt.title("Medium 26: eig(A - kBC), 0 <= k <= 12")
plt.savefig(out / "26_root_locus.png", dpi=120)
c.check("plot saved to verify/medium/plots/26_root_locus.png", (out / "26_root_locus.png").is_file())
c.finish()
