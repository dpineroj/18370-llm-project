# Red-team review: q2 d459

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
The plant $G(s)=\dfrac{10(s+3)}{(s+4)(s+7)}$ is placed in negative feedback with a unity sensor $H(s)=1$, so $Y(s)/R(s)=G/(1+GH)$. Claim: the zeros of $Y(s)/R(s)$ are exactly the zeros of $G(s)$. Is the claim true or false? Answer true or false.

REFERENCE ANSWER: true

````

## Response

# Review: closed-loop zeros question

**Overall verdict: No real defect found. The question is well-formed and the reference answer "true" is correct.** The prompt says it is malformed, but I checked strictly and found nothing that fails a criterion.

## Verifying the reference answer

$$\frac{Y}{R}=\frac{G}{1+G}=\frac{10(s+3)}{(s+4)(s+7)+10(s+3)}=\frac{10(s+3)}{s^2+21s+58}$$

- **Zeros of $G$:** $s=-3$ (finite). With relative degree 1, there is also one zero at infinity.
- **Zeros of $T$:** We need to check whether the denominator cancels the numerator at $s=-3$. It gives $9-63+58=4\neq 0$, so there is no cancellation. The only finite zero is $s=-3$, and the relative degree is still 1, so the zero at infinity matches too.
- **General reason:** With unity feedback, $T=N_G/(D_G+N_G)$. A common root of $N_G$ and $D_G+N_G$ would also have to be a root of $D_G$. That would mean $G$ had a pole-zero cancellation, which it doesn't.

The zero sets match exactly, so **"true" is correct**.

## Criteria

**(a) Control-systems content: PASS.** Closed-loop zeros under unity negative feedback are a standard topic in undergraduate controls.

**(b) Self-contained: PASS.** $G(s)$, $H(s)=1$, the negative-feedback sign, and the closed-loop formula $G/(1+GH)$ are all given. Nothing else is needed.

**(c) Exactly one correct answer: PASS.** I considered whether "exactly" could be read two ways:
- The finite zeros match.
- No cancellation occurs.
- Counting multiplicity or zeros at infinity doesn't change the result.

So the answer is unambiguously "true."

**(d) Clear ask and form: PASS.** It asks for a true/false judgment of a precisely stated claim and says "Answer true or false."

**(e) Text-only: PASS.** There is no figure, link, or file. Everything is in the text.

## Optional note (not a defect)

The question is fairly easy because unity feedback always preserves the zeros of $G$ when $G$ has no pole-zero cancellation. To make it more discriminating, you could use a non-unity $H(s)$ with poles, since the poles of $H$ then become closed-loop zeros. As written, though, it is valid.
