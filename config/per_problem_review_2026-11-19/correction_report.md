# Correction release and remaining proof obligations

The user authorized answer and verifier edits on2026-11-20. This supersedes
the earlier audit-only restriction for this correction pass. Reference files
remain immutable. No commit or push is included in this authorization.

## Corrected records

- Medium4: convolution bound holds almost everywhere for arbitrary L1 inputs.
- Medium17: ramp-control sign follows the sign of the reference.
- Medium29: approximate-identity estimate establishes sufficiency.
- Medium56: reduced overshoot is specific to the chosen parameters.
- Medium64: distinguish gain11 at unit frequency from local peak11.0139.
- Medium67: report sampled overshoot/resonance variation; remove unsupported
  inference of uniform damping from phase margin.
- Hard25: internal stability excludes the endpoint, not finite plant DC gain.
- Hard31: apply LaSalle on a compact invariant annulus excluding the origin.
- Hard39: include signed negative critical velocity and stabilizability distinction.
- Hard46: restrict cubic peak relation to the requested bandwidths; include
  the low-bandwidth counterexample to the universal statement.
- Hard49: state invertibility and transmission-zero assumptions for the optional
  state-space interpretation.
- Hard63: separate T(0)=1 normalization from |T(0)|=1 integrability requirement.
- Hard67: put the return-difference derivation into the submitted section.
- Hard69: put the outer-product singular-value derivation into that section.

## Regression evidence

Six verifier files strengthened. Five prior Final Answers are rejected by
in-memory substitution in check_old_answer_regressions.py, with failures
retained in old_answer_regression_results.json. These targeted text guards
catch the known regression and are NOT semantic proof checkers. Computational
counterexamples and root/magnitude checks accompany the guards.

All147 scripts passed on the first full run; binding correctly refused because
M4 changed during that run. The clean frozen-input rerun is recorded separately
in correction_gate_final.log. Final gate/build outcomes are appended below.

## What is not certified

The original147-question comparison was not a fully blind experiment; M22-23
were written after reading submitted answers. A static inventory finds only6
scripts with recognized calls to the submitted-answer reader. This count does
not detect every possible custom binding method and does not measure proof
coverage. Most executable checks cannot certify every assertion in the prose.
Numerical sampling is not a proof over a continuous domain.

Therefore this release does not certify147/147 independently proven correct.
Inherited verified statuses record the repository's evidence gate, not a new
universal proof guarantee. A fresh source-only manifest and instructions cover
all147 for an independently documented pass; its unchecked fields accurately
indicate that this stricter new pass has not been performed. Course convention
and plot-format grading questions also remain outside executable verification.

Historical audit reports and baseline hashes are retained, not rewritten to
pretend the corrected submission was the original audited file.

## Final validation outcome

Clean frozen-input gate passed147/147 scripts and rebound evidence hashes.
Subsequent schema/evidence validation: zero errors and zero warnings.
Ruff passes for all six changed verifiers; git diff --check passes.
Build regenerated147 answer blocks; model disclosures, cross-model packet
and progress counts regenerated. Source course files unchanged.
No commit or push performed. The stronger independent-proof goal remains
unfulfilled for the reasons above; the correction pass itself is complete.
