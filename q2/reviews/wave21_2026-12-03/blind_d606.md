# Blind second-model solve: q2 d606

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
A unity negative-feedback loop has a stable plant with DC gain 99 and a controller with constant gain 1. The plant's DC gain then drops by 10%, and the loop remains stable. By what percentage does the closed-loop DC gain change? Give the exact value, negative for a decrease.
````

## Response

**The closed-loop DC gain changes by exactly −100/901 %, which is about −0.111 %.**

1. With unity negative feedback and a controller gain of 1, the closed-loop DC gain is T(0) = G/(1+G), where G is the plant's DC gain.

2. Original closed-loop gain:
 T₀ = 99/100 = 0.99

3. After the 10 % drop, G = 89.1, so:
 T₁ = 89.1/90.1

4. Relative change:
 T₁/T₀ − 1 = 89.1/(90.1 × 0.99) − 1 = 89.1/89.199 − 1 = −0.099/89.199 = −1/901

5. As a percentage, that is −100/901 % ≈ −0.111 %.

The 10 % drop in plant gain changes the closed-loop gain by only about 0.11 %. That is roughly 1/(1+G) = 1/100 of the plant's change, because the feedback reduces sensitivity to plant variation.
