# Blind second-model solve: q2 d560

Model: claude-opus-5-5 via `claude -p --model opus --tools "" --strict-mcp-config --no-session-persistence`, fresh context, no tools, one turn, 2026-11-30. Same model family as the question author (independent context, not model diversity).

## Prompt

````
At what time $t>0$ does the unit step response of $G(s)=\dfrac{1-s}{(s+3)^{2}}$ reach its minimum (the bottom of its initial undershoot)? Give the exact value.
````

## Response

**t = 1/4 s.** The step response is decreasing until t = 1/4 and increasing afterward, so that is where it bottoms out.

**Why:** The step response y(t) has derivative y′(t) = g(t), the impulse response. So the minimum occurs where g(t) changes sign from negative to positive.

**Impulse response:** Rewrite the numerator as 1 − s = 4 − (s+3). Then

$$
G(s)=\frac{4}{(s+3)^2}-\frac{1}{s+3}
\quad\Longrightarrow\quad
g(t)=e^{-3t}(4t-1).
$$

**Sign of g(t):**
- g(0) = −1 < 0, so the response first moves negative. This is the undershoot caused by the right-half-plane zero at s = 1.
- g(t) = 0 when 4t − 1 = 0, i.e. t = 1/4.
- g(t) > 0 for t > 1/4, so the response rises from there on.

**Depth of the dip (for reference):** The step response is

$$
y(t)=\tfrac19\left[1-e^{-3t}-12t\,e^{-3t}\right].
$$

At t = 1/4 this gives

$$
y_{\min}=\tfrac19\left(1-4e^{-3/4}\right)\approx -0.0939.
$$

The final value is G(0) = 1/9.
