# Claude continuation review, 2026-11-17

Reviewed committed work through fe0b377 (74 verified) and preserved Claude's
uncommitted, verified Hard 13 and 14 records (76 declared). Their origin Taylor
conditions and Bezout counterexample proofs were also checked by the principal
reviewer. No reference files were edited.

Recovered independent solutions from Claude session
4c855d90-99ad-449a-a2f7-55a9e9ecda02, scratchpad/waveH1 and wave6; working copies
are in scratch/claude-nov17. Hard 15/16 use original OpenAI Solver A and Claude
Solver B. Medium 41/48 have separate Claude A1 and B1 solutions. New review
agents were unavailable because of a service limit; the principal Codex reviewer
completed the adversarial review directly. Current model version/effort are
unknown and are recorded as such, separately from historical Claude metadata.

| Record | Adversarial review and corrections |
|---|---|
| Hard 15 | Checked both directions of Youla parametrization, four internal maps, properness at infinity, and all three origin cases. Made V(infinity) != 0 admissibility explicit. Added RK45/Radau step-response checks at rtol=1e-10, atol=1e-12 alongside exact DC formulas. |
| Hard 16 | Checked the sum-norm bound for separately bounded perturbations, positive finite radius, strict endpoint, and stable inverse argument. No necessity claim is made. Frequency-grid norms in randomized checks are empirical support, not certified H-infinity norms; the universal guarantee follows analytically from the true norms. |
| Medium 41 | Checked error dynamics, separation, compensation sign, and the distinction between detectability and observability. Restored the omitted initial offset-estimate value. Replaced the DC informal argument with a determinant identity proving noncancellation even for singular F. Added a stable unobservable/unreachable plant mode and tight-tolerance RK45/Radau comparisons to expm. The initial verifier failed a claimed DC check because it sampled finite frequency; replaced that approximation with a direct stable closed-loop DC linear solve, without relaxing tolerances. |
| Medium 48 | Checked the full interconnection matrices and characteristic determinant, degree loss and negation of simultaneous reachability/observability. A and B use different gains in their second example; both are valid. Retained A's exact example, verified with rational ranks and polynomials rather than unreliable repeated-root numerical eigenvalues. |

The four individual verifiers must pass before promotion. The subsequent full
execution gate binds problem, final-answer and verifier hashes. Finite numerical
checks supplement proofs and do not establish universal mathematical claims.

All 80 scripts passed the first full run, but binding rejected CRLF warnings in
the four new records. They were normalized using the repository serializer and
the complete gate rerun; no mathematical check or evidence rule was weakened.

Next-batch review notes (not promoted): Medium 43's recovered drafts need
qualification for n=1 (no differentiation), finite-difference stencil-dependent
truncation order, and stochastic assumptions for any Kalman optimality claim.
Its finite-difference and Euler examples are historical solver evidence, not
current executable verification. Medium 51 also remains unverified.

Final release: all 80 attached verifier scripts passed the full evidence-binding gate, with zero validation errors and warnings. The four completed records passed 96 checks. Ruff is clean; 166 repository tests passed. Submission, disclosures, blind review packet and progress were regenerated. Reference hashes remain unchanged.
