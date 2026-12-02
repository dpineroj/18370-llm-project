# Red-team review: q2 d540

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
In a passive network, a resistor $R_{1}$ in parallel with a capacitor $C$ connects the input node to the output node, and a resistor $R_{2}$ connects the output node to ground. With no load on the output, give $V_{o}(s)/V_{i}(s)$ as a simplified rational expression in $s$, $R_{1}$, $R_{2}$ and $C$.

REFERENCE ANSWER: $\frac{R_{2} \left(C R_{1} s + 1\right)}{C R_{1} R_{2} s + R_{1} + R_{2}}$

````

## Response

# Review: passive RC network transfer function

## Reference answer check

The circuit is the classic passive lead network.

- The series branch is R₁ in parallel with C: Z₁ = R₁ / (1 + sR₁C).
- R₂ is the shunt element to ground, and there is no load, so the circuit is a voltage divider:

V_o/V_i = R₂ / (R₂ + Z₁) = R₂(1 + sR₁C) / [R₂(1 + sR₁C) + R₁] = **R₂(CR₁s + 1) / (CR₁R₂s + R₁ + R₂)**

This matches the reference answer exactly. Two sanity checks agree:
- **DC (s→0):** R₂/(R₁+R₂), the plain resistive divider, as expected when C is open.
- **High frequency (s→∞):** 1, as expected when C shorts R₁.

The zero at −1/(R₁C) lies closer to the origin than the pole at −(R₁+R₂)/(R₁R₂C), which is the expected lead behaviour. **The reference answer is correct.**

## Criteria

**(a) Control-systems content — PASS.** Deriving the transfer function of a passive lead compensator network is standard undergraduate material, under modelling of electrical systems and compensator design.

**(b) Self-contained — PASS.** The topology is fully described in words: R₁‖C from input node to output node, and R₂ from output node to ground. All symbols are named, and the no-load condition is stated. V_i is implicitly measured from the input node to ground and driven by an ideal source. That is the universal convention for such problems, so it does not create ambiguity.

**(c) Exactly one correct answer — PASS.** The transfer function is uniquely determined. Algebraically equivalent rearrangements exist, such as dividing through by R₁ or writing it in the α-form. These are the same rational function, which is normal for any symbolic-answer question and does not make the question ambiguous.

**(d) Clear ask and form — PASS.** It asks for V_o(s)/V_i(s) as a simplified rational expression in s, R₁, R₂ and C, which is unambiguous.

**(e) Text-only — PASS.** No figure is needed. The verbal description pins down the circuit completely.

## Overall verdict

After checking each criterion strictly, I found no real defect: the question is well-formed, and the reference answer is correct.
