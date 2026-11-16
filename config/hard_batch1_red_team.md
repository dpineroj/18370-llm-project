# Hard 1-8 adversarial review

Date: 2026-11-16. Reviewer: independent Codex agent context assigned by the
principal agent. Exact current runtime model/version and effort are unavailable
to this review; no model-diversity claim is made.

Review premise: assume each solution contains at least one error and attempt
to find it. Read config/conventions.md, all eight problem transcriptions and
answer drafts, and visually compared the statements with rendered course
pages problems/_pages/page-27.png and page-28.png. Reviewed analytical
arguments, requested deliverables, and the fact that only Final Answer is
submitted. No verifier scripts were executed or certified by this reviewer.

| Problem | Analytical and deliverable audit |
| --- | --- |
| Hard 1 | Stable rational partial fractions give integrable polynomial-exponential terms, including repeated poles. Strict properness removes Dirac feedthrough. Fourier triangle inequality gives the claimed sharp bound; zero transfer is harmless. Initially Final omitted the proof. Reread corrected Final: integrability and Fourier arguments now included; issue resolved. |
| Hard 2 | Feedthrough 1/4 and ordinary impulse mass 7/4 sum to induced gain 2. The causal constant input has output norm 2 even though its response has no finite-time maximum. Both requested deliverables present. |
| Hard 3 | Normalization proves the ball-to-sphere bound without supremum attainment. Zero vector and nonempty sphere are addressed. Initially Final omitted the normalization step. Reread corrected Final: normalization, zero case, and finiteness now explicit; issue resolved. |
| Hard 4 | Stable strictly proper counterexample with a=1/2 gives individual norms 1 and cascade norm sqrt(2). The repeated cascade pole and L2 impulse norm calculation are correct. |
| Hard 5 | Feedback signs and plant-input disturbance location give H_d=1/(10s+1+k). Induced L2-to-L-infinity gain is 1/sqrt(20(1+k)). Inclusive bounds k>=4 and k>=9 yield minimum 9. Static controller adds no hidden modes. Causal truncated time-reversed impulses justify necessity without assuming an attained maximum. |
| Hard 6 | Coprime polynomial characteristic determinant is nonzero on the imaginary axis under internal stability. The disturbance numerator N_p D_c gives precisely the sum of zero orders; simultaneous plant-zero/controller-pole cancellation would contradict internal stability. Initially requested multiplicity treatment appeared only in Working. Reread corrected Final: multiplicity, sinusoidal asymptotics, and identically-zero-plant caveat now explicit; issue resolved. |
| Hard 7 | Fixed controller 2 stabilizes the complete first-order realization while the plant pole crosses zero. At alpha=1/2 the plant has zero strictly RHP poles, despite an imaginary-axis pole. Endpoint and internal transfer claims checked. |
| Hard 8 | Under the expressly stated proper real-rational LTI scope, sD+N and sD-N have equal positive leading coefficients and opposite constant terms. Hurwitz necessity excludes both signs; N(0)=0 leaves a zero root. Dynamic controllers, integrators, and internal modes are covered. |

Disposition: the three identified submission omissions in Hard 1, 3 and 6
are resolved after rereading their updated Final Answer sections. No remaining
analytical or deliverable defect was found in this review. This is a bounded
adversarial review, not a proof that no error exists. Independent numerical
verification, evidence hashes, validation, and status promotion remain the
principal agent's responsibility. No q1 entry or verifier was edited here.
