# Blind second-model solve: q3 d138

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
A plant with state $x=(z,v,b)^T$ has $\dot z=v$, $\dot v=b$, $\dot b=0$ and $y=-z+5v$. An observer copies the three plant equations and adds the column $L(y-\hat y)$ to their right-hand sides in the stated order, using the same sensor equation on its estimate. The error $x-\hat x$ must have poles $-1,-4,-7$. Give the signed first entry of $L$ as one integer.
````

## Response

**L₁ = −907**

1. The model in matrix form is

   A = [[0,1,0],[0,0,1],[0,0,0]], C = [−1, 5, 0].

   With e = x − x̂, the error obeys ė = (A − LC)e.

2. The characteristic polynomial of A − LC, with L = (l₁, l₂, l₃)ᵀ, is

   s³ + (5l₂ − l₁)s² + (5l₃ − l₂)s − l₃.

3. The desired polynomial is (s+1)(s+4)(s+7) = s³ + 12s² + 39s + 28.

4. Matching coefficients:
   - −l₃ = 28, so l₃ = −28.
   - 5l₃ − l₂ = 39, so l₂ = −179.
   - 5l₂ − l₁ = 12, so l₁ = −907.

So L = (−907, −179, −28)ᵀ, and its first entry is **−907**.
