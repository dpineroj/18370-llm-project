# Blind second-model solve: q2 d599

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
For the characteristic equation $1+KL(s)=0$ with $L(s)=\dfrac{1}{(s+1)(s+2)}$, consider only negative gains $K<0$. Claim: the whole real-axis segment $s<-2$ belongs to the root locus for $K<0$. Is the claim true or false?
````

## Response

**True.**

**Real-axis rule for K < 0.** When K is negative, a point on the real axis lies on the locus if an **even** number of real poles and zeros lie to its right. (This is the complementary locus, the opposite of the odd-count rule for K > 0.)

For any s < −2, both poles (−1 and −2) lie to the right. That is two poles, an even count, so the whole segment s < −2 is on the locus.

**Direct check.** Solve the characteristic equation for K:

$$K = -(s+1)(s+2)$$

For real s < −2, both factors are negative, so their product is positive and K < 0. Every point of the segment therefore corresponds to a valid negative gain:
- As s → −2⁻, K → 0⁻.
- As s → −∞, K → −∞.

The same reasoning shows that s > −1 is also on the K < 0 locus. The segment (−2, −1) is not, because it belongs to the K > 0 locus.
