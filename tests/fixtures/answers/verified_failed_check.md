---
id: "1.1.easy"
tier: easy
number: 1
answer_type: multi_part
status: verified
confidence: 0.9
solved_by:
- model: fixture-model
  version: '0'
  effort: null
  tools: []
verification:
  method: Synthetic test fixture, not a real verification.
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
  units: fail
  red_team: pass
  type_specific: n/a
  cross_problem: n/a
triage_rounds: 0
verify_script: verify/easy/01.py
evidence_hashes: {}
notes: ""
---

## Final Answer

(a) The closed-loop poles are at $s = -1 \pm j\sqrt{3}$, so $\zeta = 0.5$ and $\omega_n = 2$ rad/s.

(b) With $C = [1\ 0](sI - A)^{-1}$ the bracket-paren pattern sits inside math, and \$0 is an escaped dollar:

$$
G(s) = \frac{4}{s^2 + 2s + 4}, \qquad A = \begin{bmatrix} 0 & 1 \\ -4 & -2 \end{bmatrix}
$$

- Stable: yes
- Gain margin: $\infty$

## Working

Scratch notes may hold a [link](https://example.com) or ![image](x.png): Working is never submitted.

## Verification

Synthetic fixture.
