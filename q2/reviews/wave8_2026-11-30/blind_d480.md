# Blind second-model solve: q2 d480

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
Classify the system $G(s)=\dfrac{2}{s(s^{2}+4)}$ as asymptotically stable, marginally stable, or unstable, judged by its poles and their multiplicities. Answer with exactly one of: asymptotically stable, marginally stable, unstable.
````

## Response

Poles at 0, ±2j, all simple on the imaginary axis.

marginally stable
