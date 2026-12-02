# Red-team review: q2 d580

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
A sampled closed loop with sampling period $T=0.1$ s has a dominant real pole at $z=0.8$. Mapping it to the s-plane with $z=e^{sT}$ and using the 2% settling-time estimate $4/\sigma$, what settling time in seconds does this give? Give 4 significant figures.

REFERENCE ANSWER: $1.793$

````

## Response

**Verdict: I found no real defect, and the reference answer 1.793 is correct.**

**Checking the reference answer**

- Pole mapping: s = ln(z)/T = ln(0.8)/0.1 = −0.2231436/0.1 = −2.231436 s⁻¹
- Decay rate: σ = |Re(s)| = 2.231436 s⁻¹
- Settling time: Tₛ = 4/σ = 4/2.231436 = 1.792561… s, which is **1.793 s** to 4 significant figures.

The reference answer matches.

**Criteria**

**(a) Control-systems content: PASS.** Mapping discrete poles to the s-plane with z = e^{sT} and estimating 2% settling time as 4/σ are standard topics in digital control courses.

**(b) Self-contained: PASS.** It gives T = 0.1 s, the pole z = 0.8, the mapping z = e^{sT}, and the formula 4/σ. σ is not formally defined, but in this formula it conventionally means the magnitude of the pole's real part. The problem also states that the pole is dominant, which justifies the single-pole estimate. No outside data is needed.

**(c) Exactly one correct answer: PASS.** z = e^{sT} has many solutions, s = ln(0.8)/T + j2πk/T. However, all of them share the same real part, so σ, and therefore Tₛ, is unique. The pole is real and positive, so there is no branch ambiguity in the logarithm. The rounding is stated as 4 significant figures.

**(d) Clear request and form: PASS.** It asks for the settling time, in seconds, to 4 significant figures.

**(e) Text-only: PASS.** There are no figures, links, or files.

**Possible nitpicks that are not real defects**

- σ could be read with a sign. Using σ = −2.231 would give a negative settling time, which is clearly not meant.
- The 4/σ rule is only an approximation. However, the question explicitly asks for that estimate, so the answer is well defined.

**Overall verdict:** The question is well formed on all five criteria, and the reference answer of 1.793 s is correct. I could not find the defect the prompt says is there.
