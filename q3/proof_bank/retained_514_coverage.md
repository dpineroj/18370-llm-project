# Retained Q3 question coverage

December 3, 2026. Independent Codex review of the retained portion of the working bank. The 514-entry export ends with one newline after the topic of Q3-514. Removing the blank separator immediately before Q3-515 recovers the December 2 snapshot byte for byte. Its SHA-256 is `f7e909dc1df4128ff52b577d0d8202a29aaba46956c6843e68102ea5f7ff7fee`.

## Coverage by question text

I compared complete question fields in UTF-8 with normalized line endings and omitted only the blank field separators. For combined Q3-003 through Q3-502, subtracting two from each ID identifies the corresponding standalone question. All 499 comparisons except Q3-097 match. The 500-question standalone export has SHA-256 `2fdc95c366951637256fe80bd419b9775352f9a693a8bc814b151f60a899d0b1`. Its recorded independent Sonnet review passed all five criteria on each question. For combined Q3-001 and Q3-002, the current complete question fields occur verbatim in the accepted d101 and d105 records respectively. Each accepted record contains five passing well-formedness marks. This yields 501 exact matches with applicable evidence.

## Independent checks of the thirteen unmatched questions

For each question I considered (a) course control content, (b) sufficient data and conventions, (c) one gradeable answer, (d) explicit requested deliverables and (e) text-only solvability. The table identifies the decisive calculation for each finding.

| ID | a | b | c | d | e | Independent check |
|---|---|---|---|---|---|---|
| 097 | Pass | Fail | Fail | Pass | Pass | The setup gives unknown constant bias. “Under bias-free stable gains” can specify gains that stabilize the bias-free loop or specify a run with zero bias. For a=0 and b=k=l=p=1, e(0)=d=1, x(0)=0, both diagonal rates equal -1, yet e stays 1 and x=exp(-t)-1. The key gives -t exp(-t), which requires d=0. Explicitly specifying d=0 for this run resolves the readings. |
| 503 | Pass | Pass | Pass | Pass | Pass | The modulus condition fixes frequency sqrt(8) and the phase gives a unique first crossing. The reversed characteristic cannot have a right-half-plane zero by the modulus bound 7>3. |
| 504 | Pass | Pass | Pass | Pass | Pass | Two monic characteristic polynomials have opposite constant terms. Strict stability requires both positive. |
| 505 | Pass | Pass | Pass | Pass | Pass | The stable resolvent gives numerator 1+s², which vanishes only at the specified positive frequency 1. Else the sinusoidal input is unique. |
| 506 | Pass | Pass | Pass | Pass | Pass | The variation-of-constants interval of feasible initial states at time T is closed with endpoints ±U(1-exp(-aT))/a. Comparing its endpoints with x(0) settles all regimes. |
| 507 | Pass | Pass | Pass | Pass | Pass | The posterior variance is a deterministic function of the latest run of losses. The geometric series for its mean converges precisely for p>3/4. |
| 508 | Pass | Pass | Pass | Pass | Pass | The terminal output is the inner product against (-t,1), of squared norm 4/3. Projection gives a unique minimizing equivalence class. |
| 509 | Pass | Pass | Pass | Pass | Pass | Antisymmetric plant gain vanishes at +1 so the corresponding constant target component must vanish. Both unit symmetric directions are achievable with the stated stable inverse. |
| 510 | Pass | Pass | Pass | Pass | Pass | The sector bounds the nonlinear potential between zero and L x²/2. For L<k the zero-dissipation invariant set is trivial. The linear endpoint law cancels the restoring spring for L≥k. |
| 511 | Pass | Pass | Pass | Pass | Pass | Integrating the held input gives a scalar multiplier. The longest interval has the largest absolute multiplier and can be repeated indefinitely, certifying necessity at equality. |
| 512 | Pass | Pass | Pass | Pass | Pass | Stationarity fixes the second Riccati row. The three remaining scalar equations fix both weights and the remaining entry. Nonnegativity gives the closed feasibility boundary. |
| 513 | Pass | Pass | Pass | Pass | Pass | Reality fixes both roots of the monic quadratic residual. On the unit circle its magnitude is twice the absolute cosine difference, giving the stated first-order coefficient. |
| 514 | Pass | Pass | Pass | Pass | Pass | Singular values of the exponential shear give log gain equal to -t+asinh(ct/2). Its derivative is strictly decreasing for positive t and decides uniqueness including c=2. |

The resulting retained coverage is 514/514. Of these 513 pass all five criteria and Q3-097 requires clarification before a blanket pass can be recorded. The bank was left intact. This check contributes evidence about question wording and concerns only the 514-entry prefix.

Historical sources are [the 500-question review](review_2026-12-01.md), [the sensor item](../items/d101.md), and [the Nyquist item](../items/d105.md).

## Authorized correction and final retained verdict

The corrected Q3-097 explicitly sets d=0 for this experiment and defines the signed initial error. I independently rechecked it in isolation. The error now obeys e'=-pe and supplies the unique plant forcing -bk e. The convolution of two equal rates gives the keyed -bk e(0)t exp(-pt), including zero coupling. The revised question passes (a) through (e). This closes the ambiguity above.

After the authorized edit, all 514 retained questions have passing wording coverage. The updated retained-prefix SHA-256, including one final LF after the topic of Q3-514, is `af9504a08ac28660183e1c93432abb48367e9453e3fe2dbe291969104e35b21d`. The earlier prefix hash and counterexample document the superseded version.
