---
id: "1.1.easy"
tier: easy
number: 1
answer_type: multi_part
status: verified
confidence: 0.75
solved_by:
- model: fixture-model
  version: '0'
  effort: high
  tools:
  - python
verification:
  method: 'Synthetic fixture: checks \frac, \\, $ and $$ survive load, save and build.'
  agrees: true
topics: []
twists: []
deliverables_count: null
checks:
  ab_agree: pass
  deliverables: pass
  twists: n/a
  conventions: pass
  limiting_cases: n/a
  units: n/a
  red_team: pass
  type_specific: n/a
  cross_problem: n/a
triage_rounds: 0
verify_script: verify/easy/01.py
evidence_hashes: {}
notes: |-
  Backslashes in YAML: \zeta, \omega_n, \frac{1}{s+1}, \\ and \$.
  Second line: 'single' and "double" quotes, a colon: here, and # hash.
---

## Final Answer

The closed-loop transfer function is

$$
T(s) = \frac{\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}
$$

with $\zeta = 0.5$, $\omega_n = 2\ \text{rad/s}$, $\angle G(j\omega) = -\tan^{-1}(\omega/2)$ and

$$
A = \begin{bmatrix} 0 & 1 \\ -\omega_n^2 & -2\zeta\omega_n \end{bmatrix}, \quad
x(t) = e^{At}x_0 \;\Rightarrow\; \lim_{t\to\infty} x(t) = 0.
$$

Unicode survives too: ζ = ½, and an escaped dollar \$5 is plain text.

## Working

Literal sequences that must not be interpreted: \n \t \\ \x41 é %s {0} $$ $.

## Verification

Synthetic fixture.
