# Blind second-model solve: q2 d478

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
The system $G(s)=\dfrac{2(s+1)}{s+3.2}$ has time in seconds. What is the time constant of its exponential mode, in seconds? Give the exact value.
````

## Response

Pole at s = -3.2, so the exponential mode is $e^{-3.2t}$ and its time constant is

$$\tau = \frac{1}{3.2} = \frac{5}{16}\ \text{s} = 0.3125\ \text{s}.$$
