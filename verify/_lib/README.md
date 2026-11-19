# Verification helpers

Read `config/conventions.md` before deriving or verifying a result.

- `loops.assert_internally_stable(P,C)` supports proper, continuous-time SISO
  negative feedback. It tests the full retained closed-loop state matrix before
  minimalizing S, PS, CS and T. Pass physical state-space realizations to preserve
  hidden modes. Improper ideal differentiators and delay systems need dedicated
  analysis; this helper does not approximate them silently.
- `falsify.find_counterexample(claim,cases)` searches a bounded set including
  nonminimum-phase zeros, Jordan blocks, hidden modes and integrators. Supply
  problem-specific gain boundaries. No counterexample found is not a proof.
- `statespace.assert_similarity_invariant(...)` tests z=T x through transfer and
  exponential-response comparisons. `assert_perturbations_rejected` rejects an
  empty audit and checks each nonzero coefficient, including any normalization
  factors supplied by the caller. Finite perturbations do not prove every possible
  alteration will be detected.
- `numerics.integrate_twice` fixes RK45/Radau solver tolerances to rtol=1e-10,
  atol=1e-12 and checks finite-grid agreement and successful completion.
  `exact_endpoint` refuses floating endpoints and incomplete symbolic roots;
  the caller must classify roots and prove the intervening stability interval.
- `answer.check_final_answer_numbers(c, tier, number, expected)` parses the
  current answer record's `## Final Answer` and checks that computed numeric
  values are actually present in the submitted text. Use it when a verifier
  derives numeric coefficients, margins or endpoints that could be mistyped in
  the answer file.

Existing bespoke verifiers are not automatically rewritten to use these helpers.
AST lint and hashes detect specific governance failures, not every circular or
incorrect mathematical check. Independent derivation and adversarial review remain
required.
