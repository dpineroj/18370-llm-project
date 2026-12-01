# Red-team review: q2 d510

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
You are reviewing a question written for an undergraduate control-systems course project. This question is malformed in at least one way; find it. Check it strictly against each criterion: (a) it is control-systems content from such a course; (b) it is completely self-contained, with every parameter, transfer function and convention given; (c) it has exactly one mathematically correct answer up to stated rounding; (d) it states clearly what is asked and in what form; (e) it is answerable purely in text, with no figure, image, link or file. Also check the stated reference answer and say whether it is correct. For each criterion give PASS or FAIL with concrete reasoning, then a one-line overall verdict. If you find no real defect after checking, say so plainly rather than inventing one.

QUESTION:
Claim: the zero-order-hold discretization $G(z)$ of every minimum-phase continuous-time plant $G(s)$ is minimum phase (all zeros of $G(z)$ strictly inside the unit circle) for every sampling period $T>0$. Is the claim true or false? Answer true or false.

REFERENCE ANSWER: false

````

## Response

# Review: ZOH discretization and minimum phase (true/false)

**Overall verdict:** I found no real defect. The question is well-formed, and the reference answer "false" is correct.

## Checking the reference answer

The claim is false. The standard result is the sampling-zeros result of Åström, Hagander & Sternby (1984). For a plant with relative degree $r$, ZOH sampling adds $r-1$ extra zeros. As $T\to 0$, these zeros approach the roots of the Euler–Fröbenius polynomials. For $r\ge 3$, some of those roots lie outside the unit circle.

**Exact counterexample, $G(s)=1/s^3$.** It has no finite zeros, so the minimum-phase condition on zeros holds trivially. Its ZOH discretization is

$$G(z)=\frac{T^3(z^2+4z+1)}{6(z-1)^3}.$$

The zeros are $z=-2\pm\sqrt3$, which is about $-0.268$ and $-3.732$. The second zero lies outside the unit circle, and this holds for every $T>0$.

**Example that also has stable poles, $G(s)=1/(s+1)^3$.** For small $T$, the sampling zeros approach $-2\pm\sqrt3$. So for small enough $T$, one zero lies outside the unit circle.

**Even relative degree 2 fails the strict condition.** For $1/s^2$, the ZOH model is $\frac{T^2(z+1)}{2(z-1)^2}$. Its zero is $z=-1$, which is on the unit circle, not strictly inside.

So the claim fails, and **the reference answer "false" is correct.**

## Criteria

**(a) Control-systems content: PASS.** ZOH discretization, sampled-data zeros and minimum-phase behaviour are standard topics in an undergraduate digital-control unit.

**(b) Self-contained: PASS.** The question defines minimum phase for $G(z)$ explicitly: all zeros strictly inside the unit circle. It does not define minimum phase for $G(s)$. However, the usual definitions are "zeros in the open LHP" or that condition plus stable poles. The counterexample $1/(s+1)^3$ meets either definition, so this gap cannot change the answer. No numerical parameters are needed.

**(c) Exactly one correct answer: PASS.** A universal claim is refuted by one counterexample, and the counterexamples above are exact. "False" is the only defensible answer under any standard convention.

**(d) Clear task and answer form: PASS.** The question asks whether the claim is true or false and says to answer "true or false."

**(e) Text-only: PASS.** No figure, link or file is needed.

**Overall:** No real defect. All five criteria pass, and the reference answer "false" is correct (e.g., $1/s^3$ has a sampled zero at $-2-\sqrt3$ for every $T$).
