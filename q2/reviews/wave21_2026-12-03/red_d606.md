# Red-team review: q2 d606

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
A unity negative-feedback loop has a stable plant with DC gain 99 and a controller with constant gain 1. The plant's DC gain then drops by 10%, and the loop remains stable. By what percentage does the closed-loop DC gain change? Give the exact value, negative for a decrease.

REFERENCE ANSWER: $- \frac{100}{901}$

````

## Response

# Review: closed-loop DC gain sensitivity question

## Verifying the answer

- **Original loop gain:** L(0) = 1 · 99 = 99, so the closed-loop DC gain is T₀ = 99/100 = 0.99.
- **After a 10% drop:** the plant DC gain becomes 89.1, so T₁ = 89.1/90.1 = 891/901 ≈ 0.988901.
- **Relative change:** (T₁ − T₀)/T₀ = (891·100)/(901·99) − 1 = 900/901 − 1 = −1/901.
- **As a percentage:** −100/901 % ≈ −0.111%.

As a cross-check, the sensitivity function at DC is S(0) = 1/(1 + L(0)) = 1/100. For a −10% plant change, the first-order estimate is about −0.1%. The exact value, −0.111%, is consistent with that.

**The reference answer −100/901 is correct.** It is a percentage, as the question asks.

## Criteria

**(a) Control-systems content: PASS.** This is a standard exercise on feedback desensitization and the sensitivity function from a typical undergraduate controls course.

**(b) Self-contained: PASS.** The question gives everything needed:
- the loop structure (unity, negative feedback)
- the controller (constant gain 1)
- the plant DC gain (99)
- the perturbation (−10%)
- stability before and after the change, so the final-value / DC-gain interpretation is valid

No transfer-function details beyond the DC gain are needed.

**(c) Exactly one correct answer: PASS.**
- "Drops by 10%" can only mean 99 → 89.1.
- "Percentage change" is the standard relative change (new − old)/old × 100.
- "Percentage points" would also give the same number, because 100·(T₁ − T₀) = −0.0010989… × 100 = −0.10989…, which is not −100/901. So that reading is distinct, but it is not a natural reading of "by what percentage does the gain change." The question asks for the percentage change of a gain, not the difference of two percentages.
- The answer is unique.

**(d) Clearly states what is asked and in what form: PASS.** It asks for the percentage change, as an exact value, with the sign convention stated (negative for a decrease).

**(e) Answerable purely in text: PASS.** No figure, link or file is referenced or needed.

## Reference answer

**Correct.** −100/901 (percent) is the exact value. One cosmetic point: writing it as −100/901 % would make the unit explicit. The question already says "percentage," so this is not a defect.

## Overall verdict

After checking every criterion, I found no real defect. The question is well-formed and the reference answer −100/901 % is correct.
