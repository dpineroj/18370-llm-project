# Blind second-model solve: q2 d544

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
Claim: a causal discrete-time LTI system whose rational transfer function $H(z)$ has all of its poles at $z=0$ has an impulse response that is exactly zero after finitely many samples. Is the claim true or false? Answer true or false.
````

## Response

**True.**

Since every pole is at $z=0$, $H(z)$ can be written as $B(z)/z^N$ for some polynomial $B(z)$. Causality requires $H(z)$ to be proper, with no positive powers of $z$, so the degree of $B$ is at most $N$. Dividing through gives

$$H(z)=\sum_{k=0}^{N} h[k]\,z^{-k}.$$

This is a finite sum, so $h[n]=0$ for all $n>N$. The system is FIR.
