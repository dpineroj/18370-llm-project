# Blind second-model solve: q2 d528

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
Claim: every single-input single-output state-space model written in controllable canonical form (companion-form $A$, input matrix $B=(0,\dots,0,1)^{T}$) is observable. Is the claim true or false? Answer true or false.
````

## Response

False. Controllable canonical form guarantees controllability, not observability. Observability depends on C: e.g., if numerator and denominator share a common factor (pole-zero cancellation), the realization is unobservable. Example: A=[[0,1],[-2,-3]], B=[0,1]^T, C=[1,1] gives (s+1)/((s+1)(s+2)) — unobservable.

**False**
