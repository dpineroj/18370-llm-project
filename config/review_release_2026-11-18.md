# Review corrections release: 2026-11-18

Baseline: 8fd38e2, following the pull that declared 147/147 verified.
The inherited working tree contained 64 modified answer records, 24 modified
verifiers, and 30 changed Final Answer sections. This release preserves those
corrections and historical solver attribution. Existing reference files are unchanged.

## Evidence scope

The release audit inspected the record-level re-check notes, compared corrected
answers with their prior versions, and checked the associated executable evidence.
The Hard 17-72 notes explicitly identify the original Gemini work as single pass
without committed Solver B/red-team artifacts, and attribute subsequent blind
re-checks to Claude Opus 5.5. These are recorded historical claims; this release
does not independently authenticate those model sessions or rederive all proofs.
Medium re-check attribution was added to solved_by where the Verification section
explicitly identifies Claude. Medium 67's inherited corrections lack a separately
attributed review narrative; that limitation remains explicit.

The current OpenAI assistant is recorded for release evidence/metadata maintenance,
not as an independent blind solver. Its exact model version and effort are unknown.
No new mathematical confidence ratings or independent-review passes were invented.
Historical pass counts in older Verification paragraphs refer to those older runs.

## Release fixes

- Verifier subprocesses now explicitly encode stdout/stderr as UTF-8, matching
  the existing UTF-8 reader. Previously Medium 51/64/66/67 crashed printing the
  approximation symbol under Windows cp1252. Regression tests cover inherited
  legacy encoding, lossless mathematical symbols, and rejection of FAIL output.
- Hard 68's brentq import moved to its normal import block; no math changed.
- Generated empty figure-note lines no longer contain trailing whitespace.
- All modified answer records are serialized as UTF-8 with LF line endings.

## Remaining verification scope

The user will assign a final independent mathematical verification after release.
Executable checks and matching hashes are not a proof of 147 correct answers.
Earlier limitations for Easy 6, Medium 52/57 and Hard 1-8 remain documented in
the historical handoff; this release does not claim those were independently resolved.
The generated blind packet prioritizes low-confidence and figure-dependent records;
it is a review selection, not a correctness certificate.

## Reviewed record inventory

| Record | Final Answer changed from baseline | Review evidence |
|---|---|---|
| 1.17.hard | no (metadata/review only) | Claude re-check recorded in answer |
| 1.18.hard | no (metadata/review only) | Claude re-check recorded in answer |
| 1.19.hard | no (metadata/review only) | Claude re-check recorded in answer |
| 1.20.hard | no (metadata/review only) | Claude re-check recorded in answer |
| 1.21.hard | no (metadata/review only) | Claude re-check recorded in answer |
| 1.22.hard | no (metadata/review only) | Claude re-check recorded in answer |
| 1.23.hard | yes | Claude re-check recorded in answer |
| 1.24.hard | yes | Claude re-check recorded in answer |
| 1.25.hard | yes | Claude re-check recorded in answer |
| 1.26.hard | no (metadata/review only) | Claude re-check recorded in answer |
| 1.27.hard | yes | Claude re-check recorded in answer |
| 1.28.hard | no (metadata/review only) | Claude re-check recorded in answer |
| 1.29.hard | no (metadata/review only) | Claude re-check recorded in answer |
| 1.30.hard | yes | Claude re-check recorded in answer |
| 1.31.hard | yes | Claude re-check recorded in answer |
| 1.32.hard | no (metadata/review only) | Claude re-check recorded in answer |
| 1.33.hard | yes | Claude re-check recorded in answer |
| 1.34.hard | no (metadata/review only) | Claude re-check recorded in answer |
| 1.35.hard | no (metadata/review only) | Claude re-check recorded in answer |
| 1.36.hard | no (metadata/review only) | Claude re-check recorded in answer |
| 1.37.hard | no (metadata/review only) | Claude re-check recorded in answer |
| 1.38.hard | no (metadata/review only) | Claude re-check recorded in answer |
| 1.39.hard | yes | Claude re-check recorded in answer |
| 1.40.hard | yes | Claude re-check recorded in answer |
| 1.41.hard | no (metadata/review only) | Claude re-check recorded in answer |
| 1.42.hard | no (metadata/review only) | Claude re-check recorded in answer |
| 1.43.hard | yes | Claude re-check recorded in answer |
| 1.44.hard | no (metadata/review only) | Claude re-check recorded in answer |
| 1.45.hard | yes | Claude re-check recorded in answer |
| 1.46.hard | no (metadata/review only) | Claude re-check recorded in answer |
| 1.47.hard | no (metadata/review only) | Claude re-check recorded in answer |
| 1.48.hard | yes | Claude re-check recorded in answer |
| 1.49.hard | no (metadata/review only) | Claude re-check recorded in answer |
| 1.50.hard | yes | Claude re-check recorded in answer |
| 1.51.hard | no (metadata/review only) | Claude re-check recorded in answer |
| 1.52.hard | no (metadata/review only) | Claude re-check recorded in answer |
| 1.53.hard | no (metadata/review only) | Claude re-check recorded in answer |
| 1.54.hard | no (metadata/review only) | Claude re-check recorded in answer |
| 1.55.hard | yes | Claude re-check recorded in answer |
| 1.56.hard | yes | Claude re-check recorded in answer |
| 1.57.hard | yes | Claude re-check recorded in answer |
| 1.58.hard | no (metadata/review only) | Claude re-check recorded in answer |
| 1.59.hard | no (metadata/review only) | Claude re-check recorded in answer |
| 1.60.hard | no (metadata/review only) | Claude re-check recorded in answer |
| 1.61.hard | yes | Claude re-check recorded in answer |
| 1.62.hard | no (metadata/review only) | Claude re-check recorded in answer |
| 1.63.hard | yes | Claude re-check recorded in answer |
| 1.64.hard | yes | Claude re-check recorded in answer |
| 1.65.hard | no (metadata/review only) | Claude re-check recorded in answer |
| 1.66.hard | no (metadata/review only) | Claude re-check recorded in answer |
| 1.67.hard | no (metadata/review only) | Claude re-check recorded in answer |
| 1.68.hard | yes | Claude re-check recorded in answer |
| 1.69.hard | no (metadata/review only) | Claude re-check recorded in answer |
| 1.70.hard | yes | Claude re-check recorded in answer |
| 1.71.hard | yes | Claude re-check recorded in answer |
| 1.72.hard | no (metadata/review only) | Claude re-check recorded in answer |
| 1.51.medium | yes | Claude re-check recorded in answer |
| 1.53.medium | yes | Claude re-check recorded in answer |
| 1.54.medium | yes | Claude re-check recorded in answer |
| 1.56.medium | yes | Claude re-check recorded in answer |
| 1.58.medium | yes | Claude re-check recorded in answer |
| 1.64.medium | yes | Claude re-check recorded in answer |
| 1.66.medium | yes | Claude re-check recorded in answer |
| 1.67.medium | yes | Inherited correction; separate reviewer attribution absent |

## Release validation

All 147 verifier scripts passed through the normal runner with UTF-8 subprocess output; the full gate bound current evidence hashes and reported zero errors and warnings. All 168 pytest tests passed (30 existing dependency deprecation warnings); Ruff is clean. Generated submission, disclosures, review packet and progress are synchronized. The generated build directory remains ignored by Git and is reproducible from the committed records. Final independent mathematical verification is pending user assignment.
