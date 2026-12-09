# 18-370 Fall 2026 Project Submission

## Team and models

Fill in every field inside the block below. Keep the ```` ```yaml ```` fence
around it. If you are working alone, delete the second entry under `members`.

```yaml
team_name: 'claude fc'
members:
- name: 'David Pinero-Jacome'
  andrew_id: 'dpineroj'
- name: 'James Ashby'
  andrew_id: 'jamesash'
models:
  question_1:
    name: Claude Opus 4.6 (Thinking), Claude Opus 5.5, Codex (exact runtime model
      not exposed), GPT-6 Astra, Gemini 3.8 Flash, OpenAI assistant (exact runtime
      identity unavailable)
    version: unrecorded, claude-opus-5-5, unrecorded, gpt-6-astra, unrecorded, unrecorded
  question_2:
    name: Claude Opus 5.5 (Claude Code; graded and transferred the record), Claude
      Opus 5.5 (Claude Code; wrote generator and reference), Claude Opus 5.5 (claude
      -p; blind solve and red-team review), Claude Sonnet 5.5 (claude -p, no tools,
      single shot), Claude Sonnet 5.5 (single prompt via Claude Code subagent, no
      tools), Claude Sonnet 5.5 (single prompt via Claude Code, file write for reply
      capture), GPT-4.1 (OpenAI Batch API, single shot), GPT-4.1 mini (blind reviewer),
      GPT-5.4 (OpenAI API, reasoning high; well-formedness and answer audit of the
      final set, official diversity prompt), GPT-6.2 Astra (blind solve and red-team
      review), GPT-6.2 Sol (fresh Codex CLI session), OpenAI Codex, OpenAI Codex (author
      and verifier), gpt-6.2-astra
    version: claude-opus-5-5, claude-opus-5-5, claude-opus-5-5, claude-sonnet-5-5,
      claude-sonnet-5-5, claude-sonnet-5-5, gpt-4.1-2025-04-14, gpt-4.1-mini-2025-04-14,
      gpt-5.4-2026-03-05, gpt-6.2-astra, gpt-6.2-sol, unrecorded, GPT-6, gpt-6.2-astra
  question_3:
    name: 'Claude Opus 5.5 (Claude Code; completed the reference answer and wrote
      its check script, 2026-12-09), Claude Opus 5.5 (Claude Code; reference correction
      R3-032, selection, labels and miss tags, 2026-12-08), Claude Opus 5.5 (Claude
      Code; selection and diversity labels, 2026-12-06), Claude Opus 5.5 (Claude Code;
      selection and diversity labels, 2026-12-07), Claude Opus 5.5 (Claude Code; selection,
      labels and miss tags, 2026-12-09), Claude Opus 5.5 (claude -p; blind solve and
      red-team review), Claude Opus 5.5 (claude -p; final judge, red team, blind solve,
      2026-12-08), Claude Opus 5.5 (claude -p; final judge, red team, blind solve,
      2026-12-09), Claude Opus 5.5 (claude -p; round-2 authoring: question, reference
      answer, independent check script, 2026-12-06/07), Claude Opus 5.5 (claude -p;
      round-3 authoring: question, reference answer, independent check script, 2026-12-07/08),
      Claude Opus 5.5 (claude -p; round-4 authoring: question, reference answer, independent
      check script, 2026-12-09), Claude Opus 5.5 (claude -p; stand-in judge, red team,
      blind solve, 2026-12-06), Claude Opus 5.5 (claude -p; stand-in judge, red team,
      blind solve, 2026-12-07), Claude Sonnet 5 (Anthropic Message Batches API, no
      tools, single shot), Claude Sonnet 5 (Anthropic Message Batches API, thinking
      disabled, no tools, single shot), Claude Sonnet 5 (Anthropic Message Batches
      API, thinking disabled; stand-in screen, 3 tries), Claude Sonnet 5 (claude -p,
      no tools, single shot), Claude Sonnet 5 (claude -p, thinking off via MAX_THINKING_TOKENS=0;
      stand-in screen, up to 3 tries; first-pass judge), Codex (bank authoring), Codex
      (independent blind solve), Codex (red team and key review), GPT-5.4 (OpenAI
      API, reasoning high; well-formedness audit and neutral adjudication that flagged
      the incomplete key, 2026-12-09), GPT-5.4 (OpenAI API, reasoning high; well-formedness
      audit, neutral adjudication, official diversity prompt)'
    version: claude-opus-5-5, claude-opus-5-5, claude-opus-5-5, claude-opus-5-5, claude-opus-5-5,
      claude-opus-5-5, claude-opus-5-5, claude-opus-5-5, claude-opus-5-5, claude-opus-5-5,
      claude-opus-5-5, claude-opus-5-5, claude-opus-5-5, claude-sonnet-5, claude-sonnet-5,
      claude-sonnet-5, claude-sonnet-5, claude-sonnet-5, GPT-6, gpt-6.2-sol, gpt-6.2-astra,
      gpt-5.4-2026-03-05, gpt-5.4-2026-03-05
```

**Model disclosures**

Recorded provenance for included answers; null means not recorded.

- `{"effort": "medium", "model": "GPT-6 Astra", "tools": ["source-image mathematical audit", "Python symbolic and numerical checks", "submission correction"], "version": "gpt-6-astra"}`
- `{"effort": "medium", "model": "GPT-6 Astra", "tools": ["source-image mathematical audit"], "version": "gpt-6-astra"}`
- `{"effort": null, "model": "Claude Opus 4.6 (Thinking)", "tools": ["python", "numpy", "scipy", "python-control"], "version": null}`
- `{"effort": null, "model": "Claude Opus 4.6 (Thinking)", "tools": ["python", "numpy", "scipy", "sympy"], "version": null}`
- `{"effort": null, "model": "Claude Opus 4.6 (Thinking)", "tools": ["python", "numpy", "scipy"], "version": null}`
- `{"effort": null, "model": "Claude Opus 4.6 (Thinking)", "tools": ["python", "sympy", "numpy", "scipy"], "version": null}`
- `{"effort": null, "model": "Claude Opus 5.5", "tools": ["Python", "SymPy", "NumPy", "SciPy", "python-control"], "version": "claude-opus-5-5"}`
- `{"effort": null, "model": "Claude Opus 5.5", "tools": ["python", "mpmath", "scipy", "python-control"], "version": "claude-opus-5-5"}`
- `{"effort": null, "model": "Claude Opus 5.5", "tools": ["python", "numpy", "scipy", "sympy"], "version": "claude-opus-5-5"}`
- `{"effort": null, "model": "Claude Opus 5.5", "tools": ["python", "sympy", "numpy", "python-control"], "version": "claude-opus-5-5"}`
- `{"effort": null, "model": "Claude Opus 5.5", "tools": ["python", "sympy", "numpy", "scipy", "python-control", "matplotlib"], "version": "claude-opus-5-5"}`
- `{"effort": null, "model": "Claude Opus 5.5", "tools": ["python", "sympy", "numpy", "scipy", "python-control"], "version": "claude-opus-5-5"}`
- `{"effort": null, "model": "Claude Opus 5.5", "tools": ["python", "sympy", "numpy", "scipy"], "version": "claude-opus-5-5"}`
- `{"effort": null, "model": "Claude Opus 5.5", "tools": ["python", "sympy", "numpy"], "version": "claude-opus-5-5"}`
- `{"effort": null, "model": "Claude Opus 5.5", "tools": ["python", "sympy", "python-control"], "version": "claude-opus-5-5"}`
- `{"effort": null, "model": "Claude Opus 5.5", "tools": ["python", "sympy", "scipy", "python-control"], "version": "claude-opus-5-5"}`
- `{"effort": null, "model": "Claude Opus 5.5", "tools": ["python", "sympy"], "version": "claude-opus-5-5"}`
- `{"effort": null, "model": "Codex (exact runtime model not exposed)", "tools": ["Python", "review and verifier maintenance"], "version": null}`
- `{"effort": null, "model": "Codex (exact runtime model not exposed)", "tools": ["analytical review", "Python", "SymPy", "NumPy", "SciPy"], "version": null}`
- `{"effort": null, "model": "Codex (exact runtime model not exposed)", "tools": ["symbolic reasoning", "Python", "SymPy", "NumPy", "SciPy", "python-control"], "version": null}`
- `{"effort": null, "model": "GPT-6 Astra", "tools": ["Python", "SymPy", "NumPy", "SciPy", "image_view"], "version": "gpt-6-astra"}`
- `{"effort": null, "model": "GPT-6 Astra", "tools": ["python", "numpy", "scipy", "rendered PDF inspection"], "version": "gpt-6-astra"}`
- `{"effort": null, "model": "GPT-6 Astra", "tools": ["python", "sympy", "numpy", "scipy", "mpmath"], "version": "gpt-6-astra"}`
- `{"effort": null, "model": "GPT-6 Astra", "tools": ["python"], "version": "gpt-6-astra"}`
- `{"effort": null, "model": "Gemini 3.8 Flash", "tools": ["python", "numpy", "scipy", "matplotlib"], "version": null}`
- `{"effort": null, "model": "Gemini 3.8 Flash", "tools": ["python", "numpy", "scipy", "sympy"], "version": null}`
- `{"effort": null, "model": "Gemini 3.8 Flash", "tools": ["python", "numpy", "scipy"], "version": null}`
- `{"effort": null, "model": "Gemini 3.8 Flash", "tools": ["python", "sympy", "numpy", "scipy"], "version": null}`
- `{"effort": null, "model": "Gemini 3.8 Flash", "tools": ["python", "sympy", "numpy"], "version": null}`
- `{"effort": null, "model": "OpenAI assistant (exact runtime identity unavailable)", "tools": ["analytical adversarial review", "Python", "SymPy", "SciPy"], "version": null}`
- `{"effort": null, "model": "OpenAI assistant (exact runtime identity unavailable)", "tools": ["analytical derivation", "rendered problem inspection"], "version": null}`
- `{"effort": null, "model": "OpenAI assistant (exact runtime identity unavailable)", "tools": ["release evidence audit", "Python verifier execution"], "version": null}`

**Question 2**

- {"effort": "high", "model": "gpt-6.2-astra", "tools": [], "version": "gpt-6.2-astra"}
- {"effort": "medium", "model": "Claude Opus 5.5 (Claude Code; graded and transferred the record)", "tools": ["Python"], "version": "claude-opus-5-5"}
- {"effort": "medium", "model": "Claude Opus 5.5 (Claude Code; wrote generator and reference)", "tools": ["Python", "SymPy", "SciPy", "mpmath"], "version": "claude-opus-5-5"}
- {"effort": "medium", "model": "GPT-6.2 Sol (fresh Codex CLI session)", "tools": [], "version": "gpt-6.2-sol"}
- {"effort": null, "model": "Claude Opus 5.5 (claude -p; blind solve and red-team review)", "tools": [], "version": "claude-opus-5-5"}
- {"effort": null, "model": "Claude Sonnet 5.5 (claude -p, no tools, single shot)", "tools": [], "version": "claude-sonnet-5-5"}
- {"effort": null, "model": "Claude Sonnet 5.5 (single prompt via Claude Code subagent, no tools)", "tools": [], "version": "claude-sonnet-5-5"}
- {"effort": null, "model": "Claude Sonnet 5.5 (single prompt via Claude Code, file write for reply capture)", "tools": [], "version": "claude-sonnet-5-5"}
- {"effort": null, "model": "GPT-4.1 (OpenAI Batch API, single shot)", "tools": [], "version": "gpt-4.1-2025-04-14"}
- {"effort": null, "model": "GPT-4.1 mini (blind reviewer)", "tools": [], "version": "gpt-4.1-mini-2025-04-14"}
- {"effort": null, "model": "GPT-6.2 Astra (blind solve and red-team review)", "tools": [], "version": "gpt-6.2-astra"}
- {"effort": null, "model": "GPT-6.2 Sol (fresh Codex CLI session)", "tools": [], "version": "gpt-6.2-sol"}
- {"effort": null, "model": "OpenAI Codex (author and verifier)", "tools": [], "version": "GPT-6"}
- {"effort": null, "model": "OpenAI Codex", "tools": ["Python", "SymPy"], "version": null}
- {"effort": null, "model": "OpenAI Codex", "tools": ["Python"], "version": null}
- {"effort": null, "model": "OpenAI Codex", "tools": ["SymPy"], "version": null}
- {"model": "Claude Sonnet 5.5 (claude -p, no tools, single shot)", "version": "claude-sonnet-5-5"}
- {"model": "Claude Sonnet 5.5 (single prompt via Claude Code subagent, no tools)", "version": "claude-sonnet-5-5"}
- {"model": "Claude Sonnet 5.5 (single prompt via Claude Code, file write for reply capture)", "version": "claude-sonnet-5-5"}
- {"model": "GPT-4.1 (OpenAI Batch API, single shot)", "version": "gpt-4.1-2025-04-14"}
- {"model": "GPT-5.4 (OpenAI API, reasoning high; well-formedness and answer audit of the final set, official diversity prompt)", "version": "gpt-5.4-2026-03-05"}
- {"model": "GPT-6.2 Sol (fresh Codex CLI session)", "version": "gpt-6.2-sol"}
- {"model": "gpt-6.2-astra", "version": "gpt-6.2-astra"}

**Question 3**

- {"effort": null, "model": "Claude Opus 5.5 (claude -p; blind solve and red-team review)", "tools": [], "version": "claude-opus-5-5"}
- {"effort": null, "model": "Claude Sonnet 5 (Anthropic Message Batches API, no tools, single shot)", "tools": [], "version": "claude-sonnet-5"}
- {"effort": null, "model": "Claude Sonnet 5 (Anthropic Message Batches API, thinking disabled, no tools, single shot)", "tools": [], "version": "claude-sonnet-5"}
- {"effort": null, "model": "Claude Sonnet 5 (claude -p, no tools, single shot)", "tools": [], "version": "claude-sonnet-5"}
- {"model": "Claude Opus 5.5 (Claude Code; completed the reference answer and wrote its check script, 2026-12-09)", "version": "claude-opus-5-5"}
- {"model": "Claude Opus 5.5 (Claude Code; reference correction R3-032, selection, labels and miss tags, 2026-12-08)", "version": "claude-opus-5-5"}
- {"model": "Claude Opus 5.5 (Claude Code; selection and diversity labels, 2026-12-06)", "version": "claude-opus-5-5"}
- {"model": "Claude Opus 5.5 (Claude Code; selection and diversity labels, 2026-12-07)", "version": "claude-opus-5-5"}
- {"model": "Claude Opus 5.5 (Claude Code; selection, labels and miss tags, 2026-12-09)", "version": "claude-opus-5-5"}
- {"model": "Claude Opus 5.5 (claude -p; final judge, red team, blind solve, 2026-12-08)", "version": "claude-opus-5-5"}
- {"model": "Claude Opus 5.5 (claude -p; final judge, red team, blind solve, 2026-12-09)", "version": "claude-opus-5-5"}
- {"model": "Claude Opus 5.5 (claude -p; round-2 authoring: question, reference answer, independent check script, 2026-12-06/07)", "version": "claude-opus-5-5"}
- {"model": "Claude Opus 5.5 (claude -p; round-3 authoring: question, reference answer, independent check script, 2026-12-07/08)", "version": "claude-opus-5-5"}
- {"model": "Claude Opus 5.5 (claude -p; round-4 authoring: question, reference answer, independent check script, 2026-12-09)", "version": "claude-opus-5-5"}
- {"model": "Claude Opus 5.5 (claude -p; stand-in judge, red team, blind solve, 2026-12-06)", "version": "claude-opus-5-5"}
- {"model": "Claude Opus 5.5 (claude -p; stand-in judge, red team, blind solve, 2026-12-07)", "version": "claude-opus-5-5"}
- {"model": "Claude Sonnet 5 (Anthropic Message Batches API, no tools, single shot)", "version": "claude-sonnet-5"}
- {"model": "Claude Sonnet 5 (Anthropic Message Batches API, thinking disabled, no tools, single shot)", "version": "claude-sonnet-5"}
- {"model": "Claude Sonnet 5 (Anthropic Message Batches API, thinking disabled; stand-in screen, 3 tries)", "version": "claude-sonnet-5"}
- {"model": "Claude Sonnet 5 (claude -p, no tools, single shot)", "version": "claude-sonnet-5"}
- {"model": "Claude Sonnet 5 (claude -p, thinking off via MAX_THINKING_TOKENS=0; stand-in screen, up to 3 tries; first-pass judge)", "version": "claude-sonnet-5"}
- {"model": "Codex (bank authoring)", "version": "GPT-6"}
- {"model": "Codex (independent blind solve)", "version": "gpt-6.2-sol"}
- {"model": "Codex (red team and key review)", "version": "gpt-6.2-astra"}
- {"model": "GPT-5.4 (OpenAI API, reasoning high; well-formedness audit and neutral adjudication that flagged the incomplete key, 2026-12-09)", "version": "gpt-5.4-2026-03-05"}
- {"model": "GPT-5.4 (OpenAI API, reasoning high; well-formedness audit, neutral adjudication, official diversity prompt)", "version": "gpt-5.4-2026-03-05"}

## How to fill in this file

Read this section, then leave it in place. The grading pipeline skips it.

These rules are not stylistic. The pipeline reads this file directly, and a file
that does not follow them may fail to parse. Entries that cannot be read cannot
be graded or counted toward your totals.

1. Do not rename, reorder, or delete any heading. Write your content beneath
   the headings provided.
2. Do not change the field labels. They are `**Question:**`, `**Model answer:**`
   and `**Topic:**`, each on its own line, with your content on the lines after.
3. Add entries by copying an existing entry block. Entry IDs must be unique and
   sequential: `Q2-001`, `Q2-002`, and so on. Do not renumber entries after a
   checkpoint submission.
4. Write all mathematics in LaTeX. Inline as `$G(s) = 1/(s+1)$`, display
   between `$$` delimiters on their own lines.
5. Everything must be inside this file. Images, screenshots, and links to
   external documents will not be seen by the grader, and a question that
   depends on one is malformed.
6. Submit this file as `.md`. Do not export it to PDF or Word.

A worked example of a Question 2 entry, showing the expected shape:

```markdown
### Q2-000

**Question:**
For the unity-feedback system with open-loop transfer function
$G(s) = \dfrac{4}{s(s+2)}$, determine the damping ratio of the closed-loop
system. Give a single numerical value.

**Model answer:**
The closed-loop characteristic equation is $s^2 + 2s + 4 = 0$. Comparing with
$s^2 + 2\xi\omega_n s + \omega_n^2$ gives $\omega_n = 2$ rad/s and
$2\xi\omega_n = 2$, so $\xi = 0.5$.

**Topic:**
Time-domain response
```

## Question 1

Record your final answer for each assigned problem. Derivations are not graded
and are not needed here. Use one `### 1.N` heading per assigned problem,
numbered to match the problem set, and add or remove headings so that the
numbering matches.

### 1.1.easy

**Answer:**
$$
\|g\|_1 = 1
$$

The impulse response is $g(t) = \frac{1}{\tau}e^{-t/\tau}$ for $t \ge 0$ (zero for $t < 0$), which is nonnegative, so $\|g\|_1 = \int_0^\infty \frac{1}{\tau}e^{-t/\tau}\,dt = 1$ for every $\tau > 0$ (independent of $\tau$).

### 1.2.easy

**Answer:**
For a unit step with $x(0) = 0$: $y(t) = 1 - e^{-t/\tau}$, so the time to reach a fraction $f$ of the final value is $t_f = -\tau\ln(1 - f)$.

Rise time (10% to 90%):

$$
t_r = t_{0.9} - t_{0.1} = \tau\ln 10 - \tau\ln\frac{10}{9} = \tau\ln 9 \approx 2.197\,\tau \approx 2\tau
$$

Settling times: the error $|y(t) - 1| = e^{-t/\tau}$ decreases monotonically (no overshoot), so the $p$ settling time solves $e^{-t/\tau} = p$, giving $T_s = \tau\ln(1/p)$:

- 1%: $T_s = \tau\ln 100 \approx 4.605\,\tau \approx 4.6\tau$
- 2%: $T_s = \tau\ln 50 \approx 3.912\,\tau \approx 4\tau$
- 5%: $T_s = \tau\ln 20 \approx 2.996\,\tau \approx 3\tau$

### 1.3.easy

**Answer:**
**The system is not observable.** Model the two identical subsystems as $\dot{x}_i = Ax_i + Bu_i$, $y_i = Cx_i$ ($x_i \in \mathbb{R}^n$) with combined output $y = Cx_1 + Cx_2$. The composite system has $\bar{A} = \mathrm{diag}(A, A)$ and $\bar{C} = [\,C \quad C\,]$, so $\bar{C}\bar{A}^k = [\,CA^k \quad CA^k\,]$ and the observability matrix (block rows $k = 0, \ldots, 2n-1$) is $\bar{W}_o = [\,W' \quad W'\,]$. By Cayley-Hamilton, $\mathrm{rank}\,\bar{W}_o = \mathrm{rank}\,W' \le n < 2n$. Every state of the form $[v; -v]$ lies in its null space: with zero input it produces $y \equiv 0$, and in general it cannot be distinguished from $x = 0$, because only $x_1 + x_2$ affects the output.

For the op-amp circuit (state = the two op-amp output voltages): $A = -\frac{1}{R_2C_2}I_2$, $B = -\frac{1}{R_1C_2}\begin{bmatrix}1\\1\end{bmatrix}$, $C = [\,\tfrac12 \quad \tfrac12\,]$, and

$$
W_o = \begin{bmatrix} \tfrac12 & \tfrac12 \\ -\frac{1}{2R_2C_2} & -\frac{1}{2R_2C_2} \end{bmatrix}, \qquad \mathrm{rank}\,W_o = 1 < 2,
$$

with unobservable direction $[1, -1]^T$.

### 1.4.easy

**Answer:**
(1) Exponential response ($u = e^{st}$, $s \ne a$):

$$
x(t) = y(t) = e^{at}x(0) + \frac{e^{st} - e^{at}}{s - a} = \left(x(0) - \frac{1}{s-a}\right)e^{at} + \frac{1}{s-a}e^{st}.
$$

(2) The steady exponential part is $\frac{1}{s-a}e^{st}$, so the transfer function from $u$ to $y$ is

$$
G(s) = \frac{1}{s - a} \quad (\text{pole at } s = a).
$$

(3) For $s = a$: $x(t) = e^{at}x(0) + \int_0^t e^{a(t-\tau)}e^{a\tau}\,d\tau = e^{at}x(0) + \int_0^t e^{at}\,d\tau = e^{at}x(0) + te^{at}$ (also the limit $s \to a$ of (1)).

### 1.5.easy

**Answer:**
With $x = \omega/a$: $G(i\omega) = 1 + ix$, so

$$
\log|G(i\omega)| = \tfrac12\log(1 + x^2), \qquad \angle G(i\omega) = \arctan x \in (0^\circ, 90^\circ).
$$

- Magnitude, $\omega < a$: $\log|G| = \tfrac12\log(1+x^2) \to 0$ as $x \to 0$ (error $\le \log\sqrt2 \approx 0.15$, i.e. 3 dB, reached only at $\omega = a$; $0.002$ at $\omega = a/10$).
- Magnitude, $\omega > a$: $\log|G| = \log x + \tfrac12\log(1 + 1/x^2) \to \log\omega - \log a$ (same error profile, mirror-symmetric about $\omega = a$).
- Phase, $\omega < a/10$: $\arctan x \approx 0^\circ$, error $\le \arctan 0.1 \approx 5.7^\circ$.
- Phase, $a/10 < \omega < 10a$: the line $45^\circ + 45^\circ(\log\omega - \log a)$ equals $0^\circ$, $45^\circ$ (exact), $90^\circ$ at $\omega = a/10, a, 10a$, so it joins the outer pieces; its error is at most $\arctan(0.1)\approx 5.71^\circ$ (at the band edges; interior extrema $\pm 5.3^\circ$ near $\omega/a \approx 0.39$ and $2.54$).
- Phase, $\omega > 10a$: $\arctan x = 90^\circ - \arctan(1/x) \approx 90^\circ$, error $\le \arctan(0.1)\approx 5.71^\circ$.

So the straight-line approximations hold to within about 3 dB in magnitude and $5.7^\circ$ in phase.

### 1.6.easy

**Answer:**
Step response of $P(s) = e^{-s}/s$: $y(t) = t - 1$ for $t \ge 1$, so the steepest tangent (slope $a/\tau = 1$) gives $a = 1$, $\tau = 1$. Frequency response: phase $-90^\circ - \omega\cdot\frac{180^\circ}{\pi} = -180^\circ$ at $\omega_c = \pi/2$, where $|P| = 2/\pi$, so $k_c = \pi/2 \approx 1.571$ and $T_c = 2\pi/\omega_c = 4$.

Ziegler-Nichols parameters, with $C(s) = k_p\left(1 + \frac{1}{T_i s} + T_d s\right)$:

| Controller | Step method ($a = 1$, $\tau = 1$) | Frequency method ($k_c = \pi/2$, $T_c = 4$) |
|---|---|---|
| P | $k_p = 1/a = 1$ | $k_p = 0.5k_c = \pi/4 \approx 0.785$ |
| PI | $k_p = 0.9/a = 0.9$, $T_i = 3\tau = 3$ | $k_p = 0.4k_c = \pi/5 \approx 0.628$, $T_i = 0.8T_c = 16/5 = 3.2$ |
| PID | $k_p = 1.2/a = 1.2$, $T_i = \tau/0.5 = 2$, $T_d = 0.5\tau = 0.5$ | $k_p = 0.6k_c = 3\pi/10 \approx 0.942$, $T_i = T_c/2 = 2$, $T_d = T_c/8 = 0.5$ |

Comparison: the P and PID step-method gains are $4/\pi\approx1.273$ times the frequency-method gains; the PI gain ratio is $4.5/\pi\approx1.432$. The PID integral and derivative times agree between methods. The PI integral times differ: $3$ for the step method versus $3.2$ for the frequency method.

Discussion: the step-method tunings are more aggressive, with smaller stability margins. Their phase margins are approximately $32.7^\circ$, $16.1^\circ$, $31.4^\circ$ and their gain margins are $1.57$, $1.43$, $1.41$ (P, PI, PID). The frequency-method values are $45.0^\circ$, $26.1^\circ$, $32.6^\circ$ and $2.00$, $2.08$, $1.79$. All six closed loops are stable, but these margins indicate limited robustness. PI has the smallest phase margin in each method: the plant already contains an integrator, so additional integral action costs phase. P control alone tracks a constant reference with zero steady-state error; PI additionally rejects constant disturbances added at the plant input.

### 1.7.easy

**Answer:**
- $\dfrac{1}{1+PC}$: $d \to \nu$, $n \to y$, and $n \to e$ (as $-\frac{1}{1+PC}$)
- $\dfrac{P}{1+PC}$: $d \to \eta$, $d \to y$, and $d \to e$ (as $-\frac{P}{1+PC}$)
- $\dfrac{C}{1+PC}$: $n \to u$ and $n \to \nu$ (both as $-\frac{C}{1+PC}$)
- $\dfrac{PC}{1+PC}$: $d \to u$ and $n \to \eta$ (both as $-\frac{PC}{1+PC}$)

These follow from $e = Fr - y$, $u = Ce$, $\nu = u + d$, $\eta = P\nu$, $y = \eta + n$ with the other inputs set to zero. Signals driven by $r$ pass through $F$ and are $F$ times these: $r \to e$: $\frac{F}{1+PC}$; $r \to u, \nu$: $\frac{FC}{1+PC}$; $r \to \eta, y$: $\frac{FPC}{1+PC}$.

### 1.1.medium

**Answer:**
1. $\sup_t |u'(t)|$: **not a norm** (only a seminorm). Counterexample: $u(t) = 1$ is nonzero but gives $0$.
2. $|u(0)| + \sup_t |u'(t)|$: **a norm.** Homogeneity and the triangle inequality hold term by term; if it is $0$ then $u' \equiv 0$, so $u$ is constant, equal to $u(0) = 0$.
3. $\max\{\sup_t |u(t)|, \sup_t |u'(t)|\}$: **a norm** (both terms are seminorms, the max is subadditive and homogeneous, and the value $0$ forces $\sup|u| = 0$).
4. $\sup_t |u(t)| + \sup_t |u'(t)|$: **a norm** (sum of seminorms; the value $0$ forces $\sup|u| = 0$).

### 1.2.medium

**Answer:**
**True.** For a stable, real-rational, delay-free minimum-phase transfer function with positive gain, the Bode magnitude plot uniquely determines the phase wherever the response is nonzero.

For real coefficients, $|G(j\omega)|^2=G(j\omega)G(-j\omega)$. Knowing this product at every frequency determines the rational function $G(s)G(-s)$. Its off-axis poles and zeros occur in mirrored pairs. Stability and minimum phase select the left-half-plane member of each pair for $G(s)$. Any imaginary-axis zero has twice its original multiplicity in the product. The magnitude fixes the absolute gain, and the positive-gain convention fixes its sign.

Without the sign convention, $-G$ has the same magnitude and a phase shifted by $180^\circ$.

### 1.3.medium

**Answer:**
**Both are time-delay invariant:** $\|u_\tau\|_2 = \|u\|_2$ and $\|u_\tau\|_\infty = \|u\|_\infty$ for every signal $u$ and every real delay $\tau$.

- 2-norm: $\|u_\tau\|_2^2 = \int_{-\infty}^{\infty}|u(t-\tau)|^2\,dt = \int_{-\infty}^{\infty}|u(s)|^2\,ds = \|u\|_2^2$ (substitute $s = t - \tau$; the shift maps $\mathbb{R}$ onto $\mathbb{R}$).
- $\infty$-norm: $t \mapsto t - \tau$ is a bijection of $\mathbb{R}$, so $|u(t-\tau)|$ takes exactly the same values as $|u(s)|$ and the suprema are equal.

### 1.4.medium

**Answer:**
**True.** For almost every $t$, $|(G*u)(t)| \le \int |G(\tau)||u(t-\tau)|\,d\tau$. Integrating over $t$ and exchanging the order of integration (Tonelli, since the integrand is nonnegative),

$$
\|G*u\|_1 \le \int_{-\infty}^{\infty}|G(\tau)|\left(\int_{-\infty}^{\infty}|u(t-\tau)|\,dt\right)d\tau = \|G\|_1\|u\|_1,
$$

using translation invariance of the integral. (This also shows $G*u \in L^1$; equality holds, e.g., when $G$ and $u$ are both nonnegative.)

### 1.5.medium

**Answer:**
**Headline.** With $S=\dfrac{1}{1+PC}$ and $T=\dfrac{PC}{1+PC}=1-S$, the nine closed-loop transfer functions are all $\pm$ one of the four functions $S,\;T,\;PS,\;CS$. The pair
$$
G_{yd}=PS=\frac{P}{1+PC},\qquad G_{ur}=CS=\frac{C}{1+PC}
$$
is sufficient: if these two are stable, the closed loop is internally stable, so all nine are stable. The proof is given below.

**1. The nine transfer functions.** The loop is $e=r-y-n$, $u=Ce$, $y=P(u+d)$. Substituting gives $y=PCe+Pd$, so $e=r-n-PCe-Pd$, and therefore
$$
e=S\,(r-n-Pd),\qquad u=CS\,(r-n-Pd),\qquad y=PC\,S\,(r-n)+PS\,d .
$$
Each entry below is the transfer function from the column input to the row output, with the other two inputs set to zero:

| output \ input | $r$ | $d$ | $n$ |
|---|---|---|---|
| $e$ | $S=\dfrac{1}{1+PC}$ | $-PS=-\dfrac{P}{1+PC}$ | $-S=-\dfrac{1}{1+PC}$ |
| $u$ | $CS=\dfrac{C}{1+PC}$ | $-T=-\dfrac{PC}{1+PC}$ | $-CS=-\dfrac{C}{1+PC}$ |
| $y$ | $T=\dfrac{PC}{1+PC}$ | $PS=\dfrac{P}{1+PC}$ | $-T=-\dfrac{PC}{1+PC}$ |

Write coprime polynomial factorizations $P=N_p/D_p$ and $C=N_c/D_c$, with $D_p$ and $D_c$ monic. $P$ is strictly proper, so $\deg N_p<\deg D_p$. $C$ is proper, so $\deg N_c\le\deg D_c$. Define the characteristic polynomial
$$
\varphi=D_pD_c+N_pN_c .
$$
It is monic of degree $\deg D_p+\deg D_c$, because $\deg(N_pN_c)<\deg(D_pD_c)$. In particular $1+P(\infty)C(\infty)=1\neq 0$, so the loop is well posed. Multiplying numerator and denominator by $D_pD_c$ gives
$$
S=\frac{D_pD_c}{\varphi},\qquad T=\frac{N_pN_c}{\varphi},\qquad PS=\frac{N_pD_c}{\varphi},\qquad CS=\frac{D_pN_c}{\varphi}.
$$
All four are proper. As $s\to\infty$: $S\to1$, $T\to0$, $PS\to0$ and $CS\to C(\infty)$.

**2. Internal stability equals stability of all nine.** Take minimal realizations $P:(A_p,B_p,C_p,0)$ and $C:(A_c,B_c,C_c,D_k)$. Then $\det(sI-A_p)=D_p$ and $\det(sI-A_c)=D_c$, because the realizations are minimal and the factorizations coprime. With state $(x_p,x_c)$ and inputs $(r,d,n)$, the closed loop is
$$
\dot x_p=(A_p-B_pD_kC_p)x_p+B_pC_cx_c+B_pD_k(r-n)+B_pd,\qquad \dot x_c=-B_cC_px_p+A_cx_c+B_c(r-n).
$$
So
$$
A_{cl}=\begin{pmatrix}A_p-B_pD_kC_p & B_pC_c\\ -B_cC_p & A_c\end{pmatrix}.
$$
Take the Schur complement with respect to $sI-A_c$ and use $C_c(sI-A_c)^{-1}B_c+D_k=C(s)$. Then apply $\det(I+XY)=\det(I+YX)$:
$$
\det(sI-A_{cl})=\det(sI-A_c)\det\big(sI-A_p+B_pC(s)C_p\big)=\det(sI-A_c)\det(sI-A_p)\big(1+P(s)C(s)\big)=D_pD_c+N_pN_c=\varphi .
$$
Internal stability means that the closed-loop system built from these minimal realizations is asymptotically stable, that is, $A_{cl}$ is Hurwitz. By the identity above, this holds exactly when $\varphi$ is Hurwitz.

- If $\varphi$ is Hurwitz, all nine transfer functions are stable. Each one is $\pm$ a polynomial over $\varphi$ and is proper.
- If all nine are stable, then in particular $PS$ and $CS$ are stable. Part 3 shows that this forces $\varphi$ to be Hurwitz.

So internal stability holds if and only if all nine transfer functions are stable. Checking an arbitrary reduced channel is insufficient: a cancellation between $P$ and $C$ can hide an unstable mode. The sufficient pair below avoids that problem.

**3. Proof that stability of $PS$ and $CS$ is enough.** Suppose $PS$ and $CS$ are stable, and suppose, for contradiction, that $\varphi(p)=0$ for some $p$ with $\operatorname{Re}p\ge0$. If $N_pD_c(p)\neq0$, the factor $(s-p)$ of $\varphi$ cannot cancel in $N_pD_c/\varphi$, so $p$ would be a pole of $PS$. The same holds for $CS$. So we must have
$$
N_p(p)D_c(p)=0\quad\text{and}\quad D_p(p)N_c(p)=0 .
$$

- **Case $N_p(p)=0$.** Coprimeness of $(N_p,D_p)$ gives $D_p(p)\neq0$. The second equation then gives $N_c(p)=0$, and coprimeness of $(N_c,D_c)$ gives $D_c(p)\neq0$. So $\varphi(p)=D_p(p)D_c(p)\neq0$, a contradiction.
- **Case $N_p(p)\neq0$.** Then $D_c(p)=0$, so $N_c(p)\neq0$ by coprimeness. The second equation then gives $D_p(p)=0$. So $\varphi(p)=N_p(p)N_c(p)\neq0$, a contradiction.

So $\varphi$ has no roots in $\operatorname{Re}s\ge0$, which means $\varphi$ is Hurwitz. Then, by part 2, $A_{cl}$ is Hurwitz and all nine transfer functions are stable, including $S=1-T$ and $T$. In words: an unstable root of $\varphi$ that is a pole of $P$ shows up in $CS$, one that is a pole of $C$ shows up in $PS$, and it cannot be a common zero of $N_p$ and $N_c$.

**Why the pair is needed: neither function alone, and not $\{S,T\}$, is enough.**

- Take $P=\dfrac{1}{s-1}$ and $C=\dfrac{s-1}{s+1}$. Then $S=\dfrac{s+1}{s+2}$, $T=\dfrac1{s+2}$ and $CS=\dfrac{s-1}{s+2}$ are all stable. But $PS=\dfrac{s+1}{(s-1)(s+2)}$ is unstable, and indeed $\varphi=(s-1)(s+2)$.
- Take $P=\dfrac{s-1}{(s+1)^2}$ and $C=\dfrac1{s-1}$. Then $PS=\dfrac{s-1}{s^2+2s+2}$ is stable. But $CS=\dfrac{(s+1)^2}{(s-1)(s^2+2s+2)}$ is unstable.

So the gang of four reduces to the pair $\{PS, CS\}$, but it does not reduce further in general.

### 1.6.medium

**Answer:**
**False.** Counterexample: the controller $C(s) = 2$ internally stabilizes both

$$
P_1(s) = \frac{1}{s-1} \quad \text{(one RHP pole; characteristic polynomial } s + 1\text{)}, \qquad P_2(s) = \frac{1}{s+1} \quad \text{(no RHP poles; characteristic polynomial } s + 3\text{)}.
$$

In both loops all four closed-loop transfer functions $\frac{1}{1+PC}, \frac{P}{1+PC}, \frac{C}{1+PC}, \frac{PC}{1+PC}$ are stable (poles at $-1$ and $-3$ respectively), yet the plants have different numbers of right-half-plane poles.

### 1.7.medium

**Answer:**
Gain crossover: $\omega_c = \omega_n\sqrt{\sqrt{1+4\zeta^4} - 2\zeta^2}$. Phase margin (independent of $\omega_n$):

$$
\mathrm{PM}(\zeta) = \arctan\frac{2\zeta}{\sqrt{\sqrt{1+4\zeta^4} - 2\zeta^2}} = \arccos\left(\sqrt{1+4\zeta^4} - 2\zeta^2\right)
$$

Sketch (described): PM increases monotonically from $0^\circ$ as $\zeta \to 0$ (where $\mathrm{PM} \approx 2\zeta$ rad $\approx 114.6\,\zeta^\circ$) toward $90^\circ$ as $\zeta \to \infty$, never reaching it; roughly $\mathrm{PM} \approx 100\zeta$ degrees for $\zeta \lesssim 0.6$, then it bends over. Values: $\zeta = 0.1$: $11.42^\circ$; $0.3$: $33.27^\circ$; $0.5$: $51.83^\circ$; $0.707$: $65.52^\circ$; $1$: $76.35^\circ$; $2$: $86.43^\circ$; $\mathrm{PM} = 45^\circ$ at $\zeta = 2^{-5/4} \approx 0.4204$.

### 1.8.medium

**Answer:**
With $kC$, the characteristic polynomial is $s^3 + (1+\alpha)s^2 + \alpha s + k$ (no pole-zero cancellations are possible, since $P$ and $C$ have no finite zeros).

(a) Internally stable (with $k = 1$) if and only if

$$
\alpha > \frac{\sqrt{5} - 1}{2} \approx 0.618
$$

(open interval; at the endpoint the closed-loop poles are $\pm j\sqrt{\alpha}$ and $-(1+\alpha)$, marginal).

(b) For every $\alpha$ in that range, the loop with $kC$ is stable exactly for $0 < k < \alpha(1+\alpha)$, so the upper gain margin is

$$
k_{\max} = \alpha(1+\alpha) = \alpha^2 + \alpha \quad (\text{phase crossover at } \omega = \sqrt{\alpha}).
$$

(c) For every $\alpha$ in that range, the lower gain margin is $0$: the gain can be reduced by any factor $0 < k \le 1$ without losing stability (no finite lower limit; $-\infty$ dB).

### 1.9.medium

**Answer:**
$$
k > \frac{5}{3}
$$

(open interval; $k = 5/3$ excluded). Nominal internal stability requires the closed-loop pole $1 - k < 0$, i.e. $k > 1$. Then $W_2T = \frac{2k}{(s+10)(s+k-1)}$, whose magnitude is largest at $\omega = 0$, so $\|W_2T\|_\infty = \frac{k}{5(k-1)}$, and $2\|W_2T\|_\infty < 1 \iff 2k < 5(k-1) \iff k > 5/3$.

### 1.10.medium

**Answer:**
$$
C(s) = \frac{7s^2 + 3s + 1}{3s^2} = \frac{7}{3} + \frac{1}{s} + \frac{1}{3s^2}
$$

(proper). The closed-loop characteristic polynomial is $(s-4)\cdot 3s^2 + 3(7s^2 + 3s + 1) = 3(s+1)^3$, so the closed-loop poles are $-1, -1, -1$. All four closed-loop transfer functions are stable, with no unstable cancellation (internally stable):

$$
S = \frac{s^2(s-4)}{(s+1)^3}, \quad PS = \frac{3s^2}{(s+1)^3}, \quad CS = \frac{(s-4)(7s^2+3s+1)}{3(s+1)^3}, \quad T = \frac{7s^2+3s+1}{(s+1)^3}.
$$

For a ramp $r = t$ (with $d = 0$): $E(s) = S(s)/s^2 = \frac{s-4}{(s+1)^3}$, so $e(t) = \frac{t(2-5t)}{2}e^{-t} \to 0$.

### 1.11.medium

**Answer:**
**Headline controller.** This is a fifth-order controller, proper and in fact biproper:
$$
C(s)=\frac{43429\,s^5+73020\,s^4+205716\,s^3+172080\,s^2+128000\,s+32000}{5\,s\,(s^2+4)\,(25s^2+395s+2596)} .
$$
It places all eight closed-loop poles at $s=-2$:
$$
1+P(s)C(s)=0\iff (s+2)^8=0 .
$$
The tracking error for $r(t)=t$ and $d(t)=\sin 2t$ applied together has the Laplace transform
$$
E(s)=\frac{(25s^2+395s+2596)\,(5s^4+s^3+25s^2-6s+20)}{125\,(s+2)^8},
$$
so $e(t)=r(t)-y(t)=q(t)\,e^{-2t}$ for a polynomial $q$ of degree at most 7. Hence $e(t)\to0$ exponentially.

**Setup.** $P=N_p/D_p$ with $N_p=1$ and $D_p=s(s^2+0.2s+1)=\tfrac15 s(5s^2+s+5)$. The plant poles are $0$ and $-0.1\pm j0.995$. With $e=r-y$, $y=P(u+d)$ and $u=Ce$,
$$
E=S\,R-PS\,D,\qquad S=\frac{D_pD_c}{\varphi},\quad PS=\frac{N_pD_c}{\varphi},\quad \varphi=D_pD_c+N_pN_c .
$$

**Internal-model structure.**

- **Ramp.** $R=1/s^2$, and we need $S/s^2$ to be stable. $D_p$ supplies one factor $s$, so $D_c$ must supply a second one.
- **Disturbance.** The disturbance enters at the plant input, with $D=2/(s^2+4)$. We need $PS\cdot 2/(s^2+4)=2D_c/\big(\varphi(s^2+4)\big)$ to be stable. Since $N_p=1$ has no zeros at $\pm2j$, $D_c$ itself must contain $s^2+4$.

So $D_c=s(s^2+4)(s^2+d_1s+d_0)$ and $N_c=\sum_{i=0}^5 n_is^i$. Counting unknowns gives the order: $\varphi$ is monic of degree 8, so it has 8 coefficients to assign, and there are 8 unknowns ($d_1,d_0,n_0,\dots,n_5$). This provides a sufficient fifth-order construction for the selected pole assignment; it is not a minimum-order claim for the stabilization problem.

**Pole placement.** Set $\varphi=(s+2)^8$, that is
$$
s(s^2+0.2s+1)\,s(s^2+4)(s^2+d_1s+d_0)+N_c(s)=(s+2)^8 .
$$
This linear (Sylvester) system has the unique solution $d_1=15.8$, $d_0=103.84$ and
$$
N_c=347.432\,s^5+584.16\,s^4+1645.728\,s^3+1376.64\,s^2+1024\,s+256 .
$$
These are exactly the coefficients of the headline $C$, since $N_c$ times 125 gives its numerator and $25s^2+395s+2596=25(s^2+15.8s+103.84)$.

- The controller poles are $0$, $\pm2j$ and $-7.9\pm j6.437$.
- The controller zeros are $-0.354$, $-0.314\pm j0.746$ and $-0.349\pm j1.746$. So $C$ is stable apart from its internal-model poles, and it is minimum phase.
- $\gcd(N_c,D_c)=1$.

**Proof of internal stability.** The closed-loop characteristic polynomial is $\varphi=D_pD_c+N_pN_c=(s+2)^8$, which is Hurwitz. Both factorizations are coprime: $N_p=1$, and $\gcd(N_c,D_c)=1$. So by the gang-of-four argument, every closed-loop transfer function is a proper rational function with denominator $\varphi$:
$$
S=\frac{s^2(s^2+4)(5s^2+s+5)(25s^2+395s+2596)}{125(s+2)^8},\qquad PS=\frac{s(s^2+4)(25s^2+395s+2596)}{25(s+2)^8},
$$
$$
CS=\frac{s(5s^2+s+5)\,(43429s^5+73020s^4+205716s^3+172080s^2+128000s+32000)}{625(s+2)^8},\qquad T=\frac{43429s^5+73020s^4+205716s^3+172080s^2+128000s+32000}{125(s+2)^8}.
$$
All of them are stable. In particular, $PS$ and $CS$ are stable, so the loop is internally stable.

The cancellations are all safe:

- The controller's marginal poles $0$ and $\pm2j$ are not cancelled by plant zeros, because $P$ has no zeros.
- They appear in the loop only as zeros of $S$ and $PS$.
- The plant's lightly damped poles $-0.1\pm j0.995$ are not cancelled. They appear as zeros of $S$ and $CS$.
- $\varphi(0)=N_c(0)=256\neq0$ and $\varphi(\pm2j)=N_c(\pm2j)\neq0$.

**Proof of asymptotic tracking and rejection.** Both inputs are applied together, and superposition holds.

- **Ramp.** With $R=1/s^2$,
$$
S(s)R(s)=\frac{(s^2+4)(5s^2+s+5)(25s^2+395s+2596)}{125(s+2)^8}.
$$
The double zero of $S$ at $s=0$ (one $s$ from $D_p$, one from $D_c$) cancels $1/s^2$ exactly.
- **Sinusoidal disturbance.** With $D=2/(s^2+4)$,
$$
P(s)S(s)D(s)=\frac{2s(25s^2+395s+2596)}{25(s+2)^8}.
$$
The zeros of $PS$ at $\pm2j$, which come from $D_c$, cancel the disturbance poles.

The total error is $E=SR-PSD$, which is the $E(s)$ given in the headline. It is strictly proper, with degree 6 over degree 8, and all its poles are at $-2$. So $e(t)=q(t)e^{-2t}\to0$ as $t\to\infty$. The final-value theorem gives $\lim_{t\to\infty} e(t)=\lim_{s\to0}sE(s)=0$, and similarly the velocity error constant is infinite.

**Numerical check.** The inverse Laplace transform of $E$, confirmed by a separate simulation of $y=Tr+PSd$ with r(t) = t and d(t) = sin 2t, gives:

| $t$ | 0–40 (max) | 10 | 15 | 20 | 30 |
|---|---|---|---|---|---|
| $e(t)$ | $\max|e|=0.342$ at $t\approx4.65$ | $5.4\times10^{-3}$ | $5.7\times10^{-6}$ | $2.2\times10^{-9}$ | $9\times10^{-17}$ |

### 1.12.medium

**Answer:**
**Headline:** one internally stabilizing proper controller is $C(s)=\dfrac{139s-59}{s-10}$. It places all closed-loop poles at $s=-1$ (a triple pole), and the DC gain of $G_{yd}=P/(1+PC)$ is $G_{yd}(0)=0$.

Write $P=n_p/d_p$ with $n_p=s$ and $d_p=(s-1)(10s+1)=10s^2-9s-1$. Write $C=n_c/d_c$ with $n_c,d_c$ coprime. The characteristic polynomial is

$$
\phi(s)=d_p d_c+n_p n_c .
$$

**Why a simple controller fails.** With a static gain $C=k$ we get $\phi=10s^2+(k-9)s-1$. Its constant term is $-1<0$, so it has a right-half-plane root for every $k$. An integrator in $C$ ($d_c(0)=0$) would cancel the plant zero at $s=0$, because then $\phi(0)=d_p(0)d_c(0)=0$, and a hidden closed-loop pole would sit at $0$.

**Design (pole placement, Diophantine equation).** Take $C=(b_1s+b_0)/(s+a_0)$. Then

$$
\phi=(10s^2-9s-1)(s+a_0)+s(b_1s+b_0)=10s^3+(10a_0-9+b_1)s^2+(b_0-9a_0-1)s-a_0 .
$$

Match this to $10(s+1)^3=10s^3+30s^2+30s+10$:

$$
-a_0=10,\qquad 10a_0-9+b_1=30,\qquad b_0-9a_0-1=30 .
$$

This gives $a_0=-10$, $b_1=139$ and $b_0=-59$, so

$$
C(s)=\frac{139s-59}{s-10},\qquad \phi(s)=10(s+1)^3 .
$$

$C$ is proper and real-rational. Its pole at $s=+10$ is unstable, and that is unavoidable. The constant term of any first-order design is $-a_0$, which must be positive. More generally, by parity interlacing, $P$ has one real unstable pole ($s=1$) between its real zeros in $[0,\infty]$ (at $0$ and $\infty$), so no stable $C$ can stabilize $P$.

**Internal stability (Gang of Four).** Each closed-loop map has denominator $\phi=10(s+1)^3$ and a numerator of degree at most 3:

$$
\frac{1}{1+PC}=\frac{(s-1)(10s+1)(s-10)}{10(s+1)^3},\qquad
\frac{P}{1+PC}=\frac{s(s-10)}{10(s+1)^3},
$$

$$
\frac{C}{1+PC}=\frac{(s-1)(10s+1)(139s-59)}{10(s+1)^3},\qquad
\frac{PC}{1+PC}=\frac{s(139s-59)}{10(s+1)^3}.
$$

All four maps are proper and have only the pole $-1$, so they are stable. No unstable pole/zero cancellation occurs between $P$ and $C$:
- The controller pole $10$ is not a zero of $P$, whose zeros are $0$ and $\infty$.
- The controller zero $59/139$ is not the plant pole $1$.

Equivalently, $\phi$ is formed with coprime $(n_p,d_p)$ and $(n_c,d_c)$ and is Hurwitz. The loop is therefore internally stable.

**Closed-loop poles:** $s=-1,\,-1,\,-1$, the roots of $\phi=10(s+1)^3$.

**DC gain from $d$ to $y$:**

$$
G_{yd}(s)=\frac{s(s-10)}{10(s+1)^3},\qquad G_{yd}(0)=0 .
$$

This result holds for any internally stabilizing design. Since $G_{yd}=n_pd_c/\phi$, $n_p(0)=0$ and $\phi(0)=-d_c(0)\neq 0$, we always get $G_{yd}(0)=0$. The zero comes from the plant's own zero at the origin, not from integral action.

### 1.13.medium

**Answer:**
**Headline.** On a vertical line $s=\sigma+j\omega$, with $x=\omega^2$,
$$
|W_1(\sigma+j\omega)|^2=\frac{1}{\big((\sigma+1)^2+\omega^2\big)\Big(\big(\omega^2+\sigma^2+\sigma+1\big)^2-3\omega^2\Big)}=\frac{1}{f_\sigma(\omega^2)} .
$$
All three curves ($\sigma=0.1$, $1$, $10$) have the following shape:

- They start at the real value $W_1(\sigma)=1/\big((\sigma+1)(\sigma^2+\sigma+1)\big)$.
- They decrease strictly and monotonically in $\omega$, with no resonance peak.
- They decay like $1/\omega^3$, i.e. $-60$ dB/decade.
- They are strictly nested: the curve for a larger $\sigma$ lies strictly below the curve for a smaller $\sigma$ at every $\omega$.

The $\sigma=0.1$ curve is close to the Butterworth curve on the imaginary axis, $1/\sqrt{1+\omega^6}$. At zero frequency, the $\sigma=10$ magnitude is exactly 1000 times smaller than the $\sigma=0.1$ magnitude; it falls by about 2.57 dB between zero and 5 rad/s.

**Derivation.** $W_1(s)=\dfrac{1}{(s+1)(s^2+s+1)}$, with poles $-1$ and $p,\bar p=-\tfrac12\pm j\tfrac{\sqrt3}{2}$. Then $|s+1|^2=(\sigma+1)^2+\omega^2$. With $a=\sigma+\tfrac12$ and $b=\tfrac{\sqrt3}{2}$,
$$
|s-p|^2|s-\bar p|^2=\big(a^2+(\omega-b)^2\big)\big(a^2+(\omega+b)^2\big)=(\omega^2+a^2+b^2)^2-4b^2\omega^2,
$$
and $a^2+b^2=\sigma^2+\sigma+1$. This gives the formula above. Expanding in $x=\omega^2$:
$$
f_\sigma(x)=x^3+(3\sigma^2+4\sigma)\,x^2+(3\sigma^4+8\sigma^3+8\sigma^2+2\sigma)\,x+\big(\sigma^3+2\sigma^2+2\sigma+1\big)^2 .
$$
At $\sigma=0$ this reduces to $f_0(x)=1+x^3$, which is the Butterworth magnitude $1/\sqrt{1+\omega^6}$.

For the three requested values:

| $\sigma$ | $f_\sigma(x)$ |
|---|---|
| $0.1$ | $x^3+0.43x^2+0.2883x+1.490841$ |
| $1$ | $x^3+7x^2+21x+36$ |
| $10$ | $x^3+340x^2+38820x+1490841$ |

**Shape of each curve.**

- **No peaks.** For $\sigma>0$, every coefficient of $f_\sigma$ is positive. So $f_\sigma$ is strictly increasing on $x\ge0$, and $|W_1(\sigma+j\omega)|$ is strictly decreasing in $\omega\ge0$. The maximum is at $\omega=0$, where it equals $W_1(\sigma)$.
- **High-frequency behaviour.** $|W_1|\approx\omega^{-3}$ for $\omega\gg\max(1,\sigma)$. All three curves merge onto the same $-60$ dB/decade asymptote.

**Plot description.** The horizontal axis is frequency $\omega$ in rad/s, on a log scale from $10^{-1}$ to $10^2$. The vertical axis is the magnitude $|W_1(\sigma+j\omega)|$ in dB, i.e. $20\log_{10}|W_1|$. A linear-scale plot of $|W_1|$ looks the same in shape, but the $\sigma=10$ curve is then visually flat near zero. Key values:

| $\omega$ | $\sigma=0.1$: $|W_1|$ (dB) | $\sigma=1$: $|W_1|$ (dB) | $\sigma=10$: $|W_1|$ (dB) | ref. $\sigma=0$ |
|---|---|---|---|---|
| 0 | 0.8190 (-1.73) | 0.16667 (-15.56) | $8.190\times10^{-4}$ (-61.73) | 1 |
| 0.5 | 0.7892 (-2.06) | 0.15485 (-16.20) | $8.163\times10^{-4}$ (-61.76) | 0.9923 |
| 1 | 0.5582 (-5.06) | 0.12403 (-18.13) | $8.085\times10^{-4}$ (-61.85) | 0.7071 |
| 2 | 0.11662 (-18.66) | 0.05812 (-24.71) | $7.781\times10^{-4}$ (-62.18) | 0.12403 |
| 5 | $7.930\times10^{-3}$ (-42.01) | $6.974\times10^{-3}$ (-43.13) | $6.098\times10^{-4}$ (-64.30) | $8.000\times10^{-3}$ |
| 10 | $9.978\times10^{-4}$ (-60.02) | $9.658\times10^{-4}$ (-60.30) | $3.199\times10^{-4}$ (-69.90) | $1.000\times10^{-3}$ |
| 20 | $1.249\times10^{-4}$ (-78.07) | $1.239\times10^{-4}$ (-78.14) | $8.593\times10^{-5}$ (-81.32) | $1.25\times10^{-4}$ |
| 100 | $1.000\times10^{-6}$ (-120.00) | $9.997\times10^{-7}$ (-120.00) | $9.832\times10^{-7}$ (-120.15) | $10^{-6}$ |

Some exact values: $W_1(0.1)=1000/1221$, $W_1(1)=1/6$, $W_1(10)=1/1221$, and $|W_1(1+3j)|=1/39$.

The frequency at which each curve has fallen by a factor $1/\sqrt2$ from its value at $\omega=0$ is:

| $\sigma$ | $\omega$ at $-3$ dB |
|---|---|
| 0 | 1 |
| 0.1 | 0.971 |
| 1 | 1.084 |
| 10 | 5.47 |

So the $\sigma=10$ curve is a low, flat plateau near $-62$ dB that turns down near $\omega\approx10$ and joins the $\omega^{-3}$ asymptote. The $\sigma=1$ curve starts 15.6 dB down and rolls off gently. The $\sigma=0.1$ curve is nearly the Butterworth shape: about 1.7 dB below it at low frequency and indistinguishable from it for $\omega\gtrsim5$.

**Comparison.**

1. **Ordering in $\sigma$.** For each fixed $\omega$, every factor $|s-p_i|^2=(\sigma-\operatorname{Re}p_i)^2+(\omega-\operatorname{Im}p_i)^2$ increases strictly in $\sigma$ for $\sigma>\operatorname{Re}p_i$. All poles satisfy $\operatorname{Re}p_i\le-\tfrac12$. So $|W_1(\sigma+j\omega)|$ is strictly decreasing in $\sigma$ on $\sigma>-\tfrac12$, which gives
$$
|W_1(10+j\omega)|<|W_1(1+j\omega)|<|W_1(0.1+j\omega)|<|W_1(j\omega)|\quad\text{for every }\omega\ge0 .
$$
Moving the evaluation line to the right moves it away from all three poles, so the magnitude drops.
2. **Effect on the low-frequency level.** The low-frequency level $W_1(\sigma)\approx\sigma^{-3}$ for large $\sigma$ drops sharply: by $-1.7$, $-15.6$ and $-61.7$ dB respectively. The flat region widens to roughly $\omega\lesssim\sigma$, because $|s|\approx\sigma$ dominates until $\omega$ is comparable to $\sigma$.
3. **High-frequency behaviour.** For $\omega\gg\sigma$, $|s|\approx\omega$, so all curves approach $\omega^{-3}$. The value of $\sigma$ matters less and less at high frequency.
4. **Maximum-modulus principle.** $W_1$ is analytic in $\operatorname{Re}s>-\tfrac12$, and $W_1(s)\to0$ as $|s|\to\infty$. So on each closed right half-plane $\operatorname{Re}s\ge\sigma_0$ (for $\sigma_0>-\tfrac12$), $|W_1|$ attains its supremum on the boundary line. That supremum is
$$
\sup_{\operatorname{Re}s\ge\sigma_0}|W_1(s)|=\sup_\omega|W_1(\sigma_0+j\omega)|=W_1(\sigma_0)
$$
(for $\sigma_0\ge0$). In particular $\|W_1\|_\infty=1$, attained on the imaginary axis at $\omega=0$. Each plotted curve lies below the curve of every line to its left, and none exceeds the $H_\infty$ bound 1. Only on lines closer to the poles, with $-\tfrac12<\sigma<0$, could a resonance peak appear. On the three lines asked for there is none.

### 1.14.medium

**Answer:**
$$
m \ge 1.5^{-\frac{\pi - 2\arctan(0.05)}{2\arctan(0.05)}} = 1.5^{\,1 - \frac{\pi}{2\arctan(1/20)}} \approx 4.359 \times 10^{-6}
$$

Since $P(2) = 0$, $S(2) = 1$. With $a = 2$, the Poisson weight of the band $|\omega| \le 0.1$ is $\theta = \frac{2}{\pi}\arctan(0.05) \approx 0.03180$. Bounding $\log|S| \le \log m$ on the band and $\le \log 1.5$ elsewhere gives $0 = \log|S(2)| \le \theta\log m + (1-\theta)\log 1.5$, so $\log m \ge -\frac{1-\theta}{\theta}\log 1.5$.

### 1.15.medium

**Answer:**
**Headline controller.** A single lead network:
$$
C(s)=\frac{300\,(s+3)}{s+30}.
$$
It is proper and internally stabilizing, with closed-loop poles $-5.358$ and $-12.321\pm j4.020$. It achieves
$$
\sup_{0\le\omega\le1}|S(j\omega)|=|S(j1)|=\sqrt{\tfrac{901}{846301}}=0.03263<0.05,\qquad \|S\|_\infty=1.2837<1.4\ \text{ at }\ \omega=17.97\ \text{rad/s}.
$$

**Internal stability.** $P=1/s^2$ and $C=300(s+3)/(s+30)$ are coprime factorizations. The characteristic polynomial is
$$
\varphi(s)=s^2(s+30)+300(s+3)=s^3+30s^2+300s+900 .
$$
Its coefficients are all positive, and the Routh condition for a cubic holds: $30\cdot300=9000>900$. So $\varphi$ is Hurwitz, with roots $-5.358$ and $-12.321\pm j4.020$. The gang of four is
$$
S=\frac{s^2(s+30)}{\varphi},\quad PS=\frac{s+30}{\varphi},\quad CS=\frac{300\,s^2(s+3)}{\varphi},\quad T=\frac{300(s+3)}{\varphi}.
$$
All four are proper and have Hurwitz denominator $\varphi$. In particular, $PS$ and $CS$ are stable, so the loop is internally stable. There are no pole-zero cancellations, because $\varphi(0)=900\neq0$.

**Exact sensitivity magnitude.** With $x=\omega^2$,
$$
|S(j\omega)|^2=\frac{\omega^4(\omega^2+900)}{(900-30\omega^2)^2+\omega^2(300-\omega^2)^2}=\frac{N(x)}{D(x)},\qquad N=x^2(x+900),\ \ D=x^3+300x^2+36000x+810000 .
$$
Its derivative is
$$
\frac{d}{dx}\frac{N}{D}=\frac{-600\,x\,(x^3-120x^2-58050x-2430000)}{D^2}.
$$
The cubic in parentheses has exactly one positive root, by Descartes' rule (one sign change), at $x^*=323.008$, i.e. $\omega^*=17.972$ rad/s. The cubic is negative on $(0,x^*)$ and positive beyond. So $|S(j\omega)|$ increases strictly from $0$ at $\omega=0$ up to its single maximum at $\omega^*$, and then decreases to $1$ as $\omega\to\infty$.

**Verification of the low-frequency requirement.** Because $|S|$ is increasing on $[0,1]$, its supremum there is at $\omega=1$:
$$
|S(j1)|^2=\frac{901}{870^2+299^2}=\frac{901}{846301},\qquad |S(j1)|=0.03263<0.05 .
$$
An independent bound holds for $0\le\omega\le1$: the denominator is at least $870^2$ and the numerator at most $901\,\omega^4$. So
$$
|S(j\omega)|\le\frac{\sqrt{901}}{870}\,\omega^2< 0.0346<0.05 .
$$

**Verification of the peak sensitivity.** At the unique maximum,
$$
\|S\|_\infty=|S(j\omega^*)|=1.28365<1.4,\qquad \omega^*=17.97\ \text{rad/s}.
$$
This was confirmed by a dense frequency grid on $[10^{-3},10^4]$. $|S|$ crosses 1 at $\omega=8.80$ rad/s.

**Tabulated $|S(j\omega)|$:**

| $\omega$ | 0.1 | 0.5 | 1 | 2 | 5 | 8.80 | 10 | 17.97 | 25 | 50 | 100 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $|S|$ | 0.00033 | 0.0083 | 0.0326 | 0.123 | 0.550 | 1.000 | 1.090 | 1.284 (max) | 1.244 | 1.099 | 1.029 |

Both specifications hold with strict inequality and with margin: $0.0326$ against $0.05$, and $1.284$ against $1.4$.

### 1.16.medium

**Answer:**
**Headline:** $\inf \|S\|_\infty = 6$; the infimum is **not attained**; the admissible sequence $S_n(s)=\dfrac{(s-2)(s-3)(s+6n+5)}{(s+2)(s+3)(s+n)}$ has $\|S_n\|_\infty = 6+5/n \to 6$.

**Admissibility constraints.** For any proper real-rational $C$ that internally stabilizes the loop, the Gang of Four $S,\ PS,\ CS,\ T=1-S$ are stable. $PS$ stable with $P$ having poles at $2,3$ forces $S(2)=S(3)=0$. $T=P\cdot(CS)$ with $CS$ stable and $P(1)=0$ gives $T(1)=0$, i.e. $S(1)=1$. $P$ strictly proper and $C$ proper give $S(\infty)=1$.

**Lower bound.** Let $B(s)=\dfrac{(s-2)(s-3)}{(s+2)(s+3)}$, so $|B(j\omega)|=1$. Define $\tilde S=S/B$. The zeros of $S$ at $2,3$ cancel the zeros of $B$, so $\tilde S$ is proper, real-rational, with poles only in the open LHP; it is analytic on the closed RHP (including $\infty$) and $\|\tilde S\|_\infty=\|S\|_\infty$. Moreover

$$
\tilde S(1)=\frac{S(1)}{B(1)}=\frac{1}{(-1)(-2)/\big((3)(4)\big)}=6 .
$$

By the maximum-modulus theorem, $\|S\|_\infty=\|\tilde S\|_\infty=\sup_{\mathrm{Re}\,s\ge 0}|\tilde S(s)|\ge |\tilde S(1)|=6$.

**Not attained.** If $\|S\|_\infty=6$, then $|\tilde S|$ reaches its supremum $6$ at the interior point $s=1$ of the RHP, so by maximum modulus $\tilde S\equiv 6$, i.e. $S=6B$. But then $S(\infty)=6\neq 1$, contradicting $S(\infty)=1$ (equivalently, $C=(1-S)/(PS)$ would be improper). Hence no admissible $S$ has norm $6$.

**Approaching sequence.** Take $\tilde S^{(n)}(s)=\dfrac{s+6n+5}{s+n}$, $n=1,2,\dots$, which satisfies $\tilde S^{(n)}(1)=\frac{6(n+1)}{n+1}=6$ and $\tilde S^{(n)}(\infty)=1$. Then

$$
S_n(s)=\frac{(s-2)(s-3)(s+6n+5)}{(s+2)(s+3)(s+n)},\qquad S_n(1)=1,\quad S_n(2)=S_n(3)=0,\quad S_n(\infty)=1 .
$$

Since $|S_n(j\omega)|^2=\dfrac{\omega^2+(6n+5)^2}{\omega^2+n^2}$ is decreasing in $\omega^2$, the peak is at $\omega=0$:

$$
\|S_n\|_\infty=\frac{6n+5}{n}=6+\frac{5}{n}\ \longrightarrow\ 6 .
$$

The corresponding controller $C_n=(1-S_n)/(PS_n)$ is

$$
C_n(s)=\frac{5\big(6(n+1)-(n-1)s\big)}{s+6n+5},
$$

which is proper and real-rational. With it,

$$
S=\frac{(s-2)(s-3)(s+6n+5)}{(s+n)(s+2)(s+3)},\qquad PS=\frac{(s-1)(s+6n+5)}{(s+n)(s+2)(s+3)},
$$

$$
CS=\frac{5(s-2)(s-3)\big(6(n+1)-(n-1)s\big)}{(s+n)(s+2)(s+3)},\qquad T=\frac{5(s-1)\big(6(n+1)-(n-1)s\big)}{(s+n)(s+2)(s+3)}.
$$

All four are proper with poles only at $-n,-2,-3$, so every $C_n$ internally stabilizes the loop. Therefore $\inf\|S\|_\infty=6$, it is not attained, and $\|S_n\|_\infty=6+5/n\downarrow 6$.

### 1.17.medium

**Answer:**
**Headline.** If $e(t)\to e_\infty$, $\dot e(t)\to 0$ and the controller output $u(t)\to u_\infty$ (all finite), then $e_\infty=0$ for both the I and the PID controller, because the integral state $I(t)=\int_0^t e(v)\,dv$ must then converge, and a convergent function whose derivative tends to $e_\infty$ forces $e_\infty=0$. A finite limit of $y$ alone is not enough: e.g. for $P(s)=s/(s+1)$ with $u=k_i\int e$, $k_i>0$ and $r\neq 0$, $y(t)\to k_i r/(1+k_i)$ but $e(t)\to r/(1+k_i)\neq 0$, while $u(t)$ grows like a ramp.

**Lemma.** Let $I$ be differentiable on $[0,\infty)$ with $I'(t)\to L$ and $I(t)\to I_\infty$ finite as $t\to\infty$. Then $L=0$.

*Proof.* Suppose $L\neq 0$, say $L>0$ (otherwise replace $I$ by $-I$). Choose $T$ with $I'(t)\ge L/2$ for $t\ge T$. By the mean value theorem, $I(t)-I(T)\ge \tfrac{L}{2}(t-T)\to\infty$, contradicting the convergence of $I$. $\square$

**Proof that $e_\infty=0$.** Let $r$ be constant and $I(t)=\int_0^t e(v)\,dv$. Since $e$ is continuous (it is differentiable in the PID case and $e=r-y$ with $y$ the output of a differential equation in general), $I'(t)=e(t)\to e_\infty$.

*Integral control.* $u(t)=k_i I(t)$ with $k_i\neq 0$, so

$$
I(t)=\frac{u(t)}{k_i}\;\longrightarrow\;\frac{u_\infty}{k_i}\quad (t\to\infty),
$$

which is finite. By the Lemma (with $L=e_\infty$), $e_\infty=0$.

*PID control.* $u(t)=k_p e(t)+k_i I(t)+k_d\dot e(t)$ with $k_i\neq 0$, so

$$
I(t)=\frac{u(t)-k_p e(t)-k_d\dot e(t)}{k_i}\;\longrightarrow\;\frac{u_\infty-k_p e_\infty-k_d\cdot 0}{k_i}\quad (t\to\infty),
$$

which is finite because each of $u$, $e$, $\dot e$ has a finite limit. Again $I'(t)=e(t)\to e_\infty$, and the Lemma gives $e_\infty=0$. (Equivalently: in steady state $u_\infty=k_pe_\infty+k_i\lim I$; if $e_\infty\neq 0$ the integral term grows without bound, $|k_iI(t)|\ge |k_i||e_\infty|(t-T)/2-C$, so $u$ cannot converge.) $\square$

**Why a finite limit of the plant output is insufficient.** If only $y(t)\to y_\infty$ is assumed, then $e(t)\to r-y_\infty$ is finite, but nothing forces the integral $I(t)$ to stay bounded: the argument above needs $I$ to converge, and that comes from the boundedness/convergence of the controller output $u$, not of $y$. If $e_\infty\neq 0$, the integral term and hence $u$ grow without bound, and the plant output can still converge whenever the plant does not "see" a slowly growing input, e.g. when the plant has a zero at $s=0$ (zero DC gain, so a ramp input produces a constant output). Then the integrator can never correct the error.

*Concrete example.* Plant $P(s)=\dfrac{s}{s+1}$, realized as $\dot x=-x+u$, $y=u-x$, $x(0)=0$; controller $u(t)=k_i\int_0^t e(v)\,dv$ with $k_i>0$, $e=r-y$, $r$ constant. Since $\dot u=k_i(r-y)$ and $\dot x=-x+u$,

$$
\dot y=\dot u-\dot x=k_i(r-y)-y=-(1+k_i)\,y+k_i r,\qquad y(0)=0,
$$

so

$$
y(t)=\frac{k_i r}{1+k_i}\left(1-e^{-(1+k_i)t}\right)\to \frac{k_i r}{1+k_i},\qquad e(t)=\frac{r}{1+k_i}+\frac{k_i r}{1+k_i}e^{-(1+k_i)t}\to\frac{r}{1+k_i}\neq 0 \ (r\neq 0),
$$

and $\dot e(t)\to 0$. The map $Y/R=k_i/(s+1+k_i)$ is stable (although the loop is not internally stable: the integrator cancels the plant zero at $s=0$), and $y$ has a finite limit, yet the tracking error does not vanish. The controller output is

$$
u(t)=\frac{k_i r}{1+k_i}\,t+\frac{k_i^2 r}{(1+k_i)^2}\left(1-e^{-(1+k_i)t}\right),
$$

so the hypothesis "$u$ has a finite limit" fails, exactly as the proof requires: the integrator keeps ramping, but the zero at $s=0$ blocks this ramp from moving the steady-state output. Hence finiteness of $\lim y$ does not imply $e\to 0$; finiteness of $\lim u$ (the controller output, which contains the integral) is what does.

### 1.18.medium

**Answer:**
With $x_1=y,\ x_2=\dot y,\ \dots,\ x_n=y^{(n-1)}$ the state equations are $\dot x = Ax + Bu$, $y = Cx$ (and $D=0$) with

$$
A=\begin{bmatrix}0&1&0&\cdots&0\\0&0&1&\cdots&0\\\vdots&&\ddots&\ddots&\vdots\\0&0&\cdots&0&1\\-a_n&-a_{n-1}&\cdots&-a_2&-a_1\end{bmatrix},\qquad B=\begin{bmatrix}0\\0\\\vdots\\0\\1\end{bmatrix},\qquad C=\begin{bmatrix}1&0&\cdots&0\end{bmatrix},\qquad D=0 .
$$

Entrywise: $A_{i,i+1}=1$ for $i=1,\dots,n-1$; $A_{n,j}=-a_{n+1-j}$ for $j=1,\dots,n$; every other entry of $A$ is $0$.

Derivation. For $i=1,\dots,n-1$, differentiating the definition $x_i=y^{(i-1)}$ gives

$$
\dot x_i = y^{(i)} = x_{i+1},
$$

so row $i$ of $A$ has a single $1$ in column $i+1$ (just above the diagonal), and $B_i=0$, because $u$ does not appear. For the last state, $\dot x_n=y^{(n)}$. Solving the ODE for $y^{(n)}$ and substituting $y^{(n-j)}=x_{n-j+1}$ gives

$$
\dot x_n = y^{(n)} = -a_1 y^{(n-1)} - a_2 y^{(n-2)} - \cdots - a_n y + u = -a_n x_1 - a_{n-1}x_2 - \cdots - a_1 x_n + u .
$$

So the last row of $A$ is $[-a_n,\ -a_{n-1},\ \dots,\ -a_1]$ and $B_n=1$, which means $B=[0,\dots,0,1]^T$. The output is $y=x_1$, so $C=[1,0,\dots,0]$ and $D=0$. This is the chain-of-integrators structure: $x_n\to x_{n-1}\to\cdots\to x_1=y$ is a chain of $n$ integrators, and $u$ together with the feedback $-\sum_j a_j x_{n+1-j}$ enters only the last one.

Edge case $n=1$: there is no superdiagonal and the "last row" is the only row, so $A=[-a_1]$, $B=[1]$, $C=[1]$. This is $\dot y=-a_1y+u$.

Check: $C(sI-A)^{-1}B = 1/(s^n+a_1s^{n-1}+\cdots+a_n)$, which is the transfer function of the original ODE.

### 1.19.medium

**Answer:**
**Headline.** (a) $y[k]=a_{11}^{\,k}\,x_1[0]$. (b) $x_e=\begin{pmatrix} \dfrac{a_{12}\,r}{(1-a_{11})(1-a_{22})} \\ \dfrac{r}{1-a_{22}}\end{pmatrix}$ (needs $a_{11}\neq1$, $a_{22}\neq1$), and $|a_{11}|,|a_{22}|<1$ gives $x[k]\to x_e$ from every initial condition. (c) For $a_{11}=0.5$, $a_{12}=1$, $a_{22}=0.25$, $x[0]=0$ and a unit step input, $y[k]=\tfrac83-8\left(\tfrac12\right)^k+\tfrac{16}{3}\left(\tfrac14\right)^k$. This response rises monotonically with no overshoot to $8/3\approx2.667$.

The system is

$$
x[k+1]=\begin{pmatrix} a_{11} & a_{12}\\ 0 & a_{22}\end{pmatrix}x[k]+\begin{pmatrix}0\\1\end{pmatrix}u[k],\qquad y[k]=x_1[k].
$$

**(a) $a_{12}=0$, $u=0$.** The first row reads $x_1[k+1]=a_{11}x_1[k]+a_{12}x_2[k]=a_{11}x_1[k]$. By induction $x_1[k]=a_{11}^{\,k}x_1[0]$, so

$$
y[k]=a_{11}^{\,k}\,x_1[0],\qquad k=0,1,2,\dots
$$

Here $a_{11}^0=1$, and $x_2[k]=a_{22}^{\,k}x_2[0]$ does not reach the output. Because $a_{12}=0$, the input could not reach $y$ either: it drives only $x_2$.

**(b) Equilibrium.** With $u[k]=r$ constant, an equilibrium satisfies $x_e=Ax_e+Br$, that is, $(I-A)x_e=Br$:

$$
\begin{pmatrix}1-a_{11} & -a_{12}\\ 0 & 1-a_{22}\end{pmatrix}\begin{pmatrix}x_{1e}\\ x_{2e}\end{pmatrix}=\begin{pmatrix}0\\ r\end{pmatrix}.
$$

Since $\det(I-A)=(1-a_{11})(1-a_{22})$, the solution is unique exactly when $a_{11}\neq1$ and $a_{22}\neq1$:

$$
x_{2e}=\frac{r}{1-a_{22}},\qquad x_{1e}=\frac{a_{12}\,x_{2e}}{1-a_{11}}=\frac{a_{12}\,r}{(1-a_{11})(1-a_{22})},\qquad y_e=x_{1e}.
$$

If $a_{11}=1$ or $a_{22}=1$, there is either no equilibrium or a continuum of them, depending on $r$ and $a_{12}$. The hypothesis $|a_{ii}|<1$ rules both cases out.

*Convergence.* Let $e[k]=x[k]-x_e$. Subtracting $x_e=Ax_e+Br$ from the state equation gives $e[k+1]=Ae[k]$, so $e[k]=A^ke[0]$. Because $A$ is upper triangular,

$$
A^k=\begin{pmatrix} a_{11}^{\,k} & a_{12}\,s_k\\ 0 & a_{22}^{\,k}\end{pmatrix},\qquad s_k=\sum_{j=0}^{k-1}a_{11}^{\,j}a_{22}^{\,k-1-j}.
$$

Proof by induction: $s_1=1$, and the off-diagonal entry of $A\cdot A^k$ is $a_{11}a_{12}s_k+a_{12}a_{22}^{\,k}$, so $s_{k+1}=a_{11}s_k+a_{22}^{\,k}$, which matches the sum. In closed form,

$$
s_k=\frac{a_{11}^{\,k}-a_{22}^{\,k}}{a_{11}-a_{22}}\ \ (a_{11}\neq a_{22}),\qquad s_k=k\,a^{k-1}\ \ (a_{11}=a_{22}=a).
$$

Let $\rho=\max(|a_{11}|,|a_{22}|)<1$. Every term in the sum is at most $\rho^{k-1}$ in absolute value, so

$$
|a_{11}^{\,k}|\le\rho^k\to0,\qquad |a_{22}^{\,k}|\le\rho^k\to0,\qquad |a_{12}s_k|\le|a_{12}|\,k\,\rho^{k-1}\to0,
$$

because $k\rho^{k-1}\to0$ for $0\le\rho<1$. This bound covers the repeated-eigenvalue case $a_{11}=a_{22}$, where $A$ can be a Jordan block, and needs no special treatment. Hence $A^k\to0$ and $e[k]\to0$ for every $e[0]$. Every initial condition therefore converges to $x_e$, and $y[k]\to a_{12}r/\big((1-a_{11})(1-a_{22})\big)$. (Equivalently, the eigenvalues of $A$ are its diagonal entries $a_{11},a_{22}$, and all lie inside the unit circle.)

**(c) Step response for $a_{11}=0.5$, $a_{12}=1$, $a_{22}=0.25$, $x[0]=0$, $u[k]=1$.** Program (iterate the recursion directly):

```python
import numpy as np
import matplotlib.pyplot as plt

A = np.array([[0.5, 1.0], [0.0, 0.25]])
B = np.array([0.0, 1.0])
x_state = np.zeros(2)
N = 25
y = np.empty(N + 1)
for k in range(N + 1):
    y[k] = x_state[0]
    x_state = A @ x_state + B
plt.stem(np.arange(N + 1), y)
plt.axhline(8 / 3, color="gray", linestyle="--")
plt.xlabel("k (samples)")
plt.ylabel("y[k]")
plt.title("Unit step response")
plt.grid(True)
plt.show()
```

*Closed form.* From the recursion, $x_2[k]=\tfrac43\left(1-(\tfrac14)^k\right)$ and $x_1[k+1]=\tfrac12x_1[k]+x_2[k]$. The general distinct-eigenvalue step formula (with $x[0]=0$) is

$$
y[k]=\frac{a_{12}\,r}{(1-a_{11})(1-a_{22})}\left[1-\frac{(1-a_{22})a_{11}^{\,k}-(1-a_{11})a_{22}^{\,k}}{a_{11}-a_{22}}\right].
$$

With the given numbers, this becomes

$$
y[k]=\frac{8}{3}-8\left(\frac12\right)^k+\frac{16}{3}\left(\frac14\right)^k,\qquad \lim_{k\to\infty}y[k]=\frac{8}{3}\approx2.6667 .
$$

This matches part (b): $x_e=(8/3,\ 4/3)$.

| $k$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | $\infty$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $y[k]$ exact | 0 | 0 | 1 | 7/4 | 35/16 | 155/64 | 651/256 | 2667/1024 | 10795/4096 | 43435/16384 | 174251/65536 | 8/3 |
| $y[k]$ | 0 | 0 | 1.0000 | 1.7500 | 2.1875 | 2.4219 | 2.5430 | 2.6045 | 2.6355 | 2.6511 | 2.6589 | 2.6667 |

*Description of the plot.*
- **First two samples.** $y[0]=y[1]=0$. The output lags the input by two samples (one more than a relative-degree-1 system) because the input enters $x_2$ and reaches $x_1=y$ only through $a_{12}$; the relative degree is 2.
- **Rise.** The response then increases monotonically with no overshoot. The increments are $y[k+1]-y[k]=4(\tfrac12)^k-4(\tfrac14)^k\ge0$.
- **Settling.** It enters the 2% band around $8/3$ at $k=8$, because $y[8]=2.6355>0.98\cdot\tfrac83=2.6133$.
- **Convergence rate.** It approaches $8/3$ geometrically, at the rate of the slower eigenvalue $0.5$.

### 1.20.medium

**Answer:**
**Headline:** the equilibrium is $Y_e=\dfrac{I_e+G_e}{1-a}$ with $I_e=0$, so $Y_e=\dfrac{G_e}{1-a}$. For $a=0.75$ this gives $\Delta Y_e=4\,\Delta G_e$. The state model with $x=[C,\ I]^T$ is

$$
x[k+1]=\begin{bmatrix} a & a\\ ab-b & ab\end{bmatrix}x[k]+\begin{bmatrix} a\\ ab\end{bmatrix}G[k],\qquad Y[k]=\begin{bmatrix}1 & 1\end{bmatrix}x[k]+G[k].
$$

**State model derivation.** Substitute $Y[k]=C[k]+I[k]+G[k]$:

$$
C[k+1]=aY[k]=aC[k]+aI[k]+aG[k].
$$

Then

$$
I[k+1]=b\big(C[k+1]-C[k]\big)=b\big(aC[k]+aI[k]+aG[k]-C[k]\big)=(ab-b)C[k]+ab\,I[k]+ab\,G[k].
$$

So, in terms of $a$ and $b$,

$$
A=\begin{bmatrix} a & a\\ ab-b & ab\end{bmatrix},\quad B=\begin{bmatrix} a\\ ab\end{bmatrix},\quad C_{\mathrm{out}}=\begin{bmatrix}1&1\end{bmatrix},\quad D=1 .
$$

**Equilibrium.** At an equilibrium, $C[k]=C_e$, $I[k]=I_e$, $G[k]=G_e$ and $Y[k]=Y_e$. The consumption equation gives $C_e=aY_e$. Then

$$
Y_e=C_e+I_e+G_e=aY_e+I_e+G_e\ \Longrightarrow\ Y_e=\frac{I_e+G_e}{1-a}\quad(a\neq 1).
$$

The investment equation gives $I_e=b(C_e-C_e)=0$. So

$$
I_e=0,\qquad C_e=\frac{a\,G_e}{1-a},\qquad Y_e=\frac{G_e}{1-a}.
$$

The state model gives the same result. Here $\det(I-A)=(1-a)(1-ab)+ab(1-a)=1-a$, and

$$
x_e=(I-A)^{-1}BG_e=\frac{1}{1-a}\begin{bmatrix}1-ab & a\\ -(b-ab) & 1-a\end{bmatrix}\begin{bmatrix}a\\ ab\end{bmatrix}G_e=\begin{bmatrix}\frac{a}{1-a}\\ 0\end{bmatrix}G_e .
$$

**Multiplier.** $Y_e$ is linear in $G_e$, so a permanent change $\Delta G_e$ gives $\Delta Y_e=\Delta G_e/(1-a)$. For $a=0.75$:

$$
\Delta Y_e=\frac{1}{1-0.75}\,\Delta G_e=4\,\Delta G_e .
$$

The equilibrium GNP therefore rises by four times the increase in government expenditure.

### 1.21.medium

**Answer:**
Headline: with $\omega_0=\sqrt{k/m}$, $\zeta=c/(2\sqrt{km})$, $u=F/k$, $\tau=\omega_0 t$, $z_1=q$, $z_2=dq/d\tau=\dot q/\omega_0$ and $v=u=F/k$, the oscillator becomes

$$
\frac{dz_1}{d\tau}=z_2,\qquad \frac{dz_2}{d\tau}=-z_1-2\zeta z_2+v .
$$

So the normalized dynamics depend only on the damping parameter $\zeta$. Equivalently they depend on $Q=1/(2\zeta)=\sqrt{km}/c$.

(a) Since $m>0$, divide $m\ddot q+c\dot q+kq=F$ by $m$:

$$
\ddot q+\frac{c}{m}\dot q+\frac{k}{m}q=\frac{F}{m}.
$$

Each coefficient matches the normalized form:

$$
2\zeta\omega_0=2\cdot\frac{c}{2\sqrt{km}}\cdot\sqrt{\frac{k}{m}}=\frac{c}{m},\qquad \omega_0^2=\frac{k}{m},\qquad \omega_0^2u=\frac{k}{m}\cdot\frac{F}{k}=\frac{F}{m}.
$$

Hence

$$
\ddot q+2\zeta\omega_0\dot q+\omega_0^2q=\omega_0^2u,\qquad u=F/k .
$$

(b) Rescale time by $\tau=\omega_0 t$. Since $\omega_0>0$ is constant, $d\tau/dt=\omega_0$, so by the chain rule

$$
\dot q=\omega_0\frac{dq}{d\tau},\qquad \ddot q=\omega_0^2\frac{d^2q}{d\tau^2}.
$$

Substitute these into (a):

$$
\omega_0^2\frac{d^2q}{d\tau^2}+2\zeta\omega_0^2\frac{dq}{d\tau}+\omega_0^2q=\omega_0^2u .
$$

Dividing by $\omega_0^2>0$ gives

$$
\frac{d^2q}{d\tau^2}+2\zeta\frac{dq}{d\tau}+q=u .
$$

Now let $z_1=q$, $z_2=dq/d\tau=\dot q/\omega_0$ and $v=u=F/k$. Then $dz_1/d\tau=z_2$ and $dz_2/d\tau=d^2q/d\tau^2=-z_1-2\zeta z_2+v$, which is the stated normal form. The only parameter left is $\zeta$, because $\omega_0$ has been absorbed into the time scale and the static gain $1/k$ has been absorbed into the input. In terms of the quality factor $Q=1/(2\zeta)$ the second equation reads $dz_2/d\tau=-z_1-z_2/Q+v$. Here $Q=\sqrt{km}/c$, so $Q$ and $\zeta$ carry the same information.

### 1.22.medium

**Answer:**
$$
\tau = \sqrt{\frac{EV}{JX}}\;t, \qquad \mu = \frac{P_m X}{EV} = \frac{P_m}{P_{\max}}, \quad P_{\max} = \frac{EV}{X},
$$

which gives $\dfrac{d^2\varphi}{d\tau^2} = \mu - \sin\varphi$ (divide by $EV/X$ and rescale time by the small-oscillation frequency $\sqrt{EV/(JX)}$).

Pendulum analogy: $\varphi$ is the angle of a frictionless pendulum with inertia $J$; the electrical term $\frac{EV}{X}\sin\varphi$ plays the role of the gravity torque $mgl\sin\varphi$, and the mechanical power $P_m$ acts as a constant torque applied at the pivot, so $\mu$ is the applied torque relative to the maximum restoring torque. For $|\mu| < 1$ there are two equilibria per revolution: a stable center at $\varphi = \arcsin\mu$ (synchronous operation, with undamped rotor swings about it) and a saddle at $\varphi = \pi - \arcsin\mu$; a disturbance large enough to pass the saddle makes the pendulum go over the top (loss of synchronism). At $|\mu| = 1$ the two equilibria merge, and for $|\mu| > 1$ there is none: the pendulum always whirls (the generator cannot stay synchronized).

### 1.23.medium

**Answer:**
With $u = [\,I \quad T_d\,]^T$ and time $t$ (only the states are normalized), $\dfrac{dx}{dt} = Ax + Bu$ with

$$
A = \begin{bmatrix} 0 & 0 & \omega_0 & 0 \\ 0 & 0 & 0 & \omega_0 \\ -\frac{k}{J_1\omega_0} & \frac{k}{J_1\omega_0} & -\frac{c}{J_1} & \frac{c}{J_1} \\ \frac{k}{J_2\omega_0} & -\frac{k}{J_2\omega_0} & \frac{c}{J_2} & -\frac{c}{J_2} \end{bmatrix}, \qquad B = \begin{bmatrix} 0 & 0 \\ 0 & 0 \\ \frac{k_I}{J_1\omega_0} & 0 \\ 0 & \frac{1}{J_2\omega_0} \end{bmatrix},
$$

where $\frac{k}{J_1\omega_0} = \frac{\omega_0 J_2}{J_1 + J_2}$ and $\frac{k}{J_2\omega_0} = \frac{\omega_0 J_1}{J_1 + J_2}$. Equivalently: $\dot x_1 = \omega_0x_3$, $\dot x_2 = \omega_0x_4$, $\dot x_3 = \frac{1}{J_1\omega_0}\left[k_I I - c\,\omega_0(x_3 - x_4) - k(x_1 - x_2)\right]$, $\dot x_4 = \frac{1}{J_2\omega_0}\left[T_d - c\,\omega_0(x_4 - x_3) - k(x_2 - x_1)\right]$. (For $c = 0$ the eigenvalues are $0, 0, \pm i\omega_0$.)

### 1.24.medium

**Answer:**
**Headline.** The shifted function $\tilde x(\tau)=x(\tau+t_0)$ satisfies $\dfrac{d\tilde x}{d\tau}=f(\tilde x(\tau))$ and $\tilde x(0)=x_0$, by the chain rule and because $f$ does not depend on time.

**Proof.** Let $x:J\to\mathbb R^n$ be a solution of $\dot x=f(x)$ on an interval $J$ with $t_0\in J$ and $x(t_0)=x_0$. Define $\tau=t-t_0$ and

$$
\tilde x(\tau)=x(\tau+t_0),\qquad \tau\in \tilde J:=J-t_0=\{t-t_0: t\in J\},
$$

so $0\in\tilde J$. The map $\tau\mapsto \tau+t_0$ is differentiable with derivative $1$, and $x$ is differentiable on $J$, so by the chain rule $\tilde x$ is differentiable on $\tilde J$ and

$$
\frac{d\tilde x}{d\tau}(\tau)=\frac{dx}{dt}\Big|_{t=\tau+t_0}\cdot\frac{d(\tau+t_0)}{d\tau}=\dot x(\tau+t_0)=f\big(x(\tau+t_0)\big)=f\big(\tilde x(\tau)\big).
$$

The third equality uses that $x$ solves $\dot x=f(x)$ at the time $t=\tau+t_0\in J$; the right-hand side contains no explicit time, so evaluating it at time $\tau+t_0$ gives the same function $f$ of the state. For the initial condition,

$$
\tilde x(0)=x(0+t_0)=x(t_0)=x_0 .
$$

Hence $\tilde x$ solves $\dfrac{d\tilde x}{d\tau}=f(\tilde x)$, $\tilde x(0)=x_0$, with $\tau=t-t_0$. $\square$

*Remark (uniqueness, not needed above).* If $f$ is locally Lipschitz, solutions are unique, so $\tilde x$ is *the* solution starting at $x_0$ at time $0$. Writing $\phi(\tau,x_0)$ for that solution, every solution with $x(t_0)=x_0$ is $x(t)=\phi(t-t_0,x_0)$: for autonomous systems the response depends only on elapsed time, and one may take $t_0=0$ without loss of generality. The argument fails for $\dot x=f(x,t)$, where the same computation gives $d\tilde x/d\tau=f(\tilde x,\tau+t_0)$, a different equation.

### 1.25.medium

**Answer:**
**Headline.** With state $x=(q,\dot q)$, $V=\tfrac12 m\dot q^2+\tfrac12 kq^2$ is positive definite and radially unbounded, $\dot V=-c\dot q^2\le 0$, and the largest invariant set in $\{\dot V=0\}=\{\dot q=0\}$ is the origin; by the Krasovskii-LaSalle principle the origin is globally asymptotically stable.

**Theorem used (Krasovskii-LaSalle invariance principle).** Let $\dot x=f(x)$ with $f$ locally Lipschitz and $f(0)=0$. Let $V:\mathbb R^n\to\mathbb R$ be $C^1$, positive definite, and suppose that on a compact sublevel set $\Omega_r=\{x: V(x)\le r\}$ we have $\dot V(x)=\nabla V(x)\,f(x)\le 0$. Let $S=\{x\in\Omega_r:\dot V(x)=0\}$ and $M$ the largest invariant set contained in $S$. Then every solution starting in $\Omega_r$ approaches $M$ as $t\to\infty$. In particular, if $M=\{0\}$ then the origin is asymptotically stable with $\Omega_r$ in its region of attraction; if $V$ is radially unbounded and this holds for every $r>0$, the origin is globally asymptotically stable.

**State equations.** With $x_1=q$, $x_2=\dot q$ and $m,c,k>0$:

$$
\dot x_1=x_2,\qquad \dot x_2=-\frac{k}{m}x_1-\frac{c}{m}x_2 .
$$

The right-hand side is linear, hence globally Lipschitz, and the origin is the unique equilibrium.

**Step 1: $V$ is positive definite and radially unbounded.** $V(x)=\tfrac12 m x_2^2+\tfrac12 k x_1^2$ is $C^1$, $V(0)=0$, and

$$
\tfrac12\min(m,k)\,\|x\|^2\le V(x)\le \tfrac12\max(m,k)\,\|x\|^2 .
$$

So $V(x)>0$ for $x\neq 0$ and $V(x)\to\infty$ as $\|x\|\to\infty$. Each sublevel set $\Omega_r=\{V\le r\}$ is a closed, bounded ellipse, hence compact, for every $r>0$.

**Step 2: $\dot V\le 0$.** Along solutions,

$$
\dot V=m x_2\dot x_2+k x_1\dot x_1=x_2\left(-k x_1-c x_2\right)+k x_1x_2=-c\,x_2^2\le 0 .
$$

Hence $V$ is nonincreasing along solutions, so every $\Omega_r$ is positively invariant, and every solution is bounded and exists for all $t\ge 0$.

**Step 3: Lyapunov stability.** Given $\varepsilon>0$, let $r=\tfrac12\min(m,k)\varepsilon^2$, so $\Omega_r\subset\{\|x\|\le\varepsilon\}$, and let $\delta=\sqrt{2r/\max(m,k)}$, so $\{\|x\|<\delta\}\subset\Omega_r$. If $\|x(0)\|<\delta$ then $x(t)\in\Omega_r$ for all $t\ge 0$, so $\|x(t)\|\le\varepsilon$. Thus the origin is stable.

**Step 4: the largest invariant set in $\{\dot V=0\}$.** $S=\{x:\dot V(x)=0\}=\{x: x_2=0\}$ (the $q$-axis). Let $x(t)$ be a solution that stays in $S$ for all $t$. Then $x_2(t)\equiv 0$, so $\dot x_2(t)\equiv 0$, and the second state equation gives

$$
0=\dot x_2=-\frac{k}{m}x_1(t)-\frac{c}{m}\cdot 0=-\frac{k}{m}x_1(t)\quad\Longrightarrow\quad x_1(t)\equiv 0 ,
$$

since $k>0$. Hence the only trajectory remaining in $S$ is $x\equiv 0$, i.e. $M=\{0\}$.

**Conclusion.** Take any initial state $x(0)$ and choose $r\ge V(x(0))$; $\Omega_r$ is compact and positively invariant with $\dot V\le 0$ on it, and the largest invariant set in $S\cap\Omega_r$ is $\{0\}$. By the Krasovskii-LaSalle principle, $x(t)\to 0$. Together with Step 3, the origin $(q,\dot q)=(0,0)$ is (globally) asymptotically stable. Note that the plain Lyapunov theorem would not suffice, since $\dot V=-c\dot q^2$ is only negative semidefinite (it vanishes on the whole $q$-axis); the invariance argument is what rules out solutions staying where $\dot V=0$. $\square$

### 1.26.medium

**Answer:**
$A - kBC = \begin{bmatrix} k & 1 \\ -4k & -3 \end{bmatrix}$, characteristic polynomial $s^2 + (3-k)s + k$ (equivalently loop $C(sI-A)^{-1}B = \frac{1-s}{s(s+3)}$, poles $0, -3$, zero $+1$). Eigenvalues:

$$
\lambda_{1,2}(k) = \frac{(k-3) \pm \sqrt{(k-1)(k-9)}}{2}
$$

- Repeated roots: $k = 1$, double eigenvalue $s = -1$ (breakaway); $k = 9$, double eigenvalue $s = 3$ (break-in).
- Imaginary-axis crossing: $k = 3$, at $s = \pm j\sqrt{3} \approx \pm 1.732j$ (from the left into the right half-plane). The only other point on the axis is the starting eigenvalue $s = 0$ at $k = 0$.
- Loci for $0 \le k \le 12$: start at $0$ and $-3$; move toward each other on the real axis and meet at $-1$ ($k = 1$); for $1 < k < 9$ a complex pair on the circle $|s - 1| = 2$, crossing the imaginary axis at $k = 3$, reaching $1 \pm 2j$ at $k = 5$; rejoin the real axis at $+3$ ($k = 9$); then real, one moving toward the zero at $+1$ and one toward $+\infty$; at $k = 12$: $\frac{9 \pm \sqrt{33}}{2} \approx 1.628, 7.372$.
- Asymptotically stable only for $0 < k < 3$.

### 1.27.medium

**Answer:**
**Headline:** $s^2+a_1s+a_2$ is Hurwitz (all roots in $\mathrm{Re}\,s<0$) iff $a_1>0,\ a_2>0$; $s^3+a_1s^2+a_2s+a_3$ is Hurwitz iff $a_1,a_2,a_3>0$ and $a_1a_2>a_3$. Proof (real coefficients):

**Quadratic, necessity.** If the roots are real, $r_1,r_2<0$, then $a_1=-(r_1+r_2)>0$ and $a_2=r_1r_2>0$. If they are complex, $\sigma\pm j\omega$ with $\sigma<0$, then $a_1=-2\sigma>0$ and $a_2=\sigma^2+\omega^2>0$.

**Quadratic, sufficiency.** Let $a_1,a_2>0$. If the roots are complex, their real part is $-a_1/2<0$. If they are real, $r_1r_2=a_2>0$ means they have the same sign, and $r_1+r_2=-a_1<0$ means that sign is negative. In both cases the polynomial is Hurwitz.

**Cubic, key identity.** A real cubic has a real root $-\alpha$, so $\lambda(s)=(s+\alpha)(s^2+bs+c)$ with $b,c$ real. Then $a_1=\alpha+b$, $a_2=c+\alpha b$, $a_3=\alpha c$, and

$$
a_1a_2-a_3=(\alpha+b)(c+\alpha b)-\alpha c=b\,(c+\alpha^2+\alpha b)=b\,(c+\alpha a_1).
$$

**Cubic, necessity.** If $\lambda$ is Hurwitz, then $\alpha>0$, and the quadratic factor is Hurwitz, so $b,c>0$ by the quadratic case. Hence $a_1=\alpha+b>0$, $a_2=c+\alpha b>0$, $a_3=\alpha c>0$, and $a_1a_2-a_3=b(c+\alpha^2+\alpha b)>0$.

**Cubic, sufficiency.** Let $a_1,a_2,a_3>0$ and $a_1a_2>a_3$. For real $s\ge0$, $\lambda(s)\ge a_3>0$, so the real root $-\alpha$ satisfies $\alpha>0$. Then $c=a_3/\alpha>0$ and $c+\alpha a_1>0$, so the identity gives

$$
b=\frac{a_1a_2-a_3}{c+\alpha a_1}>0 .
$$

With $b,c>0$, the quadratic case puts the other two roots in the open LHP, and $-\alpha<0$. So all three roots have negative real part, i.e. the system is asymptotically stable. $\blacksquare$

### 1.28.medium

**Answer:**
**Headline.** For an LTI system $y=h*u$ with $h\in L^1(\mathbb R)$ and $u\in C^1$ with $\sup|u'|=M<\infty$, the response to $u'$ is $y'$, that is, $h*u'=(h*u)'$. The key step is time invariance: the difference quotient of the output is the response to the difference quotient of the input. The limit is then taken by dominated convergence. Linearity alone is not enough. For example, $y(t)=t\,u(t)$ is linear but time-varying; its response to $u'$ is $t\,u'(t)$, while $y'(t)=u(t)+t\,u'(t)$.

**Setting.** The zero-state response is

$$
y(t)=(h*u)(t)=\int_{-\infty}^{\infty}h(\tau)\,u(t-\tau)\,d\tau ,
$$

which by the stated regularity assumption exists (as a Lebesgue integral) for every $t$. Write $(S_\delta v)(t)=v(t+\delta)$ for the time shift and $G$ for the system map $u\mapsto h*u$.

**Step 1: the response to $u'$ is well defined.** We have $|h(\tau)u'(t-\tau)|\le M|h(\tau)|$ and $M|h|\in L^1$. So $(h*u')(t)$ exists for every $t$, and $|(h*u')(t)|\le M\|h\|_1$.

**Step 2: difference quotients commute with $G$ (this uses linearity and time invariance).** Time invariance means $G S_\delta=S_\delta G$, and for a convolution this follows from the substitution in the integral:

$$
(G S_\delta u)(t)=\int h(\tau)u(t+\delta-\tau)\,d\tau=y(t+\delta)=(S_\delta G u)(t).
$$

Linearity of $G$ (of the integral) then gives, for $\delta\neq0$,

$$
\frac{y(t+\delta)-y(t)}{\delta}=G\!\left[\frac{S_\delta u-u}{\delta}\right](t)=\int_{-\infty}^{\infty}h(\tau)\,q_\delta(t-\tau)\,d\tau,\qquad q_\delta(s)=\frac{u(s+\delta)-u(s)}{\delta}.
$$

**Step 3: pass to the limit.** Fix $t$ and take any sequence $\delta_n\to0$ with $\delta_n\neq0$.
1. *Bound.* By the mean value theorem, $q_{\delta_n}(s)=u'(s+\theta_n\delta_n)$ for some $\theta_n\in(0,1)$. Hence $|h(\tau)q_{\delta_n}(t-\tau)|\le M|h(\tau)|$, and $M|h|\in L^1$ does not depend on $n$.
2. *Pointwise limit.* Since $u$ is differentiable, $q_{\delta_n}(t-\tau)\to u'(t-\tau)$ for every $\tau$.

By the dominated convergence theorem,

$$
\lim_{n\to\infty}\frac{y(t+\delta_n)-y(t)}{\delta_n}=\int_{-\infty}^{\infty}h(\tau)\,u'(t-\tau)\,d\tau=(h*u')(t).
$$

The limit is the same for every sequence, so $y$ is differentiable at every $t$, and

$$
y'(t)=(h*u')(t)=\big(G u'\big)(t).
$$

So the zero-state response to $u'$ equals $y'$. (By dominated convergence again, with the continuity of $u'$, $y'$ is also continuous and bounded by $M\|h\|_1$.) $\blacksquare$

*Remark on one-sided signals.* If the input is switched on at $t=0$ ($u(t)=0$ for $t<0$), the hypothesis $u\in C^1(\mathbb R)$ forces $u(0)=0$. If instead $u$ jumps at $0$, its derivative contains $u(0^+)\delta(t)$, and the classical derivative of the input gives $y'=h*u'+u(0^+)h$. The result holds exactly under the smoothness that was assumed.

**Why linearity alone does not justify the conclusion.** The proof uses linearity only to turn the difference of responses $Gu(\cdot+\delta)-Gu$ into the response to the difference. Identifying $G[S_\delta u]$ with $S_\delta[Gu]$, the shifted output, requires time invariance. Without it, the output's difference quotient need not be the response to the input's difference quotient, and the limit is the wrong object.

*Concrete counterexample.* Take the system $y(t)=(Gu)(t)=t\,u(t)$.
- **Linear:** $G(\alpha u_1+\beta u_2)=\alpha\,t u_1+\beta\,t u_2$.
- **Not time invariant:** $(G S_\delta u)(t)=t\,u(t+\delta)$, whereas $(S_\delta G u)(t)=(t+\delta)u(t+\delta)$.
- **Comparison:** the response to $u'$ is $(Gu')(t)=t\,u'(t)$, but

$$
y'(t)=\frac{d}{dt}\big(t\,u(t)\big)=u(t)+t\,u'(t)\neq t\,u'(t)\quad\text{whenever }u(t)\neq0 .
$$

For example, take $u(t)\equiv1$, which is $C^1$ with bounded derivative. The response to $u'=0$ is $0$, but $y(t)=t$ has $y'=1$. With $u=\sin t$, the response to $u'$ is $t\cos t$, while $y'=\sin t+t\cos t$.

*General reason.* Consider a linear time-varying system $y(t)=\int k(t,s)u(s)\,ds$ with a smooth kernel that decays fast enough for boundary terms to vanish. Integrating by parts, the response to $u'$ is $\int k(t,s)u'(s)\,ds=-\int \partial_s k(t,s)\,u(s)\,ds$. Differentiating under the integral, $y'(t)=\int\partial_t k(t,s)\,u(s)\,ds$. These agree for all inputs only if

$$
(\partial_t+\partial_s)\,k(t,s)=0 .
$$

That condition means $k(t,s)=h(t-s)$, which is exactly time invariance. For a causal kernel, both sides pick up the same term $k(t,t)u(t)$, and the condition is unchanged.

### 1.29.medium

**Answer:**
**Headline.** $\delta*u=u$, i.e. $u(t)=\int_{-\infty}^{\infty}\delta(t-\tau)u(\tau)\,d\tau$ as distributions (and pointwise at every Lebesgue point of $u$, in particular at every continuity point); writing $u$ as this superposition of shifted impulses and using linearity, time invariance and causality gives the zero-state response $y(t)=\int_0^t h(t-\tau)u(\tau)\,d\tau$, $t>0$.

**Setting.** $u:\mathbb R\to\mathbb R$ is locally integrable with $u(t)=0$ for $t<0$. $\delta$ is the Dirac distribution, $\langle\delta,\varphi\rangle=\varphi(0)$ for test functions $\varphi\in C_c^\infty(\mathbb R)$. The system $S$ (zero initial state) maps causal inputs to outputs and is assumed linear, time invariant ($S[u(\cdot-\tau)]=S[u](\cdot-\tau)$), causal (the output on $(-\infty,T]$ depends only on the input on $(-\infty,T]$), and continuous in the sense that underlies superposition: if causal inputs $u_n\to u$ in the sense of distributions then $S[u_n]\to S[u]$ in the sense of distributions. The impulse response is $h=S[\delta]$, with $h(t)=0$ for $t<0$; we take $h$ locally integrable on $[0,\infty)$ (an impulsive part is treated in the final remark).

**Part 1: the sifting identity.**

*(a) Distributional statement.* For a test function $\varphi$, the definition of convolution of the compactly supported distribution $\delta$ with $u\in L^1_{\rm loc}$ gives

$$
\langle \delta*u,\varphi\rangle=\int_{-\infty}^{\infty}u(\tau)\,\langle\delta(s),\varphi(s+\tau)\rangle\,d\tau=\int_{-\infty}^{\infty}u(\tau)\varphi(\tau)\,d\tau=\langle u,\varphi\rangle .
$$

Hence $\delta*u=u$, which is the precise meaning of $u(t)=\int_{-\infty}^{\infty}\delta(t-\tau)u(\tau)\,d\tau$: equality as distributions, equivalently as elements of $L^1_{\rm loc}$ (almost everywhere).

*(b) Pointwise meaning via approximate identities.* Let $\rho\ge 0$ be bounded, supported in $[-1,1]$, with $\int\rho=1$ (e.g. a rectangular pulse), and $\delta_\varepsilon(t)=\varepsilon^{-1}\rho(t/\varepsilon)$; then $\delta_\varepsilon\to\delta$ in distributions. Since $\int\delta_\varepsilon=1$,

$$
\left|\int_{-\infty}^{\infty}\delta_\varepsilon(t-\tau)u(\tau)\,d\tau-u(t)\right|=\left|\int_{t-\varepsilon}^{t+\varepsilon}\delta_\varepsilon(t-\tau)\big(u(\tau)-u(t)\big)\,d\tau\right|\le 2\sup\rho\cdot\frac{1}{2\varepsilon}\int_{t-\varepsilon}^{t+\varepsilon}|u(\tau)-u(t)|\,d\tau .
$$

The right side tends to $0$ whenever $t$ is a Lebesgue point of $u$. By the Lebesgue differentiation theorem almost every $t$ is a Lebesgue point, and every point of continuity of $u$ is one. So the sifting identity holds pointwise, as the limit $\varepsilon\to 0$, at every continuity point (and a.e.). At a jump it can fail pointwise: with symmetric $\rho$ the limit is $\tfrac12\big(u(t^+)+u(t^-)\big)$, e.g. $\tfrac12$ at $t=0$ for a unit step. This is why the identity is a distributional (a.e.) statement.

**Part 2: derivation of the convolution formula.**

*Step 1 (time invariance).* Since $S[\delta]=h$, time invariance gives, for each $\tau$,

$$
S\big[\delta(\cdot-\tau)\big]=h(\cdot-\tau).
$$

*Step 2 (the input as a limit of sums of impulses).* By Part 1, $u=\int_0^\infty u(\tau)\,\delta(\cdot-\tau)\,d\tau$ (lower limit $0$ because $u$ is causal). Approximate this integral by Riemann sums: for $\Delta>0$ let $u_k=\Delta^{-1}\int_{k\Delta}^{(k+1)\Delta}u(\tau)\,d\tau$ and

$$
u_\Delta=\sum_{k\ge 0}u_k\,\Delta\,\delta(\cdot-k\Delta).
$$

For a test function $\varphi$ supported in $[a,b]$,

$$
\big|\langle u_\Delta,\varphi\rangle-\langle u,\varphi\rangle\big|=\Big|\sum_{k\ge0}\int_{k\Delta}^{(k+1)\Delta}u(\tau)\big(\varphi(k\Delta)-\varphi(\tau)\big)\,d\tau\Big|\le \Delta\,\|\varphi'\|_\infty\int_0^{|b|+\Delta}|u(\tau)|\,d\tau\to 0,
$$

so $u_\Delta\to u$ in distributions.

*Step 3 (linearity).* On any window $(-\infty,T]$ only the finitely many terms with $k\Delta\le T$ of $u_\Delta$ are present, and by causality of $S$ the output on that window depends only on them. Linearity and Step 1 therefore give

$$
y_\Delta:=S[u_\Delta]=\sum_{k\ge0}u_k\,\Delta\,h(\cdot-k\Delta).
$$

*Step 4 (passage to the limit).* For $\varphi$ supported in $[a,b]$,

$$
\langle y_\Delta,\varphi\rangle=\sum_{k\ge0}u_k\,\Delta\,\psi(k\Delta),\qquad \psi(\tau):=\int_{-\infty}^{\infty}h(s)\varphi(s+\tau)\,ds .
$$

Because $h$ is locally integrable and causal, $\psi$ is continuously differentiable, $\psi'(\tau)=\int h(s)\varphi'(s+\tau)\,ds$ is bounded on bounded sets, and $\psi(\tau)=0$ for $\tau>b$. The estimate of Step 2 with $\varphi$ replaced by $\psi$ gives

$$
\langle y_\Delta,\varphi\rangle\to\int_0^{\infty}u(\tau)\psi(\tau)\,d\tau=\int_0^\infty\!\!\int_{-\infty}^{\infty}u(\tau)h(s)\varphi(s+\tau)\,ds\,d\tau=\int_{-\infty}^{\infty}\varphi(t)\left[\int_{-\infty}^{\infty}h(t-\tau)u(\tau)\,d\tau\right]dt,
$$

where we substituted $s=t-\tau$ and used Fubini, justified by Tonelli: $\int\!\!\int |u(\tau)h(t-\tau)\varphi(t)|\,d\tau\,dt \le \|\varphi\|_\infty\|u\|_{L^1[0,b]}\|h\|_{L^1[0,b]}<\infty$, since the integrand vanishes unless $0\le\tau\le b$ and $a\le t\le b$. By the continuity of $S$, $y_\Delta\to S[u]=y$, so

$$
y(t)=\int_{-\infty}^{\infty}h(t-\tau)\,u(\tau)\,d\tau .
$$

*Step 5 (causality fixes the limits).* $u(\tau)=0$ for $\tau<0$, and $h(t-\tau)=0$ for $t-\tau<0$, i.e. for $\tau>t$. Hence the integrand vanishes outside $[0,t]$ and, for $t>0$,

$$
y(t)=\int_0^t h(t-\tau)\,u(\tau)\,d\tau ,
$$

while $y(t)=0$ for $t<0$, consistent with the zero initial state. (If $h$ is locally bounded, e.g. $h(t)=Ce^{At}B$ for a state-space system, the right side is continuous in $t$ and the formula holds for every $t>0$, not just a.e.) $\square$

*Remark (direct feedthrough).* If $h$ contains an impulse at the origin, $h=D\delta+h_r$ with $h_r$ locally integrable, the same argument applies ($\psi$ is still smooth) and gives $y=Du+h_r*u$. The usual causal-convolution convention reads $\int_0^t$ as $\int_{0^-}^{t^+}$, so that the impulse at $\tau=t$ contributes $Du(t)$ (at Lebesgue points of $u$).

### 1.30.medium

**Answer:**
**Headline.** (a) $y[k]=CA^k x[0]+\sum_{j=0}^{k-1}CA^{k-1-j}Bu[j]+Du[k]$; (b) $x[k]=A^k x[0]\to 0$ for every $x[0]$ $\iff$ every eigenvalue of $A$ satisfies $|\lambda|<1$; (c) the output tends to $M\sin(\omega k+\varphi)$ with $Me^{i\varphi}=G(e^{i\omega})=C(e^{i\omega}I-A)^{-1}B+D$; (d) $\delta x[k+1]=A\,\delta x[k]+B\,\delta u[k]$, $\delta y[k]=C\,\delta x[k]+D\,\delta u[k]$, with $A=f_x$, $B=f_u$, $C=h_x$, $D=h_u$ evaluated at $(x_e,u_e)$.

**(a) Solution formula.** We claim that for all $k\ge 0$

$$
x[k]=A^k x[0]+\sum_{j=0}^{k-1}A^{k-1-j}Bu[j],
$$

where an empty sum is zero. For $k=0$ this reads $x[0]=x[0]$. Suppose it holds for some $k$. Then

$$
x[k+1]=Ax[k]+Bu[k]=A^{k+1}x[0]+\sum_{j=0}^{k-1}A^{k-j}Bu[j]+A^{0}Bu[k]=A^{k+1}x[0]+\sum_{j=0}^{k}A^{(k+1)-1-j}Bu[j],
$$

so the claim holds for $k+1$, and by induction for every $k$. Substituting into $y[k]=Cx[k]+Du[k]$ gives

$$
y[k]=CA^k x[0]+\sum_{j=0}^{k-1}CA^{k-1-j}Bu[j]+Du[k].
$$

**(b) Stability condition.** With $u\equiv 0$, part (a) gives $x[k]=A^k x[0]$. So the claim is: $A^k x_0\to 0$ for every $x_0\in\mathbb R^n$ if and only if every eigenvalue of $A$ has $|\lambda|<1$.

*Necessity.* Suppose $Av=\lambda v$ with $v\in\mathbb C^n\setminus\{0\}$ and $|\lambda|\ge 1$. Then $\|A^k v\|=|\lambda|^k\|v\|\ge\|v\|>0$ for all $k$, so $A^k v\not\to 0$. Write $v=v_R+iv_I$ with $v_R,v_I\in\mathbb R^n$. Since $A$ is real, $A^k v=A^k v_R+iA^k v_I$. If both real sequences $A^k v_R$ and $A^k v_I$ tended to $0$, then $A^k v\to 0$ would follow, which is a contradiction. So at least one real initial state, $x_0=v_R$ or $x_0=v_I$, gives a solution that does not converge to zero.

*Sufficiency, for any $A$, including non-diagonalizable $A$.* Let $A=SJS^{-1}$ be a Jordan form, so $A^k=SJ^kS^{-1}$, and it is enough to show $J^k\to 0$. $J$ is block diagonal, so it is enough to treat one block $J_m=\lambda I+N$, where $N$ is the $m\times m$ nilpotent shift ($N^m=0$) and $|\lambda|<1$. Because $\lambda I$ and $N$ commute, the binomial theorem gives, for $k\ge m$,

$$
J_m^k=\sum_{l=0}^{m-1}\binom{k}{l}\lambda^{k-l}N^l .
$$

If $\lambda=0$, then $J_m^k=N^k=0$ for $k\ge m$. If $0<|\lambda|<1$, each coefficient obeys $\big|\binom{k}{l}\lambda^{k-l}\big|\le |\lambda|^{-l}\,k^l|\lambda|^k\to 0$. The limit holds because the ratio of consecutive terms of $c_k=k^l|\lambda|^k$ is $(1+1/k)^l|\lambda|\to|\lambda|<1$. Hence every entry of $J_m^k$ tends to zero. So $J^k\to 0$, $A^k\to 0$, and $x[k]=A^kx_0\to 0$ for every $x_0$.

**(c) Frequency response.** Assume every $|\lambda_i(A)|<1$ and let $z=e^{i\omega}$. Since $|z|=1$, $z$ is not an eigenvalue, so $zI-A$ is invertible and $G(z)=C(zI-A)^{-1}B+D$ is well defined.

First take the complex input $u_c[k]=z^k=e^{i\omega k}$ and the candidate $x_c[k]=(zI-A)^{-1}Bz^k$. Using the identity $A(zI-A)^{-1}+I=(A+zI-A)(zI-A)^{-1}=z(zI-A)^{-1}$,

$$
Ax_c[k]+Bu_c[k]=\big(A(zI-A)^{-1}+I\big)Bz^k=z(zI-A)^{-1}Bz^k=x_c[k+1],
$$

so $x_c$ solves the state equation. Its output is

$$
y_c[k]=Cx_c[k]+Du_c[k]=\big(C(zI-A)^{-1}B+D\big)e^{i\omega k}=G(e^{i\omega})e^{i\omega k}.
$$

$A,B,C,D$ are real, so taking imaginary parts commutes with the dynamics. Therefore $x_p[k]=\operatorname{Im}x_c[k]$ is a real solution for the real input $\operatorname{Im}u_c[k]=\sin(\omega k)$, with output $y_p[k]=\operatorname{Im}\big(G(e^{i\omega})e^{i\omega k}\big)$. Write $G(e^{i\omega})=Me^{i\varphi}$ with $M=|G(e^{i\omega})|$ and $\varphi=\arg G(e^{i\omega})$. Then

$$
y_p[k]=\operatorname{Im}\big(Me^{i(\omega k+\varphi)}\big)=M\sin(\omega k+\varphi).
$$

Now let $x[k]$ be the solution for an arbitrary initial state with input $u[k]=\sin(\omega k)$. The difference $e[k]=x[k]-x_p[k]$ satisfies $e[k+1]=Ae[k]$, so by (b) $e[k]=A^ke[0]\to 0$. Hence

$$
y[k]-M\sin(\omega k+\varphi)=Ce[k]\to 0 ,
$$

so the steady-state output is $y_{ss}[k]=M\sin(\omega k+\varphi)$.

The steady-state sinusoid determines $Me^{i\varphi}$ uniquely. Suppose $c\sin(\omega k+\psi)\to 0$ with $c>0$, and write $s_k=\sin(\omega k+\psi)$ and $c_k=\cos(\omega k+\psi)$. From $s_{k+1}=s_k\cos\omega+c_k\sin\omega$ and $\sin\omega\neq 0$ (because $0<\omega<\pi$), we would also get $c_k\to 0$. That contradicts $s_k^2+c_k^2=1$. So the difference of two candidate steady states $M\sin(\omega k+\varphi)$ and $M'\sin(\omega k+\varphi')$, which is itself a sinusoid of frequency $\omega$, must vanish identically. Evaluating at $k=0,1$ then gives $M\sin\varphi=M'\sin\varphi'$ and $M\cos\varphi=M'\cos\varphi'$, so $Me^{i\varphi}=M'e^{i\varphi'}$. Therefore

$$
Me^{i\varphi}=C(e^{i\omega}I-A)^{-1}B+D .
$$

**(d) Linearization.** Let $f,h$ be differentiable and let $(x_e,u_e)$ be an equilibrium, meaning $x_e=f(x_e,u_e)$, with $y_e=h(x_e,u_e)$. Define $A=\frac{\partial f}{\partial x}(x_e,u_e)$, $B=\frac{\partial f}{\partial u}(x_e,u_e)$, $C=\frac{\partial h}{\partial x}(x_e,u_e)$ and $D=\frac{\partial h}{\partial u}(x_e,u_e)$. Write $x[k]=x_e+\delta x[k]$, $u[k]=u_e+\delta u[k]$ and $y[k]=y_e+\delta y[k]$. Differentiability at $(x_e,u_e)$ means

$$
f(x_e+\delta x,u_e+\delta u)=f(x_e,u_e)+A\,\delta x+B\,\delta u+r_f(\delta x,\delta u),
$$

$$
h(x_e+\delta x,u_e+\delta u)=h(x_e,u_e)+C\,\delta x+D\,\delta u+r_h(\delta x,\delta u),
$$

where $\|r_{f}\|,\|r_h\|=o(\|(\delta x,\delta u)\|)$. Substituting into $x[k+1]=f(x[k],u[k])$ and $y[k]=h(x[k],u[k])$ and cancelling $x_e=f(x_e,u_e)$ and $y_e=h(x_e,u_e)$ gives the exact relations

$$
\delta x[k+1]=A\,\delta x[k]+B\,\delta u[k]+r_f,\qquad \delta y[k]=C\,\delta x[k]+D\,\delta u[k]+r_h .
$$

The remainders are higher than first order. Dropping them gives the first-order perturbation model

$$
\delta x[k+1]=A\,\delta x[k]+B\,\delta u[k],\qquad \delta y[k]=C\,\delta x[k]+D\,\delta u[k].
$$

This model approximates the nonlinear system for small $\delta x$ and $\delta u$.

### 1.31.medium

**Answer:**
**Headline:**
- The eigenvalues are $\lambda=\tfrac12\big[a(1+b)\pm\sqrt{a^2(1+b)^2-4ab}\big]$. For $a=0.25$, $b=0.5$ they are $\lambda=\tfrac{3}{16}\pm i\tfrac{\sqrt{23}}{16}\approx0.1875\pm0.2997i$, with $|\lambda|=1/(2\sqrt2)\approx0.354<1$.
- For $a,b>0$, both eigenvalues have $|\lambda|<1$ iff $a<1$ and $ab<1$.
- A 10% rise in $G$ moves the equilibrium from $(C,I,Y)=(\tfrac13,0,\tfrac43)G_0$ to $(0.3667,0,1.4667)G_0$. Output rises by $\Delta Y=\tfrac{4}{3}(0.1G_0)\approx0.133G_0$.
- The approach is fast and only slightly oscillatory: one overshoot of about 4.3%, settling within about 3 to 4 periods. Investment shows a temporary boom that dies out.

**Eigenvalues.** For $A=\begin{bmatrix}a&a\\ ab-b&ab\end{bmatrix}$, $\operatorname{tr}A=a(1+b)$ and $\det A=a\cdot ab-a(ab-b)=ab$. So

$$
\lambda^2-a(1+b)\lambda+ab=0,\qquad \lambda_{1,2}=\frac{a(1+b)\pm\sqrt{a^2(1+b)^2-4ab}}{2}.
$$

For $a=\tfrac14$, $b=\tfrac12$: the trace is $\tfrac38$, the determinant is $\tfrac18$, and the discriminant is $\tfrac{9}{64}-\tfrac12=-\tfrac{23}{64}$. Therefore

$$
\lambda_{1,2}=\frac{3}{16}\pm i\frac{\sqrt{23}}{16},\qquad |\lambda|=\sqrt{\det A}=\frac{1}{2\sqrt2}\approx0.3536,\qquad \theta=\arg\lambda=\arctan\frac{\sqrt{23}}{3}\approx1.012\ \text{rad}.
$$

**When $|\lambda|<1$.** Apply the Jury/Schur test to $z^2-Tz+D$. Both roots lie strictly inside the unit circle iff $|D|<1$ and $|T|<1+D$. Here $T=a(1+b)$ and $D=ab$. For $a,b>0$ the second condition is $a+ab<1+ab$, so the test reduces to

$$
a<1\quad\text{and}\quad ab<1 .
$$

For $a=0.25$, $b=0.5$: $a=0.25<1$ and $ab=0.125<1$, so the system is stable. The roots are complex, giving an oscillatory response, when $a(1+b)^2<4b$; here $0.5625<2$.

**Equilibrium.** With constant $G$, the equilibrium is $I_e=0$ (from $I=b(C-C)$), $C_e=\tfrac{a}{1-a}G$ and $Y_e=\tfrac{1}{1-a}G$. With $a=\tfrac14$ this becomes $C_e=\tfrac13G$, $I_e=0$ and $Y_e=\tfrac43G$.

| | $G$ | $C_e$ | $I_e$ | $Y_e$ |
|---|---|---|---|---|
| before | $G_0$ | $0.3333G_0$ | $0$ | $1.3333G_0$ |
| after (+10%) | $1.1G_0$ | $0.3667G_0$ | $0$ | $1.4667G_0$ |
| change | $0.1G_0$ | $+0.0333G_0$ | $0$ | $+0.1333G_0$ |

Consumption and GNP each rise by 10%. Investment returns to zero.

**Transient.** Start at the old equilibrium and step $G$ to $1.1G_0$ at $t=0$. Let $\Delta G=0.1G_0$ and write $\delta$ for deviations from the old equilibrium. The output obeys

$$
\delta Y[t]=\tfrac38\,\delta Y[t-1]-\tfrac18\,\delta Y[t-2]+\Delta G .
$$

This holds because the transfer function from $G$ to $Y$ is $z^2/(z^2-a(1+b)z+ab)$. The closed-form solution, valid for $t\ge-1$, is

$$
\delta Y[t]=\Delta G\Big[\tfrac43-r^t\Big(\tfrac13\cos\theta t-\tfrac{5}{3\sqrt{23}}\sin\theta t\Big)\Big],\qquad r=\tfrac{1}{2\sqrt2}.
$$

Consumption and investment follow from the output:

$$
\delta C[t]=a\,\delta Y[t-1],\qquad \delta I[t]=ab\big(\delta Y[t-1]-\delta Y[t-2]\big),\qquad \delta Y[-1]=\delta Y[-2]=0 .
$$

Values in units of $G_0$:

| $t$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | $\infty$ |
|---|---|---|---|---|---|---|---|---|
| $\delta C$ | 0 | 0.0250 | 0.0344 | 0.0348 | 0.0337 | 0.0333 | 0.0333 | 0.0333 |
| $\delta I$ | 0 | 0.0125 | 0.0047 | 0.0002 | $-0.0005$ | $-0.0002$ | $-0.00002$ | 0 |
| $\delta Y$ | 0.1000 | 0.1375 | 0.1391 | 0.1350 | 0.1332 | 0.1331 | 0.1333 | 0.1333 |

How each quantity behaves:
- **GNP.** It jumps immediately by $\Delta G$, which is 75% of the final change. It overshoots to a peak of $0.1391G_0$ at $t=2$, which is 4.3% above the final change. It is within 2% of the final change from $t=3$ onward.
- **Consumption.** It rises monotonically for three steps to its peak at $t=3$ (also 4.3% overshoot), and is within 2% from $t=4$.
- **Investment.** It has a transient boom: a positive spike of $0.0125G_0$ at $t=1$, then a tiny negative dip around $t=4$ to $5$, and it decays to zero.

All deviations decay like $r^t\approx0.354^t$, a factor of about 2.8 per period, which corresponds to a time constant $-1/\ln r\approx0.96$ period. The oscillation period is $2\pi/\theta\approx6.2$ periods, but the damping is so strong (amplitude falls by $r^{6.2}\approx0.002$ per cycle) that only one overshoot is visible. All results scale linearly with $G_0$.

### 1.32.medium

**Answer:**
The unforced system has exactly one real equilibrium, $x_e = 1$ (with $u_e = 0$), and the linearization about it is

$$
\frac{dz}{dt} = -3z + v, \qquad A = -3,\quad B = 1,\quad z = x - 1,\quad v = u .
$$

Equilibria: $1 - x_e^3 = 0$ gives $x_e^3 = 1$, so $x_e = 1$. The other two cube roots, $x = -\tfrac12 \pm \tfrac{\sqrt3}{2} i$, are complex. A real scalar state cannot take those values, so they are not equilibria.

Taylor expansion: substitute $x = 1 + z$ and $u = v$ to get

$$
\frac{dz}{dt} = 1 - (1+z)^3 + v = -3z - 3z^2 - z^3 + v .
$$

Keeping only the first-order terms gives $\dot z = -3z + v$.

Jacobian check: $A = \partial f/\partial x\,|_{(1,0)} = -3x^2|_{x=1} = -3$ and $B = \partial f/\partial u = 1$. These match the Taylor result. Since $A = -3 < 0$, the equilibrium is locally asymptotically stable.

### 1.33.medium

**Answer:**
**Headline:** Apply $u(t)=1$ for $0\le t<1$, then $u(t)=0$ for $1\le t\le \tfrac32$. The state reaches $x(T)=(1,1)$ at $T=\tfrac32$.

**Verification** ($\dot x_1=x_2,\ \dot x_2=u,\ x(0)=0$):

On $0\le t\le 1$ ($u=1$):

$$
x_2(t)=t,\qquad x_1(t)=\tfrac12 t^2,\qquad x(1)=\left(\tfrac12,\,1\right).
$$

On $1\le t\le\tfrac32$ ($u=0$):

$$
x_2(t)=1,\qquad x_1(t)=\tfrac12+(t-1),\qquad x\!\left(\tfrac32\right)=(1,\,1).
$$

The target cannot be held: at $x=(1,1)$, $\dot x_1=x_2=1\neq0$ for every $u$, so $(1,1)$ is not an equilibrium and $x_1$ immediately leaves $1$ after $T$ (for example, with $u=0$ for $t>T$, $x(t)=(1+(t-T),\,1)$). The problem only asks to drive the state to $(1,1)$, and that happens at the finite time $T=3/2$.

**Other strategies.** The constant control $u\equiv\tfrac12$ on $[0,2]$ also works: $x_2(2)=1$ and $x_1(2)=\tfrac12\cdot\tfrac{2^2}{2}=1$. More generally, two equal steps of length $h>0$, with $u=u_1$ on $[0,h)$ and $u=u_2$ on $[h,2h]$, reach $(1,1)$ at $T=2h$ when

$$
u_1=\frac{2-h}{2h^2},\qquad u_2=\frac{3h-2}{2h^2}.
$$

### 1.34.medium

**Answer:**
**Headline.** Given $x_0$ and $x_f$, take a control $u$ that steers $0$ to $z:=x_f-e^{AT}x_0$ in time $T$. That same $u$ steers $x_0$ to $x_f$ in time $T$.

**Proof.** For $\dot x=Ax+Bu$ with $x(0)=\xi$ and an admissible control $u$ on $[0,T]$, the variation-of-constants formula gives the unique solution

$$
x(t)=e^{At}\xi+\int_0^t e^{A(t-\tau)}Bu(\tau)\,d\tau .
$$

Write $\Phi_T(u):=\int_0^T e^{A(T-\tau)}Bu(\tau)\,d\tau$. Starting from $\xi=0$, the state at time $T$ is $x(T)=\Phi_T(u)$. So the hypothesis that every state can be reached from zero in time $T$ means: for every $z\in\mathbb R^n$ there is an admissible $u$ with $\Phi_T(u)=z$.

Now fix any $x_0$ and any target $x_f$, and set

$$
z:=x_f-e^{AT}x_0\in\mathbb R^n .
$$

By the hypothesis there is a control $u^\ast$, which depends on $x_0$ and $x_f$ through $z$, such that $\Phi_T(u^\ast)=z$. Apply $u^\ast$ starting from $x(0)=x_0$. The variation-of-constants formula at $t=T$ gives

$$
x(T)=e^{AT}x_0+\Phi_T(u^\ast)=e^{AT}x_0+x_f-e^{AT}x_0=x_f .
$$

So every $x_f$ is reachable in time $T$ from every $x_0$. In particular this holds for every $x_0\neq 0$. The argument uses only the variation-of-constants formula, that is, the fact that the response is the free response $e^{AT}x_0$ plus the zero-state response $\Phi_T(u)$. No restriction is placed on the control values, which is why the shifted target $z$ is always achievable. $\blacksquare$

### 1.35.medium

**Answer:**
**Headline.** For the two identical subsystems driven by the same input, the combined system has $\bar A=\operatorname{diag}(A,A)$ and $\bar B=\begin{pmatrix}B\\ B\end{pmatrix}$. The input never affects the difference $e=x-z$, since $\dot e=Ae$. Starting from $x(0)=z(0)$, no state with $x\neq z$ can ever be reached, so the system is not reachable. Its reachability matrix is $W_r=\begin{pmatrix}W\\ W\end{pmatrix}$, and $\operatorname{rank}W_r\le n<2n$.

**Combined system.** Let $x,z\in\mathbb R^n$, $u\in\mathbb R^m$, and $\xi=(x,z)\in\mathbb R^{2n}$:

$$
\frac{d\xi}{dt}=\bar A\,\xi+\bar B\,u,\qquad \bar A=\begin{pmatrix}A&0\\0&A\end{pmatrix},\qquad \bar B=\begin{pmatrix}B\\ B\end{pmatrix}.
$$

**Definition used.** The system is reachable if for every $\xi_0,\xi_f\in\mathbb R^{2n}$ there exist a time $T>0$ and an input $u$ on $[0,T]$ such that the solution with $\xi(0)=\xi_0$ satisfies $\xi(T)=\xi_f$.

**1. Equal initial conditions stay equal, whatever the input.** Let $e=x-z$. Subtracting the two state equations cancels the common input term:

$$
\frac{de}{dt}=(Ax+Bu)-(Az+Bu)=Ae,\qquad\text{so}\qquad e(t)=e^{At}e(0).
$$

If $x(0)=z(0)$, then $e(0)=0$, and by uniqueness of solutions $e(t)\equiv0$. So $x(t)=z(t)$ for all $t\ge0$ and every input $u$.

**2. This violates the definition of reachability.** Take $\xi_0=(x_0,x_0)$, for instance the origin. Choose any target $\xi_f=(x_f,z_f)$ with $x_f\neq z_f$, for example $(v,0)$ with $v\neq0$; such a target exists because $n\ge1$. By step 1, every trajectory from $\xi_0$ stays in the diagonal subspace

$$
\mathcal D=\{(x,z):x=z\},\qquad \dim\mathcal D=n,
$$

so $\xi(T)\neq\xi_f$ for every $T>0$ and every $u$. The definition requires that every pair $(\xi_0,\xi_f)$ be steerable, so the combined system is not reachable.

More generally, from any $\xi_0$ we have $x(T)-z(T)=e^{AT}\big(x(0)-z(0)\big)$ for every input. The input cannot change $n$ of the $2n$ state coordinates. Physically, the same input cannot make the two identical subsystems (the two identical pendula in Figure 6.3) behave differently.

**3. The reachability matrix is not full rank.** Because $\bar A$ is block diagonal, $\bar A^k=\operatorname{diag}(A^k,A^k)$, and therefore $\bar A^k\bar B=\begin{pmatrix}A^kB\\ A^kB\end{pmatrix}$. Hence

$$
W_r=\begin{pmatrix}\bar B&\bar A\bar B&\cdots&\bar A^{2n-1}\bar B\end{pmatrix}=\begin{pmatrix}B&AB&\cdots&A^{2n-1}B\\ B&AB&\cdots&A^{2n-1}B\end{pmatrix}=\begin{pmatrix}W\\ W\end{pmatrix},
$$

where $W=\begin{pmatrix}B&AB&\cdots&A^{2n-1}B\end{pmatrix}\in\mathbb R^{n\times 2nm}$. The last $n$ rows of $W_r$ repeat the first $n$ rows, so

$$
\operatorname{rank}W_r=\operatorname{rank}W\le n<2n .
$$

Equivalently, every vector $(v^{T},\,-v^{T})$ with $v\in\mathbb R^n$ satisfies $(v^{T},\,-v^{T})\,W_r=v^{T}W-v^{T}W=0$. The left null space of $W_r$ therefore has dimension at least $n$. In the single-input case ($m=1$), $W_r$ is $2n\times2n$ and $\det W_r=0$. By Cayley–Hamilton, $\operatorname{rank}W=\operatorname{rank}\begin{pmatrix}B&\cdots&A^{n-1}B\end{pmatrix}$, so $\operatorname{rank}W_r=n$ exactly when a single subsystem is reachable, and is smaller otherwise.

This agrees with step 2: the column space of $W_r$, which is the set of states reachable from the origin, lies inside $\mathcal D$. Both the definition and the rank test show the system is not reachable.

*Illustration.* Take the normalized single-pendulum model $A=\begin{pmatrix}0&1\\1&0\end{pmatrix}$, $B=\begin{pmatrix}0\\1\end{pmatrix}$, which is reachable by itself. The combined system gives

$$
W_r=\begin{pmatrix}0&1&0&1\\1&0&1&0\\0&1&0&1\\1&0&1&0\end{pmatrix},\qquad \operatorname{rank}W_r=2<4 .
$$

### 1.36.medium

**Answer:**
Headline: $\det(sI-A)=s^n+a_1s^{n-1}+\cdots+a_n$, and for each $k=1,\dots,n$

$$
z_k^{(n)}+a_1z_k^{(n-1)}+\cdots+a_nz_k=u^{(n-k)}
$$

(with $u^{(0)}=u$). Equivalently $Z_k(s)=\dfrac{s^{n-k}}{s^n+a_1s^{n-1}+\cdots+a_n}U(s)$ under zero initial conditions.

(1) Determinant. Here

$$
sI-A=\begin{bmatrix}s+a_1&a_2&a_3&\cdots&a_n\\-1&s&0&\cdots&0\\0&-1&s&\cdots&0\\\vdots&&\ddots&\ddots&\vdots\\0&\cdots&0&-1&s\end{bmatrix}.
$$

Expand along the first row. Let $M_{1j}$ be the minor obtained by deleting row 1 and column $j$. In row $i\ge2$ the only nonzero entries are $-1$ in column $i-1$ and $s$ in column $i$. After column $j$ is deleted, the submatrix is block diagonal:

- Rows $2,\dots,j$ with columns $1,\dots,j-1$ form a $(j-1)\times(j-1)$ upper-bidiagonal block with $-1$ on its diagonal, so its determinant is $(-1)^{j-1}$. These rows have no entries in columns $>j$.
- Rows $j+1,\dots,n$ with columns $j+1,\dots,n$ form an $(n-j)\times(n-j)$ lower-bidiagonal block with $s$ on its diagonal, so its determinant is $s^{n-j}$. These rows have no entries in columns $<j$. The $-1$ of row $j+1$ sat in the deleted column $j$.

Hence $M_{1j}=(-1)^{j-1}s^{n-j}$. Write $c_1=s+a_1$ and $c_j=a_j$ for $j\ge2$ for the first-row entries. Then

$$
\det(sI-A)=\sum_{j=1}^n(-1)^{1+j}c_jM_{1j}=\sum_{j=1}^n(-1)^{2j}c_js^{n-j}=(s+a_1)s^{n-1}+\sum_{j=2}^na_js^{n-j}=s^n+a_1s^{n-1}+\cdots+a_n .
$$

For $n=1$, $A=[-a_1]$ and $\det(s-(-a_1))=s+a_1$, which agrees.

(2) Differential equations. Componentwise the dynamics are

$$
\dot z_1=-a_1z_1-a_2z_2-\cdots-a_nz_n+u,\qquad \dot z_k=z_{k-1}\quad(k=2,\dots,n).
$$

From $\dot z_k=z_{k-1}$, induction downward from $k=n$ gives $z_j=z_n^{(n-j)}$ for $j=1,\dots,n$. In particular $z_1=z_n^{(n-1)}$ and $\dot z_1=z_n^{(n)}$. Substituting into the first equation:

$$
z_n^{(n)}+a_1z_n^{(n-1)}+\cdots+a_nz_n=u,
$$

which is the claim for $k=n$. Now fix $k$ and differentiate this identity $n-k$ times. This is allowed because $u$ is $n-k$ times differentiable, and then so is every term on the left. The result is

$$
z_n^{(2n-k)}+a_1z_n^{(2n-k-1)}+\cdots+a_nz_n^{(n-k)}=u^{(n-k)} .
$$

Since $z_n^{(n-k+m)}=\big(z_n^{(n-k)}\big)^{(m)}=z_k^{(m)}$, this is exactly

$$
z_k^{(n)}+a_1z_k^{(n-1)}+\cdots+a_nz_k=u^{(n-k)},\qquad 1\le k\le n .
$$

Frequency-domain check with zero initial conditions: $(sI-A)Z=BU$. The rows $k\ge2$ give $sZ_k=Z_{k-1}$, so $Z_k=s^{n-k}Z_n$. Row 1 together with part (1) gives $a(s)Z_n=U$, where $a(s)=\det(sI-A)$. Hence $a(s)Z_k=s^{n-k}U$, which is the Laplace transform of the ODE above.

### 1.37.medium

**Answer:**
**Headline:** $W_r^{-1}=T$, where $T_{ij}=a_{j-i}$ for $j\ge i$ (with $a_0:=1$) and $T_{ij}=0$ for $j<i$. For $n=4$:

$$
W_r^{-1}=\begin{bmatrix}1 & a_1 & a_2 & a_3\\ 0 & 1 & a_1 & a_2\\ 0 & 0 & 1 & a_1\\ 0&0&0&1\end{bmatrix}.
$$

**Proof.** Let $e_j$ be the $j$-th unit vector. In reachable canonical form, $B=e_1$, row 1 of $A$ is $[-a_1,\dots,-a_n]$, and $A_{j+1,j}=1$; all other entries are zero. Reading off column $j$ of $A$ gives

$$
Ae_j=-a_je_1+e_{j+1}\qquad (1\le j\le n-1).
$$

Define $T$ as the upper-triangular Toeplitz matrix with $T_{ij}=a_{j-i}$ for $i\le j$ ($a_0=1$) and $T_{ij}=0$ for $i>j$. Column $j$ of $W_rT$ is

$$
v_j:=\sum_{i=1}^{j}T_{ij}\,A^{i-1}B=\sum_{k=0}^{j-1}a_k\,A^{j-1-k}B=A^{j-1}B+a_1A^{j-2}B+\cdots+a_{j-1}B .
$$

From the definition, $v_1=B=e_1$ and $v_{j+1}=Av_j+a_jB$.

Claim: $v_j=e_j$ for $j=1,\dots,n$. The case $j=1$ holds. If $v_j=e_j$ with $j\le n-1$, then

$$
v_{j+1}=Ae_j+a_je_1=(-a_je_1+e_{j+1})+a_je_1=e_{j+1}.
$$

By induction $W_rT=[v_1\ \cdots\ v_n]=I$. Since $W_r$ and $T$ are square, $T=W_r^{-1}$. In particular, $W_r$ is invertible, so the system is reachable.

$T$ is the required matrix:
- its diagonal entries are $T_{ii}=a_0=1$;
- the entries on the $j$-th superdiagonal are $T_{i,i+j}=a_j$ for $1\le j\le n-1$, constant along that diagonal (Toeplitz);
- all entries below the diagonal are $0$.

### 1.38.medium

**Answer:**
**Headline.** The unit step response of $G(s)=\dfrac{as+1}{s^2+0.5s+1}$ is $y_a(t)=y_0(t)+a\,y_0'(t)=1-e^{-t/4}\!\left[\cos\omega_dt+\dfrac{1-4a}{\sqrt{15}}\sin\omega_dt\right]$, with $\omega_d=\sqrt{15}/4$.
- **(a)** The initial slope is $y_a'(0^+)=a$. For $a<0$ the response starts in the wrong direction, an inverse response caused by the right-half-plane zero at $s=-1/a>0$.
- **(b)** Every curve passes through the extrema of the $a=0$ response, at $t_k=4k\pi/\sqrt{15}$ with values $1-(-1)^ke^{-k\pi/\sqrt{15}}$.
- **(c)** The overshoot is $\sqrt{a^2-a/2+1}\;e^{-(\pi-\varphi)/\sqrt{15}}$, where $\varphi=\operatorname{atan2}\big(a,(4-a)/\sqrt{15}\big)$. It is smallest at $a=0$ ($44.4\%$) and grows for either sign of $a$. A larger $a$ makes the response faster: smaller $t_{90}$ and peak time. A negative $a$ adds undershoot and slows the response.

**Setup.** With zero initial conditions, $Y(s)=G(s)U(s)$, and the poles $-\tfrac14\pm j\tfrac{\sqrt{15}}{4}$ ($\omega_n=1$, $\zeta=0.25$) do not depend on $a$. Let $y_0$ be the step response for $a=0$:

$$
y_0(t)=1-e^{-t/4}\left(\cos\omega_dt+\tfrac{1}{\sqrt{15}}\sin\omega_dt\right),\qquad y_0'(t)=\tfrac{4}{\sqrt{15}}e^{-t/4}\sin\omega_dt .
$$

It satisfies $y_0(0)=y_0'(0)=0$, and from the ODE $y_0''(0^+)=1-0.5\cdot0-0=1$. The system is linear and time invariant, and $G(s)=(1+as)\cdot\frac{1}{s^2+0.5s+1}$. The response to the input $a\dot u+u$ is therefore $y_0$ plus $a$ times the response to $\dot u$, and by time invariance the response to $\dot u$ is $\dot y_0$. Hence

$$
y_a(t)=y_0(t)+a\,y_0'(t)=1-e^{-t/4}\left[\cos\omega_dt+\frac{1-4a}{\sqrt{15}}\sin\omega_dt\right],
$$

$$
y_a'(t)=e^{-t/4}\left[a\cos\omega_dt+\frac{4-a}{\sqrt{15}}\sin\omega_dt\right].
$$

**(a) Initial slope.** From the formulas, $y_a(0^+)=y_0(0)+a\,y_0'(0)=0$ and

$$
y_a'(0^+)=y_0'(0)+a\,y_0''(0^+)=0+a\cdot1=a .
$$

The initial value theorem gives the same result: $y'(0^+)=\lim_{s\to\infty}s\big(sY(s)-y(0^+)\big)=\lim_{s\to\infty}\dfrac{s(as+1)}{s^2+0.5s+1}=a$. The $a\dot u$ term contains $a\,\delta(t)$, which makes $\dot y$ jump from $0$ to $a$ while $y$ stays continuous.

*Meaning of $a<0$.* The output initially moves away from its final value $G(0)=1$ and becomes negative. This is an inverse, or wrong-way, response. The transfer function has a zero at $s=-1/a>0$ in the right half-plane, so the system is nonminimum phase. Since $y_a'(0^+)<0$ and $y_a(\infty)=1>0$, the response must undershoot below zero and then cross zero before rising. The minimum occurs at $t_u=-\varphi/\omega_d$, with value $y_{\min}=1-\sqrt{a^2-a/2+1}\,e^{\varphi/\sqrt{15}}$. Practically, a controller first sees the output move the wrong way, and this limits how aggressive feedback can be. For $a>0$ the zero is in the left half-plane, the response starts with positive slope $a$, and the zero acts like derivative (lead) action. For $a=0$ the initial slope is zero.

**(b) Points invariant with $a$.** We have $y_a(t)-y_0(t)=a\,y_0'(t)$. This vanishes for all $a$ exactly when $y_0'(t)=\tfrac{4}{\sqrt{15}}e^{-t/4}\sin\omega_dt=0$, that is, at the extrema of the $a=0$ step response:

$$
t_k=\frac{k\pi}{\omega_d}=\frac{4k\pi}{\sqrt{15}},\qquad y_a(t_k)=y_0(t_k)=1-(-1)^k e^{-k\pi/\sqrt{15}},\qquad k=0,1,2,\dots
$$

| $k$ | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| $t_k$ | 0 | 3.2446 | 6.4892 | 9.7339 | 12.9785 | 16.2231 |
| $y(t_k)$ | 0 | 1.4443 | 0.8026 | 1.0877 | 0.9610 | 1.0173 |

*Qualitative effect of $a$.*
1. **Shape.** We can write $y_a=(1+a\,\tfrac{d}{dt})y_0\approx y_0(t+a)$ for small $|a|$. A positive $a$ advances the response in time, so it rises and peaks earlier; a negative $a$ delays it.
2. **Pivot points.** Between the pivot points, $y_a$ lies above $y_0$ where $y_0$ is rising ($a>0$) and below it where $y_0$ is falling, with the opposite pattern for $a<0$.
3. **What stays fixed.** The decay rate $e^{-t/4}$, the oscillation frequency $\omega_d$ and the final value $1$ are the same for every $a$, because the poles and $G(0)$ do not depend on $a$.
4. **Amplitude.** The oscillation envelope is $\tfrac{4}{\sqrt{15}}\sqrt{a^2-a/2+1}\,e^{-t/4}$. It grows roughly in proportion to $|a|$ for large $|a|$, as the zero $-1/a$ moves toward the origin.

**(c) Simulation: rise time and overshoot.** The closed form above was checked against a numerical simulation (scipy `step`, maximum deviation about $10^{-12}$).
- **Rise time** $t_r=t_{90}-t_{10}$ is measured between the first upward crossings of $0.1$ and $0.9$.
- **Overshoot** is $y_{\max}-1$.
- **Peak and overshoot in closed form.** The zeros of $y_a'$ are at $\omega_dt=k\pi-\varphi$ with $\varphi=\operatorname{atan2}\!\big(a,(4-a)/\sqrt{15}\big)$. The first maximum, which is also the global maximum, is at

$$
t_p=\frac{4(\pi-\varphi)}{\sqrt{15}},\qquad M_p(a)=y_a(t_p)-1=\sqrt{a^2-\tfrac a2+1}\;\exp\!\left(-\frac{\pi-\varphi}{\sqrt{15}}\right).
$$

- **Overshoot is minimal at $a=0$.** Using $\varphi'(a)=\dfrac{\sqrt{15}}{4(a^2-a/2+1)}$, we get $\dfrac{d}{da}\ln M_p=\dfrac{a}{a^2-a/2+1}$. This has the sign of $a$, so the overshoot is strictly decreasing for $a<0$, strictly increasing for $a>0$, and minimal at $a=0$, where $M_p=e^{-\pi/\sqrt{15}}=44.43\%$.

| $a$ | zero $-1/a$ | $t_{10}$ | $t_{90}$ | $t_r$ (10–90%) | $t_p$ | $y_{\max}$ | overshoot | undershoot $y_{\min}$ (at $t_u$) | $t_s$ (2%) |
|---|---|---|---|---|---|---|---|---|---|
| $-2$ | $+0.5$ | 2.149 | 2.744 | 0.595 | 4.186 | 1.860 | 86.0% | $-0.936$ (0.942) | 18.2 |
| $-1$ | $+1$ | 1.576 | 2.447 | 0.871 | 3.925 | 1.593 | 59.3% | $-0.334$ (0.681) | 17.5 |
| $-0.5$ | $+2$ | 1.070 | 2.162 | 1.092 | 3.664 | 1.490 | 49.0% | $-0.103$ (0.420) | 14.6 |
| $0$ | none | 0.469 | 1.729 | 1.260 | 3.245 | 1.444 | 44.4% | none | 14.1 |
| $0.5$ | $-2$ | 0.178 | 1.225 | 1.047 | 2.723 | 1.506 | 50.6% | none | 13.7 |
| $1$ | $-1$ | 0.098 | 0.841 | 0.743 | 2.303 | 1.689 | 68.9% | none | 16.1 |
| $2$ | $-0.5$ | 0.050 | 0.466 | 0.416 | 1.883 | 2.249 | 124.9% | none | 18.5 |

*Trends.*
- **Speed.** As $a$ increases, the response gets faster: the time to reach 90% falls from $2.74$ at $a=-2$ to $0.47$ at $a=2$, and the peak time falls from $4.19$ to $1.88$.
- **Overshoot.** It is minimal at $a=0$ ($44.4\%$) and grows in both directions, faster for $a>0$: $124.9\%$ at $a=2$ against $86.0\%$ at $a=-2$.
- **Undershoot.** For $a<0$ the response first dips below zero, and the dip deepens as $a$ becomes more negative ($-0.10$, $-0.33$, $-0.94$).
- **10–90% rise time.** It is largest near $a=0$ ($1.26$) and shrinks for both signs of $a$. For $a<0$ this is misleading: the response climbs steeply only after the undershoot, so the 10% crossing is delayed and the response is in fact slower, as $t_{90}$ and $t_p$ show.
- **Settling.** Among the tabulated values, the 2% settling time is smallest at $a=0.5$, and it grows with $|a|$, since the oscillation envelope grows while its decay rate stays fixed.
- **Description of the simulated curves.** All curves start at $0$ with slope $a$, cross at the invariant points $(3.24,\,1.444)$, $(6.49,\,0.803)$, $(9.73,\,1.088)$, …, oscillate at $\omega_d\approx0.968$ rad/s, and settle to $1$.

### 1.39.medium

**Answer:**
**Headline:** $\tilde W_o = W_o T^{-1}$, so $\operatorname{rank}\tilde W_o=\operatorname{rank}W_o$ and observability does not depend on the choice of coordinates.

Setup. Let $\dot x = Ax+Bu$, $y=Cx$, with $x\in\mathbb R^n$, $y\in\mathbb R^p$ ($p\ge 1$ arbitrary), and $W_o=\begin{bmatrix}C\\ CA\\ \vdots\\ CA^{n-1}\end{bmatrix}$. With $z=Tx$, $T$ invertible, we have $x=T^{-1}z$, so

$$
\dot z = T\dot x = TAT^{-1}z + TBu,\qquad y = CT^{-1}z ,
$$

that is, $\tilde A = TAT^{-1}$, $\tilde B = TB$, $\tilde C = CT^{-1}$. The state dimension is still $n$, so

$$
\tilde W_o=\begin{bmatrix}\tilde C\\ \tilde C\tilde A\\ \vdots\\ \tilde C\tilde A^{n-1}\end{bmatrix}.
$$

Step 1: $\tilde A^k = TA^kT^{-1}$ for every $k\ge 0$. For $k=0$ both sides equal $I$. If the claim holds for $k$, then $\tilde A^{k+1}=\tilde A^k\tilde A = TA^kT^{-1}\,TAT^{-1}=TA^{k+1}T^{-1}$, so induction gives the claim for all $k$.

Step 2: each block row. For $k=0,\dots,n-1$,

$$
\tilde C\tilde A^k = CT^{-1}\,TA^kT^{-1} = CA^kT^{-1}.
$$

Step 3: stack the rows. Right-multiplying a block column by $T^{-1}$ multiplies every block by $T^{-1}$, so

$$
\tilde W_o=\begin{bmatrix}CT^{-1}\\ CAT^{-1}\\ \vdots\\ CA^{n-1}T^{-1}\end{bmatrix}=\begin{bmatrix}C\\ CA\\ \vdots\\ CA^{n-1}\end{bmatrix}T^{-1}=W_oT^{-1}.
$$

Step 4: invariance. Because $T^{-1}$ is invertible, $\tilde W_o v=0 \iff W_o(T^{-1}v)=0$, so $\ker\tilde W_o = T\,\ker W_o$. The two kernels have the same dimension, and by rank–nullity (both matrices have $n$ columns)

$$
\operatorname{rank}\tilde W_o=\operatorname{rank}W_o .
$$

The system is observable exactly when its observability matrix has rank $n$ (full column rank, i.e. trivial kernel). So $(\tilde A,\tilde C)$ is observable if and only if $(A,C)$ is. Observability is a property of the system, not of the coordinates used to describe it. More precisely, the unobservable subspace is carried along by the change of coordinates: $\ker\tilde W_o=T\ker W_o$. $\blacksquare$

### 1.40.medium

**Answer:**
**Headline.** If $(A,C)$ is observable, then $T=\widetilde W_o^{-1}W_o$ is invertible and satisfies $TAT^{-1}=A_o$ and $CT^{-1}=C_o$. Here

$$
W_o=\begin{bmatrix}C\\ CA\\ \vdots\\ CA^{n-1}\end{bmatrix},\qquad \widetilde W_o=\begin{bmatrix}C_o\\ C_oA_o\\ \vdots\\ C_oA_o^{n-1}\end{bmatrix}.
$$

In the new coordinates $z=Tx$, the input and feedthrough matrices are $B_o=TB$ and $D_o=D$.

The target form is

$$
A_o=\begin{bmatrix}-a_1&1&0&\cdots&0\\ -a_2&0&1&\cdots&0\\ \vdots&\vdots&&\ddots&\vdots\\ -a_{n-1}&0&\cdots&0&1\\ -a_n&0&\cdots&0&0\end{bmatrix},\qquad C_o=\begin{bmatrix}1&0&\cdots&0\end{bmatrix}.
$$

Let $e_j^T$ denote the $j$-th unit row vector. The structure of $A_o$ gives the row relations

$$
e_j^TA_o=-a_je_1^T+e_{j+1}^T\ \ (j<n),\qquad e_n^TA_o=-a_ne_1^T .
$$

**Step 1: $(A_o,C_o)$ is observable.** We show by induction that $C_oA_o^k\in e_{k+1}^T+\operatorname{span}\{e_1^T,\dots,e_k^T\}$ for $k=0,\dots,n-1$. For $k=0$ this is $C_o=e_1^T$. For the induction step, multiply by $A_o$ on the right. By the row relations, $e_{k+1}^TA_o=e_{k+2}^T-a_{k+1}e_1^T$, and for $j\le k$ each $e_j^TA_o$ lies in $\operatorname{span}\{e_1^T,\dots,e_{k+1}^T\}$. So the claim holds for $k+1$. Consequently $\widetilde W_o$ is lower triangular with ones on the diagonal. Then $\det\widetilde W_o=1$, and $(A_o,C_o)$ is observable.

**Step 2: $\det(sI-A_o)=\lambda(s)$.** Expand $\det(sI-A_o)$ along its first column. The entries of that column are $s+a_1,a_2,\dots,a_n$. Delete row $j$ and column $1$. Since column 1 is gone, every remaining row $i$ has the entry $s$ in column $i$ (for $i\ge2$) and $-1$ in column $i+1$ (for $i<n$), and zeros elsewhere. The remaining matrix is therefore block lower triangular, with two diagonal blocks:
- rows $1,\dots,j-1$ and columns $2,\dots,j$: a lower bidiagonal block with $-1$ on its diagonal, so its determinant is $(-1)^{j-1}$;
- rows $j+1,\dots,n$ and columns $j+1,\dots,n$: an upper bidiagonal block with $s$ on its diagonal, so its determinant is $s^{n-j}$.

The off-diagonal block, rows $1,\dots,j-1$ and columns $j+1,\dots,n$, is zero. So the minor is $(-1)^{j-1}s^{n-j}$, and with the cofactor sign $(-1)^{j+1}$,

$$
\det(sI-A_o)=(s+a_1)s^{n-1}+\sum_{j=2}^{n}a_js^{n-j}=s^n+a_1s^{n-1}+\dots+a_n=\lambda(s).
$$

**Step 3: both observability matrices intertwine with the same companion matrix.** Let

$$
\Phi=\begin{bmatrix}0&1&0&\cdots&0\\ \vdots&&\ddots&\ddots&\vdots\\ 0&\cdots&&0&1\\ -a_n&-a_{n-1}&\cdots&\cdots&-a_1\end{bmatrix}.
$$

The Cayley–Hamilton theorem gives $\lambda(A)=0$, so $CA^n=-a_nC-a_{n-1}CA-\dots-a_1CA^{n-1}$. Hence the rows of $W_oA$, which are $CA,\dots,CA^{n-1},CA^n$, are exactly the rows of $\Phi W_o$:

$$
W_oA=\Phi W_o .
$$

By Step 2, $A_o$ has the same characteristic polynomial $\lambda$, so Cayley–Hamilton for $A_o$ gives in the same way

$$
\widetilde W_oA_o=\Phi\widetilde W_o .
$$

**Step 4: $T$ works.** $W_o$ is invertible because $(A,C)$ is observable, and $\widetilde W_o$ is invertible by Step 1. So $T=\widetilde W_o^{-1}W_o$ is invertible and real. From Step 3,

$$
TAT^{-1}=\widetilde W_o^{-1}(W_oAW_o^{-1})\widetilde W_o=\widetilde W_o^{-1}\Phi\widetilde W_o=A_o .
$$

The first row of $\widetilde W_o$ is $C_o$ and the first row of $W_o$ is $C$, so

$$
C_oT=e_1^T\widetilde W_o\widetilde W_o^{-1}W_o=e_1^TW_o=C ,
$$

that is, $CT^{-1}=C_o$. This proves that the required $T$ exists.

**Uniqueness.** $T$ is in fact the only matrix that works. If $TAT^{-1}=A_o$ and $CT^{-1}=C_o$, then $C_oA_o^kT=CT^{-1}(TA^kT^{-1})T=CA^k$ for every $k$, i.e. $\widetilde W_oT=W_o$, which forces $T=\widetilde W_o^{-1}W_o$.

**Transformation of $B$ and $D$.** Substitute $x=T^{-1}z$ into $\dot x=Ax+Bu$ and $y=Cx+Du$:

$$
\dot z=T\dot x=TAT^{-1}z+TBu=A_oz+B_ou,\qquad y=CT^{-1}z+Du=C_oz+D_ou .
$$

So $B_o=TB=\widetilde W_o^{-1}W_oB$, which in general has no special structure, and $D_o=D$ is unchanged, since the input–output feedthrough does not depend on the state coordinates. $\blacksquare$

### 1.41.medium

**Answer:**
**Headline.** Estimate the augmented state $(x,u_0)$ with the observer

$$
\dot{\hat x}=A\hat x+B(u+\hat u_0)+L_x(y-C\hat x),\qquad \dot{\hat u}_0=l_0\,(y-C\hat x),
$$

with $L_a=\begin{bmatrix}L_x\\ l_0\end{bmatrix}$ chosen so that $\det(sI-A_a+L_aC_a)=p_o(s)$ is Hurwitz, and apply $u=-K\hat x-\hat u_0$ with $\det(sI-A+BK)=p_c(s)$ Hurwitz. Then $(x-\hat x,\,u_0-\hat u_0)\to 0$, $x\to 0$, $u\to -u_0$, and the state $\hat u_0(t)=\hat u_0(0)+l_0\int_0^t (y-C\hat x)\,d\sigma$ is an integrator of the output prediction error, so the controller transfer function from $y$ to $u$ has a pole at $s=0$ (integral action).

**1. Augmented model and observer.** Treat the constant offset as a state: with $x_a=(x,u_0)$,

$$
\dot x_a=A_a x_a+B_a u,\qquad y=C_a x_a,\qquad A_a=\begin{bmatrix}A & B\\ 0 & 0\end{bmatrix},\quad B_a=\begin{bmatrix}B\\ 0\end{bmatrix},\quad C_a=\begin{bmatrix}C & 0\end{bmatrix}.
$$

The observer is $\dot{\hat x}_a=A_a\hat x_a+B_au+L_a(y-C_a\hat x_a)$, which written componentwise is the pair of equations in the headline. The estimation error $e=(e_x,e_0)=(x-\hat x,\,u_0-\hat u_0)$ satisfies (the input $u$ cancels exactly, whatever it is)

$$
\dot e=(A_a-L_aC_a)\,e,\qquad A_a-L_aC_a=\begin{bmatrix}A-L_xC & B\\ -l_0C & 0\end{bmatrix}.
$$

The gain is fixed by the pole-assignment equation

$$
\det(sI-A_a+L_aC_a)=p_o(s)=s^{n+1}+q_1s^{n}+\dots+q_{n+1},
$$

with $p_o$ Hurwitz. Detectability of $(A_a,C_a)$ guarantees that a gain $L_a$ with $A_a-L_aC_a$ Hurwitz exists (the observable eigenvalues can be placed anywhere and the unobservable ones are already stable). If $(A_a,C_a)$ is observable, every monic $p_o$ of degree $n+1$ can be assigned, e.g. $L_a=p_o(A_a)\,W_{o,a}^{-1}\,[0\ \cdots\ 0\ 1]^T$ (Ackermann), with $W_{o,a}$ the observability matrix of $(A_a,C_a)$. Hence $e(t)\to 0$ exponentially for every initial condition and every constant $u_0$: $\hat x\to x$ and $\hat u_0\to u_0$. Note that detectability forces the eigenvalue $0$ of $A_a$ coming from $\dot u_0=0$ to be observable, i.e. $\operatorname{rank}\begin{bmatrix}A&B\\ C&0\end{bmatrix}=n+1$ (the plant has no zero at $s=0$), which is exactly what makes the offset identifiable from $y$.

**2. Control law.** Choose $K$ from

$$
\det(sI-A+BK)=p_c(s)\quad\text{Hurwitz}
$$

(possible because $(A,B)$ is stabilizable; arbitrary $p_c$ if reachable), and use the estimated state and estimated offset:

$$
u=-K\hat x-\hat u_0 .
$$

The term $-\hat u_0$ is feedforward compensation of the estimated input offset: the plant sees $u+u_0=-K\hat x+(u_0-\hat u_0)$, i.e. the offset is cancelled up to the estimation error.

**3. Closed-loop proof.** Substituting $\hat x=x-e_x$, $\hat u_0=u_0-e_0$:

$$
\dot x=Ax+B(-Kx+Ke_x-u_0+e_0+u_0)=(A-BK)x+BKe_x+Be_0 ,
$$

so in coordinates $(x,e)$

$$
\frac{d}{dt}\begin{bmatrix}x\\ e\end{bmatrix}=\begin{bmatrix}A-BK & \begin{bmatrix}BK & B\end{bmatrix}\\ 0 & A_a-L_aC_a\end{bmatrix}\begin{bmatrix}x\\ e\end{bmatrix}.
$$

The matrix is block upper triangular, so the closed-loop characteristic polynomial is $p_c(s)\,p_o(s)$ (separation principle), all roots in the open left half plane. The unknown $u_0$ has disappeared from these equations, so for every constant $u_0$ and every initial condition $e(t)\to0$ and $x(t)\to 0$ exponentially; consequently $\hat x\to0$, $\hat u_0\to u_0$, $y\to0$ and $u\to-u_0$: in steady state the control exactly cancels the offset.

**4. The integral mode.** The controller is the dynamic system with input $y$, state $(\hat x,\hat u_0)$ and output $u$. Substituting $u$ into the observer, the $\hat u_0$ terms cancel in the $\hat x$ equation:

$$
\dot{\hat x}=F\hat x+L_xy,\quad F=A-BK-L_xC,\qquad \dot{\hat u}_0=l_0\,(y-C\hat x),\qquad u=-K\hat x-\hat u_0 .
$$

Hence $\hat u_0(t)=\hat u_0(0)+l_0\int_0^t\big(y(\sigma)-C\hat x(\sigma)\big)\,d\sigma$ is a pure integrator of the output prediction error; its controller matrix $\begin{bmatrix}F&0\\ -l_0C&0\end{bmatrix}$ has a zero column, so it has the eigenvalue $s=0$. In transfer-function form ($u=-C_{\rm fb}(s)\,y$)

$$
C_{\rm fb}(s)=K(sI-F)^{-1}L_x+\frac{l_0}{s}\Big(1-C(sI-F)^{-1}L_x\Big).
$$

The pole at $s=0$ is not cancelled. The Hurwitz error matrix requires $l_0\ne0$ (otherwise its bottom row is zero). The determinant lemma gives
$$
\det(sI-F)\bigl[1-C(sI-F)^{-1}L_x\bigr]=\det(sI-A+BK).
$$
Consequently the numerator of $C_{\rm fb}$ over $s\det(sI-F)$ is
$$
sK\operatorname{adj}(sI-F)L_x+l_0\det(sI-A+BK).
$$
At zero this is $l_0\det(-A+BK)\ne0$, since $A-BK$ is Hurwitz. Thus the origin pole survives even when $F$ is singular. The observer integrates the output prediction error, estimates the constant offset, and compensates it through $-\hat u_0$.

### 1.42.medium

**Answer:**
**Headline:** For a single-output observable pair $(A,C)$, the observer characteristic polynomial is $\det(sI-A+LC)=a(s)+C\operatorname{adj}(sI-A)L$, and the map $L\mapsto C\operatorname{adj}(sI-A)L$ is linear and injective. So the gain assigning a given pole multiset is unique, and it also exists. Two-output counterexample: $A=\begin{bmatrix}0&1\\0&0\end{bmatrix}$, $C=I_2$, poles $\{-1,-2\}$, $L_1=\begin{bmatrix}1&1\\0&2\end{bmatrix}\neq L_2=\begin{bmatrix}1&0\\0&2\end{bmatrix}$.

**Part 1: uniqueness for a single output.** Let $A\in\mathbb R^{n\times n}$ and $C\in\mathbb R^{1\times n}$ with $(A,C)$ observable, i.e. $W_o=\begin{bmatrix}C\\ CA\\ \vdots\\ CA^{n-1}\end{bmatrix}$ is invertible. The prescribed multiset $\{\lambda_1,\dots,\lambda_n\}$ is closed under conjugation, so it determines exactly one monic polynomial $p(s)=\prod_{i=1}^n(s-\lambda_i)$, and that polynomial has real coefficients. A gain $L\in\mathbb R^{n\times1}$ assigns these poles if and only if $\det(sI-A+LC)=p(s)$. Let $a(s)=\det(sI-A)$.

Step 1 (the characteristic polynomial is affine in $L$). For $s$ not an eigenvalue of $A$,

$$
\det(sI-A+LC)=\det(sI-A)\det\bigl(I_n+(sI-A)^{-1}LC\bigr)=a(s)\bigl(1+C(sI-A)^{-1}L\bigr),
$$

using $\det(I_n+xy)=1+yx$ for a column $x$ and a row $y$. Since $a(s)(sI-A)^{-1}=\operatorname{adj}(sI-A)$, this gives

$$
\det(sI-A+LC)=a(s)+C\operatorname{adj}(sI-A)\,L .
$$

Both sides are polynomials that agree at all but finitely many $s$, so the identity holds for all $s$. The term $\phi(L):=C\operatorname{adj}(sI-A)L$ is a polynomial of degree at most $n-1$ whose coefficients depend linearly on $L$. So $\phi$ is a linear map from $\mathbb R^n$ to the $n$-dimensional space of real polynomials of degree $\le n-1$.

Step 2 ($\phi$ is injective). Suppose $\phi(v)\equiv0$ for some $v\in\mathbb R^n$. Then $C(sI-A)^{-1}v=\phi(v)/a(s)=0$ for every $s$ that is not an eigenvalue of $A$. For $|s|>\|A\|$ the Neumann series converges, so

$$
C(sI-A)^{-1}v=\sum_{k=0}^{\infty}\frac{CA^kv}{s^{k+1}}=0 .
$$

A convergent Laurent series in $1/s$ that vanishes identically has all its coefficients equal to zero. So $CA^kv=0$ for all $k\ge0$, and in particular for $k=0,\dots,n-1$, which says $W_ov=0$. Observability then gives $v=0$.

Step 3 (uniqueness). Let $L_1$ and $L_2$ both assign the multiset. Then

$$
0=p(s)-p(s)=\det(sI-A+L_1C)-\det(sI-A+L_2C)=\phi(L_1-L_2),
$$

so Step 2 gives $L_1-L_2=0$, i.e. $L_1=L_2$. This holds even among complex gains, because Step 2 works equally over $\mathbb C$.

Existence follows as well. $\phi$ is an injective linear map between real spaces of the same dimension $n$, so it is bijective. Because $p$ and $a$ are both monic of degree $n$, $p-a$ has degree at most $n-1$. Hence every conjugation-closed multiset is assigned by exactly one real gain, $L=\phi^{-1}(p-a)$. $\blacksquare$

**Part 2: two outputs, non-unique gain.** Take the double integrator with both states measured:

$$
A=\begin{bmatrix}0&1\\0&0\end{bmatrix},\qquad C=\begin{bmatrix}1&0\\0&1\end{bmatrix}=I_2,\qquad \text{prescribed observer poles }\{-1,-2\}.
$$

Observability: $W_o=\begin{bmatrix}C\\CA\end{bmatrix}=\begin{bmatrix}1&0\\0&1\\0&1\\0&0\end{bmatrix}$ has rank $2=n$ (its first two rows are $I_2$), so $(A,C)$ is observable.

Two gains ($L\in\mathbb R^{2\times2}$):

$$
L_1=\begin{bmatrix}1&1\\0&2\end{bmatrix},\qquad L_2=\begin{bmatrix}1&0\\0&2\end{bmatrix},\qquad L_1\neq L_2 .
$$

Verification: since $C=I_2$, $A-L_iC=A-L_i$, which gives

$$
A-L_1C=\begin{bmatrix}-1&0\\0&-2\end{bmatrix},\qquad A-L_2C=\begin{bmatrix}-1&1\\0&-2\end{bmatrix}.
$$

Both matrices are upper triangular with diagonal $(-1,-2)$, so

$$
\det(sI-A+L_1C)=\det(sI-A+L_2C)=(s+1)(s+2)=s^2+3s+2 .
$$

Both observer matrices therefore have eigenvalue multiset exactly $\{-1,-2\}$, so with two outputs the prescribed observer poles do not determine $L$. In fact, for every real $\alpha$, the gain $L(\alpha)=\begin{bmatrix}1&1-\alpha\\0&2\end{bmatrix}$ gives $A-L(\alpha)C=\begin{bmatrix}-1&\alpha\\0&-2\end{bmatrix}$ with the same poles, a whole one-parameter family. The extra freedom comes from counting: $L$ now has $pn=4$ entries, while matching the characteristic polynomial imposes only $n=2$ conditions. $\blacksquare$

### 1.43.medium

**Answer:**
**Exact instantaneous state recovery.** For the autonomous system $\dot{x} = Ax$, $y = Cx$ with a single output, the $k$-th time derivative of $y$ is

$$
y^{(k)}(t) = C A^k x(t), \qquad k = 0, 1, \ldots, n-1.
$$

This follows by induction: $y = Cx$, $\dot{y} = C\dot{x} = CAx$, and $y^{(k)} = CA^k x$ since $\dot{x} = Ax$ implies $x^{(k)} = A^k x$. Stacking,

$$
\begin{bmatrix} y \\ \dot{y} \\ \vdots \\ y^{(n-1)} \end{bmatrix} = \underbrace{\begin{bmatrix} C \\ CA \\ \vdots \\ CA^{n-1} \end{bmatrix}}_{W_o} x(t).
$$

Since $W_o$ is invertible by assumption,

$$
\hat{x}(t) = W_o^{-1} \begin{bmatrix} y(t) \\ \dot{y}(t) \\ \vdots \\ y^{(n-1)}(t) \end{bmatrix} = W_o^{-1} W_o\, x(t) = x(t),
$$

so $\hat{x}(t) = x(t)$ for all $t$, recovering the state instantaneously from the output and its first $n-1$ derivatives in exact arithmetic. No transient is needed; the state is determined algebraically at each instant. The invertibility of $W_o$ is precisely the observability condition for $(A, C)$.

**Edge case $n = 1$.** When $n = 1$, $W_o = C$ (a nonzero scalar), and $\hat{x} = y/C$: the state is recovered directly from the output with no differentiation at all. The noise discussion below begins at $n \ge 2$.

**Practical effect of measurement noise.** In practice the measured output is $y_m(t) = y(t) + \eta(t)$, where $\eta$ is sensor noise. The $k$-th derivative of the measured signal is $y_m^{(k)} = y^{(k)} + \eta^{(k)}$, so the reconstructed state is

$$
\hat{x} = x + W_o^{-1} \begin{bmatrix} \eta \\ \dot\eta \\ \vdots \\ \eta^{(n-1)} \end{bmatrix}.
$$

Each differentiation amplifies high-frequency noise. For white noise with spectral density $S_0$, the $k$-th derivative has power spectral density $\omega^{2k} S_0$, which grows without bound. In a finite-bandwidth implementation using finite differences with step $\Delta t$, the $k$-th derivative amplifies noise variance by a factor of order $(\Delta t)^{-2k}$: a first-order forward difference $\dot{y} \approx (y(t+\Delta t) - y(t))/\Delta t$ amplifies noise standard deviation by $1/\Delta t$, a second difference by $1/(\Delta t)^2$, and so on.

Concretely, if $\sigma_\eta$ is the noise standard deviation of $y_m$, then the standard deviation of the $k$-th finite-difference approximation scales as $\sigma_\eta / (\Delta t)^k$. For $n$-dimensional systems, the $(n-1)$-th derivative produces noise amplification of order $(\Delta t)^{-(n-1)}$, making the estimator extremely sensitive to noise for large $n$ or small $\Delta t$. The condition number of $W_o$ further amplifies any derivative noise.

This is why differentiation-based observers are rarely used in practice. Instead, Luenberger observers or Kalman filters estimate the state through a stable dynamic filter that uses only $y$ (no derivatives), trading instantaneous recovery for robustness: the observer $\dot{\hat{x}} = A\hat{x} + L(y - C\hat{x})$ converges exponentially with tunable speed and does not differentiate the measurement.

### 1.44.medium

**Answer:**
**Headline:** $y(t)=A|G(i\omega)|\sin\bigl(\omega t+\arg G(i\omega)\bigr)+r(t)$, where $r(t)$ is a finite sum of terms $t^je^{p_kt}$ over the poles $p_k$ of $G$, all with $\operatorname{Re}p_k<0$. So $r(t)\to0$ exponentially, and the output approaches the stated sinusoid. This includes the case $D=G(\infty)\neq0$, and when $G(i\omega)=0$ the limit is $0$.

Setup. Write $G$ in lowest terms: real-rational and proper, with all poles $p_1,\dots,p_m$ (multiplicities $\mu_k$) in $\operatorname{Re}s<0$. In particular, $G$ is analytic at $\pm i\omega$.

The zero-state response has Laplace transform $Y(s)=G(s)U(s)$. This is the defining property of the transfer function. For any realization $\dot x=\mathcal Ax+\mathcal Bu$, $y=\mathcal Cx+\mathcal Du$ with $x(0)=0$, we get $Y=(\mathcal C(sI-\mathcal A)^{-1}\mathcal B+\mathcal D)U=GU$. Modes cancelled from $G$ do not contribute to the zero-state input-output transfer function. They may still be excited internally if they are reachable but unobservable.

With $u(t)=A\sin\omega t$ for $t\ge0$,

$$
U(s)=\frac{A\omega}{s^2+\omega^2},\qquad Y(s)=\frac{A\omega\,G(s)}{(s-i\omega)(s+i\omega)} .
$$

Step 1 ($Y$ is strictly proper; the case $D\neq0$). $G$ is proper, so $G(\infty)=D$ is finite and possibly nonzero, and $U$ has relative degree 2. Hence $Y$ has relative degree at least 2, so it is strictly proper. Its partial-fraction expansion has no polynomial part, and $y(t)$ contains no impulses.

A direct term $D\neq0$ needs no separate treatment. It is part of $G(s)$ and enters the result through the value $G(i\omega)$. Splitting $G=D+G_{sp}$ instead gives $y=Du+y_{sp}$ and the same final formula, since $DA\sin\omega t$ is already a pure sinusoid.

Step 2 (separate the poles on the imaginary axis). The poles of $Y$ lie among the poles of $G$ and $\pm i\omega$. At each of $\pm i\omega$ there is at most a simple pole. If $G(i\omega)=0$, both apparent poles cancel because $G$ has real coefficients, and the corresponding residues are zero. The residues at $\pm i\omega$ are

$$
c=\lim_{s\to i\omega}(s-i\omega)Y(s)=\frac{A\omega\,G(i\omega)}{2i\omega}=\frac{A\,G(i\omega)}{2i},\qquad \lim_{s\to -i\omega}(s+i\omega)Y(s)=\frac{A\,G(-i\omega)}{-2i}=\bar c .
$$

The last equality uses $G(-i\omega)=\overline{G(i\omega)}$, which holds because $G$ has real coefficients. Define

$$
R(s)=Y(s)-\frac{c}{s-i\omega}-\frac{\bar c}{s+i\omega}.
$$

$R$ is rational and strictly proper, being a difference of strictly proper functions. It has no pole at $\pm i\omega$, because the subtracted terms remove the principal parts there. So its poles lie among $p_1,\dots,p_m$, all with $\operatorname{Re}p_k<0$.

Step 3 (steady-state part). Inverting the two removed terms gives

$$
y_{ss}(t)=c\,e^{i\omega t}+\bar c\,e^{-i\omega t}=2\operatorname{Re}\bigl(c\,e^{i\omega t}\bigr)=A\operatorname{Re}\Bigl(\frac{G(i\omega)e^{i\omega t}}{i}\Bigr).
$$

If $G(i\omega)\neq0$, write $G(i\omega)=|G(i\omega)|e^{i\varphi}$ with $\varphi=\arg G(i\omega)$. Since $\operatorname{Re}(e^{i\theta}/i)=\operatorname{Re}(-ie^{i\theta})=\sin\theta$,

$$
y_{ss}(t)=A\,|G(i\omega)|\sin(\omega t+\varphi).
$$

If $G(i\omega)=0$, then $c=0$ and $y_{ss}\equiv0$. This is the same expression with amplitude $|G(i\omega)|A=0$, and the undefined phase does not matter.

Step 4 (the transient decays). By partial fractions, $R(s)=\sum_{k=1}^m\sum_{j=1}^{\mu_k}\dfrac{r_{kj}}{(s-p_k)^j}$, so

$$
r(t)=\mathcal L^{-1}\{R\}(t)=\sum_{k=1}^m\sum_{j=1}^{\mu_k}r_{kj}\,\frac{t^{j-1}}{(j-1)!}\,e^{p_kt}.
$$

Let $\sigma=\min_k(-\operatorname{Re}p_k)>0$ and $\mu=\max_k\mu_k$. Then $|r(t)|\le K(1+t)^{\mu-1}e^{-\sigma t}$ for some constant $K$, and this tends to 0 as $t\to\infty$ because the exponential decay dominates the polynomial factor. Also $r$ is real, since $r=y-y_{ss}$ and both $y$ and $y_{ss}$ are real.

Conclusion. Since $y(t)=y_{ss}(t)+r(t)$,

$$
\Bigl|\,y(t)-A|G(i\omega)|\sin\bigl(\omega t+\arg G(i\omega)\bigr)\Bigr|=|r(t)|\le K(1+t)^{\mu-1}e^{-\sigma t}\longrightarrow0\quad(t\to\infty).
$$

So the output approaches $|G(i\omega)|A\sin(\omega t+\arg G(i\omega))$, read as $0$ when $G(i\omega)=0$. If $G$ has no poles at all, i.e. $G\equiv D$ is constant, then $R\equiv0$ and $y=y_{ss}$ exactly. $\blacksquare$

### 1.45.medium

**Answer:**
$$
G(s) = \frac{1}{J_t s^2 - m g l} = \frac{1/J_t}{s^2 - m g l/J_t}
$$

The poles are at $s = \pm\sqrt{m g l / J_t}$. One of them is in the right half-plane, so the upright position is unstable. There are no finite zeros, and the relative degree is 2.

### 1.46.medium

**Answer:**
**Headline.** $G(s)=C(sI-A)^{-1}B=\dfrac{b_1s^{n-1}+\dots+b_n}{\lambda(s)}$, with

$$
b_k=\sum_{j=0}^{k-1}a_j\,CA^{k-1-j}B,\qquad a_0:=1,\quad k=1,\dots,n .
$$

This follows from the resolvent identity $(sI-A)^{-1}=\frac{1}{\lambda(s)}\sum_{k=1}^n s^{n-k}R_k$ with $R_k=\sum_{j=0}^{k-1}a_jA^{k-1-j}$.

**Proof.** With zero initial state, take Laplace transforms of $\dot x=Ax+Bu$ and $y=Cx$: $sX(s)=AX(s)+BU(s)$ and $Y(s)=CX(s)$. Therefore $Y(s)=G(s)U(s)$ with $G(s)=C(sI-A)^{-1}B$, wherever $\lambda(s)=\det(sI-A)\neq0$.

Define the matrices, with $a_0:=1$,

$$
R_k=\sum_{j=0}^{k-1}a_jA^{k-1-j}=A^{k-1}+a_1A^{k-2}+\dots+a_{k-1}I,\qquad k=1,\dots,n+1 .
$$

So $R_1=I$. They satisfy the recursion $R_{k+1}=AR_k+a_kI$, and by the Cayley–Hamilton theorem

$$
R_{n+1}=A^n+a_1A^{n-1}+\dots+a_nI=\lambda(A)=0 .
$$

Hence $AR_k=R_{k+1}-a_kI$ for $k=1,\dots,n$. Now compute

$$
(sI-A)\sum_{k=1}^{n}s^{n-k}R_k=\sum_{k=1}^{n}s^{n-k+1}R_k-\sum_{k=1}^{n}s^{n-k}R_{k+1}+\sum_{k=1}^{n}a_ks^{n-k}I .
$$

Shift the index in the middle sum ($k\to k-1$), so that it becomes $\sum_{k=2}^{n+1}s^{n-k+1}R_k$. The first two sums then telescope to $s^nR_1-R_{n+1}=s^nI$. Therefore

$$
(sI-A)\sum_{k=1}^{n}s^{n-k}R_k=\Big(s^n+\sum_{k=1}^{n}a_ks^{n-k}\Big)I=\lambda(s)\,I .
$$

For $\lambda(s)\neq0$ the matrix $sI-A$ is invertible, and we get

$$
(sI-A)^{-1}=\frac{1}{\lambda(s)}\sum_{k=1}^{n}s^{n-k}R_k .
$$

Multiplying on the left by $C$ and on the right by $B$ gives

$$
G(s)=\frac{\sum_{k=1}^{n}(CR_kB)\,s^{n-k}}{\lambda(s)}=\frac{b_1s^{n-1}+b_2s^{n-2}+\dots+b_n}{s^n+a_1s^{n-1}+\dots+a_n},
$$

with

$$
b_k=CR_kB=CA^{k-1}B+a_1CA^{k-2}B+\dots+a_{k-1}CB .
$$

In particular $b_1=CB$, $b_2=CAB+a_1CB$, and $b_n=CA^{n-1}B+a_1CA^{n-2}B+\dots+a_{n-1}CB$, as claimed. $\blacksquare$

### 1.47.medium

**Answer:**
**Headline:**

$$
G_{yd}=\frac{P}{1+PC},\qquad G_{yn}=\frac{1}{1+PC}.
$$

**Derivation.** The block equations of Figure 8.7 are $e=Fr-y,\ u=Ce,\ \nu=u+d,\ \eta=P\nu,\ y=\eta+n$. Set $r=0$ and eliminate the internal signals:

$$
e=-y,\qquad u=-Cy,\qquad \nu=d-Cy,\qquad \eta=P(d-Cy),
$$

$$
y=Pd-PCy+n\ \Longrightarrow\ (1+PC)\,y=P\,d+n\ \Longrightarrow\ y=\frac{P}{1+PC}\,d+\frac{1}{1+PC}\,n .
$$

- $G_{yd}$ ($r=n=0$): the forward path from $d$ to $y$ is $P$, and the loop transfer function is $L=PC$, with the $-1$ block giving negative feedback. The feedback rule gives $G_{yd}=\dfrac{P}{1+PC}$.
- $G_{yn}$ ($r=d=0$): the forward path from $n$ to $y$ is direct (gain $1$) around the same loop, so $G_{yn}=\dfrac{1}{1+PC}$.

This assumes the loop is well posed, i.e. $1+PC\not\equiv0$.

### 1.48.medium

**Answer:**
**Headline.** A pole-zero cancellation in $PC$ makes the factor cancel also in $G_{yr}=PC/(1+PC)$, so the McMillan degree of $G_{yr}$ is at most $n_P+n_C-1$, less than the order $n_P+n_C$ of the closed-loop realization; a non-minimal realization cannot be both reachable and observable. Non-minimality only means that at least one property fails: e.g. $P=1/(s+1)$, $C=(s+1)/s$ gives a closed loop that is observable but not reachable (ranks $2$ and $1$), while $P=(s+1)/(s(s+2))$, $C=1/(s+1)$ gives one that is reachable but not observable (ranks $3$ and $2$).

**Setup.** Let $(A_P,B_P,C_P,0)$ (order $n_P$) and $(A_C,B_C,C_C,D_C)$ (order $n_C$) be minimal realizations, and write $P=n_p/d_p$, $C=n_c/d_c$ in coprime form with $d_p,d_c$ monic. By minimality $\det(sI-A_P)=d_p$, $\det(sI-A_C)=d_c$, $\deg d_p=n_P$, $\deg d_c=n_C$. With $e=r-y$, $u=C_Cx_C+D_Ce$, the closed loop with state $(x_P,x_C)$, input $r$ and output $y$ is

$$
A_{cl}=\begin{bmatrix}A_P-B_PD_CC_P & B_PC_C\\ -B_CC_P & A_C\end{bmatrix},\quad B_{cl}=\begin{bmatrix}B_PD_C\\ B_C\end{bmatrix},\quad C_{cl}=\begin{bmatrix}C_P & 0\end{bmatrix},
$$

which is well posed because $P$ is strictly proper. Its order is $n_P+n_C$.

**Closed-loop characteristic polynomial.** Write $A_{cl}=A_{ol}-B_{cl}C_{cl}$ with $A_{ol}=\begin{bmatrix}A_P&B_PC_C\\0&A_C\end{bmatrix}$; $(A_{ol},B_{cl},C_{cl})$ realizes the series connection $P(s)C(s)$ from $e$ to $y$. By the matrix determinant lemma,

$$
\det(sI-A_{cl})=\det(sI-A_{ol})\big(1+C_{cl}(sI-A_{ol})^{-1}B_{cl}\big)=d_pd_c\,(1+PC)=d_pd_c+n_pn_c .
$$

Since $\deg(n_pn_c)<n_P+n_C$, this polynomial has exact degree $n_P+n_C$.

**Proof.** Suppose a finite factor $(s-p)$ cancels in $PC=\dfrac{n_pn_c}{d_pd_c}$, i.e. $(s-p)$ divides both $n_pn_c$ and $d_pd_c$ (a pole of $P$ cancelled by a zero of $C$, or a pole of $C$ cancelled by a zero of $P$; coprimeness of each factor rules out cancellation within $P$ or within $C$). Then $(s-p)$ divides $d_pd_c+n_pn_c$, and

$$
G_{yr}(s)=C_{cl}(sI-A_{cl})^{-1}B_{cl}=\frac{PC}{1+PC}=\frac{n_pn_c}{d_pd_c+n_pn_c}=\frac{n_pn_c/(s-p)}{(d_pd_c+n_pn_c)/(s-p)} .
$$

The reduced denominator has degree at most $n_P+n_C-1$, so the McMillan degree of $G_{yr}$ (the degree of the denominator in coprime form, which equals the order of any minimal realization) satisfies $\deg G_{yr}\le n_P+n_C-1<n_P+n_C$. Hence $(A_{cl},B_{cl},C_{cl})$ is not a minimal realization of $G_{yr}$. By Kalman's theorem a realization is minimal if and only if it is both reachable and observable; therefore the closed-loop realization from $r$ to $y$ cannot be both reachable and observable. $\blacksquare$ (For a complex $p$ the conjugate factor cancels as well and the degree drops by $2$; the argument is unchanged.) Moreover the cancelled root $p$ is still an eigenvalue of $A_{cl}$, a closed-loop pole hidden from $G_{yr}$; if $\operatorname{Re}p\ge0$ the loop is internally unstable even though $G_{yr}$ may look stable.

**Why not both properties fail.** "Not minimal" is the negation of "reachable and observable", i.e. "unreachable or unobservable". By the Kalman decomposition the transfer function only sees the reachable-and-observable subsystem; the missing degree can come from a mode that is unreachable from $r$ (but visible in $y$) or from a mode that is unobservable in $y$ (but excited by $r$). Which occurs depends on where the cancellation sits: in the examples below a plant pole cancelled by a controller zero gives an unreachable mode (the signal from $r$ passes through the controller zero before reaching the plant mode), and a controller pole cancelled by a plant zero gives an unobservable mode (the controller mode is blocked by the plant zero before reaching $y$). A single cancellation therefore typically destroys only one of the two properties.

**Example 1 (observable, not reachable).** $P=\dfrac1{s+1}$: $A_P=-1$, $B_P=C_P=1$. $C=\dfrac{s+1}{s}=1+\dfrac1s$: $A_C=0$, $B_C=C_C=D_C=1$. The plant pole $-1$ cancels the controller zero; $PC=1/s$.

$$
A_{cl}=\begin{bmatrix}-2&1\\-1&0\end{bmatrix},\quad B_{cl}=\begin{bmatrix}1\\1\end{bmatrix},\quad C_{cl}=\begin{bmatrix}1&0\end{bmatrix},
$$

$$
W_r=\begin{bmatrix}B_{cl}&A_{cl}B_{cl}\end{bmatrix}=\begin{bmatrix}1&-1\\1&-1\end{bmatrix}\ (\text{rank }1),\qquad W_o=\begin{bmatrix}C_{cl}\\C_{cl}A_{cl}\end{bmatrix}=\begin{bmatrix}1&0\\-2&1\end{bmatrix}\ (\text{rank }2).
$$

$\det(sI-A_{cl})=(s+1)^2$, $G_{yr}=1/(s+1)$ of degree $1<2$: observable but not reachable.

**Example 2 (reachable, not observable).** $P=\dfrac{s+1}{s(s+2)}$: $A_P=\begin{bmatrix}0&1\\0&-2\end{bmatrix}$, $B_P=\begin{bmatrix}0\\1\end{bmatrix}$, $C_P=\begin{bmatrix}1&1\end{bmatrix}$ (minimal, since $s+1$ and $s(s+2)$ are coprime). $C=\dfrac1{s+1}$: $A_C=-1$, $B_C=C_C=1$, $D_C=0$. The controller pole $-1$ cancels the plant zero; $PC=1/(s(s+2))$.

$$
A_{cl}=\begin{bmatrix}0&1&0\\0&-2&1\\-1&-1&-1\end{bmatrix},\quad B_{cl}=\begin{bmatrix}0\\0\\1\end{bmatrix},\quad C_{cl}=\begin{bmatrix}1&1&0\end{bmatrix},
$$

$$
W_r=\begin{bmatrix}0&0&1\\0&1&-3\\1&-1&0\end{bmatrix}\ (\text{rank }3,\ \det W_r=-1),\qquad W_o=\begin{bmatrix}1&1&0\\0&-1&1\\-1&1&-2\end{bmatrix}\ (\text{rank }2).
$$

($W_o$ is singular: row 3 $=-$row 1 $-2\cdot$row 2.) $\det(sI-A_{cl})=(s+1)^3$, $G_{yr}=1/(s+1)^2$ of degree $2<3$: reachable but not observable.

### 1.49.medium

**Answer:**
The loop is **not internally stable**. The reference response is stable, but the disturbance response keeps the unstable pole at $s=1$:

$$
G_{yr}(s) = \frac{a}{s + a + 1}, \qquad G_{yd}(s) = \frac{1}{(s-1)(s+a+1)}
$$

(1) $G_{yr} = PC/(1+PC)$. It has a single stable pole at $s=-(a+1)$ and steady-state gain $a/(a+1)$.

(2) $G_{yd} = P/(1+PC)$, with poles at $s=1$ (unstable) and $s=-(a+1)$.

(3) Effect of $a$:

- **Reference response.** As $a$ grows, the pole $-(a+1)$ moves left. The time constant $1/(a+1)$ shrinks, the bandwidth $a+1$ grows, and the steady-state error $1/(a+1)$ goes to zero. The reference response therefore gets faster and more accurate.
- **Disturbance response.** The factor $(s-1)$ in $C$ cancels the plant pole at $s=1$ in $PC$. That pole is still present in $P$, which is how $d$ reaches $y$. In partial fractions,

$$
G_{yd}(s) = \frac{1}{a+2}\left(\frac{1}{s-1} - \frac{1}{s+a+1}\right), \qquad g_{yd}(t) = \frac{e^{t} - e^{-(a+1)t}}{a+2}.
$$

  A larger $a$ only scales the growing mode $e^{t}$ down by $1/(a+2)$; it never removes it. A generic disturbance (one whose transform does not vanish at $s=1$), or a nonzero initial condition in the cancelled mode, makes $y$ grow without bound.

(4) The loop is **not internally stable**, because $G_{yd}$ has a pole at $s=+1$ for every $a>0$. The other closed-loop transfer functions are $G_{ur} = a(s-1)(s+1)/(s+a+1)$ (improper, because the ideal PD law is improper, but with only a stable pole) and $G_{ud} = -a/(s+a+1)$. Neither of these shows the unstable mode, which is why the problem is hidden from the $r \to y$ map. This is the standard result that an unstable pole–zero cancellation between $P$ and $C$ destroys internal stability.

### 1.50.medium

**Answer:**
Closed-loop characteristic polynomial: $s^3 + (a_1 + a_2)s^2 + a_1a_2 s + k a_1 a_2$.

1. Closed-loop stable for $0 < k < a_1 + a_2$.
2. Oscillatory stability boundary: $k = a_1 + a_2$, where the polynomial factors as $(s^2 + a_1a_2)(s + a_1 + a_2)$.
3. Oscillation frequency there: $\omega = \sqrt{a_1 a_2}$ rad/s.
4. Multiplicative upper gain margin for a nominal stable gain $0 < k_0 < a_1 + a_2$:

$$
\mathrm{GM} = \frac{a_1 + a_2}{k_0} \quad \left(= 20\log_{10}\frac{a_1+a_2}{k_0}\ \text{dB}\right).
$$

### 1.51.medium

**Answer:**
**Nyquist curve in terms of $z = a\tau$.** With the normalized frequency $v = \omega\tau$, the plant frequency response is

$$
P(j\omega) = \frac{z(1 - e^{-jv})}{jv(jv + z)}.
$$

Using $1 - e^{-jv} = e^{-jv/2} \cdot 2j\sin(v/2)$ for $0 < v < 2\pi$,

$$
|P(j\omega)| = \frac{2z\,|\sin(v/2)|}{v\sqrt{v^2 + z^2}}, \qquad \arg P(j\omega) = -\frac{v}{2} - \arctan\frac{v}{z}.
$$

The Nyquist curve starts at $P(0) = 1$ on the positive real axis (the DC gain), and $|P| \to 0$ as $\omega \to \infty$. As $\omega$ increases the curve makes a sequence of shrinking clockwise loops that pass through the origin at $\omega = 2\pi k/\tau$ ($k = 1, 2, \ldots$), where the averaging zeros $1 - e^{-j\omega\tau} = 0$ lie. For $a = \tau = 1$ its later negative-real-axis crossings are at $P \approx -0.0213$ ($\omega \approx 9.632$) and $P \approx -0.0079$ ($\omega \approx 15.83$), closer to the origin than $-0.138$, so the first crossing sets $K_{\max}$. The magnitude decays as $O(1/\omega^2)$ because $P$ has a double rolloff (integrator plus first-order lag, partially cancelled by the delay zero).

**Phase-crossover frequency.** The phase crossover (where $\arg P = -\pi$) occurs at the first positive root $v_\mathrm{pc}$ of

$$
\frac{v}{2} + \arctan\frac{v}{z} = \pi.
$$

This is an implicit equation in $v$ parameterized by $z$. For any $z > 0$ there is exactly one root in $(0, 2\pi)$.

**First stability-boundary gain.** The critical proportional gain is

$$
K_{\max} = \frac{1}{|P(j\omega_\mathrm{pc})|} = \frac{v_\mathrm{pc}\sqrt{v_\mathrm{pc}^2 + z^2}}{2z\sin(v_\mathrm{pc}/2)}.
$$

The unity-negative-feedback system is stable for $0 < K < K_{\max}$ and becomes unstable at $K = K_{\max}$.

**Numerical values for $a = 1\,\mathrm{s}^{-1}$, $\tau = 1\,\mathrm{s}$ ($z = 1$).** Solving $v/2 + \arctan v = \pi$ numerically,

$$
\omega_\mathrm{pc} \approx 3.6732\;\mathrm{rad/s}, \qquad |P(j\omega_\mathrm{pc})| \approx 0.1380, \qquad K_{\max} \approx 7.246.
$$

The Nyquist plot starts at $P(0) = 1$, crosses the negative real axis at $P(j\omega_\mathrm{pc}) \approx -0.138$, reaches the origin at $\omega = 2\pi$, and then makes shrinking clockwise loops through the origin (later negative-real-axis crossings at about $-0.0213$ and $-0.0079$). The first positive phase-crossover frequency is $\omega_\mathrm{pc} \approx 3.673\;\mathrm{rad/s}$.

### 1.52.medium

**Answer:**
For $k>0$, use the principal square root and unity negative feedback. The first phase crossover and corresponding magnitude are
$$
\boxed{\omega_{180}=2\pi^2\approx19.7392,\qquad
|P(j\omega_{180})|=k e^{-\pi}\approx0.0432139k.}
$$
Writing $q=\sqrt{\omega/2}$ gives the positive-frequency Nyquist curve
$$
P(j\omega)=k e^{-q}(\cos q-j\sin q),\qquad 0\le q<\infty.
$$
It starts at $k$ on the real axis, spirals clockwise toward the origin, and passes through these landmarks in order:
$$
\begin{array}{c|ccccc}
\omega &0&\pi^2/2&2\pi^2&9\pi^2/2&8\pi^2\\ \hline
P(j\omega)&k&-jk e^{-\pi/2}&-k e^{-\pi}&jk e^{-3\pi/2}&k e^{-2\pi}
\end{array}
$$
Each complete turn shrinks the radius by $e^{-2\pi}$. Reflect this spiral across the real axis for negative frequencies, using $P(-j\omega)=\overline{P(j\omega)}$.

The first negative-real crossing is the farthest left. It reaches the critical point $-1$ when
$$
-k e^{-\pi}=-1
\quad\Longrightarrow\quad
\boxed{k_{\mathrm{crit}}=e^{\pi}\approx23.1407.}
$$
At this boundary the closed-loop characteristic equation has roots $s=\pm j2\pi^2$.

### 1.53.medium

**Answer:**
For the vehicle steering system with $P(s) = (\gamma s + 1)/s^2$ and the observer-based controller

$$
C(s) = \frac{s(k_1 l_1 + k_2 l_2) + k_1 l_2}{s^2 + s(\gamma k_1 + k_2 + l_1) + k_1 + l_2 + k_2 l_1 - \gamma k_2 l_2}
$$

with $\gamma = 0.5$, $k_1 = 1$, $k_2 = 0.914$, $l_1 = 2.828$, $l_2 = 4$, the loop transfer function is $L(s) = P(s)C(s)$ with controller

$$
C(s) = \frac{6.484\,s + 4}{s^2 + 4.242\,s + 5.757}.
$$

The stability margins are:

**Phase margin:** $\mathrm{PM} \approx 44.08^\circ$ at gain-crossover frequency $\omega_{gc} \approx 1.259\;\mathrm{rad/s}$.

**Gain margin:** $\mathrm{GM} = \infty$ (there is no phase crossover, i.e., the phase of $L(j\omega)$ never reaches $-180^\circ$).

**Stability margin:** $s_m = \min_\omega |1 + L(j\omega)| \approx 0.670$ at $\omega \approx 1.84\;\mathrm{rad/s}$, so the maximum sensitivity is $M_s = 1/s_m \approx 1.49$.

The closed-loop poles are approximately $-1.414 \pm 1.414j$ and $-0.707 \pm 0.707j$, all in the open left half-plane, confirming stability. The plant has a zero at $s = -1/\gamma = -2$ and the controller poles are at $-2.121 \pm 1.122j$, both stable.

### 1.54.medium

**Answer:**
For $P(s) = 1/s^2$ with ideal PD controller $C(s) = k_d s + k_p$, $k_d = 2\zeta\omega_0$, $k_p = \omega_0^2$, the loop transfer function is

$$
L(s) = \frac{2\zeta\omega_0 s + \omega_0^2}{s^2}.
$$

Introducing the normalized frequency $u = \omega/\omega_0$, we have $L(j\omega) = -(1 + 2\zeta j u)/u^2$.

**Gain margin.** The phase of $L(j\omega)$ is $\arg L = \arctan(2\zeta u) - \pi$, which lies in $(-\pi, -\pi/2)$ for all $\omega > 0$ and all $\zeta > 0$. The phase never reaches $-\pi$ at any finite positive frequency (it approaches $-\pi$ only as $\omega \to 0^+$). Therefore the gain margin is infinite:

$$
\mathrm{GM} = \infty \quad \text{for all } \zeta > 0.
$$

**Phase margin.** The gain crossover satisfies $|L(j\omega)| = 1$, giving $u^4 - 4\zeta^2 u^2 - 1 = 0$. The unique positive solution is

$$
u_{gc}^2 = 2\zeta^2 + \sqrt{4\zeta^4 + 1}, \qquad \omega_{gc} = u_{gc}\,\omega_0.
$$

The phase margin is

$$
\mathrm{PM} = \arctan(2\zeta\, u_{gc}).
$$

This is a monotonically increasing function of $\zeta$, approaching $0^\circ$ as $\zeta \to 0^+$ and $90^\circ$ as $\zeta \to \infty$.

**Stability margin.** The sensitivity function is $S(j\omega) = 1/(1 + L(j\omega))$, and the stability margin is $s_m = \inf_\omega |1 + L(j\omega)|$. Writing $|1 + L(j\omega)|^2 = ((u^2 - 1)^2 + 4\zeta^2 u^2)/u^4$ and substituting $t = 1/u^2$, this becomes a quadratic in $t$:

$$
|1 + L|^2 = t^2 + (4\zeta^2 - 2)t + 1.
$$

For $\zeta < 1/\sqrt{2}$, the minimum occurs at $t^* = 1 - 2\zeta^2 > 0$ (i.e., $u^* = 1/\sqrt{1 - 2\zeta^2}$), giving

$$
s_m = 2\zeta\sqrt{1 - \zeta^2}, \qquad 0 < \zeta < \frac{1}{\sqrt{2}}.
$$

For $\zeta \ge 1/\sqrt{2}$, the quadratic in $t$ is monotonically increasing for $t > 0$, and $|1 + L| > 1$ for all positive frequencies. The infimum approaches $1$ as $\omega \to \infty$:

$$
s_m = 1, \qquad \zeta \ge \frac{1}{\sqrt{2}}.
$$

The peak sensitivity is $M_s = 1/s_m$: for $\zeta < 1/\sqrt{2}$, $M_s = 1/(2\zeta\sqrt{1-\zeta^2})$; for $\zeta \ge 1/\sqrt{2}$, $M_s = 1$. All three margins depend only on $\zeta$, not on $\omega_0$ separately.

**Computed values (data for the plots).** Evaluating the formulas above (and confirming $s_m$ by a dense frequency sweep) gives, with $\mathrm{GM} = \infty$ for every $\zeta$:

$$
\begin{array}{c|c|c|c}
\zeta & \omega_{gc}/\omega_0 & \mathrm{PM}\ (\mathrm{deg}) & s_m \\
\hline
0.1 & 1.0100 & 11.42 & 0.199 \\
0.2 & 1.0408 & 22.60 & 0.392 \\
0.3 & 1.0937 & 33.27 & 0.572 \\
0.5 & 1.2720 & 51.83 & 0.866 \\
0.6 & 1.3972 & 59.19 & 0.960 \\
1/\sqrt{2} & 1.5538 & 65.53 & 1 \\
1 & 2.0582 & 76.35 & 1 \\
2 & 4.0078 & 86.43 & 1
\end{array}
$$

Plotted against $\zeta$, the gain margin is the constant $\infty$; the phase margin rises monotonically from $0^\circ$ (roughly linearly, about $114^\circ$ per unit $\zeta$, for small $\zeta$) toward $90^\circ$; and the stability margin rises from $0$ as $s_m \approx 2\zeta$, reaches $1$ at $\zeta = 1/\sqrt{2}$ with zero slope, and stays at $1$ for larger $\zeta$.

### 1.55.medium

**Answer:**
The unit-step response of $G$ is

$$
y(t) = 1 - 9e^{-2t} + 8e^{-3t}, \quad t \ge 0
$$

It starts at $y(0)=0$ with initial slope $\dot y(0^+) = -6 < 0$, so the output first moves the wrong way. It reaches its minimum $y_{\min} = -11/16 \approx -0.6875$ at $t = \ln(4/3) \approx 0.288$, then rises monotonically to $y(\infty)=1$ with no overshoot.

**Minimum-phase comparison.** For $G_{mp}(s) = 6(s+1)/(s^2+5s+6)$ the step response is

$$
y_{mp}(t) = 1 + 3e^{-2t} - 4e^{-3t}, \quad t \ge 0
$$

It starts at 0 with slope $\dot y_{mp}(0^+) = +6$, so it moves the right way from the start. It overshoots to a peak of $5/4$ (25% overshoot) at $t=\ln 2 \approx 0.693$, then decays to the same final value of 1.

Both systems have the same poles ($-2$, $-3$), DC gain $G(0)=1$, initial value $y(0)=0$ and decay rates. They differ only in the sign of the zero. That sign flips the sign of the initial slope ($\pm 6$, which equals $\lim_{s\to\infty} sG(s)$) and turns a 25% overshoot into a 68.75% undershoot.

### 1.56.medium

**Answer:**
**1. Transfer Function for Error Feedback (System a).** For ideal PID control acting on the tracking error $e = r - y$, the controller output is

$$
u(s) = C_a(s) e(s) = \left( k_p + \frac{k_i}{s} + k_d s \right)(r(s) - y(s)) = \frac{k_d s^2 + k_p s + k_i}{s}(r(s) - y(s)).
$$

With plant $P(s) = \frac{b}{s + a}$, the closed-loop output satisfies $y(s) = P(s) u(s)$:

$$
y(s) = \frac{b}{s + a} \frac{k_d s^2 + k_p s + k_i}{s}(r(s) - y(s)).
$$

Multiplying both sides by $s(s + a)$ gives

$$
s(s + a) y(s) = b(k_d s^2 + k_p s + k_i)(r(s) - y(s)),
$$

which rearranges to

$$
\left[ (1 + b k_d) s^2 + (a + b k_p) s + b k_i \right] y(s) = (b k_d s^2 + b k_p s + b k_i) r(s).
$$

Thus, the transfer function from reference $r$ to output $y$ is

$$
G_{yr}(s) = \frac{b k_d s^2 + b k_p s + b k_i}{(1 + b k_d) s^2 + (a + b k_p) s + b k_i}.
$$

**2. Transfer Function for Two-Degrees-of-Freedom PID (System b).** In the two-degrees-of-freedom configuration, the reference $r$ enters only the integral action, while the plant output $y$ is fed back to the proportional, integral, and derivative channels:

$$
u(s) = \frac{k_i}{s}(r(s) - y(s)) - k_p y(s) - k_d s y(s) = \frac{k_i}{s} r(s) - \left( k_p + \frac{k_i}{s} + k_d s \right) y(s).
$$

Substituting into the plant relation $y(s) = P(s) u(s) = \frac{b}{s + a} u(s)$:

$$
y(s) = \frac{b}{s + a} \left[ \frac{k_i}{s} r(s) - \frac{k_d s^2 + k_p s + k_i}{s} y(s) \right].
$$

Multiplying both sides by $s(s + a)$:

$$
s(s + a) y(s) = b k_i r(s) - b(k_d s^2 + k_p s + k_i) y(s).
$$

Collecting all terms in $y(s)$ on the left-hand side:

$$
\left[ (1 + b k_d) s^2 + (a + b k_p) s + b k_i \right] y(s) = b k_i r(s).
$$

Thus, the transfer function from reference $r$ to output $y$ is

$$
G_{yr}(s) = \frac{b k_i}{(1 + b k_d) s^2 + (a + b k_p) s + b k_i}.
$$

**3. Parameter Selection and Step Response Comparison.** We select representative plant and controller parameters:

$$
a = 1, \quad b = 1, \quad k_p = 3, \quad k_i = 5, \quad k_d = 0.2.
$$

Under these parameters, both architectures share the identical closed-loop characteristic denominator:

$$
D(s) = (1 + 0.2) s^2 + (1 + 3) s + 5 = 1.2 s^2 + 4 s + 5,
$$

which has stable complex poles at $s = -\frac{5}{3} \pm j \frac{5\sqrt{2}}{6} \approx -1.667 \pm 1.179 j$ (natural frequency $\omega_n \approx 2.041$ rad/s, damping ratio $\zeta \approx 0.817$). Both systems also achieve identical steady-state unit DC gain:

$$
G_{yr}(0) = \frac{b k_i}{b k_i} = 1,
$$

ensuring zero steady-state tracking error to a unit reference step.

However, their transient step responses differ markedly due to their zero structures:

1. **Initial Discontinuity (Derivative Kick in System a):**
   - For System (a), the relative degree is $0$, with high-frequency limit $\lim_{s \to \infty} G_{yr}^{(a)}(s) = \frac{b k_d}{1 + b k_d} = \frac{0.2}{1.2} = \frac{1}{6} \approx 0.1667$.
   - By the initial value theorem, upon a unit step change in $r(t)$, the output exhibits an instantaneous jump to $y(0^+) = \frac{b k_d}{1 + b k_d} \approx 0.1667$ because the ideal derivative action differentiates the reference step edge, delivering an impulse to the plant.
   - For System (b), the relative degree is $2$, so $\lim_{s \to \infty} G_{yr}^{(b)}(s) = 0$ and $\lim_{s \to \infty} s G_{yr}^{(b)}(s) = 0$. Consequently, $y(0^+) = 0$ and $\dot{y}(0^+) = 0$. The response starts smoothly from rest without any derivative kick or initial step jump.

2. **Overshoot and Peak Response:**
   - In System (a), the numerator polynomial $0.2 s^2 + 3 s + 5$ introduces zeros at $s = \frac{-3 \pm \sqrt{5}}{0.4}$, that is $s \approx -1.910$ and $s \approx -13.090$. The presence of the dominant left-half plane zero increases phase lead and accelerates the transient, causing an overshoot with a peak response of $y_{\max} \approx 1.052$ (5.2% overshoot).
   - In System (b), there are no finite zeros; the all-pole transfer function produces a well-damped, monotonic-like smooth trajectory reaching a peak of only $y_{\max} \approx 1.012$ (1.2% overshoot).

In conclusion, the two-degrees-of-freedom architecture (b) retains the exact disturbance-rejection and closed-loop pole locations of error feedback while eliminating reference derivative kick. For the specified numerical parameters, it also reduces step-response overshoot; this reduction is not guaranteed for arbitrary gains.

### 1.57.medium

**Answer:**
The closed-loop characteristic polynomial is
$$
D(s)=s^3+a_1s^2+(a_2+bk_p)s+bk_i.
$$
Thus the three poles satisfy $p_1+p_2+p_3=-a_1$. Conversely, any desired real-coefficient monic cubic with this pole sum is attainable, because $b\ne0$ lets $k_p$ and $k_i$ independently set its remaining two coefficients. For real gains, nonreal desired poles must occur in conjugate pairs.

The specified factorization is attainable precisely when
$$
\boxed{\alpha_0+2\zeta_0\omega_0=a_1},
$$
with
$$
\boxed{k_p=\frac{\omega_0^2+2\alpha_0\zeta_0\omega_0-a_2}{b},\qquad
k_i=\frac{\alpha_0\omega_0^2}{b}}.
$$
These are the three-state characteristic roots, including the retained integrator state. If $k_i=0$, a zero eigenvalue remains in that realization but may disappear from a reduced input-output transfer function. No positivity restriction on the controller gains is assumed.

### 1.58.medium

**Answer:**
**System Dynamics and Formulation.** The plant is the pure integrator $\dot{y} = u$ with $y(0) = 0$. The reference is a constant step $r(t) = R$ for $t \ge 0$, with tracking error $e = R - y$. The unsaturated control request is

$$
v = e + x_I = (R - y) + x_I,
$$

and the applied control is clipped to the actuator range:

$$
u = \mathrm{sat}_1(v) = \begin{cases} 1, & v > 1, \\ v, & -1 \le v \le 1, \\ -1, & v < -1. \end{cases}
$$

We compare two integrator update laws starting from $x_I(0) = 0$:
1. **Ordinary PI (no anti-windup):**
   $$
   \dot{x}_I = e = R - y.
   $$
2. **Back-calculation anti-windup ($T_t = 1$):**
   $$
   \dot{x}_I = e + \frac{u - v}{T_t} = (R - y) + (u - v).
   $$
   Substituting $v = (R - y) + x_I$ into this expression yields the simplified governing equation
   $$
   \dot{x}_I = u - x_I.
   $$
   During saturation ($u = 1$), the integrator does not grow quadratically with the error; instead, it is exponentially bounded towards $1$ with time constant $T_t = 1$: $x_I(t) = 1 - e^{-t} \le 1$.

---

**Simulation Results and Comparison over $0 \le t \le 20$.**

**1. Case $R = 1$ (Linear Regime / Boundary of Saturation):**
- At $t = 0$, $e(0) = 1$, $x_I(0) = 0 \implies v(0) = 1$ and $u(0) = 1$.
- Because $v(t) \le 1$ for all $t \ge 0$, the actuator operates entirely in the linear range ($u(t) = v(t)$).
- Consequently, $u - v = 0$ identically for all $t$, and the back-calculation term has no effect.
- **Comparison:**
  - **Output $y(t)$:** Identical for both controllers. Peak output is $y_{\max} = 1.2984$ (overshoot $29.84\%$).
  - **Integrator state $x_I(t)$:** Identical. Peaking at $x_{I,\max} = 0.5463$ at $t \approx 1.21$ s.
  - **Control signals $v(t), u(t)$:** Identical throughout ($u(t) = v(t)$). Both reach steady state $u = 0, v = 0, y = 1.0, x_I = 0$.

**2. Case $R = 2$ (Moderate Saturation and Windup):**
- At $t = 0$, $v(0) = 2.0 > 1$, saturating the control to $u(0) = 1$. The plant moves at maximum velocity $\dot{y} = 1$, so $y(t) = t$.
- **Ordinary PI:**
  - The integrator accumulates error unconstrained while $u = 1$:
    $$
    x_I(t) = \int_0^t (2 - \tau)\, d\tau = 2t - \frac{t^2}{2}.
    $$
    When the plant reaches the setpoint at $t = 2$, $x_I(2) = 2.0000$ (exactly $R^2/2$).
  - Because $v(2) = e(2) + x_I(2) = 0 + 2.0 = 2.0$, the actuator remains pinned at full saturation $u = 1$ even after reaching the reference.
  - The plant overshoots severely, reaching $y_{\max} = 3.0573$ ($52.86\%$ overshoot). The integrator must unwind while $y > 2$ ($e < 0$) before $u$ can drop below $1$. Settling time to $2\%$ is $t_s \approx 8.88$ s.
- **Anti-Windup ($T_t = 1$):**
  - While saturated ($u = 1$), $\dot{x}_I = 1 - x_I \implies x_I(t) = 1 - e^{-t} < 1$.
  - While saturated, $y = t$ and $v = (2 - t) + 1 - e^{-t}$, so the controller desaturates ($v = 1$) when $2 - t = e^{-t}$, i.e. at $t \approx 1.841$ s with $y \approx 1.841$ and $x_I \approx 0.841$: it **desaturates before** reaching the setpoint. After that the loop is linear, and at $t = 2$ the simulation gives $x_I(2) \approx 0.8545$, $y(2) \approx 1.989$, $v(2) \approx 0.8652$.
  - Peak integrator state is restricted to $x_{I,\max} = 0.8546$.
  - Peak output is dramatically reduced to $y_{\max} = 2.4669$ ($23.34\%$ overshoot, less than half that of ordinary PI). Settling time improves to $t_s \approx 8.09$ s.

**3. Case $R = 3$ (Severe Saturation and Windup):**
- At $t = 0$, $v(0) = 3.0 \gg 1$, saturating $u(0) = 1$. Plant trajectory is $y(t) = t$ for $t \in [0, 3]$.
- **Ordinary PI:**
  - The integrator winds up to $x_I(3) = \int_0^3 (3 - \tau)\, d\tau = 4.5000$ (exactly $R^2/2 = 9/2$).
  - At $t = 3$, $v(3) = 4.5$, so the actuator remains stuck at $u = 1$ for a long duration while the output surges past the setpoint.
  - Peak output reaches $y_{\max} = 5.0226$ ($67.42\%$ overshoot). Settling time increases to $t_s \approx 10.84$ s.
- **Anti-Windup ($T_t = 1$):**
  - Integrator state remains strictly bounded below $1.0$ ($x_I(t) = 1 - e^{-t} < 1$ while saturated, until $t \approx 2.947$ s), reaching a maximum of only $x_{I,\max} = 0.9489$.
  - Peak output is held down to $y_{\max} = 3.5184$ ($17.28\%$ overshoot, reduced by a factor of nearly $4$). Settling time is $t_s \approx 8.74$ s.

**4. Requested control $v$ versus applied control $u$:**
- **Ordinary PI:** during saturation $v(t) = (R - t) + Rt - t^2/2$, which keeps rising after $t = 0$ and peaks at $t = R - 1$ with $v_{\max} = (R^2 + 1)/2$, i.e. $2.5$ for $R = 2$ and $5.0$ for $R = 3$. The actuator stays at $u = 1$ until $v$ falls back to $1$, at $t = 1 + \sqrt{3} \approx 2.732$ s ($R = 2$) and $t = 2 + 2\sqrt{2} \approx 4.828$ s ($R = 3$), well after $y$ has passed the setpoint. The wound-up integrator then drives a strong negative correction: for $R = 2$, $u_{\min} = v_{\min} \approx -0.578$; for $R = 3$, $v$ drops to $v_{\min} \approx -1.147$ at $t \approx 6.58$ s, so the actuator also saturates at the lower limit $u = -1$ (for $t \approx 6.04$ to $7.13$ s).
- **Anti-windup:** the request is largest at $t = 0$, $v_{\max} = R$ ($2$ and $3$), and then decreases. The actuator leaves saturation at $t \approx 1.841$ s ($R = 2$) and $t \approx 2.947$ s ($R = 3$), the roots of $R - t = e^{-t}$, before the output reaches the setpoint. The subsequent negative control is mild, $u_{\min} = v_{\min} \approx -0.255$ ($R = 2$) and $-0.283$ ($R = 3$), and the lower limit is never reached.
- **$R = 1$:** $v = u$ throughout ($v_{\max} = v(0) = 1$, $u_{\min} \approx -0.163$) for both controllers.

---

**Summary Table:**

| Metric | $R = 1$ (Ord) | $R = 1$ (AW) | $R = 2$ (Ord) | $R = 2$ (AW) | $R = 3$ (Ord) | $R = 3$ (AW) |
|---|---|---|---|---|---|---|
| **Peak Output $y_{\max}$** | $1.2984$ | $1.2984$ | $3.0573$ | $2.4669$ | $5.0226$ | $3.5184$ |
| **Overshoot (%)** | $29.8\%$ | $29.8\%$ | $52.9\%$ | $23.3\%$ | $67.4\%$ | $17.3\%$ |
| **Peak Integrator $x_{I,\max}$** | $0.5463$ | $0.5463$ | $2.0000$ | $0.8546$ | $4.5000$ | $0.9489$ |
| **Peak Request $v_{\max}$** | $1.0000$ | $1.0000$ | $2.5000$ | $2.0000$ | $5.0000$ | $3.0000$ |
| **Min Applied $u_{\min}$** | $-0.163$ | $-0.163$ | $-0.578$ | $-0.255$ | $-1.000$ | $-0.283$ |
| **Leaves $u = 1$ at $t$** | (never saturated) | (never saturated) | $2.732$ s | $1.841$ s | $4.828$ s | $2.947$ s |
| **Settling Time $t_s$ (2%)** | $7.50$ s | $7.50$ s | $8.88$ s | $8.09$ s | $10.84$ s | $8.74$ s |
| **Steady-State $y(20)$** | $1.0000$ | $1.0000$ | $2.0001$ | $2.0000$ | $3.0015$ | $3.0002$ |

**Conclusion:** Back-calculation anti-windup prevents integrator windup by driving $\dot{x}_I = u - x_I$ during actuator saturation. This keeps $x_I \le 1$, allows early desaturation before crossing the reference setpoint, drastically cuts overshoot for large reference steps, and avoids excessive settling times.

### 1.59.medium

**Answer:**
Take $w=(n,d)$, $z=(\eta,\nu)$ and $r=0$. With $u=\mathcal{C}y$ as in Figure 11.2, the generalized plant and controller are

$$
\begin{pmatrix}\eta\\ \nu\\ y\end{pmatrix}=\mathcal{P}\begin{pmatrix}n\\ d\\ u\end{pmatrix},\qquad \mathcal{P}=\begin{pmatrix}0 & P & P\\ 0 & 1 & 1\\ 1 & P & P\end{pmatrix},\qquad \mathcal{C}=-C .
$$

Eliminating signals in Figure 11.1 gives $\eta = P(d+u)$, $\nu = d+u$, $y = n + P(d+u)$ and $u = Ce = -Cy$, which is exactly the form of Figure 11.2. The closed-loop map is $H_{zw} = \mathcal{P}_{zw} + \mathcal{P}_{zu}\mathcal{C}(1 - \mathcal{P}_{yu}\mathcal{C})^{-1}\mathcal{P}_{yw}$ with $1 - \mathcal{P}_{yu}\mathcal{C} = 1 + PC$, which gives

$$
H_{zw}=\begin{pmatrix}-\dfrac{PC}{1+PC} & \dfrac{P}{1+PC}\\[2mm] -\dfrac{C}{1+PC} & \dfrac{1}{1+PC}\end{pmatrix}.
$$

The entries are the Gang of Four:
- $\eta$ from $n$: $-T$, where $T=PC/(1+PC)$;
- $\eta$ from $d$: $PS$, where $PS=P/(1+PC)$;
- $\nu$ from $n$: $-CS$, where $CS=C/(1+PC)$;
- $\nu$ from $d$: $S$, where $S=1/(1+PC)$.

The minus signs on the $n$ column come from the $-1$ block in the controller.

### 1.60.medium

**Answer:**
The feedforward compensator is

$$
F(s)=\frac{m s^2+c s+k}{m\,(s+\omega_0)^2}=\frac{s^2+(c/m)s+k/m}{(s+\omega_0)^2},\qquad \omega_0=\sqrt{k/m}.
$$

It gives the critically damped reference-to-output transfer function

$$
P(s)F(s)=\frac{1}{m(s+\omega_0)^2}=\frac{1}{k}\,\frac{\omega_0^2}{(s+\omega_0)^2}.
$$

This has damping $\zeta=1$, natural frequency $\omega_0=\sqrt{k/m}$ and static gain $1/k$, the same as $P$. The unit-step response is

$$
y(t)=\frac{1}{k}\left(1-(1+\omega_0 t)e^{-\omega_0 t}\right),
$$

which rises monotonically with no overshoot.

Justification:
- $F$ is biproper: its numerator and denominator are both degree 2.
- $F$ is stable: it has a double pole at $-\omega_0<0$.
- $F(0)=1$.
- Its zeros cancel only the poles of $P$. These are stable because $m,c,k>0$, so all coefficients are positive.

More generally, for any $\omega_f>0$,

$$
F(s)=\frac{\omega_f^2\,(ms^2+cs+k)}{k\,(s+\omega_f)^2}
$$

gives $PF=\omega_f^2/\big(k(s+\omega_f)^2\big)$, which is also critically damped with the same static gain. The headline answer is the case $\omega_f=\omega_0$. Multiplying $F$ by a constant changes only the static gain, not the damping; for example $kF$ gives $PF = \omega_0^2/(s+\omega_0)^2$ with unit steady-state gain.

### 1.61.medium

**Answer:**
Headline: with $d=n=0$,

$$
G_{yr}=\frac{PCF}{1+PC},\qquad \frac{\partial G_{yr}}{\partial F}=\frac{CP}{1+PC},\qquad \frac{\partial G_{yr}}{\partial C}=\frac{FP}{(1+PC)^2}=\frac{G_{yr}S}{C},\qquad S=\frac{1}{1+PC}.
$$

Derivation of $G_{yr}$. Set $d=n=0$. Then $\nu=u$, $\eta=P\nu$ and $y=\eta$, so $y=Pu=PCe=PC(Fr-y)$. Solving for $y$, assuming $1+PC\neq0$:

$$
(1+PC)\,y=PCF\,r\quad\Longrightarrow\quad G_{yr}=\frac{y}{r}=\frac{PCF}{1+PC}.
$$

Sensitivity to $F$. At fixed $s$, treat $F$, $C$, $P$ as independent complex variables. $G_{yr}$ is linear in $F$, so

$$
\frac{\partial G_{yr}}{\partial F}=\frac{PC}{1+PC}=\frac{CP}{1+PC}.
$$

Sensitivity to $C$. By the quotient rule,

$$
\frac{\partial G_{yr}}{\partial C}=\frac{PF(1+PC)-PCF\cdot P}{(1+PC)^2}=\frac{FP}{(1+PC)^2}.
$$

Second form. Use $S=1/(1+PC)$ and assume $C\neq0$:

$$
\frac{G_{yr}S}{C}=\frac{1}{C}\cdot\frac{PCF}{1+PC}\cdot\frac{1}{1+PC}=\frac{FP}{(1+PC)^2}=\frac{\partial G_{yr}}{\partial C}.
$$

So $dG_{yr}/dC=FP/(1+PC)^2=G_{yr}S/C$, as stated. Equivalently, the relative sensitivities are $\dfrac{dG_{yr}/G_{yr}}{dC/C}=S$ and $\dfrac{dG_{yr}/G_{yr}}{dF/F}=1$.

### 1.62.medium

**Answer:**
**Headline:** with $r=0$, $Y_{cl}(s)=\dfrac{P(s)D(s)+N(s)}{1+P(s)C(s)}=S(s)\,Y_{ol}(s)$, $S=1/(1+PC)$. Feedback multiplies the open-loop effect of both disturbances by the sensitivity function.

Setting and standing assumptions. $P$ and $C$ are real-rational (proper) transfer functions. The disturbances $d,n$ are applied from zero initial state and have Laplace transforms $D(s),N(s)$, e.g. piecewise continuous of exponential order. Well-posedness means $1+P(\infty)C(\infty)\neq 0$. It implies $1+P(s)C(s)\not\equiv 0$, so the loop equations below have a unique solution, and it makes every closed-loop transfer function ($S$, $PS$, $CS$, $T$) proper. Nominal internal stability means all four closed-loop maps

$$
S=\frac{1}{1+PC},\quad PS=\frac{P}{1+PC},\quad CS=\frac{C}{1+PC},\quad T=\frac{PC}{1+PC}
$$

have all their poles in the open left half-plane.

Open loop ($u=0$). The equation $y=P(u+d)+n$ becomes $y_{ol}=P d+n$. In the zero-state Laplace domain this is

$$
Y_{ol}(s)=P(s)D(s)+N(s).
$$

This is a transform on a right half-plane $\operatorname{Re}s>\sigma_0$ where $D$ and $N$ converge and which lies to the right of the poles of $P$. It exists even if $P$ is unstable, since $d$ has exponential order and $P$ is rational.

Closed loop ($u=-Cy$, $r=0$). In zero-state Laplace transforms the loop equations are

$$
Y=P(U+D)+N,\qquad U=-C\,Y .
$$

Substituting the second into the first gives $Y=-PC\,Y+PD+N$, i.e.

$$
\bigl(1+P(s)C(s)\bigr)\,Y(s)=P(s)D(s)+N(s).
$$

Role of well-posedness. Since $1+P(\infty)C(\infty)\neq 0$, $1+PC$ is a nonzero rational function, so we may divide by it: it vanishes at only finitely many points, and we work on a right half-plane that avoids them. So the closed loop has a unique solution,

$$
Y_{cl}(s)=\frac{P(s)D(s)+N(s)}{1+P(s)C(s)}=S(s)\bigl(P(s)D(s)+N(s)\bigr)=S(s)\,Y_{ol}(s).
$$

If $1+PC\equiv0$, the equation $(1+PC)Y=PD+N$ either has no solution or does not determine $Y$. If only $1+P(\infty)C(\infty)=0$, the algebra still gives $Y_{cl}=S\,Y_{ol}$, but $S$ is improper (for example $P=1$, $C=-s/(s+1)$ gives $S=s+1$), so the loop is not a causal, realizable system. Well-posedness excludes both cases.

Role of internal stability. The same computation gives every internal signal in terms of the inputs: $Y_{cl}=PS\,D+S\,N$ and $U_{cl}=-CS\,(PD+N)$. Internal stability makes these maps stable (and proper, by well-posedness). So every signal in the loop, not only $y$, is a well-defined response of exponential order to $d,n$ through a stable proper system, with no hidden unstable mode inside the loop. Hence $Y_{cl}$ is really the Laplace transform of the physical closed-loop output, valid on a common half-plane $\operatorname{Re}s>\sigma$ where all transforms converge. On that half-plane the identity $Y_{cl}=S\,Y_{ol}$ holds pointwise as an identity of analytic functions. It is an identity between the two outputs' transforms for the same $d,n$, and $S$ is a stable transfer function. So the comparison is meaningful: $|S(i\omega)|<1$ attenuates the open-loop disturbance output and $|S(i\omega)|>1$ amplifies it.

So $Y_{cl}(s)=S(s)Y_{ol}(s)$ with $S=1/(1+PC)$. $\blacksquare$

### 1.63.medium

**Answer:**
Feedback reduces the disturbance by about a factor of $6.7$ (RMS of the oscillating part $4.138 \to 0.616$, about $-16.5$ dB), and the drift $0.1t$ becomes a constant $0.1$.

With feedback the disturbance becomes $Y_{cl}(s) = S(s)Y_{ol}(s)$, with $|S(j\omega)| = \frac{\omega}{\sqrt{(1-\omega^2)^2 + \omega^2}}$:

- $5\sin(0.1t)$: $|S(0.1j)| = 0.1005$, amplitude $5 \to 0.5025$ (about $10\times$ reduction).
- $3\sin(0.17t)$: $|S(0.17j)| = 0.1724$, amplitude $3 \to 0.5173$ (about $5.8\times$).
- $0.5\cos(0.9t)$: $|S(0.9j)| = 0.9784$, amplitude $0.5 \to 0.4892$ (almost no reduction).
- $0.1t$: since $S(0) = 0$ and $S'(0) = 1$, the drift becomes a constant offset $0.1$.

Steady state:

$$
y_{cl}(t) \approx 0.5025\sin(0.1t + 84.23^\circ) + 0.5173\sin(0.17t + 80.07^\circ) + 0.4892\cos(0.9t + 11.92^\circ) + 0.1
$$

The two large slow components are cut about $10\times$ and $6\times$; the $0.9$ rad/s component is essentially not attenuated.

### 1.64.medium

**Answer:**
**1. Controller Gain at $\omega_0$ and Growth as $\zeta \to 0$.** The resonant controller transfer function is

$$
C(s) = k_p + \frac{k_s s}{s^2 + 2\zeta\omega_0 s + \omega_0^2}, \qquad k_p, k_s, \zeta, \omega_0 > 0.
$$

Evaluating at the resonance frequency $s = j\omega_0$:

$$
(j\omega_0)^2 + 2\zeta\omega_0(j\omega_0) + \omega_0^2 = -\omega_0^2 + 2j\zeta\omega_0^2 + \omega_0^2 = 2j\zeta\omega_0^2.
$$

Substituting this denominator into the resonant term:

$$
\frac{k_s(j\omega_0)}{2j\zeta\omega_0^2} = \frac{k_s}{2\zeta\omega_0}.
$$

Notice that the imaginary unit $j$ cancels completely; the resonant term is purely real and in phase with proportional action. Therefore, the frequency response at $\omega_0$ is purely real:

$$
C(j\omega_0) = k_p + \frac{k_s}{2\zeta\omega_0},
$$

with magnitude

$$
|C(j\omega_0)| = k_p + \frac{k_s}{2\zeta\omega_0}.
$$

As the damping ratio $\zeta$ decreases toward zero, the second term grows inversely proportional to $\zeta$:

$$
|C(j\omega_0)| \sim \frac{k_s}{2\zeta\omega_0} \to +\infty \quad \text{as } \zeta \to 0^+.
$$

In the undamped limit $\zeta \to 0$, the controller places pure imaginary poles at $s = \pm j\omega_0$, providing infinite gain at $\omega_0$ in accordance with the internal model principle for complete asymptotic rejection of sinusoidal disturbances at that frequency.

---

**2. Closed-Loop Disturbance-to-Output Transfer Function.** With plant $P(s) = 1/s$, tracking control $u = C(r - y) = -C y$ (since $r = 0$), and input disturbance $y = P(u + d) = \frac{1}{s}(u + d)$, the closed-loop output satisfies

$$
s y = -C(s) y + d \implies (s + C(s)) y = d.
$$

Thus, the transfer function from disturbance $d$ to plant output $y$ is

$$
G_{yd}(s) = \frac{P(s)}{1 + P(s)C(s)} = \frac{1}{s + C(s)}.
$$

Evaluating at $s = j\omega_0$:

$$
G_{yd}(j\omega_0) = \frac{1}{j\omega_0 + \left( k_p + \frac{k_s}{2\zeta\omega_0} \right)},
$$

with magnitude

$$
|G_{yd}(j\omega_0)| = \frac{1}{\sqrt{\left( k_p + \frac{k_s}{2\zeta\omega_0} \right)^2 + \omega_0^2}}.
$$

For small $\zeta$, this scales as $\approx \frac{2\zeta\omega_0}{k_s} \to 0$, demonstrating that decreasing $\zeta$ sharply attenuates the disturbance transmission to the output.

---

**3. Numerical Comparison: Resonant Controller vs PI Controller.**

Using the prescribed parameters:

$$
k_p = 1, \quad k_s = 1, \quad \omega_0 = 1, \quad \zeta = 0.05, \quad r = 0, \quad d(t) = \sin t \quad (\omega = 1).
$$

**A. Resonant Controller ($C_{\mathrm{res}}(s)$):**
- **Controller gain at $\omega = 1$:**
  $$
  |C_{\mathrm{res}}(j\cdot 1)| = 1 + \frac{1}{2(0.05)(1)} = 1 + 10 = 11 \quad (20.83\text{ dB}).
  $$
- **Loop transfer function:** $L_{\mathrm{res}}(s) = P(s) C(s) = \frac{s^2 + 1.1s + 1}{s(s^2 + 0.1s + 1)}$.
  At $\omega = 1$, $|L_{\mathrm{res}}(j)| = 11$, with phase $\arg L_{\mathrm{res}}(j) = -90^\circ$ (since $C(j)$ is purely real and $P(j) = -j$).
- **Disturbance transmission gain at $\omega = 1$:**
  $$
  |G_{yd,\mathrm{res}}(j)| = \frac{1}{\sqrt{11^2 + 1^2}} = \frac{1}{\sqrt{122}} \approx 0.090536 \quad (-20.86\text{ dB}).
  $$
- **Steady-state time-domain response:** For $d(t) = \sin t$, the output settles to a sinusoidal oscillation of amplitude:
  $$
  y_{\mathrm{res}, \mathrm{ss}}(t) \approx 0.090536 \sin(t - \phi_{\mathrm{res}}),
  $$
  where $G_{yd,\mathrm{res}}(j) = 1/(11 + j)$, so $\phi_{\mathrm{res}} = \arctan(1/11) \approx 5.19^\circ$ (the output lags the disturbance by $5.19^\circ$).

**B. Conventional PI Controller ($C_{\mathrm{PI}}(s) = 1 + 1/s$):**
- **Controller gain at $\omega = 1$:**
  $$
  C_{\mathrm{PI}}(j\cdot 1) = 1 + \frac{1}{j} = 1 - j \implies |C_{\mathrm{PI}}(j)| = \sqrt{1^2 + (-1)^2} = \sqrt{2} \approx 1.4142 \quad (3.01\text{ dB}).
  $$
- **Disturbance transmission transfer function:**
  $$
  G_{yd,\mathrm{PI}}(s) = \frac{1}{s + 1 + 1/s} = \frac{s}{s^2 + s + 1}.
  $$
- **Disturbance transmission gain at $\omega = 1$:**
  $$
  G_{yd,\mathrm{PI}}(j\cdot 1) = \frac{j}{(j)^2 + j + 1} = \frac{j}{-1 + j + 1} = \frac{j}{j} = 1.000000 \quad (0\text{ dB}).
  $$
- **Steady-state time-domain response:** The PI controller provides **zero attenuation** at $\omega = 1$ rad/s:
  $$
  y_{\mathrm{PI}, \mathrm{ss}}(t) = \sin t.
  $$

**C. Comparison of Disturbance Attenuation:**
- The ratio of output amplitudes is
  $$
  \frac{|y_{\mathrm{PI}}|_{\mathrm{ss}}}{|y_{\mathrm{res}}|_{\mathrm{ss}}} = \frac{1.0}{1/\sqrt{122}} = \sqrt{122} \approx 11.0454 \quad (20.86\text{ dB improvement}).
  $$
- While the PI controller integrates DC disturbances ($\omega = 0$), its gain rolls off to only $\sqrt{2}$ at $\omega = 1$, offering no attenuation of a unit sinusoid at 1 rad/s.
- In contrast, the resonant controller introduces a high-gain resonant peak at $\omega_0 = 1$ rad/s, suppressing the steady-state sinusoidal tracking error by about $90.9\%$ (attenuation factor $\sqrt{122} \approx 11.05$).

**D. Loop Bode response.** The loop magnitude $|L(j\omega)|$ of the resonant design has magnitude $11$ ($20.83$ dB) at $\omega = 1$ rad/s and a nearby local peak approximately $11.0139$ at $\omega = 0.99748$ rad/s on top of the $1/\omega$ integrator slope, with phase exactly $-90^\circ$ there; the PI loop $L_{\mathrm{PI}}(s) = (s + 1)/s^2$ has no such peak ($|L_{\mathrm{PI}}(j)| = \sqrt{2}$). Each loop has a single gain crossover:
- Resonant: $\omega_{gc} \approx 1.556$ rad/s, $\mathrm{PM} \approx 45.95^\circ$, $M_s \approx 1.28$.
- PI: $\omega_{gc} \approx 1.272$ rad/s, $\mathrm{PM} \approx 51.83^\circ$, $M_s \approx 1.155$.

The resonant controller therefore buys its $20.9$ dB disturbance attenuation at $1$ rad/s with a modest loss of robustness (about $6^\circ$ less phase margin and a higher sensitivity peak).

---

**4. Simulation to $t = 100$.**

Simulating both systems from zero initial conditions over $t \in [0, 100]$:
- After initial transient decay (by $t \ge 80$), the PI-controlled system exhibits persistent oscillations with amplitude $1.000000$.
- The resonant-controlled system rapidly converges to a steady-state sinusoidal oscillation of amplitude $0.090536$, in exact agreement with the analytical gain $1/\sqrt{122}$.

### 1.65.medium

**Answer:**
Let $P_1(s) = \frac{1}{s + 1}$ and $P_a(s) = \frac{1}{s + a}$ with $a \in \mathbb{R} \setminus \{0\}$. By definition, an uncertainty $\Delta(s)$ is admissible if it is proper real-rational with all poles strictly in the open left half-plane (OLHP) and finite $\mathcal{H}_\infty$ norm $\|\Delta\|_\infty < \infty$. A bounded continuous path connecting $a = 1$ to a target value $a$ is a continuous family $\Delta(\theta)$ for $\theta \in [0, 1]$ such that each $\Delta(\theta)$ is admissible and $\sup_{\theta \in [0, 1]} \|\Delta(\theta)\|_\infty < \infty$.

---

**1. Additive Uncertainty Description.** From the definition $P_a = P_1 + \Delta_A$, we solve for $\Delta_A$:

$$
\Delta_A(s) = P_a(s) - P_1(s) = \frac{1}{s + a} - \frac{1}{s + 1} = \frac{(s + 1) - (s + a)}{(s + a)(s + 1)} = \frac{1 - a}{(s + 1)(s + a)}.
$$

- **Poles:** The poles of $\Delta_A(s)$ are $s = -1$ and $s = -a$.
- **Case $a > 0$:** Both poles $s = -1$ and $s = -a$ lie strictly in the open left half-plane ($\operatorname{Re}(s) < 0$). $\Delta_A(s)$ has relative degree $2$, so it is strictly proper with no poles in $\operatorname{Re}(s) \ge 0$, and its $\mathcal{H}_\infty$ norm is finite:
  $$
  \|\Delta_A\|_\infty = \sup_{\omega \in \mathbb{R}} \frac{|1 - a|}{|j\omega + 1|\cdot |j\omega + a|} \le \frac{|1 - a|}{a} < \infty.
  $$
  The straight-line path $a(\theta) = 1 + \theta(a - 1)$ for $\theta \in [0, 1]$ stays entirely within $(0, \infty)$ (specifically, $a(\theta) \ge \min(1, a) > 0$). Along this path, $\Delta_A(\theta)$ is strictly proper, stable, and continuous in $\mathcal{H}_\infty$ norm, with uniform bound $\sup_\theta \|\Delta_A(\theta)\|_\infty < \infty$.
- **Case $a < 0$:** The pole $s = -a$ has $\operatorname{Re}(s) = -a > 0$, lying strictly in the open right half-plane. Hence, $\Delta_A(s)$ is open-loop unstable and violates admissibility. Furthermore, any continuous path in parameter space attempting to connect $a = 1$ to $a < 0$ must cross $a = 0$, where the DC gain evaluates to
  $$
  |\Delta_A(0)| = \frac{|1 - a|}{|a|} \to \infty \quad \text{as } a \to 0,
  $$
  so the $\mathcal{H}_\infty$ norm diverges to infinity.
- **Conclusion:** Additive uncertainty permits a bounded continuous path from $a = 1$ to any $a > 0$, but **not** to $a < 0$.

---

**2. Multiplicative Uncertainty Description.** From the definition $P_a = P_1(1 + \Delta_M)$, we solve for $\Delta_M$:

$$
1 + \Delta_M(s) = \frac{P_a(s)}{P_1(s)} = \frac{s + 1}{s + a} \implies \Delta_M(s) = \frac{s + 1}{s + a} - 1 = \frac{1 - a}{s + a}.
$$

- **Poles:** $\Delta_M(s)$ has a single pole at $s = -a$.
- **Case $a > 0$:** The pole $s = -a$ lies strictly in the OLHP. $\Delta_M(s)$ is proper (degree $0$ over degree $1$), stable, and has finite $\mathcal{H}_\infty$ norm:
  $$
  \|\Delta_M\|_\infty = \sup_{\omega \in \mathbb{R}} \frac{|1 - a|}{\sqrt{\omega^2 + a^2}} = \frac{|1 - a|}{a} < \infty.
  $$
  The parameter path $a(\theta) = 1 + \theta(a - 1)$ for $\theta \in [0, 1]$ remains strictly positive, yielding an admissible, uniformly bounded, and continuous path in $\mathcal{H}_\infty$ norm.
- **Case $a < 0$:** The pole $s = -a > 0$ lies strictly in the open right half-plane, making $\Delta_M(s)$ unstable and inadmissible. Moreover, as $a \to 0$, $\|\Delta_M\|_\infty = \frac{|1 - a|}{|a|} \to \infty$, presenting an insurmountable barrier to any bounded continuous path.
- **Conclusion:** Multiplicative uncertainty permits a bounded continuous path from $a = 1$ to any $a > 0$, but **not** to $a < 0$.

---

**3. Feedback Uncertainty Description.** From the definition $P_a = \frac{P_1}{1 + \Delta_F P_1}$, we invert to solve for $\Delta_F$:

$$
1 + \Delta_F(s) P_1(s) = \frac{P_1(s)}{P_a(s)} = \frac{\frac{1}{s + 1}}{\frac{1}{s + a}} = \frac{s + a}{s + 1}.
$$

Subtracting $1$:

$$
\Delta_F(s) P_1(s) = \frac{s + a}{s + 1} - 1 = \frac{a - 1}{s + 1}.
$$

Dividing by $P_1(s) = \frac{1}{s + 1}$:

$$
\Delta_F(s) = \frac{\frac{a - 1}{s + 1}}{\frac{1}{s + 1}} = a - 1.
$$

Remarkably, $\Delta_F(s)$ is a **static real constant gain**:

$$
\Delta_F(s) = a - 1.
$$

- **Poles and Admissibility:** As a constant polynomial of degree $0$, $\Delta_F(s)$ has **no finite poles** anywhere in the complex plane. It is proper (degree $0$ over degree $0$), trivially stable, and its $\mathcal{H}_\infty$ norm is simply its absolute magnitude:
  $$
  \|\Delta_F\|_\infty = |a - 1| < \infty.
  $$
  This holds for **every real number $a$**, whether $a > 0$ or $a < 0$.
- **Path Construction for Either Sign:** For any target $a \in \mathbb{R} \setminus \{0\}$, define the continuous path
  $$
  \Delta_F(\theta) = \theta(a - 1), \qquad \theta \in [0, 1].
  $$
  At $\theta = 0$, $\Delta_F(0) = 0$ (nominal model $P_1$). At $\theta = 1$, $\Delta_F(1) = a - 1$ (target model $P_a$). Along this entire path, $\Delta_F(\theta)$ is a real constant, has no poles in the closed right half-plane, and is uniformly bounded:
  $$
  \sup_{\theta \in [0, 1]} \|\Delta_F(\theta)\|_\infty = |a - 1| < \infty.
  $$
- **Plant Stability Along the Feedback Path:**
  The intermediate plant along the feedback path is
  $$
  P_\theta(s) = \frac{P_1(s)}{1 + \Delta_F(\theta) P_1(s)} = \frac{1}{s + 1 + \theta(a - 1)}.
  $$
  The pole of $P_\theta(s)$ is located at $s = -[1 + \theta(a - 1)]$.
  When $a < 0$, $a - 1 < -1$. As $\theta$ increases from $0$ to $1$:
  - For $0 \le \theta < \frac{1}{1 - a}$, $1 + \theta(a - 1) > 0$, so the plant pole is in the OLHP (stable).
  - At $\theta^* = \frac{1}{1 - a} \in (0, 1)$, $1 + \theta^*(a - 1) = 0$, placing the plant pole at the origin $s = 0$.
  - For $\frac{1}{1 - a} < \theta \le 1$, $1 + \theta(a - 1) < 0$, so the plant pole moves into the open right half-plane at $s = |1 + \theta(a - 1)| > 0$ (open-loop unstable).
  At $\theta = 1$, the pole arrives at $s = -a > 0$, exactly matching the unstable target plant $P_a(s)$.

Throughout this transition, the uncertainty $\Delta_F(\theta) = \theta(a - 1)$ remains strictly stable, proper, and uniformly bounded in $\mathcal{H}_\infty$ norm. This proves that the feedback description permits connecting $a = 1$ to either sign ($a > 0$ or $a < 0$), with the plant models along the path permitted to become open-loop unstable.

### 1.66.medium

**Answer:**
**Phase margin bound.** For a well-posed unity negative-feedback loop that is internally stable with $M_s = \|S\|_\infty = 2$ where $S = 1/(1+L)$:

At any gain crossover frequency $\omega_{gc}$ where $|L(j\omega_{gc})| = 1$, write $L(j\omega_{gc}) = e^{j\varphi}$. Then

$$
|S(j\omega_{gc})| = \frac{1}{|1 + e^{j\varphi}|} = \frac{1}{2|\sin(\mathrm{PM}/2)|}
$$

where the phase margin is $\mathrm{PM} = \pi + \varphi$, using the identity $|1 + e^{j(\mathrm{PM} - \pi)}| = 2|\sin(\mathrm{PM}/2)|$. Since $|S(j\omega)| \le M_s = 2$ for all $\omega$, we have $|S(j\omega_{gc})| \le 2$, so

$$
\frac{1}{2\sin(\mathrm{PM}/2)} \le 2 \implies \sin(\mathrm{PM}/2) \ge \frac{1}{4} \implies \mathrm{PM} \ge 2\arcsin\!\left(\frac{1}{4}\right) \approx 28.96°.
$$

This holds for every positive gain-crossover phase margin.

**Gain stability interval.** The condition $\|S\|_\infty = 2$ means $|1 + L(j\omega)| \ge 1/M_s = 1/2$ for all $\omega$; equivalently, the Nyquist plot of $L$ does not enter the open disk $B(-1, 1/2)$ of radius $1/2$ centered at $-1$.

Replacing $L$ by $kL$ makes the new critical point $-1/k$ (since $1 + kL = 0 \iff L = -1/k$). If $-1/k$ lies strictly inside $B(-1, 1/2)$, then no point of the Nyquist curve equals $-1/k$, and $1 + kL(j\omega) \neq 0$ for all $\omega$. The condition $|-1/k + 1| < 1/2$, i.e., $|k-1|/|k| < 1/2$, holds exactly for

$$
\frac{2}{3} < k < 2.
$$

**Derivation:** For $k > 1$: $(k-1)/k < 1/2 \Rightarrow k < 2$. For $0 < k < 1$: $(1-k)/k < 1/2 \Rightarrow k > 2/3$. Thus $-1/k \in B(-1, 1/2)$ for $2/3 < k < 2$, and since the Nyquist curve stays outside the open disk (by $|1+L| \ge 1/2$; it may touch the boundary circle), the Nyquist curve of $L$ never passes through $-1/k$, i.e. $1 + kL \neq 0$ on the Nyquist contour.

By continuity of the Nyquist encirclement count, the winding number $N$ of $1 + kL$ along the Nyquist contour is a continuous integer-valued function of $k$ on the connected interval $(2/3, 2)$, hence constant there. At $k = 1$ the nominal loop is stable ($Z = 0$), so $N = Z - P = -P$, where $P$ is the number of open-loop RHP poles of $L$ (independent of $k$). It therefore stays $-P$ on $(2/3, 2)$, and the number of closed-loop RHP poles is $Z = N + P = 0$ throughout $2/3 < k < 2$. Scaling by a constant $k \neq 0$ does not change any pole/zero cancellations between $P$ and $C$, so internal stability (not only stability of $S$) is preserved. Hence $kL$ preserves internal stability.

**Why endpoints are excluded.** At $k = 2/3$, $-1/k = -3/2$ lies on the boundary of $B(-1, 1/2)$: $|-3/2 + 1| = 1/2$. At $k = 2$, $-1/k = -1/2$ is also on the boundary: $|-1/2 + 1| = 1/2$. Since $M_s = \sup_\omega |S(j\omega)| = 2$ and the supremum may be achieved (or approached), there may exist frequencies where $|1 + L(j\omega)| = 1/2$, meaning $L(j\omega)$ lies exactly on the exclusion circle. If $L$ reaches $-3/2$ or $-1/2$, then $1 + kL = 0$ at that frequency, and the closed loop is marginally stable or unstable. The small-gain theorem requires the strict inequality $|k-1|/k < 1/2$ and cannot guarantee stability at the endpoints. Both endpoints can actually fail: the static loop $L = -1/2$ has $S = 2$, so $M_s = 2$, yet $1 + 2L = 0$; and $L = -3/2$ has $S = -2$, so $M_s = 2$, yet $1 + \tfrac{2}{3}L = 0$.

### 1.67.medium

**Answer:**
**1. Target Loop Characteristics.** The target fractional-order transfer function is Bode's ideal cutoff loop:

$$
L_{\mathrm{target}}(s) = s^{-3/2}.
$$

Evaluating along the imaginary axis $s = j\omega$ for $\omega > 0$ on the principal branch:

$$
L_{\mathrm{target}}(j\omega) = (j\omega)^{-3/2} = \omega^{-3/2} e^{-j \frac{3\pi}{4}}.
$$

- **Magnitude:** $|L_{\mathrm{target}}(j\omega)| = \omega^{-3/2}$ (a uniform $-30$ dB/decade log-magnitude slope).
- **Phase:** $\arg L_{\mathrm{target}}(j\omega) = -\frac{3\pi}{4} = -135^\circ$ across all frequencies $\omega > 0$.
- **Nominal Phase Margin:** $\mathrm{PM} = 180^\circ - 135^\circ = 45^\circ$, independent of the gain crossover frequency.

---

**2. Controller Synthesis via Integral Quadrature.** The nominal plant is $P(s) = \frac{1}{s(s + 1)}$. To achieve $L(s) = P(s) C(s) \approx s^{-3/2}$, the ideal controller requires

$$
C(s) = \frac{L_{\mathrm{target}}(s)}{P(s)} = s(s + 1) s^{-3/2} = (s + 1) s^{-1/2}.
$$

We approximate the fractional operator $s^{-1/2}$ using the integral representation given in the problem:

$$
s^{-1/2} = \frac{2}{\pi} \int_0^\infty \frac{dt}{s + t^2}, \qquad \operatorname{Re} s > 0.
$$

Under the substitution $t = e^x$, $dt = e^x dx$, this integral transforms to

$$
s^{-1/2} = \frac{2}{\pi} \int_{-\infty}^\infty \frac{e^x}{s + e^{2x}}\, dx.
$$

We discretize this integral via an $N = 10$-point equally weighted (rectangle, i.e. truncated trapezoidal) rule over $x \in [-5, 5]$, with nodes including both endpoints and step size $\Delta x = \frac{10}{9} \approx 1.1111$, sampling at nodes $x_k = -5 + (k - 1)\Delta x$ for $k = 1, \ldots, 10$:

$$
s^{-1/2} \approx H(s) = \sum_{k=1}^{10} \frac{w_k}{s + p_k},
$$

where the poles $p_k = e^{2x_k} > 0$ and weights $w_k = \frac{2}{\pi} e^{x_k} \Delta x > 0$ are strictly positive real numbers:

| $k$ | Pole $p_k$ | Residue Weight $w_k$ |
|---|---|---|
| 1 | $4.539993 \times 10^{-5}$ | $0.004766$ |
| 2 | $4.189421 \times 10^{-4}$ | $0.014478$ |
| 3 | $3.865920 \times 10^{-3}$ | $0.043981$ |
| 4 | $3.567399 \times 10^{-2}$ | $0.133602$ |
| 5 | $3.291930 \times 10^{-1}$ | $0.405848$ |
| 6 | $3.037732 \times 10^{0}$ | $1.232856$ |
| 7 | $2.803162 \times 10^{1}$ | $3.745086$ |
| 8 | $2.586706 \times 10^{2}$ | $11.376566$ |
| 9 | $2.386965 \times 10^{3}$ | $34.558955$ |
| 10 | $2.202647 \times 10^{4}$ | $104.980835$ |

The controller is formed by cascading this filter with $(s + 1)$:

$$
C(s) = (s + 1) H(s) = (s + 1) \sum_{k=1}^{10} \frac{w_k}{s + p_k} = \frac{N_c(s)}{D_c(s)}.
$$

- Because $H(s)$ has degree $9$ over $10$, the factor $(s + 1)$ makes $C(s)$ a **proper rational transfer function** with degree $10$ in both numerator and denominator (relative degree $0$).
- All $10$ poles of $C(s)$ are located at $s = -p_k < 0$, strictly in the open left half-plane (stable real poles).

The resulting loop transfer function is

$$
L(s) = P(s) C(s) = \frac{1}{s(s + 1)} \cdot (s + 1) H(s) = \frac{H(s)}{s}.
$$

---

**3. Numerical Error Verification over $0.01 \le \omega \le 100$ rad/s.** Evaluating $L(j\omega) = \frac{H(j\omega)}{j\omega}$ across a dense log-spaced mesh of 2000 frequencies in $[0.01, 100]$ rad/s:

- **Magnitude Error:**
  $$
  \max_{0.01 \le \omega \le 100} \left| \frac{|L(j\omega)|}{\omega^{-3/2}} - 1 \right| = 3.88\% < 5.0\%.
  $$
- **Phase Error:**
  $$
  \max_{0.01 \le \omega \le 100} \left| \arg L(j\omega) - (-135^\circ) \right| = 2.03^\circ < 5.0^\circ.
  $$

Both the magnitude error and phase error strictly satisfy the prescribed $5\%$ and $5^\circ$ bounds across the entire four-decade specified frequency band.

---

**4. Behavior Under Plant Gain Variations $k P(s)$ with $0.1 \le k \le 10$.** When the plant is perturbed by an unknown gain factor $k \in [0.1, 10]$, the perturbed open-loop transfer function is

$$
L_k(s) = k P(s) C(s) = k L(s) \approx k s^{-3/2}.
$$

- **Frequency Response:**
  - **Magnitude:** $|L_k(j\omega)| = k |L(j\omega)| \approx k \omega^{-3/2}$. On a Bode plot, the magnitude curve shifts vertically by exactly $20 \log_{10} k$ dB ($-20$ dB for $k = 0.1$, $+20$ dB for $k = 10$).
  - **Phase:** $\arg L_k(j\omega) = \arg k + \arg L(j\omega) = 0 + \arg L(j\omega) \approx -135^\circ$. The phase curve is **completely invariant** to the plant gain $k$.
- **Gain Crossover Frequency:** The gain crossover frequency $\omega_{gc}$ occurs where $|L_k(j\omega_{gc})| = 1 \implies k \omega_{gc}^{-3/2} \approx 1$:
  $$
  \omega_{gc}(k) \approx k^{2/3}.
  $$
  Across the two-decade range of $k \in [0.1, 10]$, $\omega_{gc}$ shifts smoothly from about $0.216$ rad/s to $4.654$ rad/s (theory $k^{2/3}$: $0.215$ to $4.642$), remaining well within the synthesized flat-phase band $[0.01, 100]$ rad/s:

  | Plant Gain $k$ | Crossover $\omega_{gc}$ (rad/s) | Theoretical $k^{2/3}$ | Phase Margin |
  |---|---|---|---|
  | $0.1$ | $0.2161$ | $0.215$ | $46.42^\circ$ |
  | $0.2$ | $0.3465$ | $0.342$ | $44.91^\circ$ |
  | $0.5$ | $0.6261$ | $0.630$ | $43.73^\circ$ |
  | $1.0$ (nominal) | $0.9822$ | $1.000$ | $44.93^\circ$ |
  | $2.0$ | $1.5768$ | $1.587$ | $46.26^\circ$ |
  | $5.0$ | $2.9628$ | $2.924$ | $44.99^\circ$ |
  | $10.0$ | $4.6545$ | $4.642$ | $43.57^\circ$ |

- **Closed-loop stability for every $k > 0$:** each term $w_k/(j\omega + p_k)$ has phase in $(-90^\circ, 0^\circ)$, so $\arg H(j\omega) \in (-90^\circ, 0^\circ)$ and $\arg L(j\omega) \in (-180^\circ, -90^\circ)$ for all $\omega > 0$. The Nyquist curve of $L$ never reaches the negative real axis, and $L$ has no open-loop RHP poles, so $1 + kL$ has no RHP zeros for any $k > 0$. The cancelled factor $s + 1$ is a stable plant pole, so the loop is internally stable for all $0.1 \le k \le 10$ (indeed for all $k > 0$).
- **Iso-Damping Property:**
  Because the phase remains locked within $135^\circ \pm 2.03^\circ$ over the entire band of crossover frequencies, the phase margin satisfies
  $$
  \mathrm{PM}(k) \approx 45^\circ \pm 1.5^\circ
  $$
  on the sampled gain sweep. A separate 101-gain logarithmic sweep over this interval gives step overshoots approximately $29.15\%$ to $30.86\%$ and complementary-sensitivity peaks approximately $1.37785$ to $1.44745$. These are numerical observations of approximate invariance, not a consequence guaranteed by phase margin alone or a proof for every intermediate gain. The order-11 rational closed loop has no unique second-order damping ratio.

### 1.68.medium

**Answer:**
**1. Plant and Diophantine Problem Formulation.** The given minimal plant is

$$
P(s) = \frac{N(s)}{D(s)} = \frac{(s + 3)(s + 200)}{(s + 1)(s^2 + 10s + 40)(s + 40)},
$$

with plant polynomials

$$
N(s) = s^2 + 203 s + 600,
$$

$$
D(s) = s^4 + 51 s^3 + 490 s^2 + 2040 s + 1600.
$$

We seek a proper real-rational controller $C(s) = N_c(s)/D_c(s)$ with $D_c(s)$ monic of degree $3$ and $N_c(s)$ of degree at most $3$:

$$
D_c(s) = s^3 + d_2 s^2 + d_1 s + d_0, \qquad N_c(s) = n_3 s^3 + n_2 s^2 + n_1 s + n_0.
$$

The closed-loop characteristic equation is the Diophantine (Aryabhatta) equation:

$$
D(s) D_c(s) + N(s) N_c(s) = F_{\omega_n}(s),
$$

where the monic degree-$7$ target polynomial is

$$
F_{\omega_n}(s) = (s^2 + 1.4\omega_n s + \omega_n^2)(s + 10\omega_n)(s + 12\omega_n)(s + 14\omega_n)(s + 16\omega_n)(s + 18\omega_n).
$$

Because $\deg(D) = 4$, $\deg(D_c) = 3$, and $\deg(N N_c) \le 5 < 7$, equating coefficients of $s^6, s^5, s^4, s^3, s^2, s^1, s^0$ produces a $7 \times 7$ linear Sylvester system. Since $N(s)$ and $D(s)$ share no common factors, the solution is unique.

---

**2. Controller for $\omega_n = 1$ rad/s.** For $\omega_n = 1$:

$$
F_1(s) = (s^2 + 1.4 s + 1)(s + 10)(s + 12)(s + 14)(s + 16)(s + 18).
$$

Solving the Diophantine equation yields the exact rational controller:

$$
D_c(s) = s^3 + \frac{102}{5} s^2 + \frac{50371586179}{88694698} s + \frac{219454464603}{221736745},
$$

$$
N_c(s) = -\frac{26307313881}{443473490} s^3 - \frac{124506817754}{221736745} s^2 - \frac{627461088406}{221736745} s - \frac{81280678888}{44347349},
$$

or in decimal approximation:

$$
D_c(s) \approx s^3 + 20.400000 s^2 + 567.921052 s + 989.707252,
$$

$$
N_c(s) \approx -59.321052 s^3 - 561.507376 s^2 - 2829.756919 s - 1832.819339.
$$

- **Open-Loop Controller Stability:**
  The poles of $C_1(s)$ (roots of $D_c(s)$) are $s \approx -1.855$ and $s \approx -9.272 \pm 21.155 j$. All have negative real parts, so $C_1(s)$ is **open-loop stable**.

---

**3. Controller for $\omega_n = 10$ rad/s.** For $\omega_n = 10$:

$$
F_{10}(s) = (s^2 + 14 s + 100)(s + 100)(s + 120)(s + 140)(s + 160)(s + 180).
$$

Solving the Diophantine equation yields the exact rational controller:

$$
D_c(s) = s^3 + 663 s^2 - \frac{918642633505901}{88694698} s - \frac{92686100692070100}{44347349},
$$

$$
N_c(s) = \frac{933684988202607}{88694698} s^3 + \frac{22631155149758375}{44347349} s^2 + \frac{175139350368920740}{44347349} s + \frac{604779957514853600}{44347349},
$$

or in decimal approximation:

$$
D_c(s) \approx s^3 + 663.000000 s^2 - 1.035736 \times 10^7 s - 2.090003 \times 10^9,
$$

$$
N_c(s) \approx 1.052695 \times 10^7 s^3 + 5.103159 \times 10^8 s^2 + 3.949263 \times 10^9 s + 1.363734 \times 10^{10}.
$$

- **Open-Loop Controller Stability:**
  The poles of $C_{10}(s)$ are located at $s \approx -3472.42$, $s \approx -200.00$, and $s \approx +3009.42$.
  Because $s \approx +3009.42 > 0$ is in the open right half-plane, $C_{10}(s)$ is **open-loop unstable** (as permitted by the problem statement).

---

**4. Verification of Characteristic Polynomials and Internal Stability.**

1. **Exact Polynomial Matching:**
   For both $\omega_n = 1$ and $\omega_n = 10$, direct symbolic expansion confirms:
   $$
   D(s) D_c(s) + N(s) N_c(s) - F_{\omega_n}(s) \equiv 0.
   $$
2. **Internal Stability:**
   The roots of $F_{\omega_n}(s)$ consist of:
   - The complex conjugate pair $-\zeta\omega_n \pm j\omega_n\sqrt{1-\zeta^2} = -0.7\omega_n \pm j 0.7141\omega_n$, which has strictly negative real part $-0.7\omega_n < 0$.
   - Five real roots at $-10\omega_n, -12\omega_n, -14\omega_n, -16\omega_n, -18\omega_n$, which are all strictly negative.
   Because $N(s)$ and $D(s)$ share no roots (plant is minimal), all Gang of Four transfer functions ($S = D D_c/F$, $P S = N D_c/F$, $C S = N_c D/F$, $T = N N_c/F$) share the strictly Hurwitz denominator $F_{\omega_n}(s)$ with no unstable pole-zero cancellations. Hence, **both closed-loop systems are internally stable**.

---

**5. Unit Reference Step Responses and Influence of Plant Zero at $s = -3$.**

Under unity feedback, the closed-loop transfer function from reference $r$ to output $y$ is

$$
T(s) = \frac{P(s) C(s)}{1 + P(s) C(s)} = \frac{N(s) N_c(s)}{F_{\omega_n}(s)}.
$$

Critically, the open-loop plant zeros are roots of $N(s) = (s + 3)(s + 200)$, which appear directly as closed-loop zeros of $T(s)$. In particular, **$s = -3$ remains a closed-loop zero for these controllers**.

The unit-step final values are not normalized to one:

$$
T_1(0)=-2.2728414424, \qquad T_{10}(0)=1.6911386196.
$$

Thus the assigned pole locations alone do not create a standard unit-gain second-order reference response.

**Comparison of Dominant Step Responses:**

1. **For $\omega_n = 1$ rad/s:**
   - The target "dominant" pole pair is located at $s = -0.7 \pm 0.714j$, with magnitude $|s| = 1$ rad/s and real part $-0.7$.
   - The five far poles are at $s = -10, -12, -14, -16, -18$, which decay much faster ($10$ to $18$ times further to the left).
   - The plant zero at $s = -3$ changes the residues and response shape, but it is still farther left than the dominant pair's real part $-0.7$.
   - Consequently, the dominant complex pole pair dictates the slow decay time scale and oscillation frequency. The zero at $s = -3$ has only a secondary effect on the long-time shape.

2. **For $\omega_n = 10$ rad/s:**
   - The intended "dominant" pole pair is placed at $s = -7 \pm 7.14j$, with real part $-7$ and magnitude $\omega_n = 10$ rad/s.
   - The fixed plant zero at $s=-3$ is closer to the imaginary axis than the real part of the intended dominant pair, but it is not a pole and does not create an $e^{-3t}$ decay term.
   - The slowest decay exponents remain the assigned poles $-7\pm 7.14j$ unless their residues vanish. The zero changes those residues and the early transient rather than replacing the decay rates.
   - Simulation confirms that instead of the well-behaved 4.6% overshoot of a normalized standard $\zeta = 0.7$ second-order response, the unnormalized step response exhibits an enormous early peak, approximately $109.534$ near $0.01176$ s.

**Conclusion on Pole Dominance:**
Polynomial pole placement assigns closed-loop poles, but the reference response also depends on zeros, residues, and DC gain. In the $\omega_n=10$ design, the assigned poles are internally stable, yet the fixed zero and large controller coefficients produce a huge early transient and a final value different from one. The plant zero affects amplitudes and response shape; it should not be described as a slow transient mode.

### 1.1.hard

**Answer:**
For every stable strictly proper real-rational $G$,

$$
\|G\|_1=\int_0^\infty |g(t)|\,dt<\infty,
\qquad \boxed{\|G\|_\infty\leq\|G\|_1}.
$$

The constant 1 is sharp, for example for $G(s)=1/(s+a)$ with $a>0$.
Indeed, partial fractions express $g$ as a finite sum of
$c_{j\ell}t^{\ell-1}e^{p_jt}/(\ell-1)!$, where $a_j=-\Re p_j>0$.
Thus $\int_0^\infty|g(t)|dt\leq\sum_{j,\ell}|c_{j\ell}|/a_j^\ell<\infty$.
Strict properness excludes a Dirac term. Finally,
$|G(i\omega)|=|\int_0^\infty g(t)e^{-i\omega t}dt|\leq\|G\|_1$;
taking the frequency supremum proves the inequality.

### 1.2.hard

**Answer:**
The supremum is $\boxed{2}$, attained as an output norm by the causal
input $u(t)=1$ for $t\geq0$ (also by its negative). Its response is

$$
y(t)=2-\frac74 e^{-t/4},\qquad \|y\|_\infty=2.
$$

The response approaches 2; attaining the norm does not require a finite-time peak.
For any input with $\|u\|_\infty=1$, the feedthrough gain is $1/4$ and
the remaining impulse response is $(7/16)e^{-t/4}$ for $t\geq0$.
Consequently $|y(t)|\leq 1/4+(7/4)(1-e^{-t/4})\leq2$ almost everywhere.
This gives the matching upper bound for every admissible input.

### 1.3.hard

**Answer:**
The two suprema are equal. If $M=\sup_{\|v\|_X=1}\|Av\|_Y$,
then $\|Au\|_Y\leq M$ for every $\|u\|_X\leq1$, while the unit sphere
is contained in the unit ball. This proves both inequalities without assuming
either supremum is attained.
To justify the bound, for nonzero $u$ in the ball take
$v=u/\|u\|_X$: then $\|Au\|_Y=\|u\|_X\|Av\|_Y\leq M$.
For $u=0$ it follows from linearity. Nonzero $X$ makes the sphere nonempty,
and boundedness makes $M$ finite.

### 1.4.hard

**Answer:**
A counterexample is $G(s)=H(s)=1/(s+1/2)$. Their impulse responses
give $\|G\|_2=\|H\|_2=1$, whereas

$$
\boxed{\|GH\|_2=\sqrt2>1=\|G\|_2\|H\|_2}.
$$

Thus the impulse-response 2-norm is not submultiplicative.

### 1.5.hard

**Answer:**
The smallest gain is $\boxed{k=9}$. Internal stability requires
$k>-1$, the reference condition requires $k\geq9$, and the disturbance
condition requires $k\geq4$. At $k=9$, $|e(\infty)|=0.1$ and the
induced disturbance gain is $1/\sqrt{200}<0.1$.

### 1.6.hard

**Answer:**
The statement is true. With minimal polynomial representations
$P=N_p/D_p$ and $C=N_c/D_c$, internal stability makes
$\Delta=D_pD_c+N_pN_c$ nonzero at $s=i\omega$. Therefore

$$
H_d(i\omega)=\left.\frac{N_pD_c}{\Delta}\right|_{s=i\omega}=0
\iff N_p(i\omega)=0\ \text{or}\ D_c(i\omega)=0.
$$

These alternatives mean a plant zero or a controller pole, respectively.
The stable sinusoidal response tends to zero exactly when $H_d(i\omega)=0$.
More explicitly, $y(t)=\operatorname{Im}(H_d(i\omega)e^{i\omega t})+o(1)$;
a nonzero-amplitude sinusoid with $\omega>0$ cannot converge to zero.
At this point the zero multiplicity of $H_d$ is the sum of those of $N_p$
and $D_c$, since $\Delta$ does not vanish. All polynomials are reduced
within each transfer function; unstable internal cancellations are excluded.
For an identically zero plant, $y=0$ trivially and the zero condition is
understood as a vanishing value, without a finite isolated multiplicity.

### 1.7.hard

**Answer:**
False. Take $P_\alpha(s)=1/(s-(2\alpha-1))$, $0\leq\alpha\leq1$,
and the fixed controller $C(s)=2$ in unity negative feedback. The closed-loop
pole is $2\alpha-3\in[-3,-1]$, so the loop is internally stable throughout.
The plant has zero RHP poles for $\alpha\leq1/2$ and one for $\alpha>1/2$.

### 1.8.hard

**Answer:**
No single proper real-rational controller can internally stabilize
both signs. If $C=N/D$ is coprime, the two characteristic polynomials are
$q_+(s)=sD(s)+N(s)$ and $q_-(s)=sD(s)-N(s)$. They have the same leading
coefficient but opposite constant terms, which is incompatible with both
being strictly Hurwitz.

### 1.9.hard

**Answer:**
**Headline.** (a) The loop is internally stable exactly for $a<10$. (b) With nominal plant $1/s$, small gain guarantees $-10<a<10$. (c) With nominal plant $1/(s+100)$, small gain guarantees $-210<a<10$. Both robust ranges get the upper limit $a<10$ exactly. Their lower limits are conservative, because the true range has no lower limit.

**(a) Exact range.** Write $P_a(s)=\dfrac{1}{s-a}$ and $C=10$. Since $P_a$ is strictly proper, $1+P_a(\infty)C(\infty)=1\neq 0$, so the loop is well posed. The four closed-loop transfer functions are

$$
S_a=\frac{s-a}{s-a+10},\qquad P_aS_a=\frac{1}{s-a+10},\qquad CS_a=\frac{10(s-a)}{s-a+10},\qquad T_a=\frac{10}{s-a+10}.
$$

None of them has a cancellation of the factor $s-a+10$. So all four lie in $RH_\infty$ if and only if the single pole $s=a-10$ lies in the open left half-plane. Hence the loop is internally stable if and only if

$$
a<10 .
$$

**Uncertainty model.** Fix a nominal value $a_0$ with $a_0<10$. Let $P(s)=\dfrac{1}{s-a_0}$ and $\delta=a-a_0$, a real constant. Then

$$
\frac{P}{1-\delta P}=\frac{1/(s-a_0)}{1-\delta/(s-a_0)}=\frac{1}{s-a_0-\delta}=\frac{1}{s-a}=P_a .
$$

So the parameter change is a feedback uncertainty around the nominal plant. This has the form $P_\Delta=P/(1+\Delta W_2P)$ with constant weight $W_2=\alpha>0$ and constant perturbation $\Delta=-\delta/\alpha$. The perturbation $\Delta$ is stable and proper, and $\|\Delta\|_\infty\le 1$ if and only if $|a-a_0|\le\alpha$.

A multiplicative model $P_a=P(1+\Delta W)$ does not fit here. It would need $\Delta W=P_a/P-1=\dfrac{a-a_0}{s-a}$, which is unstable whenever $a>0$. So the multiplicative theorem, which needs a stable $\Delta$, does not cover the range of interest.

**Robust stability test (small gain).** Let $S=1/(1+PC)$, $P$ and $C=10$ be the nominal loop, which is internally stable. Then $PS\in RH_\infty$. Clearing the factor $1-\delta P$ gives

$$
1+P_aC=\frac{1-\delta P+PC}{1-\delta P}=\frac{(1+PC)(1-\delta PS)}{1-\delta P}.
$$

Write $S-\delta PS=S(1-\delta P)$. The perturbed closed-loop maps are then

$$
S_a=\frac{S-\delta PS}{1-\delta PS},\qquad P_aS_a=\frac{PS}{1-\delta PS},\qquad CS_a=\frac{C(S-\delta PS)}{1-\delta PS},\qquad T_a=1-S_a .
$$

The numerators $S-\delta PS$, $PS$ and $C(S-\delta PS)$ all belong to $RH_\infty$ ($C$ is a constant). Suppose $|\delta|\,\|PS\|_\infty<1$. By the maximum modulus principle, $|\delta P(s)S(s)|<1$ on the closed right half-plane including $s=\infty$. So $1-\delta PS$ has no zeros there, and $(1-\delta PS)^{-1}\in RH_\infty$. Hence all four perturbed maps are in $RH_\infty$, and the perturbed loop is internally stable.

Equivalently, apply the robust stability test $\|W_2PS\|_\infty<1$ with $W_2=\alpha$: stability is guaranteed for all $|a-a_0|\le\alpha$ whenever $\alpha<1/\|PS\|_\infty$. Taking the union over such $\alpha$ gives the guaranteed set

$$
|a-a_0|<\frac{1}{\|PS\|_\infty}.
$$

For this plant,

$$
PS=\frac{1}{s-a_0+10},\qquad \|PS\|_\infty=\frac{1}{10-a_0}\quad(\text{peak at }\omega=0),
$$

so the guaranteed range is $2a_0-10<a<10$.

**(b) Nominal $P=1/s$ ($a_0=0$).** Here $PS=1/(s+10)$ and $\|PS\|_\infty=1/10$. The robust-stability range is

$$
-10<a<10 .
$$

Compared with (a), the upper limit $a<10$ is exact. The lower limit is conservative: every $a\le-10$ also gives a stable loop, since the pole $a-10$ is even further left. The test loses this because small gain uses only $|\delta|$ and treats $\delta$ as an arbitrary (complex) gain of that size. The real sign information is lost. Indeed $1-\delta PS=(s+10-\delta)/(s+10)$ is invertible in $RH_\infty$ for every real $\delta<10$.

**(c) Nominal $P=1/(s+100)$ ($a_0=-100$).** Here $PS=1/(s+110)$ and $\|PS\|_\infty=1/110$. The robust-stability range is

$$
|a+100|<110\iff -210<a<10 .
$$

The upper limit is again exact, and the lower limit is again conservative, since the exact range $a<10$ has no lower limit. The guaranteed interval is much larger than in (b), length $220$ versus $20$. Its size depends on the choice of nominal model: it is the interval of radius $10-a_0$ centred at $a_0$. Moving the nominal model further from the stability boundary at $a=10$ enlarges the certified set, but never beyond the true set $a<10$.

### 1.10.hard

**Answer:**
A sufficient condition is
$$
\|TW\|_\infty+\|TV\|_\infty+\|TWV\|_\infty<1.
$$
Let $A=1+W\Delta_1$, $B=1+V\Delta_2$ and $E=AB-1=W\Delta_1+V\Delta_2+WV\Delta_1\Delta_2$. Then
$$
1+P_\Delta C_\Delta=(1+PC)D,\qquad D=1+TE.
$$
All factors of $TE$ are stable proper, and the uncertainty bounds give $\|TE\|_\infty\le\|TW\|_\infty+\|TV\|_\infty+\|TWV\|_\infty<1$. By the maximum modulus principle $|D(s)|\ge 1-\|TE\|_\infty>0$ on the closed right half-plane including $s=\infty$, so (small gain) $D^{-1}\in RH_\infty$. The perturbed internal maps are
$$
S_\Delta=SD^{-1},\quad P_\Delta S_\Delta=PS\,A D^{-1},\quad C_\Delta S_\Delta=CS\,B D^{-1},\quad T_\Delta=T AB D^{-1}.
$$
Each is a product of stable proper factors. The assumed well-posedness and stable uncertainty blocks therefore give internal stability for every admissible pair. The still more conservative bound $\|T\|_\infty(\|W\|_\infty+\|V\|_\infty+\|W\|_\infty\|V\|_\infty)<1$ also suffices.

### 1.11.hard

**Answer:**
The stable nominal transfer function seen by the uncertainty is
$$
H=W_2PS=(W_2P)S.
$$
Indeed set $A=1+\Delta W_2P$ and $D=1+\Delta H$. Then $A+PC=1+PC+\Delta W_2P=(1+PC)\bigl(1+\Delta W_2PS\bigr)=(1+PC)D$. (In the loop realization the map from the uncertainty output back to its input is $-W_2PS$; the sign does not affect $\|H\|_\infty$.) Since $W_2P$ is stable strictly proper and $S$ is stable proper, $H$ is stable strictly proper. If $\|H\|_\infty<1$, then $\|\Delta H\|_\infty<1$, and small gain gives $D^{-1}\in RH_\infty$. In particular,
$$
S_\Delta=ASD^{-1},\quad P_\Delta S_\Delta=PSD^{-1},\quad C S_\Delta=CASD^{-1},\quad T_\Delta=TD^{-1}.
$$
Here $A$ is stable proper and all nominal internal maps are stable proper. Thus all four perturbed internal maps are stable proper. Together with the assumed well-posedness this proves internal stability for every admissible $\Delta$. Stability of $A^{-1}$, or of the perturbed plant by itself, is not required.

### 1.12.hard

**Answer:**
One coprime factorization is $G=NM^{-1}$ with
$$
N=\frac{s^3}{(s+1)^3},\qquad M=\frac{s^2-s+1}{(s+1)^3}.
$$
Both factors are proper and have poles only at $-1$. Define
$$
X=\frac{s^3+6s^2-6s+34}{(s+1)^3},\qquad Y=\frac{21s^2+7s+1}{(s+1)^3}.
$$
These also belong to $\mathcal S$, and the polynomial identity
$$
s^3(s^3+6s^2-6s+34)+(s^2-s+1)(21s^2+7s+1)=(s+1)^6
$$
gives $XN+YM=1$, proving coprimeness. Although $G$ is improper, it is the quotient of two proper stable coprime factors; its improper behavior comes from the strictly proper denominator factor $M$.

### 1.13.hard

**Answer:**
The necessary and sufficient conditions on proper real-rational $Q$ are
$$
Q\in RH_\infty,\qquad Q(0)=0,\qquad Q'(0)=1.
$$
Indeed $C=sQ/(s-Q)$ and direct algebra gives
$$
CS=Q,\qquad T=\frac Qs,\qquad S=1-\frac Qs,\qquad PS=\frac{s-Q}{s^2}.
$$
Necessity follows because $CS$ must be stable, $T$ must have no pole at zero, and $PS$ must have its apparent double pole at zero removed. Since $Q$ is stable it is analytic at $0$: $Q(s)=q_0+q_1s+q_2s^2+\cdots$, so $s-Q=-q_0+(1-q_1)s-q_2s^2-\cdots$. Hence $T=Q/s$ has no pole at $0$ iff $q_0=0$, and $PS=(s-Q)/s^2$ has none iff also $q_1=1$; that is, exactly $Q(0)=0$ and $Q'(0)=1$. Conversely these conditions remove every possible origin pole in the displayed maps; their other poles are stable and all maps are proper. Also $C$ is proper since $Q$ is proper and $s-Q\sim s$ at infinity, while the strictly proper plant makes the loop well posed. Thus these conditions suffice under the stated four-transfer-function definition. For example, $Q=s/(s+1)^2$ satisfies them.

### 1.14.hard

**Answer:**
Since $NM^{-1}$ exists, $M\not\equiv 0$. Since $XN+YM=1$ for some $X,Y\in\mathcal S$, multiplication by $M^{-1}$ gives
$$
M^{-1}=X(NM^{-1})+Y\in\mathcal S.
$$
This uses closure of $\mathcal S$ under addition and multiplication.

Without coprimeness the claim is false. Take $N=M=(s-1)/(s+1)$. Both belong to $\mathcal S$, and $NM^{-1}=1\in\mathcal S$, but $M^{-1}=(s+1)/(s-1)$ has an unstable pole at $1$. They are not coprime: any $X,Y\in\mathcal S$ are analytic at $s=1$, so evaluating a putative identity $XN+YM=1$ there would give $0=1$.

### 1.15.hard

**Answer:**
All proper internally stabilizing controllers are
$$
C=\frac{Y+MQ}{X-NQ},\qquad Q\in RH_\infty,
$$
restricted to $X-NQ\not\equiv0$, proper $C$, and a well-posed feedback loop, equivalently $1+P(\infty)C(\infty)\ne0$. Write $U=Y+MQ$, $V=X-NQ$. Then $MV+NU=1$, and
$$
S=MV,\qquad PS=NV,\qquad CS=MU,\qquad T=NU.
$$
Equivalently the admissibility restriction is $V(\infty)\ne0$. Properness of $P=N/M$ and $MV+NU=1$ imply $M(\infty)\ne0$: otherwise properness forces $N(\infty)=0$, contradicting the identity. If $V(\infty)=0$, the identity forces $U(\infty)\ne0$, making $C$ improper; if $V(\infty)\ne0$, $C$ is proper and $1+P(\infty)C(\infty)=1/[M(\infty)V(\infty)]\ne0$.

These prove sufficiency. Conversely, for any proper internally stabilizing $C$, take $V=S/M$ and $U=CS/M$. They are stable proper because the Bezout identity gives $V=XS+YPS$ and $U=XCS+YT$. They satisfy $MV+NU=1$ and $C=U/V$. Setting $Q=XU-YV\in RH_\infty$ recovers $U=Y+MQ$, $V=X-NQ$, proving completeness.

For a unit step $E=S/s$, so internal stability and the final-value theorem give $e(\infty)=S(0)$. Thus the additional condition is
$$
M(0)\bigl[X(0)-N(0)Q(0)\bigr]=0.
$$
If $P$ has an origin zero, then $N(0)=0$, $M(0)\ne0$, and the Bezout identity forces $S(0)=M(0)X(0)=1$: tracking is impossible. If $P$ has an origin pole, then $M(0)=0$, $N(0)\ne0$, and every admissible stabilizing controller tracks a step. If neither occurs, impose $Q(0)=X(0)/N(0)$. This interpolation is feasible while retaining properness and well-posedness: modify the parameter of any admissible stabilizer by a stable strictly proper term with the required DC value, preserving its value at infinity.

### 1.16.hard

**Answer:**
A sufficient uncertainty bound is any
$$
0\le\gamma<\frac{1}{\|U\|_\infty+\|V\|_\infty}.
$$
The denominator is finite and positive because $U,V$ are stable proper and $MV+NU=1$ prevents both from vanishing. Put $N_\Delta=N+\Delta_N$, $M_\Delta=M+\Delta_M$. The perturbed Bezout denominator is
$$
D_\Delta=M_\Delta V+N_\Delta U=1+\Delta_M V+\Delta_N U.
$$
The perturbation $F=\Delta_M V+\Delta_N U$ is stable proper and satisfies $\|F\|_\infty\le\gamma(\|V\|_\infty+\|U\|_\infty)<1$. Small gain therefore gives $D_\Delta^{-1}\in RH_\infty$. The four perturbed internal maps are
$$
S_\Delta=\frac{M_\Delta V}{D_\Delta},\quad P_\Delta S_\Delta=\frac{N_\Delta V}{D_\Delta},\quad CS_\Delta=\frac{M_\Delta U}{D_\Delta},\quad T_\Delta=\frac{N_\Delta U}{D_\Delta}.
$$
All are stable proper. Under the stipulated well-posedness this proves robust internal stability. Strict inequality is essential for this guarantee; equality is not certified.

### 1.17.hard

**Answer:**
**1. Plant Analysis and Parity Interlacing Property.** The given plant is

$$
P(s) = \frac{(s - 1)(s^2 + s + 1)}{(s - 2)(s - 3)(s + 1)^2}.
$$

The open right half-plane (RHP) singularities of $P(s)$ on the non-negative real axis $[0, \infty)$ are:
- A non-minimum phase real zero at $s = 1$.
- Two unstable real poles at $s = 2$ and $s = 3$.
- (The other zeros are at $s = -\frac{1}{2} \pm j \frac{\sqrt{3}}{2}$ in the open left half-plane, and the remaining poles are at $s = -1$ with multiplicity 2).

By the Youla-Bongiorno-Lu theorem (1974), a plant is strongly stabilizable (stabilizable by a stable controller $C(s) \in \mathcal{RH}_\infty$) if and only if it satisfies the **Parity Interlacing Property (PIP)**: the number of real poles of $P(s)$ strictly to the right of each real zero of $P(s)$ in the closed RHP $[0, \infty]$ must be even.
Here, to the right of the real zero $z = 1$, the plant possesses exactly two poles: $p_1 = 2$ and $p_2 = 3$. Because $2$ is an even integer, $P(s)$ satisfies the Parity Interlacing Property, guaranteeing that a stable, proper stabilizing controller exists.

---

**2. Synthesis of the Stable Controller.** We design the controller via the sensitivity function $S(s) = \frac{1}{1 + P(s)C(s)}$. Because $C(s)$ must be stable ($C \in \mathcal{RH}_\infty$) and the closed loop internally stable, $S(s)$ must satisfy:
1. $S(s) \in \mathcal{RH}_\infty$ (stable and proper).
2. $S(2) = 0$ and $S(3) = 0$ to cancel the unstable plant poles at $s = 2, 3$.
3. $S(1) = 1$ so that $1 - S(1) = 0$, ensuring that $C(s) = \frac{1 - S(s)}{P(s)S(s)}$ does not inherit a pole from the plant zero at $s = 1$.
4. $S(s)$ must have **no other zeros** in the closed right half-plane $\operatorname{Re}(s) \ge 0$, so that $C(s)$ has no unstable poles.

We choose the minimal-order structure for $S(s)$:

$$
S(s) = \frac{(s - 2)(s - 3)}{\left(s + \frac{1}{3}\right)\left(s + \frac{1}{2}\right)}.
$$

Evaluating at the interpolation node $s = 1$:

$$
S(1) = \frac{(1 - 2)(1 - 3)}{\left(1 + \frac{1}{3}\right)\left(1 + \frac{1}{2}\right)} = \frac{(-1)(-2)}{\left(\frac{4}{3}\right)\left(\frac{3}{2}\right)} = \frac{2}{2} = 1.
$$

Thus $S(1) = 1$ is satisfied exactly.

We compute the tracking error operator $1 - S(s)$:

$$
1 - S(s) = 1 - \frac{s^2 - 5s + 6}{s^2 + \frac{5}{6}s + \frac{1}{6}} = \frac{\left(s^2 + \frac{5}{6}s + \frac{1}{6}\right) - (s^2 - 5s + 6)}{s^2 + \frac{5}{6}s + \frac{1}{6}} = \frac{\frac{35}{6}(s - 1)}{\left(s + \frac{1}{3}\right)\left(s + \frac{1}{2}\right)}.
$$

The plant-sensitivity product is

$$
P(s) S(s) = \left[ \frac{(s - 1)(s^2 + s + 1)}{(s - 2)(s - 3)(s + 1)^2} \right] \cdot \left[ \frac{(s - 2)(s - 3)}{\left(s + \frac{1}{3}\right)\left(s + \frac{1}{2}\right)} \right] = \frac{(s - 1)(s^2 + s + 1)}{(s + 1)^2 \left(s + \frac{1}{3}\right)\left(s + \frac{1}{2}\right)}.
$$

Dividing $1 - S(s)$ by $P(s)S(s)$, the common factors $(s - 1)$ and $\left(s + \frac{1}{3}\right)\left(s + \frac{1}{2}\right)$ cancel completely, yielding the proper rational controller:

$$
C(s) = \frac{1 - S(s)}{P(s) S(s)} = \frac{35 (s + 1)^2}{6 (s^2 + s + 1)}.
$$

---

**3. Controller Verification and Stability.**
1. **Properness:** The numerator polynomial $35(s + 1)^2$ has degree 2, and the denominator polynomial $6(s^2 + s + 1)$ has degree 2. Thus $C(s)$ is a proper rational transfer function with non-zero high-frequency gain $\lim_{s \to \infty} C(s) = \frac{35}{6}$.
2. **Open-Loop Controller Stability:** The poles of $C(s)$ are the roots of $s^2 + s + 1 = 0$:
   $$
   s = -\frac{1}{2} \pm j \frac{\sqrt{3}}{2}.
   $$
   Both poles have strictly negative real part $\operatorname{Re}(s) = -0.5 < 0$. Therefore, $C(s)$ is **open-loop stable** ($C \in \mathcal{RH}_\infty$).

---

**4. Closed-Loop Internal Stability.**
In unity negative feedback, the open-loop transfer function is

$$
L(s) = P(s) C(s) = \frac{(s - 1)(s^2 + s + 1)}{(s - 2)(s - 3)(s + 1)^2} \cdot \frac{35(s + 1)^2}{6(s^2 + s + 1)} = \frac{35(s - 1)}{6(s - 2)(s - 3)}.
$$

The pole-zero cancellations between $P(s)$ and $C(s)$ are:
- The double pole of $P$ at $s = -1$ cancelled by the double zero of $C$ at $s = -1$.
- The complex conjugate zeros of $P$ at $s = -\frac{1}{2} \pm j \frac{\sqrt{3}}{2}$ cancelled by the poles of $C$ at $s = -\frac{1}{2} \pm j \frac{\sqrt{3}}{2}$.
Because all cancelled poles and zeros lie strictly in the open left half-plane ($\operatorname{Re}(s) < 0$), no unstable unobservable or uncontrollable modes are introduced into the internal dynamics.

The uncancelled characteristic polynomial is

$$
6(s - 2)(s - 3) + 35(s - 1) = 6(s^2 - 5s + 6) + 35s - 35 = 6s^2 + 5s + 1 = (2s + 1)(3s + 1).
$$

Its roots are $s = -\frac{1}{2}$ and $s = -\frac{1}{3}$, both strictly in the open left half-plane.

All four Gang of Four closed-loop transfer functions are strictly stable and proper:
- **Sensitivity:** $S(s) = \frac{(s - 2)(s - 3)}{\left(s + \frac{1}{2}\right)\left(s + \frac{1}{3}\right)}$, poles at $-\frac{1}{2}, -\frac{1}{3}$.
- **Complementary Sensitivity:** $T(s) = \frac{\frac{35}{6}(s - 1)}{\left(s + \frac{1}{2}\right)\left(s + \frac{1}{3}\right)}$, poles at $-\frac{1}{2}, -\frac{1}{3}$.
- **Load Disturbance Sensitivity:** $PS(s) = \frac{(s - 1)(s^2 + s + 1)}{(s + 1)^2 \left(s + \frac{1}{2}\right)\left(s + \frac{1}{3}\right)}$, poles at $-1, -1, -\frac{1}{2}, -\frac{1}{3}$.
- **Control Sensitivity:** $CS(s) = \frac{\frac{35}{6}(s - 2)(s - 3)(s + 1)^2}{(s^2 + s + 1)\left(s + \frac{1}{2}\right)\left(s + \frac{1}{3}\right)}$, poles at $-\frac{1}{2} \pm j\frac{\sqrt{3}}{2}, -\frac{1}{2}, -\frac{1}{3}$.

Since every pole across all four transfer functions lies strictly in the open left half-plane, the closed-loop system is **internally stable**.

### 1.18.hard

**Answer:**
**1. Truth Value.** The statement is **False**.

**2. Concrete Counterexample.** Consider the plant

$$
P(s) = \frac{s - 2}{(s - 1)(s + 3)}
$$

and choose $\delta = 2 > 1$.

*Plant Properties:*
- $P(s)$ is real-rational.
- It is strictly proper ($\deg(\text{numerator}) = 1 < 2 = \deg(\text{denominator})$).
- It is minimal: its zeros are $\{2\}$ and its poles are $\{1, -3\}$, with no pole-zero cancellations ($\gcd(s-2, (s-1)(s+3)) = 1$).
- It admits internal stabilization by a proper controller because its open right half-plane (RHP) pole $p = 1$ and RHP zero $z = 2$ are distinct ($p \neq z$).

*Proof that $\|T\|_\infty \ge 3 > \delta$ for every internally stabilizing proper controller:*
Let $C(s)$ be any proper controller that internally stabilizes unity negative feedback with $P(s)$.
Internal stability requires that the closed-loop transfer functions, in particular the complementary sensitivity function $T(s) = \frac{P(s)C(s)}{1 + P(s)C(s)}$ and the sensitivity function $S(s) = \frac{1}{1 + P(s)C(s)}$, belong to $\mathcal{RH}_\infty$ (analytic and bounded in the closed right half-plane $\overline{\mathbb{C}}_+$).

Because internal stability prohibits cancellation of open RHP singularities between plant and controller:
1. $P(s)$ has an open RHP zero at $s = z = 2$, which $C(s)$ cannot cancel, implying

$$
T(2) = 0.
$$

2. $P(s)$ has an open RHP pole at $s = p = 1$, which $C(s)$ cannot cancel, implying

$$
S(1) = 0 \implies T(1) = 1 - S(1) = 1.
$$

Define the inner (all-pass) Blaschke factor for the RHP zero $z = 2$:

$$
m(s) = \frac{s - 2}{s + 2}.
$$

On the imaginary axis $s = j\omega$, $|m(j\omega)| = \left|\frac{j\omega - 2}{j\omega + 2}\right| = 1$.
Now consider the function

$$
g(s) = \frac{T(s)}{m(s)} = T(s) \frac{s + 2}{s - 2}.
$$

Since $T(s) \in \mathcal{RH}_\infty$ and $T(2) = 0$, the zero at $s = 2$ cancels the pole of $1/m(s)$ at $s = 2$. Thus $g(s)$ is analytic in the open right half-plane $\mathbb{C}_+$ and continuous and bounded on its closure $\overline{\mathbb{C}}_+$.

Along the imaginary boundary $s = j\omega$:

$$
|g(j\omega)| = \frac{|T(j\omega)|}{|m(j\omega)|} = |T(j\omega)|.
$$

Therefore, the $\mathcal{H}_\infty$ norm of $g$ equals that of $T$:

$$
\|g\|_\infty = \|T\|_\infty.
$$

By the Maximum Modulus Principle applied to $g(s)$ on the closed right half-plane $\overline{\mathbb{C}}_+$:

$$
\|T\|_\infty = \|g\|_\infty \ge |g(p)| = |g(1)|.
$$

Evaluating $g(1)$ with $T(1) = 1$:

$$
|g(1)| = \left| T(1) \frac{1 + 2}{1 - 2} \right| = \left| 1 \cdot \frac{3}{-1} \right| = 3 = \frac{p + z}{|p - z|}.
$$

Therefore, every proper internally stabilizing controller $C(s)$ must satisfy

$$
\|T\|_\infty \ge 3.
$$

Since $\delta = 2 < 3$, no internally stabilizing controller can achieve $\|T\|_\infty < 2$, refuting the universal claim.

### 1.19.hard

**Answer:**
**1. Derived Inequality.**
Using the algebraic identity $S + PCS = 1$, the quantities $\epsilon = \|W_1 S\|_\infty$, $\delta = \|CS\|_\infty$, $\|W_1\|_\infty$, and $\|W_1 P\|_\infty$ satisfy the fundamental inequality:

$$
\|W_1\|_\infty \le \epsilon + \|W_1 P\|_\infty \delta,
$$

or equivalently,

$$
\epsilon + \|W_1 P\|_\infty \delta \ge \|W_1\|_\infty.
$$

*Derivation:*
Starting from the given identity

$$
S + P(CS) = 1,
$$

multiply both sides by the weighting transfer function $W_1$:

$$
W_1 S + (W_1 P)(CS) = W_1.
$$

Rearranging and taking the $\mathcal{H}_\infty$ norm of both sides:

$$
\|W_1\|_\infty = \|W_1 S + (W_1 P)(CS)\|_\infty.
$$

By the triangle inequality for the $\mathcal{H}_\infty$ norm:

$$
\|W_1 S + (W_1 P)(CS)\|_\infty \le \|W_1 S\|_\infty + \|(W_1 P)(CS)\|_\infty.
$$

By the submultiplicative property of the $\mathcal{H}_\infty$ norm (since $W_1 P \in \mathcal{RH}_\infty$ and internal stability ensures $CS \in \mathcal{RH}_\infty$):

$$
\|(W_1 P)(CS)\|_\infty \le \|W_1 P\|_\infty \|CS\|_\infty.
$$

Substituting the definitions $\epsilon = \|W_1 S\|_\infty$ and $\delta = \|CS\|_\infty$ into the inequality yields:

$$
\|W_1\|_\infty \le \epsilon + \|W_1 P\|_\infty \delta.
$$

**2. Proof that $\epsilon$ and $\delta$ Cannot Both Tend to Zero.**
We are given that $P$ and $W_1$ are fixed, stable proper transfer functions with finite $\mathcal{H}_\infty$ norms, with $W_1 \neq 0$.

1. Since $W_1$ is nonzero and in $\mathcal{RH}_\infty$, its norm is strictly positive:

$$
\|W_1\|_\infty > 0.
$$

2. Since both $W_1$ and $P$ are stable proper transfer functions with finite $\mathcal{H}_\infty$ norms, their product $W_1 P$ has a finite, fixed $\mathcal{H}_\infty$ norm:

$$
M \coloneqq \|W_1 P\|_\infty \le \|W_1\|_\infty \|P\|_\infty < \infty.
$$

3. Suppose, for contradiction, that there exists a sequence of proper internally stabilizing controllers $\{C_k\}_{k=1}^\infty$ such that both $\epsilon_k \to 0$ and $\delta_k \to 0$ as $k \to \infty$. Then:

$$
\lim_{k \to \infty} \left( \epsilon_k + M \delta_k \right) = 0 + M \cdot 0 = 0.
$$

4. However, from the inequality derived above, every controller in the sequence must satisfy:

$$
\epsilon_k + M \delta_k \ge \|W_1\|_\infty.
$$

5. Taking the limit as $k \to \infty$ on both sides preserves the weak inequality:

$$
0 = \lim_{k \to \infty} \left( \epsilon_k + M \delta_k \right) \ge \|W_1\|_\infty > 0.
$$

This produces the direct contradiction $0 \ge \|W_1\|_\infty > 0$.
Therefore, $\epsilon$ and $\delta$ cannot both tend to zero while $P$ and $W_1$ remain fixed.

### 1.20.hard

**Answer:**
**1. Lower Bound for $|C(i\omega)|$.**
Fix frequency $\omega$ where $0 < |P(i\omega)| < \infty$. With sensitivity $S(i\omega) = \frac{1}{1 + P(i\omega)C(i\omega)}$ and $\epsilon = |S(i\omega)|$ satisfying $0 < \epsilon < 1$, the controller magnitude $|C(i\omega)|$ satisfies the sharp lower bound:

$$
|C(i\omega)| \ge \frac{1 - \epsilon}{\epsilon |P(i\omega)|}.
$$

*Derivation:*
At the fixed frequency $\omega$, write $S = S(i\omega)$, $P = P(i\omega)$, and $C = C(i\omega)$. Since $\epsilon = |S| > 0$, $S \neq 0$, and the definition of sensitivity gives

$$
1 + PC = \frac{1}{S}.
$$

Subtracting $1$ yields

$$
PC = \frac{1}{S} - 1 = \frac{1 - S}{S}.
$$

Taking the complex magnitude of both sides:

$$
|PC| = |P| |C| = \frac{|1 - S|}{|S|} = \frac{|1 - S|}{\epsilon}.
$$

By the reverse triangle inequality for complex numbers:

$$
|1 - S| \ge |1| - |S| = 1 - \epsilon.
$$

Since $\epsilon < 1$, the numerator $1 - \epsilon > 0$ is strictly positive. Therefore,

$$
|P(i\omega)| |C(i\omega)| \ge \frac{1 - \epsilon}{\epsilon}.
$$

Dividing both sides by the strictly positive plant magnitude $|P(i\omega)| > 0$ establishes the lower bound:

$$
|C(i\omega)| \ge \frac{1 - \epsilon}{\epsilon |P(i\omega)|} = \frac{1}{|P(i\omega)|} \left( \frac{1}{\epsilon} - 1 \right).
$$

*(Sharpness: Equality holds whenever $S(i\omega) = \epsilon$ is a positive real number, so the bound cannot be improved without additional phase assumptions.)*

**2. Divergence as $\epsilon \to 0$.**
With the plant $P$ and frequency $\omega$ held fixed, $|P(i\omega)|$ is a fixed positive constant ($0 < |P(i\omega)| < \infty$).
Taking the limit as $\epsilon \to 0^+$:

$$
\lim_{\epsilon \to 0^+} \frac{1 - \epsilon}{\epsilon |P(i\omega)|} = \frac{1}{|P(i\omega)|} \lim_{\epsilon \to 0^+} \left( \frac{1}{\epsilon} - 1 \right) = \frac{1}{|P(i\omega)|} \cdot (+\infty) = +\infty.
$$

Hence, the lower bound on $|C(i\omega)|$ diverges to $+\infty$ as $\epsilon \to 0$. In feedback control, achieving arbitrarily small sensitivity $|S(i\omega)| \to 0$ at any frequency where the plant gain is finite requires an unbounded controller gain $|C(i\omega)| \to \infty$.

### 1.21.hard

**Answer:**
**1. Optimal Value.**
The optimal value of the model-matching problem is

$$
\gamma^* = \min_{Q \in \mathcal{RH}_\infty} \|T_1 - T_2 Q\|_\infty = 1.
$$

**2. Admissible Minimizer.**
An admissible minimizer in $\mathcal{RH}_\infty$ is

$$
Q(s) = 0.
$$

Since $Q(s) = 0$ is a proper real-rational transfer function with no unstable poles, $Q \in \mathcal{RH}_\infty$. For this choice, the error transfer function is $E(s) = T_1(s) - T_2(s) \cdot 0 = T_1(s)$, which satisfies

$$
\|E\|_\infty = \|T_1\|_\infty = \sup_{\omega \in \mathbb{R}} \frac{\omega}{\sqrt{\omega^2 + 100}} = 1.
$$

**3. Justification of the Lower Bound Using High-Frequency Behavior.**
For any candidate $Q \in \mathcal{RH}_\infty$:
1. Properness of $Q(s)$ implies that its high-frequency gain is finite:

$$
\lim_{\omega \to \infty} Q(j\omega) = Q(\infty) \in \mathbb{R}.
$$

2. The transfer function $T_2(s) = \frac{s - 1}{s^2 + s + 1}$ is strictly proper ($\deg(\text{numerator}) = 1 < 2 = \deg(\text{denominator})$). Therefore, its frequency response vanishes at infinity:

$$
\lim_{\omega \to \infty} T_2(j\omega) = \lim_{\omega \to \infty} \frac{j\omega - 1}{(j\omega)^2 + j\omega + 1} = 0.
$$

Consequently, the correction term vanishes at infinite frequency for every proper $Q$:

$$
\lim_{\omega \to \infty} \left[ T_2(j\omega) Q(j\omega) \right] = 0 \cdot Q(\infty) = 0.
$$

3. Meanwhile, the target transfer function $T_1(s) = \frac{s}{s + 10}$ has relative degree zero, so its high-frequency response approaches $1$:

$$
\lim_{\omega \to \infty} T_1(j\omega) = \lim_{\omega \to \infty} \frac{j\omega}{j\omega + 10} = 1.
$$

4. The error response $E(j\omega) = T_1(j\omega) - T_2(j\omega) Q(j\omega)$ therefore satisfies:

$$
\lim_{\omega \to \infty} |E(j\omega)| = \lim_{\omega \to \infty} |T_1(j\omega) - T_2(j\omega) Q(j\omega)| = |1 - 0| = 1.
$$

5. By definition of the $\mathcal{H}_\infty$ norm as the supremum over all frequencies:

$$
\|T_1 - T_2 Q\|_\infty = \sup_{\omega \in \mathbb{R}} |E(j\omega)| \ge \lim_{\omega \to \infty} |E(j\omega)| = 1.
$$

Hence, no proper transfer function $Q(s)$ can achieve an $\mathcal{H}_\infty$ norm strictly less than $1$. Since $Q(s) = 0$ achieves $\|T_1 - T_2 \cdot 0\|_\infty = 1$, the lower bound is tight and the optimal value is exactly $1$.

### 1.22.hard

**Answer:**
**1. Smallest $\gamma$.**
The smallest $\gamma$ for which an interpolating function $G \in \mathcal{S}_c$ exists is

$$
\gamma_{\min} = 12 + 2\sqrt{41} = \sqrt{308 + 48\sqrt{41}} \approx 24.806248.
$$

*Derivation via Nevanlinna-Pick Criterion:*
For interpolation nodes $s_1 = 1$, $s_2 = 2$ and target values $w_1 = 2$, $w_2 = 10$, the $2 \times 2$ Pick matrix $\Pi(\gamma)$ has entries

$$
\Pi_{11}(\gamma) = \frac{\gamma^2 - w_1^2}{s_1 + s_1} = \frac{\gamma^2 - 4}{2},
$$

$$
\Pi_{22}(\gamma) = \frac{\gamma^2 - w_2^2}{s_2 + s_2} = \frac{\gamma^2 - 100}{4},
$$

$$
\Pi_{12}(\gamma) = \Pi_{21}(\gamma) = \frac{\gamma^2 - w_1 w_2}{s_1 + s_2} = \frac{\gamma^2 - 20}{3}.
$$

The Pick matrix is positive semidefinite ($\Pi(\gamma) \succeq 0$) if and only if its diagonal entries are non-negative and its determinant is non-negative:
1. $\Pi_{22}(\gamma) \ge 0 \implies \gamma \ge 10$.
2. $\det \Pi(\gamma) = \Pi_{11}\Pi_{22} - \Pi_{12}^2 \ge 0$.

Setting $x = \gamma^2$:

$$
\det \Pi = \frac{(x - 4)(x - 100)}{8} - \frac{(x - 20)^2}{9} = \frac{x^2 - 616x + 400}{72}.
$$

The quadratic equation $x^2 - 616x + 400 = 0$ has roots

$$
x = 308 \pm \sqrt{308^2 - 400} = 308 \pm \sqrt{94464} = 308 \pm 48\sqrt{41}.
$$

The smaller root $x_1 \approx 0.65004 < 100$ violates $\Pi_{22} \ge 0$. The larger root is

$$
x_2 = 308 + 48\sqrt{41} > 100.
$$

The minimum value $\gamma_{\min} = \sqrt{x_2}$ denests algebraically:

$$
(12 + 2\sqrt{41})^2 = 144 + 48\sqrt{41} + 164 = 308 + 48\sqrt{41}.
$$

Therefore, $\gamma_{\min} = 12 + 2\sqrt{41}$.

**2. Extremal Rational Interpolant.**
Because $\det \Pi(\gamma_{\min}) = 0$, the Pick matrix has rank 1, yielding a unique degree-1 all-pass interpolant in $\mathcal{S}_c$:

$$
G(s) = (12 + 2\sqrt{41}) \frac{s - \alpha}{s + \alpha}, \quad \text{with } \alpha = \frac{\sqrt{41} - 3}{4} \approx 0.850781.
$$

In polynomial ratio form:

$$
G(s) = (12 + 2\sqrt{41}) \frac{4s - (\sqrt{41} - 3)}{4s + (\sqrt{41} - 3)}.
$$

*Properties of $G(s)$:*
- It is a proper real-rational function.
- Its pole lies at $s = -\alpha = -\frac{\sqrt{41}-3}{4} \approx -0.850781 < 0$, strictly in the open left half-plane. Thus $G(s)$ is analytic in the closed right half-plane $\overline{\mathbb{C}}_+$ ($G \in \mathcal{S}_c$).
- On the imaginary axis $s = j\omega$, $\left|\frac{j\omega - \alpha}{j\omega + \alpha}\right| = 1$, so $|G(j\omega)| = \gamma_{\min}$ for all $\omega \in \mathbb{R}$, yielding $\|G\|_\infty = \gamma_{\min}$.
- Interpolation conditions are satisfied exactly:

$$
G(1) = (12 + 2\sqrt{41}) \frac{1 - \alpha}{1 + \alpha} = 2,
$$

$$
G(2) = (12 + 2\sqrt{41}) \frac{2 - \alpha}{2 + \alpha} = 10.
$$

### 1.23.hard

**Answer:**
**1. Parameter Choice and Controller Design.**
We choose $a = 1.0 \ge 1$, giving the sensitivity weight

$$
W_1(s) = \frac{1}{100s + 1}.
$$

For the plant $P(s) = \frac{(s - 1)(s - 2)}{(s + 1)^3} = \frac{s^2 - 3s + 2}{s^3 + 3s^2 + 3s + 1}$, we design the proper, non-zero proportional controller

$$
C(s) = 0.5.
$$

**2. Internal Stability and Weighted-Sensitivity Bound.**
The closed-loop characteristic polynomial is

$$
D_{\text{cl}}(s) = (s + 1)^3 + 0.5(s - 1)(s - 2) = s^3 + 3.5s^2 + 1.5s + 2.
$$

Its roots are

$$
s_1 \approx -3.2272, \qquad s_{2,3} \approx -0.1364 \pm 0.7753j.
$$

Since all roots lie strictly in the open left half-plane ($\operatorname{Re}(s) < 0$) and no open right half-plane pole-zero cancellations occur between plant and controller, all four Gang of Four transfer functions ($S, T, PS, CS$) are proper and strictly stable, ensuring internal stability.

The weighted sensitivity transfer function is

$$
W_1(s)S(s) = \frac{(s + 1)^3}{(100s + 1)(s^3 + 3.5s^2 + 1.5s + 2)}.
$$

At DC ($\omega = 0$), $|W_1(0)S(0)| = 1 \cdot \frac{1}{2} = 0.5$. Because $W_1(s)$ rolls off rapidly beyond its corner frequency $\omega = 0.01\text{ rad/s}$ while $S(s)$ remains bounded ($|S| \le 2.89$), $|W_1(j\omega)S(j\omega)| < 0.5$ for every $\omega > 0$, so the supremum is attained at DC and the $\mathcal{H}_\infty$ norm is

$$
\|W_1 S\|_\infty = 0.5 < 1.
$$

Hence the specification $\|W_1 S\|_\infty < 1$ is strictly met.

**3. Quantitative Bode Magnitude Characteristics.**
The frequency responses of $S$, $W_1$, and $CS$ exhibit the following characteristics:

- **Sensitivity $S(j\omega) = \frac{(j\omega + 1)^3}{(j\omega)^3 + 3.5(j\omega)^2 + 1.5(j\omega) + 2}$:**
  - DC magnitude: $|S(0)| = 1/2 = 0.5$ ($-6.02\text{ dB}$).
  - Low frequency: rises monotonically from $-6.02\text{ dB}$ at $\omega \ll 0.1\text{ rad/s}$.
  - Peak: attains a resonant peak $|S(j\omega)|_{\max} \approx 2.89$ ($+9.2\text{ dB}$) near $\omega \approx 0.79\text{ rad/s}$ (caused by the lightly damped closed-loop poles $-0.136 \pm 0.775j$).
  - High frequency: approaches $|S(j\infty)| = 1.0$ ($0\text{ dB}$) with zero slope.

- **Weight $W_1(j\omega) = \frac{1}{100j\omega + 1}$:**
  - DC magnitude: $|W_1(0)| = 1.0$ ($0\text{ dB}$).
  - Corner frequency: $\omega_c = 0.01\text{ rad/s}$ ($-3\text{ dB}$).
  - High frequency: rolls off at a steady $-20\text{ dB/decade}$, reaching $-40\text{ dB}$ at $\omega = 1\text{ rad/s}$ and $-80\text{ dB}$ at $\omega = 100\text{ rad/s}$.

- **Control Sensitivity $CS(j\omega) = 0.5 S(j\omega)$:**
  - Proportional to $S(j\omega)$ by a constant factor of $0.5$ (shifted down by $-6.02\text{ dB}$ across all frequencies).
  - DC magnitude: $|CS(0)| = 0.25$ ($-12.04\text{ dB}$).
  - Peak: reaches $|CS(j\omega)|_{\max} \approx 1.445$ ($+3.2\text{ dB}$) near $\omega \approx 0.79\text{ rad/s}$.
  - High frequency: approaches $|CS(j\infty)| = 0.5$ ($-6.02\text{ dB}$) with zero slope.

### 1.24.hard

**Answer:**
**1. Concrete Parameter Choice and Controller Design.**
For the plant $P(s) = \frac{s - 1}{(s - 2)(s + 1)} = \frac{s - 1}{s^2 - s - 2}$, which has an unstable pole at $s = 2$ and a non-minimum phase zero at $s = 1$, we choose the positive weighting parameter

$$
a = 0.2 > 0,
$$

giving the sensitivity weight

$$
W_1(s) = \frac{0.2}{100s + 1}.
$$

We design the proper first-order rational controller

$$
C(s) = \frac{43s + 39}{s - 33}.
$$

The controller has an unstable open-loop pole at $s = 33 > 0$, as permitted by the problem statement.

**2. Internal Stability and Weighted-Sensitivity Bound.**
The closed-loop characteristic polynomial is

$$
D_{\text{cl}}(s) = (s^2 - s - 2)(s - 33) + (s - 1)(43s + 39) = (s + 3)^3 = s^3 + 9s^2 + 27s + 27.
$$

All three closed-loop roots lie at $s = -3 < 0$, strictly in the open left half-plane. Furthermore, the four Gang of Four transfer functions:

$$
S(s) = \frac{(s^2 - s - 2)(s - 33)}{(s + 3)^3}, \qquad T(s) = \frac{(s - 1)(43s + 39)}{(s + 3)^3},
$$

$$
PS(s) = \frac{(s - 1)(s - 33)}{(s + 3)^3}, \qquad CS(s) = \frac{(43s + 39)(s^2 - s - 2)}{(s + 3)^3},
$$

are all proper and share the Hurwitz denominator $(s + 3)^3$. No unstable cancellations occur between $P(s)$ and $C(s)$, so the feedback loop is internally stable.

The weighted sensitivity transfer function is

$$
W_1(s)S(s) = \frac{0.2(s^2 - s - 2)(s - 33)}{(100s + 1)(s + 3)^3}.
$$

At DC ($\omega = 0$), $|W_1(0)S(0)| = 0.2 \cdot \frac{(-2)(-33)}{27} = 0.2 \cdot \frac{22}{9} \approx 0.48889$.
For every $\omega > 0$, $|W_1(j\omega)S(j\omega)|$ stays strictly below this DC value (the $-20$ dB/decade roll-off of $W_1$ beyond $0.01$ rad/s dominates the rise of $|S|$ to its peak $\approx 4.98$), so the supremum is attained at DC:

$$
\|W_1 S\|_\infty = \frac{22}{45} \approx 0.48889 < 1.
$$

Hence the weighted sensitivity bound $\|W_1 S\|_\infty < 1$ is satisfied.

**3. Quantitative Bode Magnitude Characteristics.**
The Bode magnitude responses of $S$, $W_1$, and $CS$ exhibit the following properties:

- **Sensitivity $S(j\omega) = \frac{(-\omega^2 - j\omega - 2)(j\omega - 33)}{(j\omega + 3)^3}$:**
  - DC magnitude: $|S(0)| = \frac{66}{27} = \frac{22}{9} \approx 2.444$ ($+7.76\text{ dB}$).
  - Low-to-mid frequency: rises from $2.444$ at $\omega = 0$, passing through $|S(j 1)| \approx 3.30$ ($+10.4\text{ dB}$) and $|S(j 3)| \approx 4.95$ ($+13.9\text{ dB}$), to a peak $|S(j\omega)|_{\max} \approx 4.98$ ($+13.9\text{ dB}$) near $\omega \approx 3.35\text{ rad/s}$.
  - High frequency: beyond the peak it falls and approaches $|S(j\infty)| = 1.0$ ($0\text{ dB}$) with zero slope.

- **Weight $W_1(j\omega) = \frac{0.2}{100j\omega + 1}$:**
  - DC magnitude: $|W_1(0)| = 0.2$ ($-13.98\text{ dB}$).
  - Corner frequency: $\omega_c = 0.01\text{ rad/s}$ ($-3\text{ dB}$ below DC, at $-16.98\text{ dB}$).
  - High frequency: rolls off at a constant $-20\text{ dB/decade}$, reaching $-34\text{ dB}$ at $\omega = 0.1\text{ rad/s}$, $-54\text{ dB}$ at $\omega = 1\text{ rad/s}$, and $-94\text{ dB}$ at $\omega = 100\text{ rad/s}$.

- **Control Sensitivity $CS(j\omega) = \frac{(43j\omega + 39)(-\omega^2 - j\omega - 2)}{(j\omega + 3)^3}$:**
  - DC magnitude: $|CS(0)| = \frac{39 \times 2}{27} = \frac{78}{27} = \frac{26}{9} \approx 2.889$ ($+9.21\text{ dB}$).
  - Mid frequency: increases smoothly through the loop crossover region.
  - High frequency: approaches the finite high-frequency limit $|CS(j\infty)| = 43$ ($+32.67\text{ dB}$) with zero slope, reflecting the proper controller with direct feedthrough gain $43$.

### 1.25.hard

**Answer:**
**1. Supremum of $a$.**
The supremum of $a$ for which nominal internal stability and the robust stability condition $\|W_2 T\|_\infty < 1$ can be achieved is

$$
a^* = \sup a = 1.01 = \frac{101}{100}.
$$

*Derivation via Maximum Modulus Principle:*
The plant $P(s) = \frac{1}{s - 1}$ has an unstable pole at $s = 1$. Internal stability requires that the controller $C(s)$ does not cancel this pole, which imposes the interpolation constraint

$$
S(1) = 0 \implies T(1) = 1 - S(1) = 1.
$$

Consider the transfer function $f(s) = W_2(s) T(s) = \frac{as}{0.01s + 1} T(s) = \frac{100as}{s + 100} T(s)$.
Because $W_2(s)$ has its only pole at $s = -100 \in \mathbb{C}_-$ and nominal internal stability guarantees $T(s) \in \mathcal{RH}_\infty$, $f(s)$ is analytic in the open right half-plane $\mathbb{C}_+$ and bounded and continuous on its closure $\overline{\mathbb{C}}_+$.

By the Maximum Modulus Principle applied to $f(s)$ on the closed right half-plane $\overline{\mathbb{C}}_+$:

$$
\|W_2 T\|_\infty = \sup_{\omega \in \mathbb{R}} |f(j\omega)| \ge |f(1)| = |W_2(1) T(1)|.
$$

Evaluating $W_2(1)$ with $T(1) = 1$:

$$
W_2(1) = \frac{a(1)}{0.01(1) + 1} = \frac{a}{1.01} = \frac{100a}{101}.
$$

Thus,

$$
\|W_2 T\|_\infty \ge \frac{100a}{101}.
$$

To satisfy $\|W_2 T\|_\infty < 1$, we must have

$$
\frac{100a}{101} \le \|W_2 T\|_\infty < 1 \implies a < \frac{101}{100} = 1.01.
$$

*Sufficiency (every $a < 1.01$ is achievable):*
Fix $0 < a < 1.01$ and choose $\varepsilon > 0$, $\tau > 0$ so small that $\frac{(1 + \varepsilon)(1 + \tau)}{1 + \varepsilon\tau} < \frac{1.01}{a}$. Set $\beta = \frac{a(1 + \varepsilon)(1 + \tau)}{1.01}$ and

$$
T(s) = \frac{\beta(0.01s + 1)}{a(s + \varepsilon)(\tau s + 1)}, \qquad C(s) = \frac{T(s)(s - 1)}{1 - T(s)} = \frac{\beta(0.01s + 1)}{a\tau s + \beta - a\varepsilon}.
$$

Then $T(1) = 1$, $C$ is proper and real-rational, and the closed-loop characteristic polynomial is

$$
(s - 1)(a\tau s + \beta - a\varepsilon) + \beta(0.01s + 1) = a(s + \varepsilon)(\tau s + 1),
$$

which is Hurwitz, so the loop is internally stable. Moreover

$$
W_2(s)T(s) = \frac{\beta s}{(s + \varepsilon)(\tau s + 1)}, \qquad \|W_2 T\|_\infty = \frac{\beta}{1 + \varepsilon\tau} = \frac{a(1 + \varepsilon)(1 + \tau)}{1.01(1 + \varepsilon\tau)} < 1,
$$

the peak being at $\omega = \sqrt{\varepsilon/\tau}$. For example, $a = 1.005$, $\varepsilon = \tau = 0.001$ gives $\|W_2 T\|_\infty \approx 0.99704 < 1$. Hence $a$ can be taken arbitrarily close to $1.01$.

Therefore, the supremum is $a^* = 1.01$.

**2. Distinction Between Supremum and Attained Maximum.**
The value $a^* = 1.01$ is a supremum and **not an attained maximum**.

*Proof:*
Suppose, for contradiction, that $a = 1.01$ is achieved by some proper internally stabilizing controller $C(s)$ such that $\|W_2 T\|_\infty \le 1$.
At $a = 1.01$, the interpolation value at $s = 1$ is

$$
|f(1)| = |W_2(1) T(1)| = \frac{100(1.01)}{101} \cdot 1 = 1.
$$

Since $\|f\|_\infty \le 1$ and $|f(1)| = 1$ at the interior point $s = 1 \in \mathbb{C}_+$, the Maximum Modulus Theorem dictates that $f(s)$ must be identically constant:

$$
f(s) \equiv e^{j\phi} \quad \text{for all } s \in \mathbb{C}_+.
$$

Since $f(1) = 1$, the constant must be $1$:

$$
W_2(s) T(s) \equiv 1 \implies T(s) = \frac{1}{W_2(s)} = \frac{0.01s + 1}{1.01s}.
$$

However, $T(s) = \frac{0.01s + 1}{1.01s}$ has a pole at the origin $s = 0$. Because $s = 0$ lies on the imaginary boundary $\operatorname{Re}(s) = 0$, $T(s) \notin \mathcal{RH}_\infty$, which violates internal stability. Furthermore, $|T(j\omega)| \to \infty$ as $\omega \to 0$, which is incompatible with internal stability. Finite plant DC gain alone would not exclude a closed-loop pole at the origin.
Consequently, no internally stabilizing controller can achieve $\|W_2 T\|_\infty \le 1$ at $a = 1.01$, proving that $1.01$ cannot be attained.

**3. Controller Design for a Smaller Positive $a$.**
Choose the smaller positive parameter

$$
a = 0.5 < 1.01,
$$

for which the weighting transfer function is $W_2(s) = \frac{0.5s}{0.01s + 1} = \frac{50s}{s + 100}$.
We design the proper proportional controller

$$
C(s) = 1.5.
$$

*Properties of the Design:*
- **Nominal Internal Stability:**
  The closed-loop characteristic polynomial is

$$
(s - 1) + 1.5 = s + 0.5.
$$

  The closed-loop pole is at $s = -0.5 < 0$. All four Gang of Four transfer functions ($S(s) = \frac{s - 1}{s + 0.5}$, $T(s) = \frac{1.5}{s + 0.5}$, $PS(s) = \frac{1}{s + 0.5}$, $CS(s) = \frac{1.5(s - 1)}{s + 0.5}$) are proper and share the stable denominator $s + 0.5$, ensuring internal stability.
- **Robust Stability Norm Bound:**
  The weighted complementary sensitivity is

$$
W_2(s)T(s) = \frac{50s}{s + 100} \cdot \frac{1.5}{s + 0.5} = \frac{75s}{(s + 100)(s + 0.5)}.
$$

  Its magnitude on the imaginary axis is

$$
|W_2(j\omega)T(j\omega)| = \frac{75\omega}{\sqrt{(\omega^2 + 100^2)(\omega^2 + 0.5^2)}}.
$$

  The peak occurs exactly at the geometric mean of the pole frequencies:

$$
\omega_0 = \sqrt{100 \times 0.5} = \sqrt{50} = 5\sqrt{2} \approx 7.0711\text{ rad/s}.
$$

  Evaluating the magnitude at $\omega_0$ yields the exact peak value:

$$
\|W_2 T\|_\infty = \frac{75}{100 + 0.5} = \frac{75}{100.5} = \frac{50}{67} \approx 0.746269 < 1.
$$

  Because $\|W_2 T\|_\infty \approx 0.7463 < 1$, robust stability is strictly satisfied.

### 1.26.hard

**Answer:**
**Proof of the Norm Implication.**
Let $u(\omega) \coloneqq |W_1(j\omega) S(j\omega)|$ and $v(\omega) \coloneqq |W_2(j\omega) T(j\omega)|$.
By definition of the complex modulus, $u(\omega) \ge 0$ and $v(\omega) \ge 0$ for all $\omega \in \mathbb{R}$.

1. We are given the hypothesis

$$
\|\, |W_1 S| + |W_2 T| \,\|_\infty = \sup_{\omega \in \mathbb{R}} \left( u(\omega) + v(\omega) \right) < 1.
$$

Let $M \coloneqq \sup_{\omega \in \mathbb{R}} \left( u(\omega) + v(\omega) \right)$. Then $0 \le M < 1$, and for every frequency $\omega \in \mathbb{R}$:

$$
0 \le u(\omega) + v(\omega) \le M < 1.
$$

2. For any non-negative real numbers $u \ge 0$ and $v \ge 0$, expand $(u + v)^2$:

$$
(u + v)^2 = u^2 + 2uv + v^2 = (u^2 + v^2) + 2uv.
$$

Since $u \ge 0$ and $v \ge 0$, the product $2uv \ge 0$ is non-negative. Subtracting $2uv$ from both sides yields the pointwise inequality:

$$
u^2 + v^2 = (u + v)^2 - 2uv \le (u + v)^2.
$$

3. Applying this pointwise inequality at each frequency $\omega \in \mathbb{R}$:

$$
u(\omega)^2 + v(\omega)^2 \le \left( u(\omega) + v(\omega) \right)^2.
$$

Because $u(\omega) + v(\omega) \le M$ for all $\omega$, and the squaring function $x \mapsto x^2$ is monotonically increasing on $[0, \infty)$:

$$
u(\omega)^2 + v(\omega)^2 \le \left( u(\omega) + v(\omega) \right)^2 \le M^2.
$$

4. Taking the supremum over all $\omega \in \mathbb{R}$:

$$
\|\, |W_1 S|^2 + |W_2 T|^2 \,\|_\infty = \sup_{\omega \in \mathbb{R}} \left( u(\omega)^2 + v(\omega)^2 \right) \le M^2.
$$

5. Since $0 \le M < 1$, its square strictly satisfies:

$$
M^2 \le M < 1.
$$

Therefore,

$$
\|\, |W_1 S|^2 + |W_2 T|^2 \,\|_\infty \le M^2 < 1,
$$

completing the proof.

### 1.27.hard

**Answer:**
**1. Unique Least-Squares Parameter Estimate.**
The scalar differential equation evaluated at the $N$ sample times $t_1, \dots, t_N$ yields the linear regression model

$$
b = H \alpha,
$$

where $b \in \mathbb{R}^N$ has entries $b_i = \dot{x}(t_i)$, $\alpha = \begin{bmatrix} \alpha_1 & \cdots & \alpha_M \end{bmatrix}^T \in \mathbb{R}^M$, and $H \in \mathbb{R}^{N \times M}$ has entries $H_{ij} = f_j(x(t_i))$.

We seek $\hat{\alpha} \in \mathbb{R}^M$ minimizing the sum of squared equation errors:

$$
J(\hat{\alpha}) = \|b - H \hat{\alpha}\|_2^2 = (b - H \hat{\alpha})^T (b - H \hat{\alpha}) = b^T b - 2 \hat{\alpha}^T H^T b + \hat{\alpha}^T H^T H \hat{\alpha}.
$$

Setting the gradient with respect to $\hat{\alpha}$ to zero:

$$
\nabla_{\hat{\alpha}} J(\hat{\alpha}) = -2 H^T b + 2 H^T H \hat{\alpha} = 0 \implies H^T H \hat{\alpha} = H^T b.
$$

Because $H$ is assumed to have full column rank ($\operatorname{rank}(H) = M$ with $N > M$), the Gram matrix $H^T H \in \mathbb{R}^{M \times M}$ is symmetric and strictly positive definite:

$$
v^T (H^T H) v = \|H v\|_2^2 > 0 \quad \text{for all } v \neq 0.
$$

Hence $H^T H$ is non-singular and invertible, yielding the unique least-squares estimate:

$$
\hat{\alpha} = (H^T H)^{-1} H^T b = H^\dagger b.
$$

**2. Exact Parameter Recovery from Noise-Free Data.**
Under exact (noise-free) measurements, the measurement vector satisfies $b = H \alpha$ exactly. Substituting $b = H \alpha$ into the least-squares estimator:

$$
\hat{\alpha} = (H^T H)^{-1} H^T b = (H^T H)^{-1} H^T (H \alpha) = (H^T H)^{-1} (H^T H) \alpha = I_M \alpha = \alpha.
$$

Therefore, the estimator recovers the true parameter vector $\alpha$ exactly.

**3. Why $N > M$ Does Not by Itself Imply Identifiability.**
Identifiability requires that the parameters $\alpha$ can be uniquely determined from the data, which mathematically requires $\operatorname{rank}(H) = M$ so that the nullspace $\ker(H) = \{0\}$.
The condition $N > M$ merely guarantees that the matrix $H$ has more rows than columns (an overdetermined linear system). However, having more rows than columns does not guarantee that the columns of $H$ are linearly independent:

- **Lack of Persistent Excitation:**
  The entries of $H$ depend entirely on the observed state trajectory: $H_{ij} = f_j(x(t_i))$. If the trajectory $x(t)$ does not sufficiently excite the basis functions, the columns of $H$ can be linearly dependent.
- **Equilibrium Trajectory Counterexample:**
  If the system remains at an equilibrium point $x(t) \equiv x^*$ for all $t_i$, then every row of $H$ is identical:

$$
H = \begin{bmatrix} f_1(x^*) & \cdots & f_M(x^*) \\ \vdots & \ddots & \vdots \\ f_1(x^*) & \cdots & f_M(x^*) \end{bmatrix}.
$$

  In this case, $\operatorname{rank}(H) \le 1$. If $M \ge 2$, $\operatorname{rank}(H) < M$ regardless of how many samples $N$ are collected ($N = 100$, $N = 1000$, etc.).
- **Consequences of Rank Deficiency:**
  When $\operatorname{rank}(H) < M$, $H^T H$ is singular ($\det(H^T H) = 0$), the normal equations have infinitely many solutions, and any perturbation $\Delta \alpha \in \ker(H)$ produces $H(\alpha + \Delta \alpha) = H\alpha = b$. Thus the individual parameters $\alpha_j$ cannot be distinguished from one another.

Therefore, $N \ge M$ is a necessary condition for a full-column-rank regression matrix ($\operatorname{rank}(H) \le \min(N, M)$), but neither it nor the stronger $N > M$ is sufficient; **sufficiently rich state excitation** ensuring $\operatorname{rank}(H) = M$ is strictly required for identifiability.

### 1.28.hard

**Answer:**
**1. Analysis of $V_1(x) = \frac{1}{2} x_1^2 + \frac{1}{2} x_2^2$.**
The function $V_1(x)$ is positive definite and radially unbounded. Its time derivative along system trajectories is

$$
\dot{V}_1(x) = x_1 \dot{x}_1 + x_2 \dot{x}_2 = x_1(-a x_1) + x_2(-b x_1 - c x_2) = -a x_1^2 - b x_1 x_2 - c x_2^2.
$$

We can write $-\dot{V}_1(x)$ as a symmetric quadratic form:

$$
-\dot{V}_1(x) = \begin{bmatrix} x_1 & x_2 \end{bmatrix} \begin{bmatrix} a & \frac{b}{2} \\ \frac{b}{2} & c \end{bmatrix} \begin{bmatrix} x_1 \\ x_2 \end{bmatrix} = \begin{bmatrix} x_1 & x_2 \end{bmatrix} Q_1 \begin{bmatrix} x_1 \\ x_2 \end{bmatrix}.
$$

For $V_1(x)$ to be a Lyapunov function, $\dot{V}_1(x)$ must be negative semidefinite, meaning $Q_1 \succeq 0$. The principal minors of $Q_1$ are $a > 0$ and

$$
\det(Q_1) = ac - \frac{b^2}{4}.
$$

- If $b^2 < 4ac$ (i.e., $b < 2\sqrt{ac}$): $\det(Q_1) > 0$, so $Q_1 \succ 0$ is strictly positive definite. Thus $\dot{V}_1(x) < 0$ for all $x \neq 0$, making $V_1(x)$ a strict Lyapunov function proving global asymptotic stability.
- If $b^2 = 4ac$ (i.e., $b = 2\sqrt{ac}$): $\det(Q_1) = 0$, so $Q_1 \succeq 0$ is positive semidefinite ($\dot{V}_1(x) \le 0$). The set where $\dot{V}_1 = 0$ is the line $x_2 = -\sqrt{a/c}\, x_1$; substituting into the dynamics shows that trajectories cannot remain on this line except at $x = 0$, so by LaSalle's Invariance Principle, $V_1(x)$ remains a valid Lyapunov function.
- If $b^2 > 4ac$ (i.e., $b > 2\sqrt{ac}$): $\det(Q_1) < 0$, which makes $Q_1$ indefinite. Along the line $x_2 = -\frac{b}{2c} x_1$, we have $\dot{V}_1(x) = \frac{b^2 - 4ac}{4c} x_1^2 > 0$ for all $x_1 \neq 0$. Thus $V_1(x)$ is **not** a Lyapunov function.

*Conclusion for $V_1$:* $V_1(x)$ is a Lyapunov function if and only if

$$
b^2 \le 4ac \quad (\text{or } b \le 2\sqrt{ac}).
$$

**2. Analysis of $V_2(x) = \frac{1}{2} x_1^2 + \frac{1}{2}\left(x_2 + \frac{b}{c - a} x_1\right)^2$.**
The function $V_2(x)$ incorporates the coordinate transformation $z_2 = x_2 + \frac{b}{c - a} x_1$.

- **Well-Definedness Condition:** The expression $\frac{b}{c - a}$ requires

$$
c \neq a.
$$

  If $c = a$, $V_2(x)$ is undefined due to division by zero.
- **Positive Definiteness:** For $c \neq a$, $V_2(x)$ is a sum of two squares of linearly independent linear forms:
  $V_2(x) = 0 \iff x_1 = 0 \text{ and } x_2 + \frac{b}{c - a} x_1 = 0 \iff x_1 = 0 \text{ and } x_2 = 0$.
  Thus $V_2(x) > 0$ for all $x \neq 0$, and $V_2(x)$ is radially unbounded.
- **Time Derivative:** Computing the derivative of the coordinate $z_2$:

$$
\dot{z}_2 = \dot{x}_2 + \frac{b}{c - a} \dot{x}_1 = (-b x_1 - c x_2) + \frac{b}{c - a} (-a x_1) = -c x_2 - b x_1 \left(1 + \frac{a}{c - a}\right).
$$

  Simplifying the bracketed term $1 + \frac{a}{c - a} = \frac{c}{c - a}$:

$$
\dot{z}_2 = -c x_2 - \frac{bc}{c - a} x_1 = -c \left(x_2 + \frac{b}{c - a} x_1\right) = -c z_2.
$$

  The state transformation $(x_1, x_2) \mapsto (x_1, z_2)$ completely uncouples the system dynamics into $\dot{x}_1 = -a x_1$ and $\dot{z}_2 = -c z_2$.
  Differentiating $V_2(x)$:

$$
\dot{V}_2(x) = x_1 \dot{x}_1 + z_2 \dot{z}_2 = -a x_1^2 - c z_2^2 = -a x_1^2 - c \left(x_2 + \frac{b}{c - a} x_1\right)^2.
$$

  Because $a > 0$ and $c > 0$, $\dot{V}_2(x) \le 0$ everywhere, with $\dot{V}_2(x) = 0 \iff x_1 = 0 \text{ and } z_2 = 0 \iff x_1 = 0 \text{ and } x_2 = 0$.
  Therefore, $\dot{V}_2(x) < 0$ for all $x \neq 0$ (strictly negative definite).

*Conclusion for $V_2$:* $V_2(x)$ is a strict Lyapunov function for **all** $b > 0$, under the sole condition

$$
c \neq a.
$$

### 1.29.hard

**Answer:**
Let $A \in \mathbb{R}^{n \times n}$ have all its eigenvalues in the open left half-plane ($\operatorname{Re}(\lambda_i) < 0$ for all $i = 1, \dots, n$, i.e., $A$ is Hurwitz), and let $Q \in \mathbb{R}^{n \times n}$ be a symmetric positive-definite matrix ($Q = Q^T \succ 0$). The continuous-time algebraic Lyapunov equation

$$
A^T P + P A = -Q
$$

always has a unique symmetric positive-definite solution $P = P^T \succ 0$.

1. Linearity and Rank-Nullity Reduction:
Define the linear operator $\mathcal{L}: \mathbb{R}^{n \times n} \to \mathbb{R}^{n \times n}$ by

$$
\mathcal{L}(P) = A^T P + P A.
$$

Since $\mathcal{L}$ is a linear mapping on the finite-dimensional vector space $\mathbb{R}^{n \times n}$ (of dimension $n^2$), the Rank-Nullity Theorem establishes that $\mathcal{L}$ is surjective (i.e., a solution $P$ exists for every right-hand side $-Q$) if and only if $\mathcal{L}$ is injective, which is equivalent to requiring that the homogeneous equation

$$
A^T P + P A = 0
$$

has only the trivial solution $P = 0$ (meaning $\ker(\mathcal{L}) = \{0\}$).

2. Solution for Distinct Eigenvalues:
First assume $A$ has $n$ distinct eigenvalues $\lambda_1, \lambda_2, \dots, \lambda_n \in \mathbb{C}$ with $\operatorname{Re}(\lambda_j) < 0$. Since the eigenvalues are distinct, $A$ is diagonalizable over $\mathbb{C}$. There exists an invertible modal matrix $T \in \mathbb{C}^{n \times n}$ such that

$$
A = T \Lambda T^{-1}, \quad \Lambda = \operatorname{diag}(\lambda_1, \lambda_2, \dots, \lambda_n).
$$

Substituting $A = T \Lambda T^{-1}$ and $A^T = T^{-T} \Lambda T^T$ into the Lyapunov equation yields

$$
T^{-T} \Lambda T^T P + P T \Lambda T^{-1} = -Q.
$$

Multiplying from the left by $T^T$ and from the right by $T$ gives

$$
\Lambda (T^T P T) + (T^T P T) \Lambda = -T^T Q T.
$$

Defining the transformed matrices $\tilde{P} = T^T P T$ and $\tilde{Q} = T^T Q T$, this matrix equation decouples entrywise into $n^2$ independent scalar linear equations:

$$
\lambda_j \tilde{P}_{jk} + \tilde{P}_{jk} \lambda_k = (\lambda_j + \lambda_k) \tilde{P}_{jk} = -\tilde{Q}_{jk}, \quad \forall j, k \in \{1, \dots, n\}.
$$

Because all eigenvalues lie in the open left half-plane, their real parts satisfy $\operatorname{Re}(\lambda_j) < 0$ and $\operatorname{Re}(\lambda_k) < 0$. Hence,

$$
\operatorname{Re}(\lambda_j + \lambda_k) = \operatorname{Re}(\lambda_j) + \operatorname{Re}(\lambda_k) < 0,
$$

which guarantees that the coefficient $\lambda_j + \lambda_k \neq 0$ for every pair $(j, k)$. Consequently, each entry $\tilde{P}_{jk}$ is uniquely determined by

$$
\tilde{P}_{jk} = -\frac{\tilde{Q}_{jk}}{\lambda_j + \lambda_k}.
$$

In particular, if $\tilde{Q} = 0$, every entry $\tilde{P}_{jk} = 0$, which implies $\tilde{P} = 0$ and thus $P = T^{-T} \tilde{P} T^{-1} = 0$. This proves $\ker(\mathcal{L}) = \{0\}$. By rank-nullity, $\mathcal{L}$ is a bijection, and the unique solution is given explicitly by $P = T^{-T} \tilde{P} T^{-1}$.

3. General Eigenvalues and Invertibility:
For an arbitrary Hurwitz matrix $A$ (including defective matrices with repeated eigenvalues), the result holds via any of the following equivalent methods:
- Kronecker Sum Representation: Using the vectorization operator $\operatorname{vec}$, the equation $\mathcal{L}(P) = -Q$ is equivalent to the linear system

$$
(I_n \otimes A^T + A^T \otimes I_n) \operatorname{vec}(P) = -\operatorname{vec}(Q).
$$

The eigenvalues of the Kronecker sum matrix $M = I_n \otimes A^T + A^T \otimes I_n$ are precisely the sums $\lambda_j(A) + \lambda_k(A)$ for all $1 \le j, k \le n$. Since $\operatorname{Re}(\lambda_j + \lambda_k) < 0$, zero is not an eigenvalue of $M$, so $\det(M) \neq 0$. Therefore $M$ is non-singular, proving existence and uniqueness for any $A$ with open left half-plane spectrum.
- Explicit Convergent Integral Formula: Because $A$ is Hurwitz, the matrix exponential satisfies $\|e^{At}\| \le C e^{-\alpha t}$ for some $C > 0, \alpha > 0$. The improper matrix integral

$$
P = \int_0^\infty e^{A^T t} Q e^{At} \, dt
$$

converges absolutely. Integrating the exact time derivative

$$
\frac{d}{dt}\left( e^{A^T t} Q e^{At} \right) = A^T e^{A^T t} Q e^{At} + e^{A^T t} Q e^{At} A
$$

from $t = 0$ to $\infty$ yields

$$
A^T P + P A = \int_0^\infty \frac{d}{dt}\left( e^{A^T t} Q e^{At} \right) dt = \left[ e^{A^T t} Q e^{At} \right]_0^\infty = 0 - Q = -Q.
$$

4. Symmetry and Positive Definiteness:
Taking the transpose of $A^T P + P A = -Q$ gives $A^T P^T + P^T A = -Q$. By uniqueness of the solution to the Lyapunov equation, $P = P^T$.
Furthermore, for any non-zero vector $x \in \mathbb{R}^n \setminus \{0\}$,

$$
x^T P x = \int_0^\infty x^T e^{A^T t} Q e^{At} x \, dt = \int_0^\infty (e^{At} x)^T Q (e^{At} x) \, dt.
$$

Since $Q \succ 0$ and $e^{At}$ is invertible for all $t$ ($e^{At} x \neq 0$), the integrand is strictly positive at $t = 0$ and non-negative for all $t \ge 0$, yielding $x^T P x > 0$. Thus $P$ is strictly positive definite ($P \succ 0$).

### 1.30.hard

**Answer:**
Consider the discrete-time autonomous system $x[k + 1] = f(x[k])$, where $f: D \to \mathbb{R}^n$ is continuously differentiable on an open domain $D \subset \mathbb{R}^n$ containing the origin with $f(0) = 0$. Let $V: D \to \mathbb{R}$ be a smooth, positive-definite function satisfying $V(0) = 0$, $V(x) > 0$ for all $x \in D \setminus \{0\}$, and

$$
\Delta V(x) := V(f(x)) - V(x) < 0 \quad \forall x \in D \setminus \{0\}.
$$

Under these hypotheses, the equilibrium point $x^* = 0$ is locally asymptotically stable.

1. Construction of a Compact Sublevel Set $\Omega_c$:
Choose $r > 0$ such that the closed ball $\bar{B}_r(0) := \{x \in \mathbb{R}^n : \|x\| \le r\} \subset D$.
Since $f$ is continuous and $f(0) = 0$, there exists $\delta_0 \in (0, r]$ such that for all $x \in \bar{B}_{\delta_0}(0)$, $f(x) \in B_r(0)$.
The closed annulus $A := \{x \in \mathbb{R}^n : \delta_0 \le \|x\| \le r\}$ is compact and does not contain the origin, and $V(x) > 0$ on it, so by the Weierstrass Extreme Value Theorem $V$ achieves a strictly positive minimum on $A$:

$$
\mu := \min_{\delta_0 \le \|x\| \le r} V(x) > 0.
$$

Now choose any constant $c$ satisfying

$$
0 < c < \mu.
$$

Define the sublevel set

$$
\Omega_c := \{x \in \bar{B}_r(0) : V(x) \le c\}.
$$

Because $V(x) \ge \mu > c$ at every point of the annulus $A$, no point of $\Omega_c$ has $\delta_0 \le \|x\| \le r$; hence

$$
\Omega_c \subset B_{\delta_0}(0) = \{x : \|x\| < \delta_0\}.
$$

(Using only the minimum of $V$ over the sphere $\|x\| = \delta_0$ would not suffice: if $V$ is not radially increasing, points with $\delta_0 < \|x\| < r$ can have $V(x)$ below that minimum.) As the preimage of the closed interval $[0, c]$ under the continuous function $V$ restricted to the compact set $\bar{B}_r(0)$, $\Omega_c$ is closed and bounded in $\mathbb{R}^n$, hence compact. Since $V$ is continuous with $V(0) = 0$, some open ball $B_\eta(0)$ satisfies $V < c$ on it, so $B_\eta(0) \subset \Omega_c$ and $\Omega_c$ is a compact neighborhood of the origin.

2. Forward Invariance of $\Omega_c$:
Let $x \in \Omega_c$.
If $x = 0$, then $f(0) = 0 \in \Omega_c$.
If $x \in \Omega_c \setminus \{0\}$, then $x \in B_{\delta_0}(0) \subset D$ because $\Omega_c \subset B_{\delta_0}(0)$ (Step 1), and the choice of $\delta_0$ guarantees that $f(x) \in B_r(0)$.
Since $x \neq 0$, the strict Lyapunov decrement condition holds:

$$
V(f(x)) - V(x) < 0 \implies V(f(x)) < V(x) \le c.
$$

Because $f(x) \in B_r(0)$ and $V(f(x)) \le c$, it follows immediately that $f(x) \in \Omega_c$ (and therefore, by Step 1, $\|f(x)\| < \delta_0$: the iterate cannot land in the annulus $A$, where $V \ge \mu > c$, nor beyond radius $r$).
Therefore, $\Omega_c$ is strictly forward invariant:

$$
f(\Omega_c) \subseteq \Omega_c.
$$

By mathematical induction, for any initial condition $x[0] \in \Omega_c$, the full trajectory satisfies $x[k] \in \Omega_c$ for all $k \ge 0$.

3. Lyapunov Stability of the Origin:
Let $\epsilon > 0$ be given; it suffices to treat $\epsilon \in (0, \delta_0]$, since a smaller $\epsilon$ gives a stronger conclusion. The closed annulus $A_\epsilon := \{x : \epsilon \le \|x\| \le r\}$ is compact and excludes the origin, so

$$
m_\epsilon := \min_{\epsilon \le \|x\| \le r} V(x) > 0.
$$

Choose $c_\epsilon \in (0, m_\epsilon)$. Exactly as in Step 1, $\Omega_{c_\epsilon} := \{x \in \bar{B}_r(0) : V(x) \le c_\epsilon\} \subset B_\epsilon(0) \subset B_{\delta_0}(0)$, and the argument of Step 2 with $c$ replaced by $c_\epsilon$ shows that $\Omega_{c_\epsilon}$ is forward invariant: for $x \in \Omega_{c_\epsilon}$, $\|x\| < \delta_0$ gives $f(x) \in B_r(0)$, and $V(f(x)) \le V(x) \le c_\epsilon$ then gives $f(x) \in \Omega_{c_\epsilon}$. By continuity of $V$ with $V(0) = 0$, there exists $\delta \in (0, \epsilon]$ such that $\|x\| < \delta \implies V(x) < c_\epsilon$, i.e. $B_\delta(0) \subset \Omega_{c_\epsilon}$.
Then for any initial condition satisfying $\|x[0]\| < \delta$, induction gives

$$
x[k] \in \Omega_{c_\epsilon} \subset B_\epsilon(0) \quad \forall k \ge 0,
$$

so $\|x[k]\| < \epsilon$ for all $k \ge 0$. (A "cannot cross the sphere $\|x\| = \epsilon$" argument is not valid in discrete time, because iterates jump; the annulus minimum excludes landing anywhere in $\epsilon \le \|x\| \le r$, and $f(B_{\delta_0}(0)) \subset B_r(0)$ excludes landing beyond radius $r$.) This establishes stability of the origin in the sense of Lyapunov.

4. Convergence to the Origin ($x[k] \to 0$ as $k \to \infty$):
For any $x[0] \in \Omega_c$, the sequence of Lyapunov values $v_k := V(x[k])$ is non-negative ($v_k \ge 0$) and strictly decreasing whenever $x[k] \neq 0$.
A bounded monotonic sequence of real numbers always converges to a limit:

$$
\lim_{k \to \infty} V(x[k]) = v^* \ge 0.
$$

Suppose for contradiction that $v^* > 0$.
Then for all $k \ge 0$, $x[k]$ lies in the compact annular set

$$
K := \{x \in \Omega_c : V(x) \ge v^*\}.
$$

Notice that $0 \notin K$, so on the compact set $K$, the continuous function $\Delta V(x) = V(f(x)) - V(x)$ is strictly negative everywhere.
By the Weierstrass Extreme Value Theorem on compact $K$:

$$
-\gamma := \max_{x \in K} \Delta V(x) < 0 \implies \Delta V(x) \le -\gamma < 0 \quad \forall x \in K.
$$

Therefore, for all $k \ge 0$,

$$
V(x[k+1]) - V(x[k]) \le -\gamma.
$$

Summing this telescoping inequality from $k = 0$ to $N - 1$ gives

$$
V(x[N]) \le V(x[0]) - N \gamma.
$$

Taking $N \to \infty$ forces $V(x[N]) \to -\infty$, which contradicts the fundamental positive-definiteness property $V(x) \ge 0$.
Thus the assumption $v^* > 0$ is false, establishing that

$$
\lim_{k \to \infty} V(x[k]) = 0.
$$

Finally, by positive definiteness and continuity of $V$, $V(x) = 0 \iff x = 0$. Since $\{x[k]\} \subset \Omega_c$ is contained in a compact set, every subsequence has a convergent sub-subsequence whose limit must be 0, proving

$$
\lim_{k \to \infty} x[k] = 0.
$$

Together, Lyapunov stability and local attractivity on $\Omega_c$ prove that the origin is locally asymptotically stable.

### 1.31.hard

**Answer:**
Consider the nonlinear operational-amplifier oscillator circuit with amplitude-error feedback. The operational amplifiers are modeled as ideal (infinite open-loop gain, zero input currents, and virtual ground at the inverting inputs: $v_- = v_+ = 0$). Multipliers are modeled as ideal with unit gain.

1. Derivation of State Equations from Circuit Topology:

The amplitude error is given by $a_e = v_1^2 + v_2^2 - v_0^2$.

Stage 2 (Inverting Gain Stage):
The inverting node is connected to $v_2$ via resistor $R_3$ and to the output $v_3$ via feedback resistor $R_4$. Applying Kirchhoff's Current Law (KCL) at the virtual ground node ($v_- = 0$):

$$
\frac{v_2 - 0}{R_3} + \frac{v_3 - 0}{R_4} = 0 \implies v_3 = -\frac{R_4}{R_3} v_2.
$$

Stage 3 (Integrator with Nonlinear Feedback for $v_1$):
The inverting node receives current from $v_3$ through resistor $R_1$, current from the multiplier output $a_e v_1$ through resistor $R_{11}$, and current from the output node $v_1$ through feedback capacitor $C_1$. KCL at the virtual ground node requires the sum of entering currents to vanish:

$$
\frac{v_3 - 0}{R_1} + \frac{a_e v_1 - 0}{R_{11}} + C_1 \frac{d(v_1 - 0)}{dt} = 0.
$$

Substituting $v_3 = -\frac{R_4}{R_3} v_2$ and isolating the time derivative yields

$$
C_1 \frac{dv_1}{dt} = -\frac{v_3}{R_1} - \frac{a_e v_1}{R_{11}} = \frac{R_4}{R_1 R_3} v_2 - \frac{1}{R_{11}} v_1 (v_1^2 + v_2^2 - v_0^2).
$$

Dividing by $C_1$ gives the first state equation:

$$
\frac{dv_1}{dt} = \frac{R_4}{R_1 R_3 C_1} v_2 + \frac{1}{R_{11} C_1} v_1 (v_0^2 - v_1^2 - v_2^2).
$$

Stage 1 (Integrator with Nonlinear Feedback for $v_2$):
The inverting node receives current from $v_1$ through resistor $R_2$, current from the multiplier output $a_e v_2$ through resistor $R_{22}$, and current from the output node $v_2$ through feedback capacitor $C_2$. Applying KCL at the virtual ground node ($v_- = 0$):

$$
\frac{v_1 - 0}{R_2} + \frac{a_e v_2 - 0}{R_{22}} + C_2 \frac{d(v_2 - 0)}{dt} = 0.
$$

Isolating the time derivative yields

$$
C_2 \frac{dv_2}{dt} = -\frac{v_1}{R_2} - \frac{a_e v_2}{R_{22}} = -\frac{v_1}{R_2} - \frac{1}{R_{22}} v_2 (v_1^2 + v_2^2 - v_0^2).
$$

Dividing by $C_2$ gives the second state equation:

$$
\frac{dv_2}{dt} = -\frac{1}{R_2 C_2} v_1 + \frac{1}{R_{22} C_2} v_2 (v_0^2 - v_1^2 - v_2^2).
$$

2. Proof of Stable Limit Cycle with Amplitude $v_0$:

Define the component parameters:

$$
\omega_0 = \frac{R_4}{R_1 R_3 C_1} = \frac{1}{R_2 C_2} > 0, \quad \gamma_1 = \frac{1}{R_{11} C_1} > 0, \quad \gamma_2 = \frac{1}{R_{22} C_2} > 0.
$$

The system dynamics are expressed as

$$
\frac{dv_1}{dt} = \omega_0 v_2 + \gamma_1 v_1 (v_0^2 - v_1^2 - v_2^2),
$$

$$
\frac{dv_2}{dt} = -\omega_0 v_1 + \gamma_2 v_2 (v_0^2 - v_1^2 - v_2^2).
$$

Let $r^2 = v_1^2 + v_2^2$ denote the radial energy. Differentiating with respect to time along trajectories of the system:

$$
\frac{d(r^2)}{dt} = 2 v_1 \frac{dv_1}{dt} + 2 v_2 \frac{dv_2}{dt}.
$$

Substituting the state equations:

$$
\frac{d(r^2)}{dt} = 2 v_1 \left[ \omega_0 v_2 + \gamma_1 v_1 (v_0^2 - r^2) \right] + 2 v_2 \left[ -\omega_0 v_1 + \gamma_2 v_2 (v_0^2 - r^2) \right].
$$

The linear cross-terms cancel identically: $2 \omega_0 v_1 v_2 - 2 \omega_0 v_1 v_2 = 0$. Factoring out $(v_0^2 - r^2)$ yields

$$
\frac{d(r^2)}{dt} = 2 \left( \gamma_1 v_1^2 + \gamma_2 v_2^2 \right) (v_0^2 - r^2).
$$

Since $\gamma_1 > 0$ and $\gamma_2 > 0$, for all $(v_1, v_2) \neq (0, 0)$ the quadratic form satisfies

$$
0 < \min(\gamma_1, \gamma_2) r^2 \le \gamma_1 v_1^2 + \gamma_2 v_2^2 \le \max(\gamma_1, \gamma_2) r^2.
$$

Hence the sign of $\frac{d(r^2)}{dt}$ is determined strictly by the factor $(v_0^2 - r^2)$:
- On the circle $r = v_0$: $v_0^2 - r^2 = 0$, so $\frac{d(r^2)}{dt} = 0$. The circle $v_1^2 + v_2^2 = v_0^2$ is an invariant orbit. On this circle, the nonlinear terms vanish and the equations become $\dot{v}_1 = \omega_0 v_2$ and $\dot{v}_2 = -\omega_0 v_1$, which produce sustained harmonic oscillations with constant amplitude $v_0$ and angular frequency $\omega_0$.
- Inside the circle ($0 < r < v_0$): $v_0^2 - r^2 > 0$, so $\frac{d(r^2)}{dt} > 0$. The radial amplitude strictly increases toward $v_0$.
- Outside the circle ($r > v_0$): $v_0^2 - r^2 < 0$, so $\frac{d(r^2)}{dt} < 0$. The radial amplitude strictly decreases toward $v_0$.

To establish asymptotic orbital stability, consider the Lyapunov function for the orbit:

$$
W(v_1, v_2) = \frac{1}{4} (v_1^2 + v_2^2 - v_0^2)^2 = \frac{1}{4} (r^2 - v_0^2)^2.
$$

Its time derivative along trajectories is

$$
\frac{dW}{dt} = \frac{1}{2} (r^2 - v_0^2) \frac{d(r^2)}{dt} = -( \gamma_1 v_1^2 + \gamma_2 v_2^2 ) (r^2 - v_0^2)^2 \le 0.
$$

For any state $(v_1, v_2) \neq (0, 0)$, $\frac{dW}{dt} \le 0$, and $\frac{dW}{dt} = 0$ if and only if $r^2 = v_0^2$. For a nonzero initial radius $r(0)$, radial monotonicity keeps the trajectory in the compact positively invariant annulus $\min(r(0),v_0)\le r\le\max(r(0),v_0)$, which excludes the origin. Applying LaSalle on this annulus, every trajectory starting from any non-zero initial state in $\mathbb{R}^2 \setminus \{(0, 0)\}$ asymptotically converges to the largest invariant set contained in $\{ (v_1, v_2) : \frac{dW}{dt} = 0 \}$, which is precisely the circular orbit $v_1^2 + v_2^2 = v_0^2$. The origin $(0, 0)$ is an unstable equilibrium: its Jacobian $\begin{bmatrix} \gamma_1 v_0^2 & \omega_0 \\ -\omega_0 & \gamma_2 v_0^2 \end{bmatrix}$ has trace $(\gamma_1 + \gamma_2) v_0^2 > 0$ and determinant $\gamma_1 \gamma_2 v_0^4 + \omega_0^2 > 0$, so both eigenvalues have positive real part; it is an unstable focus if $|\gamma_1 - \gamma_2| v_0^2 < 2\omega_0$ and an unstable node otherwise (real eigenvalues when $|\gamma_1 - \gamma_2| v_0^2 \ge 2\omega_0$). Therefore, the circuit exhibits a globally (on $\mathbb{R}^2 \setminus \{0\}$) orbitally asymptotically stable limit cycle of amplitude $v_0$.

### 1.32.hard

**Answer:**
Consider the self-activating genetic circuit dynamics for $m, p \ge 0$:

$$
\frac{dm}{dt} = \frac{\alpha p^2}{1 + k p^2} + \alpha_0 - \gamma m, \qquad \frac{dp}{dt} = \beta m - \delta p,
$$

where $\alpha, \alpha_0, k, \gamma, \beta, \delta > 0$ are positive rate constants.

1. Determination of Equilibria:
At steady state, $\frac{dm}{dt} = 0$ and $\frac{dp}{dt} = 0$.
From the second equation, $\beta m - \delta p = 0 \implies m^* = \frac{\delta}{\beta} p^*$.
Substituting $m^*$ into the first equation gives

$$
\gamma \left(\frac{\delta}{\beta} p^*\right) = \frac{\alpha (p^*)^2}{1 + k (p^*)^2} + \alpha_0.
$$

Define the composite degradation-to-production parameter $\kappa := \frac{\gamma \delta}{\beta} > 0$. The equilibrium protein concentrations $p^*$ are the non-negative roots of the function

$$
g(p) := \kappa p - \frac{\alpha p^2}{1 + k p^2} - \alpha_0 = 0.
$$

Multiplying through by $(1 + k p^2) > 0$ yields the cubic polynomial equation:

$$
P(p) := \kappa k p^3 - (\alpha + \alpha_0 k) p^2 + \kappa p - \alpha_0 = 0.
$$

Because $P(0) = -\alpha_0 < 0$ and $\lim_{p \to \infty} P(p) = +\infty$, the Intermediate Value Theorem guarantees at least one strictly positive real root $p^* > 0$. By Descartes' Rule of Signs, the polynomial sequence of coefficients $(+\kappa k, -(\alpha + \alpha_0 k), +\kappa, -\alpha_0)$ has 3 sign changes, so there are either 1 or 3 positive real roots counted with multiplicity (and no negative real roots). Thus the generic simple-root cases are:
- Monostable regime: 1 positive root $p_1^* > 0$. The system has a unique physical equilibrium $(m_1^*, p_1^*) = (\frac{\delta}{\beta} p_1^*, p_1^*)$.
- Bistable regime: 3 positive roots $0 < p_1^* < p_2^* < p_3^*$. The system has three physical equilibria $(m_j^*, p_j^*) = (\frac{\delta}{\beta} p_j^*, p_j^*)$ for $j = 1, 2, 3$.

There are also nongeneric repeated-root cases that positive rate constants do not exclude. A double root gives two distinct physical equilibria, and a triple root gives one distinct equilibrium with $g'(p^*)=0$. These are bifurcation boundary cases, not additional generic regimes.

2. Local Stability via Lyapunov Analysis:
Let $(m^*, p^*)$ be an equilibrium point. We define the perturbation coordinates $x_1 = m - m^*, x_2 = p - p^*$. The Jacobian matrix of the linearized system $\dot{x} = J x$ is

$$
J = \begin{bmatrix} -\gamma & f'(p^*) \\ \beta & -\delta \end{bmatrix},
$$

where $f(p) = \frac{\alpha p^2}{1 + k p^2}$ and its derivative is

$$
f'(p) = \frac{2 \alpha p}{(1 + k p^2)^2} > 0 \quad \forall p > 0.
$$

The trace and determinant of the Jacobian are:

$$
\operatorname{tr}(J) = -(\gamma + \delta) < 0,
$$

$$
\det(J) = \gamma \delta - \beta f'(p^*) = \beta \left( \kappa - f'(p^*) \right) = \beta g'(p^*).
$$

Notice that $\det(J)$ is strictly proportional to the derivative of the nullcline function $g'(p^*)$ at the intersection point!

- Case A ($g'(p^*) > 0 \iff \det(J) > 0$):
Since $\operatorname{tr}(J) < 0$ and $\det(J) > 0$, the characteristic polynomial $\det(\lambda I - J) = \lambda^2 - \operatorname{tr}(J)\lambda + \det(J)$ has strictly positive coefficients. By the Routh-Hurwitz criterion, both eigenvalues of $J$ lie strictly in the open left half-plane ($\operatorname{Re}(\lambda_1, \lambda_2) < 0$).
By Lyapunov's indirect method (the Lyapunov Linearization Theorem), for any symmetric positive-definite matrix $Q = Q^T \succ 0$, there exists a unique symmetric positive-definite matrix $P = P^T \succ 0$ solving the continuous Lyapunov equation

$$
J^T P + P J = -Q.
$$

The quadratic function $V(x) = x^T P x$ is a local Lyapunov function for the nonlinear system:

$$
\dot{V}(x) = x^T (J^T P + P J) x + \mathcal{O}(\|x\|^3) = -x^T Q x + \mathcal{O}(\|x\|^3) \le -\frac{1}{2} \lambda_{\min}(Q) \|x\|^2 < 0
$$

on a sufficiently small punctured neighborhood of the origin. Therefore, any equilibrium with $g'(p^*) > 0$ is locally asymptotically stable.

- Case B ($g'(p^*) < 0 \iff \det(J) < 0$):
When $\det(J) < 0$, the Jacobian possesses two real eigenvalues of opposite sign: $\lambda_1 < 0 < \lambda_2$. By the Lyapunov-Perron / Hartman-Grobman theorem, the equilibrium is a topological saddle point and is unstable.

- Case C ($g'(p^*) = 0$):
The linearization has one zero eigenvalue, so the indirect method above is inconclusive. These are exactly the repeated-root cases. A double root is the usual saddle-node boundary: it is not locally asymptotically stable in a full neighborhood, although it can be one-sided attracting. A triple root can be locally asymptotically stable but non-exponentially stable. For example, with $k=\beta=\gamma=\delta=1$, $\alpha_0=1/(3\sqrt3)$, and $\alpha=8/(3\sqrt3)$, the equilibrium polynomial is $(p-1/\sqrt3)^3$. In second-order form for $p$, the potential has a strict quartic minimum at the triple root and LaSalle's theorem gives local asymptotic stability, even though the Jacobian has a zero eigenvalue.

Conclusion across parameter regimes:
- In the monostable regime: The unique equilibrium $(m_1^*, p_1^*)$ has $g'(p_1^*) > 0$ and is locally asymptotically stable.
- In the bistable regime: The three equilibria satisfy $g'(p_1^*) > 0$, $g'(p_2^*) < 0$, and $g'(p_3^*) > 0$. Thus, the low-expression state $(m_1^*, p_1^*)$ and the high-expression state $(m_3^*, p_3^*)$ are both locally asymptotically stable, while the intermediate state $(m_2^*, p_2^*)$ is an unstable saddle point whose stable manifold acts as the separatrix partitioning the two basins of attraction.
- On repeated-root parameter boundaries: use the nonlinear analysis above. The simple-root sign test does not apply when $g'(p^*)=0$.

### 1.33.hard

**Answer:**
Let $A \in \mathbb{R}^{n \times n}$ be a real matrix.

1. Part (a): Linear Independence and Basis:
Let $\lambda_1, \dots, \lambda_n \in \mathbb{R}$ be $n$ pairwise distinct real eigenvalues of $A$, and let $v_1, \dots, v_n \in \mathbb{R}^n$ be corresponding non-zero eigenvectors satisfying $A v_i = \lambda_i v_i$ with $v_i \neq 0$.
We prove linear independence by induction on $k \in \{1, \dots, n\}$.
- Base case ($k = 1$): Since $v_1 \neq 0$, the single-element set $\{v_1\}$ is linearly independent.
- Inductive hypothesis: Assume that $\{v_1, \dots, v_k\}$ is linearly independent for some $1 \le k < n$.
- Inductive step: Consider a linear combination equal to zero:

$$
c_1 v_1 + c_2 v_2 + \dots + c_k v_k + c_{k+1} v_{k+1} = 0.
$$

Apply the matrix $A$ to both sides, utilizing $A v_i = \lambda_i v_i$:

$$
c_1 \lambda_1 v_1 + c_2 \lambda_2 v_2 + \dots + c_k \lambda_k v_k + c_{k+1} \lambda_{k+1} v_{k+1} = 0.
$$

Multiply the original linear combination by the scalar $\lambda_{k+1}$ and subtract it from the second equation:

$$
c_1 (\lambda_1 - \lambda_{k+1}) v_1 + c_2 (\lambda_2 - \lambda_{k+1}) v_2 + \dots + c_k (\lambda_k - \lambda_{k+1}) v_k = 0.
$$

By the inductive hypothesis, $\{v_1, \dots, v_k\}$ is linearly independent, which implies that every scalar coefficient must vanish:

$$
c_j (\lambda_j - \lambda_{k+1}) = 0 \quad \forall j \in \{1, \dots, k\}.
$$

Because all eigenvalues are distinct, $\lambda_j - \lambda_{k+1} \neq 0$ for all $j \le k$. Therefore, $c_j = 0$ for each $j \in \{1, \dots, k\}$. Substituting these back into the original combination leaves $c_{k+1} v_{k+1} = 0$. Since $v_{k+1} \neq 0$, we have $c_{k+1} = 0$.
By mathematical induction, the set of eigenvectors $\{v_1, \dots, v_n\}$ is linearly independent. Since any set of $n$ linearly independent vectors in an $n$-dimensional vector space spans the space, $\{v_1, \dots, v_n\}$ forms a basis for $\mathbb{R}^n$.

2. Part (b): Diagonal Form:
Define the matrix $T \in \mathbb{R}^{n \times n}$ whose columns are the eigenvectors:

$$
T = \begin{bmatrix} v_1 & v_2 & \cdots & v_n \end{bmatrix}.
$$

Because its columns form a basis of $\mathbb{R}^n$, $T$ is non-singular and invertible ($T^{-1}$ exists).
Computing the matrix product $A T$ column by column gives

$$
A T = A \begin{bmatrix} v_1 & v_2 & \cdots & v_n \end{bmatrix} = \begin{bmatrix} A v_1 & A v_2 & \cdots & A v_n \end{bmatrix} = \begin{bmatrix} \lambda_1 v_1 & \lambda_2 v_2 & \cdots & \lambda_n v_n \end{bmatrix}.
$$

On the other hand, post-multiplying $T$ by the diagonal matrix $\Lambda = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$ scales each column of $T$ by its corresponding diagonal entry:

$$
T \Lambda = \begin{bmatrix} v_1 & v_2 & \cdots & v_n \end{bmatrix} \operatorname{diag}(\lambda_1, \dots, \lambda_n) = \begin{bmatrix} \lambda_1 v_1 & \lambda_2 v_2 & \cdots & \lambda_n v_n \end{bmatrix}.
$$

Thus $A T = T \Lambda$. Multiplying on the left by $T^{-1}$ yields

$$
T^{-1} A T = \operatorname{diag}(\lambda_1, \dots, \lambda_n).
$$

3. Part (c): Real Modal Form and Necessity of Diagonalizability:
Now suppose the eigenvalues of $A$ are distinct, but include complex-conjugate pairs $\lambda = \sigma \pm i \omega$ with $\omega \neq 0$.
Let $v = v_R + i v_I \in \mathbb{C}^n$ be the complex eigenvector corresponding to $\lambda = \sigma + i \omega$, where $v_R, v_I \in \mathbb{R}^n$ are its real and imaginary parts.
Expanding $A v = \lambda v$:

$$
A (v_R + i v_I) = (\sigma + i \omega)(v_R + i v_I) = (\sigma v_R - \omega v_I) + i (\omega v_R + \sigma v_I).
$$

Equating the real and imaginary parts (since $A, v_R, v_I$ are real):

$$
A v_R = \sigma v_R - \omega v_I, \qquad A v_I = \omega v_R + \sigma v_I.
$$

Define the two-dimensional real basis columns $w_1 = v_R$ and $w_2 = v_I$. In matrix form:

$$
A \begin{bmatrix} v_R & v_I \end{bmatrix} = \begin{bmatrix} A v_R & A v_I \end{bmatrix} = \begin{bmatrix} \sigma v_R - \omega v_I & \omega v_R + \sigma v_I \end{bmatrix} = \begin{bmatrix} v_R & v_I \end{bmatrix} \begin{bmatrix} \sigma & \omega \\ -\omega & \sigma \end{bmatrix}.
$$

For a general matrix with $n_r$ distinct real eigenvalues $\lambda_k$ (with real eigenvectors $u_k$) and $m$ complex-conjugate pairs $\sigma_j \pm i \omega_j$ (with eigenvector real/imaginary parts $v_{R,j}, v_{I,j}$), construct the invertible real transformation matrix:

$$
T = \begin{bmatrix} u_1 & \cdots & u_{n_r} & v_{R,1} & v_{I,1} & \cdots & v_{R,m} & v_{I,m} \end{bmatrix}.
$$

$T$ is real and has $n_r + 2m = n$ columns; it is invertible for the following reason. Conjugating $A v_j = \lambda_j v_j$ (with $A$ real) shows that $\bar{v}_j$ is an eigenvector for $\bar{\lambda}_j = \sigma_j - i\omega_j$. The induction argument of part (a) uses only $A v_i = \lambda_i v_i$, $v_i \neq 0$ and $\lambda_i$ pairwise distinct, so it holds verbatim over $\mathbb{C}$: the $n$ eigenvectors $u_1, \dots, u_{n_r}, v_1, \bar{v}_1, \dots, v_m, \bar{v}_m$ of the $n$ distinct eigenvalues are linearly independent in $\mathbb{C}^n$. Since

$$
v_{R,j} = \frac{v_j + \bar{v}_j}{2}, \qquad v_{I,j} = \frac{v_j - \bar{v}_j}{2i}, \qquad v_j = v_{R,j} + i v_{I,j}, \qquad \bar{v}_j = v_{R,j} - i v_{I,j},
$$

we have $\operatorname{span}_{\mathbb{C}}\{v_{R,j}, v_{I,j}\} = \operatorname{span}_{\mathbb{C}}\{v_j, \bar{v}_j\}$. Hence the columns of $T$ span all of $\mathbb{C}^n$, so $\det T \neq 0$, and $T^{-1}$ is real because $T$ is real.

Then $T^{-1} A T$ is a real block-diagonal matrix:

$$
T^{-1} A T = \operatorname{diag}\left( \lambda_1, \dots, \lambda_{n_r}, \begin{bmatrix} \sigma_1 & \omega_1 \\ -\omega_1 & \sigma_1 \end{bmatrix}, \dots, \begin{bmatrix} \sigma_m & \omega_m \\ -\omega_m & \sigma_m \end{bmatrix} \right).
$$

Why distinctness or diagonalizability is needed:
Distinctness of eigenvalues is a sufficient condition that guarantees $A$ is diagonalizable over $\mathbb{C}$ (every eigenvalue has algebraic multiplicity 1, so the geometric multiplicity equals the algebraic multiplicity).
If eigenvalues are repeated and defective (meaning the geometric multiplicity $\dim(\ker(\lambda I - A))$ is strictly less than the algebraic multiplicity), $A$ does not have a complete basis of eigenvectors. In that case, no similarity transform can reduce $A$ purely to $1 \times 1$ scalar blocks and $2 \times 2$ rotation-dilation blocks; instead, generalized eigenvectors must be used, resulting in non-trivial Jordan blocks with off-diagonal 1's (or real Jordan form with $2 \times 2$ identity coupling blocks).

### 1.34.hard

**Answer:**
Let $\omega_0 > 0$, $0 \le \zeta < 1$, and $\omega_d = \omega_0 \sqrt{1 - \zeta^2} > 0$. Consider the matrix

$$
A = \begin{bmatrix} -\zeta \omega_0 & \omega_d \\ -\omega_d & -\zeta \omega_0 \end{bmatrix}.
$$

1. Explicit Derivation of $e^{At}$:
Decompose the matrix $A$ into a scalar multiple of the identity matrix and a skew-symmetric matrix:

$$
A = (-\zeta \omega_0) I + \omega_d J,
$$

where

$$
I = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}, \qquad J = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}.
$$

Notice that the identity matrix $I$ commutes with any matrix. In particular:

$$
((-\zeta \omega_0) I) (\omega_d J) = (\omega_d J) ((-\zeta \omega_0) I) = -\zeta \omega_0 \omega_d J.
$$

Because the two matrices commute, the matrix exponential factorizes:

$$
e^{At} = e^{(-\zeta \omega_0 t) I + (\omega_d t) J} = e^{(-\zeta \omega_0 t) I} e^{(\omega_d t) J}.
$$

For the scalar-identity factor, $e^{(-\zeta \omega_0 t) I} = e^{-\zeta \omega_0 t} I$.
For the skew-symmetric factor, compute the powers of $J$:

$$
J^2 = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix} \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix} = \begin{bmatrix} -1 & 0 \\ 0 & -1 \end{bmatrix} = -I,
$$

$$
J^3 = -J, \quad J^4 = I, \quad \dots
$$

Thus, $J^{2m} = (-1)^m I$ and $J^{2m+1} = (-1)^m J$ for all integers $m \ge 0$. Evaluating the Taylor series definition of the matrix exponential:

$$
e^{\omega_d t J} = \sum_{k=0}^\infty \frac{(\omega_d t)^k J^k}{k!} = \left( \sum_{m=0}^\infty \frac{(-1)^m (\omega_d t)^{2m}}{(2m)!} \right) I + \left( \sum_{m=0}^\infty \frac{(-1)^m (\omega_d t)^{2m+1}}{(2m+1)!} \right) J
$$

$$
= \cos(\omega_d t) I + \sin(\omega_d t) J = \begin{bmatrix} \cos(\omega_d t) & \sin(\omega_d t) \\ -\sin(\omega_d t) & \cos(\omega_d t) \end{bmatrix}.
$$

Multiplying the two commuting exponential factors yields the explicit matrix exponential:

$$
e^{At} = e^{-\zeta \omega_0 t} \begin{bmatrix} \cos(\omega_d t) & \sin(\omega_d t) \\ -\sin(\omega_d t) & \cos(\omega_d t) \end{bmatrix}.
$$

The factor

$$
R(t) = \begin{bmatrix} \cos(\omega_d t) & \sin(\omega_d t) \\ -\sin(\omega_d t) & \cos(\omega_d t) \end{bmatrix}
$$

is a planar rotation matrix: it satisfies $R(t)^T R(t) = I$ and $\det(R(t)) = \cos^2(\omega_d t) + \sin^2(\omega_d t) = 1$, representing a clockwise rotation in the plane by angle $\omega_d t$ (or counter-clockwise rotation by $-\omega_d t$). Thus, $e^{At}$ is precisely the decaying exponential scalar $e^{-\zeta \omega_0 t}$ times a planar rotation matrix.

2. Verification at $t = 0$:
Evaluating $e^{At}$ at $t = 0$:

$$
e^{A \cdot 0} = e^{0} \begin{bmatrix} \cos(0) & \sin(0) \\ -\sin(0) & \cos(0) \end{bmatrix} = 1 \cdot \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} = I,
$$

which correctly matches the defining initial value condition of any matrix exponential.

3. Verification by Differentiation:
Differentiating $e^{At}$ with respect to $t$ using the product rule:

$$
\frac{d}{dt} e^{At} = \frac{d}{dt} \left( e^{-\zeta \omega_0 t} \begin{bmatrix} \cos(\omega_d t) & \sin(\omega_d t) \\ -\sin(\omega_d t) & \cos(\omega_d t) \end{bmatrix} \right)
$$

$$
= -\zeta \omega_0 e^{-\zeta \omega_0 t} \begin{bmatrix} \cos(\omega_d t) & \sin(\omega_d t) \\ -\sin(\omega_d t) & \cos(\omega_d t) \end{bmatrix} + \omega_d e^{-\zeta \omega_0 t} \begin{bmatrix} -\sin(\omega_d t) & \cos(\omega_d t) \\ -\cos(\omega_d t) & -\sin(\omega_d t) \end{bmatrix}.
$$

Now, multiply $A$ by $e^{At}$:

$$
A e^{At} = \left( -\zeta \omega_0 I + \omega_d J \right) e^{At} = -\zeta \omega_0 e^{At} + \omega_d J e^{At}.
$$

Evaluating the second term:

$$
J e^{At} = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix} \left( e^{-\zeta \omega_0 t} \begin{bmatrix} \cos(\omega_d t) & \sin(\omega_d t) \\ -\sin(\omega_d t) & \cos(\omega_d t) \end{bmatrix} \right) = e^{-\zeta \omega_0 t} \begin{bmatrix} -\sin(\omega_d t) & \cos(\omega_d t) \\ -\cos(\omega_d t) & -\sin(\omega_d t) \end{bmatrix}.
$$

Therefore,

$$
A e^{At} = -\zeta \omega_0 e^{-\zeta \omega_0 t} \begin{bmatrix} \cos(\omega_d t) & \sin(\omega_d t) \\ -\sin(\omega_d t) & \cos(\omega_d t) \end{bmatrix} + \omega_d e^{-\zeta \omega_0 t} \begin{bmatrix} -\sin(\omega_d t) & \cos(\omega_d t) \\ -\cos(\omega_d t) & -\sin(\omega_d t) \end{bmatrix} = \frac{d}{dt} e^{At}.
$$

Since $\frac{d}{dt} e^{At} = A e^{At}$ and $e^{A \cdot 0} = I$, the derived formula is confirmed to be the unique matrix exponential solution.

### 1.35.hard

**Answer:**
Consider the continuous-time linear autonomous system $\dot{x} = A x$ with $A \in \mathbb{R}^{n \times n}$. Suppose that every eigenvalue of $A$ has strictly negative real part: $\operatorname{Re}(\lambda_j) < 0$ for all $j = 1, \dots, n$ (i.e., $A$ is Hurwitz). Let $Q = Q^T \in \mathbb{R}^{n \times n}$ be a symmetric positive-definite matrix ($Q \succ 0$).

1. Well-Definedness and Symmetry of the Matrix $P$:
Because $A$ is Hurwitz, there exist constants $M \ge 1$ and $\alpha > 0$ such that the matrix exponential satisfies

$$
\|e^{At}\| \le M e^{-\alpha t} \quad \forall t \ge 0.
$$

The integrand of the improper matrix integral satisfies

$$
\|e^{A^T \tau} Q e^{A \tau}\| \le \|e^{A^T \tau}\| \|Q\| \|e^{A \tau}\| \le M^2 \|Q\| e^{-2\alpha \tau}.
$$

Because $\int_0^\infty e^{-2\alpha \tau} d\tau = \frac{1}{2\alpha} < \infty$, the improper matrix integral

$$
P = \int_0^\infty e^{A^T \tau} Q e^{A\tau} \, d\tau
$$

converges absolutely and defines a finite real matrix $P \in \mathbb{R}^{n \times n}$.
Taking the matrix transpose and using $Q^T = Q$:

$$
P^T = \left( \int_0^\infty e^{A^T \tau} Q e^{A\tau} \, d\tau \right)^T = \int_0^\infty (e^{A\tau})^T Q^T (e^{A^T \tau})^T \, d\tau = \int_0^\infty e^{A^T \tau} Q e^{A\tau} \, d\tau = P.
$$

Thus $P$ is symmetric.

2. Positive Definiteness of $P$:
Let $x \in \mathbb{R}^n \setminus \{0\}$ be any non-zero state vector. The quadratic form is

$$
x^T P x = x^T \left( \int_0^\infty e^{A^T \tau} Q e^{A\tau} \, d\tau \right) x = \int_0^\infty (e^{A\tau} x)^T Q (e^{A\tau} x) \, d\tau.
$$

Since $Q \succ 0$, its minimum eigenvalue is strictly positive: $\lambda_{\min}(Q) > 0$, so $y^T Q y \ge \lambda_{\min}(Q) \|y\|^2$ for all $y \in \mathbb{R}^n$. Therefore:

$$
x^T P x \ge \lambda_{\min}(Q) \int_0^\infty \|e^{A\tau} x\|^2 \, d\tau.
$$

Because $e^{A\tau}$ is non-singular for all $\tau \in \mathbb{R}$, $e^{A\tau} x \neq 0$ for all $\tau \ge 0$.
At $\tau = 0$, $\|e^{A \cdot 0} x\|^2 = \|x\|^2 > 0$. By continuity of $\tau \mapsto \|e^{A\tau} x\|^2$, there exists $\epsilon > 0$ such that $\|e^{A\tau} x\|^2 \ge \frac{1}{2}\|x\|^2$ for all $\tau \in [0, \epsilon]$. Hence,

$$
x^T P x \ge \lambda_{\min}(Q) \int_0^\epsilon \frac{1}{2}\|x\|^2 \, d\tau = \frac{\epsilon}{2} \lambda_{\min}(Q) \|x\|^2 > 0.
$$

Since $x^T P x > 0$ for all $x \neq 0$ and $0^T P 0 = 0$, $P$ is strictly positive definite ($P \succ 0$), and $V(x) = x^T P x$ is a valid positive-definite candidate Lyapunov function.

3. Strict Decay of $V(x)$ Along Every Non-Zero Trajectory:
Let $x(t) = e^{At} x_0$ be the trajectory of $\dot{x} = A x$ originating from an arbitrary non-zero initial state $x_0 \neq 0$. Since $e^{At}$ is invertible, $x(t) \neq 0$ for all $t \ge 0$.
Differentiating $V(x(t))$ with respect to $t$ along the system dynamics via the chain rule:

$$
\dot{V}(x) = \dot{x}^T P x + x^T P \dot{x} = (A x)^T P x + x^T P (A x) = x^T (A^T P + P A) x.
$$

To evaluate $A^T P + P A$, differentiate the integrand $e^{A^T \tau} Q e^{A\tau}$ with respect to $\tau$ using the product rule:

$$
\frac{d}{d\tau}\left( e^{A^T \tau} Q e^{A\tau} \right) = A^T e^{A^T \tau} Q e^{A\tau} + e^{A^T \tau} Q e^{A\tau} A.
$$

Integrating both sides from $\tau = 0$ to $\infty$:

$$
A^T P + P A = \int_0^\infty \left( A^T e^{A^T \tau} Q e^{A\tau} + e^{A^T \tau} Q e^{A\tau} A \right) d\tau = \int_0^\infty \frac{d}{d\tau}\left( e^{A^T \tau} Q e^{A\tau} \right) d\tau.
$$

By the Fundamental Theorem of Calculus:

$$
A^T P + P A = \left[ e^{A^T \tau} Q e^{A\tau} \right]_0^\infty = \lim_{\tau \to \infty} \left( e^{A^T \tau} Q e^{A\tau} \right) - e^{A^T \cdot 0} Q e^{A \cdot 0}.
$$

Since $\|e^{A\tau}\| \le M e^{-\alpha \tau} \to 0$ as $\tau \to \infty$, the upper limit vanishes, while the lower limit evaluates to $I Q I = Q$:

$$
A^T P + P A = 0 - Q = -Q.
$$

Substituting this result into the time derivative of $V$ yields

$$
\dot{V}(x) = x^T \left( A^T P + P A \right) x = -x^T Q x.
$$

Because $Q \succ 0$, for every non-zero state $x \neq 0$:

$$
\dot{V}(x) = -x^T Q x \le -\lambda_{\min}(Q) \|x\|^2 < 0.
$$

This establishes that $V(x)$ decays strictly monotonically along every non-zero trajectory of $\dot{x} = A x$, proving that $V(x) = x^T P x$ is a strict global Lyapunov function and the origin is globally asymptotically stable.

### 1.36.hard

**Answer:**
Consider a continuous-time linear autonomous system $\dot{x} = A x$ with state $x(t) \in \mathbb{R}^n$.

1. Part (a): Real Eigenvalue $\lambda = 0$ with a Nontrivial Jordan Block:
Suppose $A$ possesses an eigenvalue $\lambda = 0$ with an associated non-trivial Jordan block of size $k \ge 2$. Without loss of generality, let $k = 2$ (any block of size $k > 2$ contains a $2 \times 2$ block as a sub-system). In the Jordan basis $\{v_1, v_2\}$, where $v_1$ is an eigenvector ($A v_1 = 0$) and $v_2$ is a generalized eigenvector of rank 2 ($A v_2 = v_1$), the block is

$$
J_0 = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}.
$$

The matrix exponential of $J_0 t$ is computed via its terminating Taylor series (since $J_0^2 = 0$ is nilpotent of index 2):

$$
e^{J_0 t} = I + J_0 t = \begin{bmatrix} 1 & t \\ 0 & 1 \end{bmatrix}.
$$

Choose the initial state along the generalized eigenvector direction:

$$
x(0) = \begin{bmatrix} 0 \\ 1 \end{bmatrix}.
$$

The state trajectory evolves explicitly as

$$
x(t) = e^{J_0 t} x(0) = \begin{bmatrix} 1 & t \\ 0 & 1 \end{bmatrix} \begin{bmatrix} 0 \\ 1 \end{bmatrix} = \begin{bmatrix} t \\ 1 \end{bmatrix}.
$$

The Euclidean norm of the state trajectory is

$$
\|x(t)\| = \sqrt{t^2 + 1}.
$$

As $t \to \infty$, $\|x(t)\| \ge t \to +\infty$.
Thus, despite the fact that $\operatorname{Re}(\lambda) = 0 \le 0$, the presence of the non-trivial off-diagonal coupling 1 in the Jordan block produces an unbounded secular polynomial growth $\mathcal{O}(t)$, demonstrating that the system is unstable (not stable in the sense of Lyapunov).

2. Part (b): Complex Eigenvalues with $\operatorname{Re}(\lambda) = 0$ and Real Block Jordan Form:
Now consider a system with a non-trivial Jordan block corresponding to purely imaginary eigenvalues $\lambda = \pm i \omega$ with $\omega > 0$. The real block Jordan form is the $4 \times 4$ matrix

$$
J_i = \begin{bmatrix} 0 & \omega & 1 & 0 \\ -\omega & 0 & 0 & 1 \\ 0 & 0 & 0 & \omega \\ 0 & 0 & -\omega & 0 \end{bmatrix}.
$$

Partition $J_i$ into $2 \times 2$ blocks:

$$
J_i = \begin{bmatrix} \Omega & I_2 \\ 0 & \Omega \end{bmatrix}, \qquad \Omega = \begin{bmatrix} 0 & \omega \\ -\omega & 0 \end{bmatrix}, \quad I_2 = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}.
$$

Decompose $J_i = D + N$, where

$$
D = \begin{bmatrix} \Omega & 0 \\ 0 & \Omega \end{bmatrix}, \qquad N = \begin{bmatrix} 0 & I_2 \\ 0 & 0 \end{bmatrix}.
$$

Compute the block product of $D$ and $N$:

$$
D N = \begin{bmatrix} \Omega & 0 \\ 0 & \Omega \end{bmatrix} \begin{bmatrix} 0 & I_2 \\ 0 & 0 \end{bmatrix} = \begin{bmatrix} 0 & \Omega \\ 0 & 0 \end{bmatrix}, \qquad N D = \begin{bmatrix} 0 & I_2 \\ 0 & 0 \end{bmatrix} \begin{bmatrix} \Omega & 0 \\ 0 & \Omega \end{bmatrix} = \begin{bmatrix} 0 & \Omega \\ 0 & 0 \end{bmatrix}.
$$

Because $D$ and $N$ commute ($D N = N D$), the matrix exponential factorizes:

$$
e^{J_i t} = e^{Dt} e^{Nt}.
$$

Since $N^2 = \begin{bmatrix} 0 & 0 \\ 0 & 0 \end{bmatrix} = 0$, $N$ is nilpotent of index 2, so $e^{Nt} = I_4 + N t = \begin{bmatrix} I_2 & t I_2 \\ 0 & I_2 \end{bmatrix}$.
Meanwhile, $e^{Dt} = \begin{bmatrix} e^{\Omega t} & 0 \\ 0 & e^{\Omega t} \end{bmatrix}$, where $e^{\Omega t} = \begin{bmatrix} \cos(\omega t) & \sin(\omega t) \\ -\sin(\omega t) & \cos(\omega t) \end{bmatrix}$ is an orthogonal planar rotation matrix.
Multiplying the commuting factors gives

$$
e^{J_i t} = \begin{bmatrix} e^{\Omega t} & 0 \\ 0 & e^{\Omega t} \end{bmatrix} \begin{bmatrix} I_2 & t I_2 \\ 0 & I_2 \end{bmatrix} = \begin{bmatrix} e^{\Omega t} & t e^{\Omega t} \\ 0 & e^{\Omega t} \end{bmatrix}.
$$

Choose the initial condition $x(0) = \begin{bmatrix} 0 \\ 0 \\ 1 \\ 0 \end{bmatrix}$. The resulting state trajectory is

$$
x(t) = e^{J_i t} x(0) = \begin{bmatrix} e^{\Omega t} & t e^{\Omega t} \\ 0 & e^{\Omega t} \end{bmatrix} \begin{bmatrix} 0 \\ 0 \\ 1 \\ 0 \end{bmatrix} = \begin{bmatrix} t e^{\Omega t} \begin{bmatrix} 1 \\ 0 \end{bmatrix} \\ e^{\Omega t} \begin{bmatrix} 1 \\ 0 \end{bmatrix} \end{bmatrix} = \begin{bmatrix} t \cos(\omega t) \\ -t \sin(\omega t) \\ \cos(\omega t) \\ -\sin(\omega t) \end{bmatrix}.
$$

Evaluating the Euclidean norm of this state vector:

$$
\|x(t)\| = \sqrt{(t \cos(\omega t))^2 + (-t \sin(\omega t))^2 + \cos^2(\omega t) + (-\sin(\omega t))^2} = \sqrt{t^2 (\cos^2(\omega t) + \sin^2(\omega t)) + (\cos^2(\omega t) + \sin^2(\omega t))} = \sqrt{t^2 + 1}.
$$

As $t \to \infty$, $\|x(t)\| = \sqrt{t^2 + 1} \to +\infty$.
The solution represents an oscillatory motion whose amplitude grows linearly with time ($t \cos(\omega t)$ and $t \sin(\omega t)$), which is the classical state-space manifestation of secular resonance caused by a non-diagonal Jordan block at imaginary eigenvalues. This proves that linear systems with non-diagonal Jordan blocks on the imaginary axis are always unstable.

### 1.37.hard

**Answer:**
Consider the transcriptional regulation circuit with negative feedback (self-repression) for $m, p \ge 0$:

$$
\frac{dm}{dt} = \frac{\alpha}{1 + k p^2} + \alpha_0 - \gamma m - u, \qquad \frac{dp}{dt} = \beta m - \delta p,
$$

where $\alpha, \alpha_0, k, \gamma, \beta, \delta > 0$ are positive rate constants and $u$ is an input disturbance.

1. Equilibrium Points:
Under nominal disturbance $u = 0$, the equilibrium conditions $\frac{dm}{dt} = 0$ and $\frac{dp}{dt} = 0$ require

$$
m^* = \frac{\delta}{\beta} p^*, \qquad \gamma m^* = \frac{\alpha}{1 + k (p^*)^2} + \alpha_0.
$$

Substituting $m^*$ into the mRNA equation gives

$$
\frac{\gamma \delta}{\beta} p^* = \frac{\alpha}{1 + k (p^*)^2} + \alpha_0.
$$

Define $\kappa := \frac{\gamma \delta}{\beta} > 0$ and the nullcline discrepancy function

$$
h(p) := \kappa p - \frac{\alpha}{1 + k p^2} - \alpha_0.
$$

Evaluating $h(p)$ at the boundary and infinity:

$$
h(0) = -\alpha - \alpha_0 < 0, \qquad \lim_{p \to \infty} h(p) = +\infty.
$$

Differentiating $h(p)$ with respect to $p$:

$$
h'(p) = \kappa + \frac{2 k \alpha p}{(1 + k p^2)^2}.
$$

Because all parameters and $p$ are non-negative, $h'(p) \ge \kappa > 0$ for all $p \ge 0$.
Since $h(p)$ is strictly monotonically increasing on $[0, \infty)$, the Intermediate Value Theorem and monotonicity guarantee that $h(p) = 0$ has a unique positive real solution $p^* > 0$. Clearing denominators yields the unique positive root of the cubic polynomial:

$$
\kappa k p^3 - \alpha_0 k p^2 + \kappa p - (\alpha + \alpha_0) = 0.
$$

Therefore, there is a unique equilibrium point given by $(m^*, p^*) = \left(\frac{\delta}{\beta} p^*, p^*\right)$.

2. Linearized Dynamics and Local Stability:
Define the state perturbations $x_1 = m - m^*, x_2 = p - p^*$, and input perturbation $\Delta u = u - 0 = u$. The linearized system is

$$
\begin{bmatrix} \dot{x}_1 \\ \dot{x}_2 \end{bmatrix} = A \begin{bmatrix} x_1 \\ x_2 \end{bmatrix} + B u,
$$

where

$$
A = \begin{bmatrix} -\gamma & -\sigma \\ \beta & -\delta \end{bmatrix}, \qquad B = \begin{bmatrix} -1 \\ 0 \end{bmatrix},
$$

with the positive feedback sensitivity parameter

$$
\sigma := -\left. \frac{\partial \dot{m}}{\partial p} \right|_{p^*} = \frac{2 k \alpha p^*}{(1 + k (p^*)^2)^2} > 0.
$$

The trace and determinant of the Jacobian matrix $A$ are:

$$
\operatorname{tr}(A) = -(\gamma + \delta) < 0,
$$

$$
\det(A) = (-\gamma)(-\delta) - (-\sigma)(\beta) = \gamma \delta + \beta \sigma > 0.
$$

Because all parameters $\gamma, \delta, \beta, \sigma > 0$ are positive, $\operatorname{tr}(A) < 0$ and $\det(A) > 0$ hold unconditionally.
The characteristic polynomial is

$$
\det(sI - A) = s^2 + (\gamma + \delta)s + (\gamma \delta + \beta \sigma) = 0.
$$

By the Routh-Hurwitz criterion, all roots have strictly negative real parts: $\operatorname{Re}(\lambda_{1, 2}) < 0$. Therefore, the unique equilibrium point is unconditionally locally asymptotically stable.

3. Linearized Step Response to Disturbance $u(t) = U \cdot 1(t)$:
Taking the Laplace transform with zero initial conditions ($x(0) = 0$):

$$
X(s) = (sI - A)^{-1} B \frac{U}{s}.
$$

Evaluating the resolvent $(sI - A)^{-1}$:

$$
(sI - A)^{-1} = \frac{1}{s^2 + (\gamma + \delta)s + (\gamma \delta + \beta \sigma)} \begin{bmatrix} s + \delta & -\sigma \\ \beta & s + \gamma \end{bmatrix}.
$$

Multiplying by $B = \begin{bmatrix} -1 \\ 0 \end{bmatrix}$ yields

$$
X(s) = -\frac{U}{s \left( s^2 + (\gamma + \delta)s + (\gamma \delta + \beta \sigma) \right)} \begin{bmatrix} s + \delta \\ \beta \end{bmatrix}.
$$

The steady-state response follows from the Final Value Theorem ($s \to 0$):

$$
x_1(\infty) = \lim_{s \to 0} s X_1(s) = -\frac{\delta U}{\gamma \delta + \beta \sigma} = -\frac{\delta U}{\det(A)},
$$

$$
x_2(\infty) = \lim_{s \to 0} s X_2(s) = -\frac{\beta U}{\gamma \delta + \beta \sigma} = -\frac{\beta U}{\det(A)}.
$$

In the time domain, depending on the damping ratio $\zeta = \frac{\gamma + \delta}{2\sqrt{\gamma \delta + \beta \sigma}}$:
- Underdamped regime ($\zeta < 1$, natural frequency $\omega_n = \sqrt{\gamma \delta + \beta \sigma}$, damped frequency $\omega_d = \sqrt{\omega_n^2 - \zeta^2 \omega_n^2}$):

$$
x_2(t) = -\frac{\beta U}{\det(A)} \left[ 1 - e^{-\zeta \omega_n t} \left( \cos(\omega_d t) + \frac{\zeta \omega_n}{\omega_d} \sin(\omega_d t) \right) \right],
$$

$$
x_1(t) = \frac{1}{\beta} \left( \frac{dx_2}{dt} + \delta x_2(t) \right) = -\frac{U}{\det(A)} \left[ \delta - e^{-\zeta \omega_n t} \left( \delta \cos(\omega_d t) + \frac{\delta \zeta \omega_n - \omega_n^2}{\omega_d} \sin(\omega_d t) \right) \right].
$$

- Overdamped regime ($\zeta > 1$, distinct real poles $\lambda_1, \lambda_2 = -\zeta \omega_n \pm \sqrt{\zeta^2 - 1}\omega_n < 0$):

$$
x_2(t) = -\frac{\beta U}{\det(A)} \left[ 1 - \frac{\lambda_2 e^{\lambda_1 t} - \lambda_1 e^{\lambda_2 t}}{\lambda_2 - \lambda_1} \right],
$$

$$
x_1(t) = -\frac{U}{\det(A)} \left[ \delta - \frac{(\lambda_1 + \delta)\lambda_2 e^{\lambda_1 t} - (\lambda_2 + \delta)\lambda_1 e^{\lambda_2 t}}{\lambda_2 - \lambda_1} \right].
$$

In both cases, a positive disturbance $U > 0$ reduces mRNA synthesis, driving both mRNA and protein levels to lower steady-state values with negative deviations proportional to $U$.

### 1.38.hard

**Answer:**
Consider the linear time-invariant system with constant input disturbance $d \in \mathbb{R}$:

$$
\dot{x} = A x + B u + F d, \qquad y = C x,
$$

where $x \in \mathbb{R}^n$, $u \in \mathbb{R}$, $y \in \mathbb{R}$, and $d \in \mathbb{R}$ is an unknown constant scalar disturbance. The pair $(A, B)$ is stabilizable, $A$ is non-singular ($\det(A) \neq 0$), and the DC gain numerator satisfies $C A^{-1} B \neq 0$. An integral state $\eta \in \mathbb{R}$ is introduced via the dynamics

$$
\dot{\eta} = -y = -C x.
$$

The augmented state vector $x_e := \begin{bmatrix} x \\ \eta \end{bmatrix} \in \mathbb{R}^{n+1}$ satisfies the augmented state-space equations

$$
\dot{x}_e = \tilde{A} x_e + \tilde{B} u + \tilde{F} d,
$$

where

$$
\tilde{A} = \begin{bmatrix} A & 0 \\ -C & 0 \end{bmatrix}, \qquad \tilde{B} = \begin{bmatrix} B \\ 0 \end{bmatrix}, \qquad \tilde{F} = \begin{bmatrix} F \\ 0 \end{bmatrix}.
$$

1. Stabilizability of the Augmented System $(\tilde{A}, \tilde{B})$:
By the Popov-Belevitch-Hautus (PBH) rank criterion, the augmented pair $(\tilde{A}, \tilde{B})$ is stabilizable if and only if

$$
\operatorname{rank} \begin{bmatrix} s I_{n+1} - \tilde{A} & \tilde{B} \end{bmatrix} = n + 1 \quad \forall s \in \mathbb{C} \text{ with } \operatorname{Re}(s) \ge 0.
$$

Writing out the PBH matrix:

$$
\begin{bmatrix} s I_{n+1} - \tilde{A} & \tilde{B} \end{bmatrix} = \begin{bmatrix} s I_n - A & 0 & B \\ C & s & 0 \end{bmatrix}.
$$

- For $s \neq 0$ with $\operatorname{Re}(s) \ge 0$:
Since $(A, B)$ is stabilizable, $\operatorname{rank}\begin{bmatrix} s I_n - A & B \end{bmatrix} = n$. The $(n+1)$-th row has the non-zero entry $s \neq 0$ in the $(n+1)$-th column, while the first $n$ rows have zero in that column. Therefore, the $(n+1)$-th row is linearly independent of the first $n$ rows, guaranteeing that the rank is $n + 1$.
- At $s = 0$ (the integrator pole on the imaginary axis):
Setting $s = 0$, the $(n+1)$-th column is entirely zero:

$$
\begin{bmatrix} 0 \cdot I - \tilde{A} & \tilde{B} \end{bmatrix} = \begin{bmatrix} -A & 0 & B \\ C & 0 & 0 \end{bmatrix}.
$$

The rank of this matrix equals the rank of the $(n+1) \times (n+1)$ submatrix obtained by deleting the zero column:

$$
M_0 := \begin{bmatrix} -A & B \\ C & 0 \end{bmatrix} \in \mathbb{R}^{(n+1) \times (n+1)}.
$$

Because $A$ is non-singular, we compute the determinant of $M_0$ using Schur's complement formula for block matrices:

$$
\det(M_0) = \det(-A) \cdot \det\left( 0 - C (-A)^{-1} B \right) = (-1)^n \det(A) \cdot \left( C A^{-1} B \right).
$$

By hypothesis, $A$ is non-singular ($\det(A) \neq 0$) and $C A^{-1} B \neq 0$. Thus:

$$
\det(M_0) \neq 0 \implies \operatorname{rank}(M_0) = n + 1.
$$

Hence $\operatorname{rank}\begin{bmatrix} -\tilde{A} & \tilde{B} \end{bmatrix} = n + 1$. The PBH test is satisfied for all $s$ in the closed right half-plane, proving that the augmented system $(\tilde{A}, \tilde{B})$ is stabilizable.
Consequently, there exists a state feedback gain vector $\tilde{K} = \begin{bmatrix} K & -k_I \end{bmatrix}$ such that the closed-loop matrix

$$
A_{cl} := \tilde{A} - \tilde{B} \tilde{K} = \begin{bmatrix} A - B K & B k_I \\ -C & 0 \end{bmatrix}
$$

is strictly Hurwitz (all eigenvalues have $\operatorname{Re}(\lambda) < 0$).

2. Asymptotic Disturbance Rejection ($y(t) \to 0$ for every constant $d$):
Apply the feedback control law $u = -\tilde{K} x_e = -K x + k_I \eta$. The closed-loop system is

$$
\dot{x}_e = A_{cl} x_e + \tilde{F} d.
$$

Because $A_{cl}$ is Hurwitz and $d$ is constant, the linear system possesses a unique, globally asymptotically stable equilibrium point $x_e^* = \begin{bmatrix} x^* \\ \eta^* \end{bmatrix} = -A_{cl}^{-1} \tilde{F} d$.
At this equilibrium, the time derivatives vanish:

$$
\dot{x}_e^* = \begin{bmatrix} \dot{x}^* \\ \dot{\eta}^* \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}.
$$

In particular, the bottom row of the state equation gives

$$
\dot{\eta}^* = -y^* = -C x^* = 0 \implies y^* = 0.
$$

Since $A_{cl}$ is Hurwitz, every closed-loop trajectory converges exponentially to $x_e^*$ regardless of the initial conditions:

$$
\lim_{t \to \infty} x_e(t) = x_e^* \implies \lim_{t \to \infty} y(t) = C x^* = y^* = 0.
$$

The steady-state input $u^* = -K x^* + k_I \eta^*$ satisfies $0 = A x^* + B u^* + F d$. Multiplying by $C A^{-1}$ yields

$$
0 = C x^* + (C A^{-1} B) u^* + C A^{-1} F d = (C A^{-1} B) u^* + C A^{-1} F d.
$$

Because $C A^{-1} B \neq 0$, the integrator uniquely converges to $\eta^* = \frac{1}{k_I}(u^* + K x^*)$ with $u^* = -\frac{C A^{-1} F d}{C A^{-1} B}$, perfectly canceling the disturbance effect on the output.

### 1.39.hard

**Answer:**
Consider the bicycle dynamics with lean angle $\varphi$, steering angle $\delta$, forward velocity $v_0$, and physical constants $J \approx m h^2$ and $D = m a h$, where $a$ is the longitudinal offset of the center of mass from the rear axle, $b$ is the wheelbase, and $h$ is the height of the center of mass.

1. Model Derivation for Rear-Wheel Steering:
Substituting $J = m h^2$ and $D = m a h$ into the bicycle equation and using the small-angle approximation $\sin\varphi \approx \varphi$:

$$
m h^2 \frac{d^2\varphi}{dt^2} - \frac{m a h v_0}{b} \frac{d\delta}{dt} = m g h \varphi + \frac{m v_0^2 h}{b} \delta.
$$

Dividing through by $m h^2$ yields the forward-steered lean equation:

$$
\frac{d^2\varphi}{dt^2} = \frac{g}{h} \varphi + \frac{a v_0}{b h} \frac{d\delta}{dt} + \frac{v_0^2}{b h} \delta.
$$

The rear-wheel-steered model is obtained by reversing the forward velocity ($v_0 \to -v_0$):

$$
\frac{d^2\varphi}{dt^2} = \frac{g}{h} \varphi - \frac{a v_0}{b h} \frac{d\delta}{dt} + \frac{v_0^2}{b h} \delta.
$$

Choosing the state vector $x = \begin{bmatrix} \varphi \\ \dot{\varphi} \\ \delta \end{bmatrix} \in \mathbb{R}^3$ and steering velocity control input $u = \frac{d\delta}{dt} \in \mathbb{R}$, the state equations are

$$
\frac{d}{dt}\begin{bmatrix} \varphi \\ \dot{\varphi} \\ \delta \end{bmatrix} = \begin{bmatrix} 0 & 1 & 0 \\ \frac{g}{h} & 0 & \frac{v_0^2}{b h} \\ 0 & 0 & 0 \end{bmatrix} \begin{bmatrix} \varphi \\ \dot{\varphi} \\ \delta \end{bmatrix} + \begin{bmatrix} 0 \\ -\frac{a v_0}{b h} \\ 1 \end{bmatrix} u.
$$

Let $A = \begin{bmatrix} 0 & 1 & 0 \\ \frac{g}{h} & 0 & \frac{v_0^2}{b h} \\ 0 & 0 & 0 \end{bmatrix}$ and $B = \begin{bmatrix} 0 \\ -\frac{a v_0}{b h} \\ 1 \end{bmatrix}$.

2. Reachability Matrix and Reachability Condition:
The reachability matrix $W_r = \begin{bmatrix} B & A B & A^2 B \end{bmatrix}$ is

$$
W_r = \begin{bmatrix} 0 & -\frac{a v_0}{b h} & \frac{v_0^2}{b h} \\ -\frac{a v_0}{b h} & \frac{v_0^2}{b h} & -\frac{g a v_0}{b h^2} \\ 1 & 0 & 0 \end{bmatrix}.
$$

Expanding the determinant along the third row:

$$
\det(W_r) = 1 \cdot \left[ \left(-\frac{a v_0}{b h}\right)\left(-\frac{g a v_0}{b h^2}\right) - \left(\frac{v_0^2}{b h}\right)^2 \right] = \frac{g a^2 v_0^2}{b^2 h^3} - \frac{v_0^4}{b^2 h^2} = \frac{v_0^2}{b^2 h^2} \left( \frac{g a^2}{h} - v_0^2 \right).
$$

For signed velocity the complete exceptional set is $v_0\in\{0,+a\sqrt{g/h},-a\sqrt{g/h}\}$. At the negative critical velocity only the stable lean mode is unreachable, so the system remains stabilizable. The system is reachable if and only if $\det(W_r) \neq 0$. Restricting to forward velocities $v_0\ge0$, the system is completely reachable for all forward velocities $v_0$ except:
- Case 1 ($v_0 = 0$): Stationary bicycle.
- Case 2 ($v_0 = a \sqrt{\frac{g}{h}}$): Critical velocity.

3. Explanation of Cases Where the System is Not Reachable:
- Case 1 ($v_0 = 0$, Stationary):
When $v_0 = 0$, $\det(W_r) = 0$ and $\operatorname{rank}(W_r) = 1$. The state matrix gives $\ddot{\varphi} = \frac{g}{h}\varphi$, while steering angle $\delta$ produces zero centrifugal acceleration ($v_0^2 / (bh) = 0$) and zero gyroscopic/reaction coupling ($-av_0/(bh) = 0$). The lean angle $\varphi$ is completely decoupled from the steering input $u$, so the unstable open-loop lean mode $s = +\sqrt{g/h}$ cannot be controlled.
- Case 2 ($v_0 = v_{crit} := a \sqrt{\frac{g}{h}}$, Critical Velocity):
When $v_0 = a \sqrt{g/h}$, $\det(W_r) = 0$ and $\operatorname{rank}(W_r) = 2 < 3$.
To understand the loss of reachability, consider the transfer function from steering angle $\delta$ to lean angle $\varphi$:

$$
P(s) = \frac{\frac{v_0^2}{b h} - \frac{a v_0}{b h} s}{s^2 - \frac{g}{h}} = -\frac{a v_0}{b h} \frac{s - \frac{v_0}{a}}{s^2 - \frac{g}{h}}.
$$

The open-loop poles are at $s = \pm \sqrt{\frac{g}{h}}$, where $s = +\sqrt{\frac{g}{h}}$ is an unstable right half-plane pole.
The system transmission zero is located at

$$
z = \frac{v_0}{a}.
$$

Evaluating the transmission zero at the critical speed $v_0 = a \sqrt{\frac{g}{h}}$:

$$
z = \frac{a \sqrt{g/h}}{a} = \sqrt{\frac{g}{h}}.
$$

The non-minimum phase zero at $z = \sqrt{g/h}$ exactly coincides with and cancels the unstable pole at $s = +\sqrt{g/h}$!
In control theory, an unstable pole-zero cancellation renders the unstable modal coordinate completely unobservable or unreachable from the input. Because of this cancellation the steering input has no influence on the unstable falling mode $e^{\sqrt{g/h}\,t}$: that mode is unreachable, so at this speed the rear-steered bicycle is not even stabilizable by any feedback.
- Note on $a = 0$: If the center of mass is located directly above the rear contact point ($a = 0$), $v_{crit} = 0$, so the system is reachable for all non-zero velocities $v_0 \neq 0$.

### 1.40.hard

**Answer:**
No. A prescribed non-zero angle $\theta = \theta_0 \neq 0$ cannot occur as an equilibrium of the full state $(x, \dot{x}, \theta, \dot{\theta})$ with constant cart position and zero velocities under a constant input. The only maintainable equilibria correspond to the vertical rest position $\theta = 0$ (the $-\theta$ term is restoring, so this is the hanging position, not an inverted one) with $u = 0$ at an arbitrary stationary cart position $x = x_0$.

1. Definition of Equilibrium for the Full State:
Let the full state vector be $X = \begin{bmatrix} x & \dot{x} & \theta & \dot{\theta} \end{bmatrix}^T = \begin{bmatrix} x_1 & x_2 & x_3 & x_4 \end{bmatrix}^T \in \mathbb{R}^4$.
The normalized equations of motion are

$$
\frac{d^2 x}{dt^2} = u, \qquad \frac{d^2 \theta}{dt^2} = -\theta + u.
$$

By definition, an equilibrium state $X^* = \begin{bmatrix} x^* & v_c^* & \theta^* & \omega_p^* \end{bmatrix}^T$ under a constant control input $u = u_0 \in \mathbb{R}$ requires all state time derivatives to vanish identically:

$$
\frac{dX}{dt} = 0 \implies \dot{x} = 0, \quad \ddot{x} = 0, \quad \dot{\theta} = 0, \quad \ddot{\theta} = 0.
$$

In particular, the problem explicitly requires constant cart position ($x(t) \equiv x_0$) and zero cart and pendulum velocities ($v_c^* = \dot{x} = 0$, $\omega_p^* = \dot{\theta} = 0$).

2. Justification Using Both Equations:

From the Cart Equation ($\ddot{x} = u$):
Since the cart position must remain constant ($x(t) \equiv x_0$), the cart acceleration is identically zero:

$$
\frac{d^2 x}{dt^2} = 0.
$$

Substituting this into the cart dynamic equation forces the control input to be strictly zero:

$$
u_0 = \frac{d^2 x}{dt^2} = 0.
$$

Thus, maintaining a stationary cart position uniquely determines the input: $u = 0$.

From the Pendulum Equation ($\ddot{\theta} = -\theta + u$):
For the pendulum angle to remain at a constant equilibrium value $\theta(t) \equiv \theta_0$, its angular velocity and angular acceleration must vanish:

$$
\dot{\theta} = 0 \implies \frac{d^2 \theta}{dt^2} = 0.
$$

Substituting $\ddot{\theta} = 0$ into the pendulum dynamic equation yields

$$
0 = -\theta_0 + u_0 \implies \theta_0 = u_0.
$$

3. Algebraic Contradiction:
Equating the input requirements from the two equations:
The cart equation requires $u_0 = 0$.
The pendulum equation requires $\theta_0 = u_0$.
Consequently:

$$
\theta_0 = u_0 = 0.
$$

If $\theta_0 \neq 0$ is prescribed, we obtain the direct contradiction:

$$
0 = u_0 = \theta_0 \neq 0,
$$

which has no solution.

4. Physical Interpretation:
In order to hold a pendulum tilted at a non-zero angle $\theta_0 \neq 0$, the pendulum requires a non-zero constant input $u = \theta_0 \neq 0$ to provide the horizontal fictitious/inertial force balancing the restoring force $-\theta_0$. However, applying a constant non-zero input $u = \theta_0 \neq 0$ drives the cart with constant acceleration $\ddot{x} = \theta_0 \neq 0$. The resulting trajectory has linearly increasing velocity $\dot{x}(t) = \theta_0 t$ and quadratically increasing position $x(t) = \frac{1}{2}\theta_0 t^2 + x_0$. Because continuously accelerating trajectories do not have constant position and zero velocity, they do not constitute an equilibrium of the full state $(x, \dot{x}, \theta, \dot{\theta})$.

Therefore, $\theta = \theta_0 \neq 0$ cannot be maintained as an equilibrium of the full state under any constant input.

### 1.41.hard

**Answer:**
For the given system $\dot{x} = Ax + Bu$ with state feedback control law $u = -k_1 x_1 - k_2 x_2 + k_r r$, the closed-loop eigenvalues cannot be assigned arbitrarily. Specifically, the closed-loop characteristic polynomial is constrained to be of the form

$$
\det(sI - (A - BK)) = s(s + k_1) = s^2 + k_1 s + 0
$$

for all possible state feedback gains $k_1, k_2 \in \mathbb{R}$. This implies that:

1. One eigenvalue is fixed at $\lambda = 0$ and cannot be shifted by any choice of $k_1$ and $k_2$.
2. The constant term of the characteristic polynomial is identically zero ($a_2 = 0$), so no pair of eigenvalues whose product is nonzero can ever be assigned.
3. In particular, it is impossible to assign arbitrary complex conjugate pairs or place both eigenvalues in the open left half-plane (meaning the system cannot be made strictly asymptotically stable via state feedback).

Proof:
Let the state feedback gain matrix be $K = [\, k_1 \quad k_2 \,]$. The closed-loop system matrix is

$$
A_{\text{cl}} = A - BK = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix} - \begin{bmatrix} 1 \\ 0 \end{bmatrix} \begin{bmatrix} k_1 & k_2 \end{bmatrix} = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix} - \begin{bmatrix} k_1 & k_2 \\ 0 & 0 \end{bmatrix} = \begin{bmatrix} -k_1 & 1 - k_2 \\ 0 & 0 \end{bmatrix}.
$$

The characteristic polynomial of $A_{\text{cl}}$ is given by the determinant

$$
\det(sI - A_{\text{cl}}) = \det \begin{bmatrix} s + k_1 & -(1 - k_2) \\ 0 & s \end{bmatrix} = (s + k_1) s - 0 \cdot (-(1 - k_2)) = s(s + k_1).
$$

The roots of this polynomial are the closed-loop eigenvalues:

$$
\lambda_1 = 0, \qquad \lambda_2 = -k_1.
$$

Since $\lambda_1 = 0$ independently of $k_1$ and $k_2$, the eigenvalue at the origin is completely invariant under state feedback. Thus, arbitrary eigenvalue assignment is impossible.

System-Theoretic Explanation:
The impossibility of assigning arbitrary eigenvalues stems from the fact that the pair $(A, B)$ is not reachable. The reachability matrix is

$$
W_r = [\, B \quad AB \,] = \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix},
$$

which has $\operatorname{rank}(W_r) = 1 < 2$. The second state equation is $\dot{x}_2 = 0$, meaning $x_2(t) = x_2(0)$ is a constant uncontrollable mode unaffected by the input $u(t)$. By Kalman reachability decomposition, the mode associated with $x_2$ corresponds to the uncontrollable eigenvalue $\lambda = 0$, which remains unchanged under any linear state feedback law $u = -Kx + k_r r$.

### 1.42.hard

**Answer:**
1. Proof that $\lambda(A) = 0$ for a diagonalizable matrix $A$:
Let $A \in \mathbb{R}^{n \times n}$ have characteristic polynomial

$$
\lambda(s) = \det(sI - A) = s^n + a_1 s^{n-1} + \cdots + a_{n-1} s + a_n.
$$

By assumption, $A$ can be diagonalized. Therefore, there exists an invertible modal matrix $T \in \mathbb{C}^{n \times n}$ and a diagonal matrix $\Lambda \in \mathbb{C}^{n \times n}$ such that

$$
A = T \Lambda T^{-1}, \qquad \Lambda = \operatorname{diag}(\lambda_1, \lambda_2, \dots, \lambda_n),
$$

where $\lambda_1, \dots, \lambda_n$ are the eigenvalues of $A$.
For any nonnegative integer power $j \ge 0$, the power of $A$ satisfies

$$
A^j = (T \Lambda T^{-1})^j = T \Lambda^j T^{-1}.
$$

Substituting this into the matrix polynomial $\lambda(A)$ and using linearity gives

$$
\lambda(A) = A^n + a_1 A^{n-1} + \cdots + a_{n-1} A + a_n I = \sum_{j=0}^n a_{n-j} T \Lambda^j T^{-1} = T \left( \sum_{j=0}^n a_{n-j} \Lambda^j \right) T^{-1} = T \lambda(\Lambda) T^{-1},
$$

where $a_0 = 1$.
Because $\Lambda$ is diagonal, any polynomial of $\Lambda$ is obtained by applying the scalar polynomial to each diagonal entry:

$$
\lambda(\Lambda) = \operatorname{diag}(\lambda(\lambda_1), \lambda(\lambda_2), \dots, \lambda(\lambda_n)).
$$

By definition of the characteristic polynomial, each eigenvalue $\lambda_i$ is a root of $\lambda(s) = 0$, so $\lambda(\lambda_i) = 0$ for all $i = 1, 2, \dots, n$. Consequently,

$$
\lambda(\Lambda) = \operatorname{diag}(0, 0, \dots, 0) = 0_{n \times n}.
$$

Multiplying by $T$ and $T^{-1}$ yields

$$
\lambda(A) = T \cdot 0_{n \times n} \cdot T^{-1} = 0_{n \times n}.
$$

2. Rewriting $A^k$, $k \ge n$, using powers of $A$ of order less than $n$:
For any integer $k \ge n$, consider the monomial scalar polynomial $p(s) = s^k$. By Euclidean polynomial division of $s^k$ by the monic degree-$n$ polynomial $\lambda(s)$, there exist unique polynomials $q(s)$ and $r(s)$ such that

$$
s^k = q(s) \lambda(s) + r(s),
$$

where the quotient $q(s)$ has degree $k - n$, and the remainder $r(s)$ has degree at most $n - 1$:

$$
r(s) = c_{n-1} s^{n-1} + c_{n-2} s^{n-2} + \cdots + c_1 s + c_0.
$$

Evaluating this polynomial identity at the matrix $A$:

$$
A^k = q(A) \lambda(A) + r(A).
$$

Since $\lambda(A) = 0_{n \times n}$ by the Cayley-Hamilton theorem proven above, the first term vanishes:

$$
A^k = q(A) \cdot 0_{n \times n} + r(A) = r(A) = \sum_{j=0}^{n-1} c_j A^j.
$$

Alternatively, by induction:
For $k = n$, the relation $\lambda(A) = 0$ directly yields

$$
A^n = -a_1 A^{n-1} - a_2 A^{n-2} - \cdots - a_n I,
$$

which is a linear combination of powers of $A$ of order at most $n-1$.
Multiplying both sides by $A$ yields $A^{n+1}$ expressed in terms of $A^n, A^{n-1}, \dots, A$; substituting the expression for $A^n$ again reduces $A^{n+1}$ to $\operatorname{span}\{I, A, \dots, A^{n-1}\}$. Repeating this inductively for any $k \ge n$ establishes that $A^k \in \operatorname{span}\{I, A, A^2, \dots, A^{n-1}\}$, which consists entirely of powers of $A$ of order strictly less than $n$.

### 1.43.hard

**Answer:**
1. Verification of Open-Loop Poles:
The open-loop system matrix $A$ has characteristic polynomial

$$
\det(sI - A) = s^2 \left( s^2 + \frac{1}{10} s + 1 \right) = s^4 + 0.1 s^3 + s^2.
$$

The open-loop poles are the roots of this polynomial:
- A double pole at the origin: $s_1 = 0, \quad s_2 = 0$.
- A complex conjugate pole pair:

$$
s_{3,4} = -\frac{0.1}{2} \pm i \sqrt{1 - (0.05)^2} = -0.05 \pm i \sqrt{0.9975} \approx -0.05 \pm 0.9987492... i,
$$

which confirms the stated values of a double zero and approximately $-0.05 \pm 0.99875i$.

2. State Feedback and Reference Gain:
The control law is $I = -K x + k_r r$, where $K = [\, k_1 \quad k_2 \quad k_3 \quad k_4 \,]$.
The desired closed-loop poles are $-2, -1, -1 + i, -1 - i$, corresponding to the desired characteristic polynomial

$$
p_{\text{des}}(s) = (s + 2)(s + 1)(s + 1 - i)(s + 1 + i) = (s^2 + 3s + 2)(s^2 + 2s + 2) = s^4 + 5s^3 + 10s^2 + 10s + 4.
$$

Equating the coefficients of $\det(sI - (A - BK))$ to $p_{\text{des}}(s)$ gives the unique state feedback gain vector:

$$
K = \begin{bmatrix} \frac{134}{15} & \frac{1598}{45} & \frac{49}{9} & \frac{911}{9} \end{bmatrix} \approx \begin{bmatrix} 8.9333 & 35.5111 & 5.4444 & 101.2222 \end{bmatrix}.
$$

To achieve unit steady-state gain from reference $r$ to output $y = \varphi_2 = x_2$ (with $T_d = 0$), the reference prefilter gain is

$$
k_r = - \frac{1}{C (A - BK)^{-1} B} = \frac{400}{9} \approx 44.4444.
$$

Thus, the complete control law is

$$
I = -\left( \frac{134}{15} \varphi_1 + \frac{1598}{45} \varphi_2 + \frac{49}{9} \omega_1 + \frac{911}{9} \omega_2 \right) + \frac{400}{9} r.
$$

3. Simulation Narrative ($0 \le t \le 30$):
Simulating from zero initial conditions $x(0) = 0$:
- For $0 \le t < 10$: Under the unit reference step $r(t) = 1$ ($T_d = 0$), the load angle $y(t) = \varphi_2(t)$ rises smoothly, reaching $50\%$ of steady state at $t \approx 2.27$ s (10-90% rise from $t \approx 1.09$ s to $t \approx 3.87$ s) and displaying a well-damped transient without overshoot. By $t = 9.9$ s, the output settles to $y(9.9) \approx 0.9997 \approx 1.000$, achieving unit tracking within $0.03\%$.
- For $10 \le t \le 30$: At $t = 10$ s, a unit disturbance-torque step $T_d(t) = 1$ is applied at the load. Because the controller is purely proportional state feedback without integral action, the constant load disturbance induces a steady-state deflection:

$$
y_{\text{ss}} = 1 + C \left( -(A - BK)^{-1} E \right) \cdot 1 = 1 + \frac{447}{2000} = \frac{2447}{2000} = 1.2235.
$$

The transient from the disturbance settles (to within 2% of the offset) in about 4.5 seconds ($t \approx 14.5$ s) to this new steady state, reaching $y(30) \approx 1.2235$, confirming stable regulation with a constant disturbance offset of $+0.2235$ rad.

### 1.44.hard

**Answer:**
1. State-Space Realization:
With the state variables defined as $x_1 = \varphi$ and $x_2 = \dot{\varphi} - q\delta$, and input $u = \delta$, the derivatives are:

$$
\dot{x}_1 = \dot{\varphi} = x_2 + q\delta = x_2 + qu,
$$

$$
\dot{x}_2 = \ddot{\varphi} - q\dot{\delta} = (r\varphi + q\dot{\delta} + t\delta) - q\dot{\delta} = r\varphi + t\delta = rx_1 + tu.
$$

The measured tilt output is $y = \varphi = x_1$. In standard state-space form $\dot{x} = Ax + Bu$, $y = Cx + Du$:

$$
A = \begin{bmatrix} 0 & 1 \\ r & 0 \end{bmatrix}, \qquad B = \begin{bmatrix} q \\ t \end{bmatrix}, \qquad C = \begin{bmatrix} 1 & 0 \end{bmatrix}, \qquad D = 0,
$$

where $r = mgh/J > 0$, $q = Dv_0/(Jb)$, and $t = mv_0^2 h/(Jb)$.

2. Observability Determination:
The observability matrix for the two-state system is

$$
W_o = \begin{bmatrix} C \\ CA \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ [\, 1 \quad 0 \,] \begin{bmatrix} 0 & 1 \\ r & 0 \end{bmatrix} \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} = I_{2 \times 2}.
$$

Because $\det(W_o) = 1 \neq 0$, the observability matrix has full rank $\operatorname{rank}(W_o) = 2$ for all parameter values. Thus, the two-state realization is strictly and unconditionally observable.

3. Effect of Zero Forward Velocity on Observability:
Zero forward velocity ($v_0 = 0$) does not change observability.
The forward velocity $v_0$ enters exclusively into the input-coupling coefficients $q = Dv_0/(Jb)$ and $t = mv_0^2 h/(Jb)$, which appear only in the input matrix $B$. The system dynamic matrix $A$ depends solely on the gravitational tilt parameter $r = mgh/J > 0$, and the output matrix $C = [\, 1 \quad 0 \,]$ is constant. Because neither $A$ nor $C$ depends on $v_0$, the observability matrix remains $W_o = I_{2 \times 2}$ with full rank 2 even when $v_0 = 0$.

4. Distinction from Loss of Reachability:
Observability is fundamentally distinct from reachability:
- Reachability governs how the input affects the state through $(A, B)$. The reachability matrix is

$$
W_r = [\, B \quad AB \,] = \begin{bmatrix} q & t \\ t & rq \end{bmatrix}, \qquad \det(W_r) = rq^2 - t^2 = \frac{v_0^2}{J^2 b^2} \left( \frac{mgh D^2}{J} - m^2 v_0^2 h^2 \right).
$$

When the bicycle is stationary ($v_0 = 0$), both input coefficients vanish identically ($q = 0, t = 0$), giving $B = [\, 0 \quad 0 \,]^T$ and $W_r = 0_{2 \times 2}$. The system completely loses reachability ($\operatorname{rank}(W_r) = 0 < 2$): steering the front wheel produces no inertial or centrifugal torque on the bicycle's roll axis when there is no forward motion.
- Observability governs how the state affects the measured output through $(A, C)$. Because the output directly measures the tilt $y = x_1 = \varphi$, and because the known input gives
  $$
  \dot y=\dot\varphi=x_2+q\delta,
  $$
  the second state is recovered as $x_2=\dot y-q\delta$. Thus both states $(x_1, x_2)$ are uniquely reconstructible from the output trajectory and known input regardless of whether the control input has any authority over the state. When $v_0=0$, $q=0$ and the shorter formula $\dot y=x_2$ is recovered.

### 1.45.hard

**Answer:**
1. Observable Compartments:
From the measurement of drug concentration in the bloodstream (compartment 2, $y = x_2$), the observable compartments are:

$$
\text{Compartments 1, 2, and 4} \quad (\text{subcutis } x_1, \text{ bloodstream } x_2, \text{ and tissue/cells } x_4).
$$

Compartments 3 (organ elimination/accumulation) and 5 (metabolic chemical inactivation/fixation) are strictly unobservable from $y = x_2$. In the system matrix $A$, columns 3 and 5 are identically zero, meaning that neither $x_3$ nor $x_5$ exerts any feedback or influence on any other compartment in the body. Consequently, columns 3 and 5 of the full $5 \times 5$ observability matrix $W_o$ are identically zero, yielding $\operatorname{rank}(W_o) = 3$.

2. Estimator Design by Eigenvalue Assignment:
Restricting the state to the observable subsystem $x_{\text{obs}} = \begin{bmatrix} x_1 & x_2 & x_4 \end{bmatrix}^T$, the subsystem matrices are

$$
A_{\text{obs}} = \begin{bmatrix} -k_1 & 0 & 0 \\ k_1 & -k_2 - k_4 & k_3 \\ 0 & k_2 & -k_3 - k_5 \end{bmatrix} = \begin{bmatrix} -0.02 & 0 & 0 \\ 0.02 & -0.105 & 0.05 \\ 0 & 0.1 & -0.055 \end{bmatrix}, \qquad B_{\text{obs}} = \begin{bmatrix} 1 \\ 0 \\ 0 \end{bmatrix}, \qquad C_{\text{obs}} = \begin{bmatrix} 0 & 1 & 0 \end{bmatrix}.
$$

The full-order Luenberger observer for this observable subsystem is

$$
\dot{\hat{x}}_{\text{obs}} = A_{\text{obs}} \hat{x}_{\text{obs}} + B_{\text{obs}} u + L (y - C_{\text{obs}} \hat{x}_{\text{obs}}), \qquad L = \begin{bmatrix} l_1 \\ l_2 \\ l_3 \end{bmatrix}.
$$

The error dynamics matrix $A_{\text{obs}} - L C_{\text{obs}}$ has characteristic polynomial

$$
\det(sI - (A_{\text{obs}} - LC_{\text{obs}})) = s^3 + (0.18 + l_2) s^2 + (0.003975 + 0.02 l_1 + 0.075 l_2 + 0.05 l_3) s + (1.55 \times 10^{-5} + 0.0011 l_1 + 0.0011 l_2 + 0.001 l_3).
$$

Equating this to the desired characteristic polynomial with eigenvalues $\{-0.03, -0.05, -0.1\}$:

$$
p_{\text{des}}(s) = (s + 0.03)(s + 0.05)(s + 0.1) = s^3 + 0.18 s^2 + 0.0095 s + 0.00015
$$

yields the unique observer gain vector:

$$
L = \begin{bmatrix} \frac{6}{175} \\ 0 \\ \frac{271}{2800} \end{bmatrix} \approx \begin{bmatrix} 0.0342857 \\ 0 \\ 0.0967857 \end{bmatrix}.
$$

Notice that $l_2 = 0$ exactly because the trace of $A_{\text{obs}}$ is $\operatorname{tr}(A_{\text{obs}}) = -0.18$, which already matches the sum of the desired observer eigenvalues $-0.03 - 0.05 - 0.10 = -0.18$.

3. Pulse-Injection Simulation Narrative ($0 \le t \le 300$):
Simulating from zero initial states $x(0) = 0$ and zero initial estimate $\hat{x}_{\text{obs}}(0) = 0$, with pulse input $u(t) = 1$ for $0 \le t < 10$ and $u(t) = 0$ for $t \ge 10$:
- During the injection phase ($0 \le t \le 10$): Drug enters subcutis compartment 1, causing $x_1(t)$ to rise to a peak of approximately $x_1(10) \approx 9.06$. Concentrations in the bloodstream ($x_2$) and tissues ($x_4$) begin rising with a characteristic pharmacokinetic delay.
- Post-injection clearance phase ($10 \le t \le 300$): For $t > 10$, $u(t) = 0$. The subcutaneous depot $x_1(t)$ slowly releases drug into the blood, decaying as $e^{-0.02(t-10)}$. Bloodstream concentration $x_2(t)$ reaches its maximum of $x_{2,\max} \approx 2.28$ around $t \approx 81$, followed by slow elimination into compartments 3 and 5. The observable subsystem has eigenvalues $-0.155$, $-0.02$ and $-0.005$, so the blood and tissue concentrations decay only slowly (dominant mode $e^{-0.005 t}$) and have not decayed to zero by $t = 300$: $x_1(300) \approx 0.027$, $x_2(300) \approx 1.007$, $x_3(300) \approx 2.53$, $x_4(300) \approx 2.007$, $x_5(300) \approx 4.42$ (the total amount stays equal to the injected dose $10$).
- Estimator performance: Because the observer starts from the true initial conditions ($\hat{x}_{\text{obs}}(0) = x_{\text{obs}}(0) = 0$), the estimation error is identically zero and the estimator tracks the true observable concentrations exactly (numerically $\|\hat{x}_{\text{obs}}(t) - x_{\text{obs}}(t)\| < 10^{-14}$). For a nonzero initial estimation error, the error decays to zero with the slowest mode $e^{-0.03 t}$; for example, with initial estimate error $0.5$ in each observable state the error norm falls below $10^{-4}$ at $t \approx 268$ and is about $3.9 \times 10^{-5}$ at $t = 300$.

### 1.46.hard

**Answer:**
1. Trajectory Generator and Desired State Synthesis:
Let the desired load angle trajectory $y_m(t) = \varphi_{2,d}(t)$ be generated by the stable 3rd-order reference model

$$
y_m^{(3)} + 2.5\omega_m \ddot{y}_m + 2.5\omega_m^2 \dot{y}_m + \omega_m^3 y_m = \omega_m^3 r, \qquad \omega_m > 0.
$$

From the load dynamics $J_2 \ddot{\varphi}_2 + c(\dot{\varphi}_2 - \dot{\varphi}_1) + k(\varphi_2 - \varphi_1) = 0$ with $T_d = 0$, the desired motor position $\varphi_{1,d}$ and motor velocity $\dot{\varphi}_{1,d}$ are uniquely determined by

$$
c \dot{\varphi}_{1,d} + k \varphi_{1,d} = J_2 \ddot{y}_m + c \dot{y}_m + k y_m.
$$

In the Laplace domain, the motor position is generated by filtering $Y_m(s)$:

$$
\Phi_{1,d}(s) = \frac{J_2 s^2 + c s + k}{c s + k} Y_m(s) = Y_m(s) + \frac{J_2 s^2}{c s + k} Y_m(s).
$$

Adding the motor equation $J_1 \ddot{\varphi}_{1,d} + c(\dot{\varphi}_{1,d} - \dot{\varphi}_{2,d}) + k(\varphi_{1,d} - \varphi_{2,d}) = k_I I_{\text{ff}}$ and substituting the load equation yields the total feedforward current:

$$
k_I I_{\text{ff}}(s) = J_1 s^2 \Phi_{1,d}(s) + J_2 s^2 Y_m(s) = \frac{s^2 \left[ J_1 J_2 s^2 + (J_1 + J_2) c s + (J_1 + J_2) k \right]}{c s + k} Y_m(s).
$$

Substituting the numerical parameters $J_1 = 10/9$, $J_2 = 10$, $c = 0.1$, $k = 1$, $k_I = 1$:

$$
I_{\text{ff}}(s) = \frac{1000}{9} \frac{s^2 (s^2 + 0.1 s + 1)}{s + 10} Y_m(s).
$$

2. Feedforward Transfer Function and Properness:
Multiplying by the trajectory generator transfer function $Y_m(s)/R(s) = \frac{\omega_m^3}{s^3 + 2.5\omega_m s^2 + 2.5\omega_m^2 s + \omega_m^3}$ gives

$$
\frac{I_{\text{ff}}(s)}{R(s)} = \frac{\frac{1000}{9} \omega_m^3 s^2 (s^2 + 0.1 s + 1)}{(s + 10)(s^3 + 2.5\omega_m s^2 + 2.5\omega_m^2 s + \omega_m^3)} = \frac{\frac{1000}{9} \omega_m^3 (s^4 + 0.1 s^3 + s^2)}{s^4 + (2.5\omega_m + 10) s^3 + (2.5\omega_m^2 + 25\omega_m) s^2 + (\omega_m^3 + 25\omega_m^2) s + 10\omega_m^3}.
$$

Properness:
The numerator polynomial has degree $\deg(\text{num}) = 4$ and the denominator polynomial has degree $\deg(\text{den}) = 1 + 3 = 4$. Because the degree of the numerator equals the degree of the denominator ($\text{relative degree} = 4 - 4 = 0$), the transfer function $I_{\text{ff}}/R$ is **proper** (specifically, biproper / semi-proper). It does not require pure differentiation of the command signal and can be realized by a standard linear state-space filter with finite direct feedthrough.

3. Peak Absolute Feedforward Current Comparison ($0 \le t \le 100$):
For a unit reference step $r(t) = 1$ ($t \ge 0$), the direct feedthrough term is

$$
D_{\text{ff}} = \lim_{s \to \infty} \frac{I_{\text{ff}}(s)}{R(s)} = \frac{1000}{9} \omega_m^3.
$$

For each of the five requested bandwidths, numerical evaluation over $0 \le t \le 100$ places the peak absolute current at the initial jump, with the following values:

- $\omega_m = 0.5$: $\max |I_{\text{ff}}| = \frac{1000}{9} (0.5)^3 = \frac{125}{9} \approx 13.8889$ A
- $\omega_m = 1.0$: $\max |I_{\text{ff}}| = \frac{1000}{9} (1.0)^3 = \frac{1000}{9} \approx 111.1111$ A
- $\omega_m = 2.0$: $\max |I_{\text{ff}}| = \frac{1000}{9} (2.0)^3 = \frac{8000}{9} \approx 888.8889$ A
- $\omega_m = 5.0$: $\max |I_{\text{ff}}| = \frac{1000}{9} (5.0)^3 = \frac{125000}{9} \approx 13888.8889$ A
- $\omega_m = 10.0$: $\max |I_{\text{ff}}| = \frac{1000}{9} (10.0)^3 = \frac{1000000}{9} \approx 111111.1111$ A

4. Effect of Faster Trajectories on Required Current:
For these five bandwidths, the computed peak current scales cubically:

$$
\max_{0 \le t \le 100} |I_{\text{ff}}(t)| = \frac{1000}{9}\omega_m^3, \qquad \omega_m\in\{0.5,1,2,5,10\}.
$$

Doubling the trajectory bandwidth ($\omega_m \to 2\omega_m$) increases the required peak current by a factor of $2^3 = 8$. Increasing the trajectory speed by a factor of 10 ($\omega_m \to 10\omega_m$) increases the required peak current by a factor of $10^3 = 1000$. Faster trajectories demand dramatically higher current because accelerating the flexible drive inertia through higher derivative commands ($\ddot{y}_m, y_m^{(3)}$) requires torques that scale sharply with trajectory frequency.


This cubic peak relation is restricted to the tested bandwidths. The feedthrough formula holds for every positive bandwidth, but need not be the peak: at $\omega_m=0.01$, $I_{\mathrm{ff}}(65.28)\approx0.0002954175$ A exceeds $D_{\mathrm{ff}}=0.0001111111$ A.

### 1.47.hard

**Answer:**
1. Part (a): State Mean and Variance at Time $k$:
From $x[0] = 0$ and the recursion $x[k] = x[0] + \sum_{j=0}^{k-1} u[j] = \sum_{j=0}^{k-1} u[j]$:
- State mean:
Because $E[u[j]] = 0$ for all $j$:

$$
E[x[k]] = \sum_{j=0}^{k-1} E[u[j]] = 0 \qquad \text{for all } k \ge 0.
$$

- State variance:
Because the noise sequence $u[j]$ is mutually independent with variance $\operatorname{Var}(u[j]) = Q$:

$$
\operatorname{Var}(x[k]) = \sum_{j=0}^{k-1} \operatorname{Var}(u[j]) = kQ \qquad \text{for all } k \ge 0
$$

(which gives $\operatorname{Var}(x[0]) = 0$, consistent with $x[0] = 0$ being known exactly).

2. Part (b): Scalar Kalman Prediction/Update Equations and Steady-State Solution:
Let $\hat{x}[k|k-1]$ and $P[k|k-1]$ denote the prior (predicted) estimate and error variance, and let $\hat{x}[k|k]$ and $P[k|k]$ denote the posterior (updated) estimate and error variance.
The system parameters are $A = 1$, $C = 1$, $Q > 0$, and measurement noise variance $R = 1$. Initial conditions are $\hat{x}[0|0] = 0$ and $P[0|0] = 0$.

- Prediction (Time Update):

$$
\hat{x}[k|k-1] = \hat{x}[k-1|k-1],
$$

$$
P[k|k-1] = P[k-1|k-1] + Q.
$$

- Measurement Update:
The Kalman gain at step $k$ is

$$
K[k] = \frac{P[k|k-1]}{P[k|k-1] + R} = \frac{P[k|k-1]}{P[k|k-1] + 1} = \frac{P[k-1|k-1] + Q}{P[k-1|k-1] + Q + 1}.
$$

The updated state estimate and posterior error variance are

$$
\hat{x}[k|k] = \hat{x}[k|k-1] + K[k]\left( y[k] - \hat{x}[k|k-1] \right),
$$

$$
P[k|k] = (1 - K[k]) P[k|k-1] = \frac{P[k|k-1]}{P[k|k-1] + 1} = K[k].
$$

Notice that because $R = 1$, the posterior error variance identically equals the Kalman gain: $P[k|k] = K[k]$.

- Steady-State Solution:
In steady state, $P[k|k] = P[k-1|k-1] = P$. Setting $P = \frac{P + Q}{P + Q + 1}$ gives the scalar algebraic Riccati equation:

$$
P(P + Q + 1) = P + Q \implies P^2 + QP - Q = 0.
$$

The unique positive root of this quadratic equation gives the steady-state posterior error variance:

$$
P = \frac{-Q + \sqrt{Q^2 + 4Q}}{2} = \sqrt{\frac{Q^2}{4} + Q} - \frac{Q}{2}.
$$

The steady-state Kalman gain $K$ is identical:

$$
K = P = \frac{-Q + \sqrt{Q^2 + 4Q}}{2} = \sqrt{\frac{Q^2}{4} + Q} - \frac{Q}{2}.
$$

(The steady-state prior variance is $P^- = P + Q = \frac{Q + \sqrt{Q^2 + 4Q}}{2}$).

3. Part (c): Known One-Time Mean $E[u[0]] = \mu \ne 0$:
- State Mean Evolution:
For $k = 0$, $x[0] = 0 \implies E[x[0]] = 0$.
For $k \ge 1$, $x[k] = u[0] + \sum_{j=1}^{k-1} u[j]$. Since $E[u[0]] = \mu$ and $E[u[j]] = 0$ for $j \ge 1$:

$$
E[x[k]] = \mu \qquad \text{for all } k \ge 1.
$$

The mean undergoes an instantaneous step change from $0$ to $\mu$ at $k = 1$ and remains constant at $\mu$ for all subsequent time steps $k \ge 1$.
- Incorporating Known Mean in the Filter:
Because the mean $\mu$ is known deterministically, the conditional expectation of $u[0]$ is added to the one-step prediction at step $k = 0 \to 1$:

$$
\hat{x}[1|0] = \hat{x}[0|0] + E[u[0]] = \hat{x}[0|0] + \mu = \mu.
$$

For all subsequent steps $k \ge 2$, $E[u[k-1]] = 0$, so the standard prediction $\hat{x}[k|k-1] = \hat{x}[k-1|k-1]$ resumes.
- Effect on Error Statistics:
The estimation error is defined about the true state: $\tilde{x}[k|k-1] = x[k] - \hat{x}[k|k-1]$.
At step 1: $\tilde{x}[1|0] = (x[0] + u[0]) - (\hat{x}[0|0] + \mu) = \tilde{x}[0|0] + (u[0] - \mu)$.
Because $\operatorname{Var}(u[0] - \mu) = \operatorname{Var}(u[0]) = Q$, the noise deviation about its mean has unchanged variance $Q$.
Consequently, the prior and posterior error variances $P[k|k-1]$ and $P[k|k]$, the Kalman gains $K[k]$, and the steady-state error variance $P$ and gain $K$ remain **completely unchanged**.
The estimator remains unbiased ($E[\tilde{x}[k|k]] = 0$ for all $k$), and no tracking bias is incurred.

### 1.48.hard

**Answer:**
Following the hint, we diagonalize $A$. The characteristic polynomial of $A$ is

$$
\det(sI - A) = s^4 + 10s^3 + 35s^2 + 50s + 24 = (s + 1)(s + 2)(s + 3)(s + 4).
$$

The four eigenvalues are distinct integers:

$$
\lambda_1 = -4, \qquad \lambda_2 = -3, \qquad \lambda_3 = -2, \qquad \lambda_4 = -1.
$$

The corresponding linearly independent eigenvectors are

$$
v_1 = \begin{bmatrix} 1 \\ -5 \\ 1 \\ 2 \end{bmatrix} \quad (\lambda = -4), \qquad v_2 = \begin{bmatrix} 0 \\ 1 \\ 1 \\ 0 \end{bmatrix} \quad (\lambda = -3), \qquad v_3 = \begin{bmatrix} 1 \\ 1 \\ 1 \\ 0 \end{bmatrix} \quad (\lambda = -2), \qquad v_4 = \begin{bmatrix} 2 \\ 2 \\ 2 \\ 1 \end{bmatrix} \quad (\lambda = -1).
$$

1. Modal Transformation:
Defining the modal transformation matrix $T = [\, v_1 \quad v_2 \quad v_3 \quad v_4 \,]$:

$$
T = \begin{bmatrix} 1 & 0 & 1 & 2 \\ -5 & 1 & 1 & 2 \\ 1 & 1 & 1 & 2 \\ 2 & 0 & 0 & 1 \end{bmatrix}, \qquad T^{-1} = \begin{bmatrix} 0 & -\frac{1}{6} & \frac{1}{6} & 0 \\ -1 & 0 & 1 & 0 \\ 1 & -\frac{1}{2} & \frac{1}{2} & -2 \\ 0 & \frac{1}{3} & -\frac{1}{3} & 1 \end{bmatrix}.
$$

In the modal coordinates $z = T^{-1} x$, the system transforms to

$$
\dot{z} = \tilde{A} z + \tilde{B} u, \qquad y = \tilde{C} z + Du,
$$

where

$$
\tilde{A} = T^{-1} A T = \begin{bmatrix} -4 & 0 & 0 & 0 \\ 0 & -3 & 0 & 0 \\ 0 & 0 & -2 & 0 \\ 0 & 0 & 0 & -1 \end{bmatrix},
$$

$$
\tilde{B} = T^{-1} B = \begin{bmatrix} 0 \\ 0 \\ 0 \\ 1 \end{bmatrix}, \qquad \tilde{C} = C T = \begin{bmatrix} -6 & 0 & 0 & 0 \end{bmatrix}, \qquad D = 0.
$$

2. Identification of Kalman Subspaces:
From the entries of $\tilde{B}$ and $\tilde{C}$:
- Mode 4 ($\lambda = -1$, state $z_4$): $\tilde{B}_4 = 1 \neq 0$ and $\tilde{C}_4 = 0$. This mode is **reachable and unobservable** ($x_{r\bar{o}}$).
- Mode 1 ($\lambda = -4$, state $z_1$): $\tilde{B}_1 = 0$ and $\tilde{C}_1 = -6 \neq 0$. This mode is **unreachable and observable** ($x_{\bar{r}o}$).
- Mode 2 ($\lambda = -3$, state $z_2$): $\tilde{B}_2 = 0$ and $\tilde{C}_2 = 0$. This mode is **unreachable and unobservable** ($x_{\bar{r}\bar{o}}$).
- Mode 3 ($\lambda = -2$, state $z_3$): $\tilde{B}_3 = 0$ and $\tilde{C}_3 = 0$. This mode is **unreachable and unobservable** ($x_{\bar{r}\bar{o}}$).

3. Canonical Kalman Decomposition Summary:
The four canonical Kalman subspaces have dimensions:
- Reachable and observable subspace $\mathcal{X}_{ro}$: $\dim(\mathcal{X}_{ro}) = 0$ (empty).
- Reachable and unobservable subspace $\mathcal{X}_{r\bar{o}}$: $\dim(\mathcal{X}_{r\bar{o}}) = 1$, spanned by $v_4 = \begin{bmatrix} 2 & 2 & 2 & 1 \end{bmatrix}^T$.
- Unreachable and observable subspace $\mathcal{X}_{\bar{r}o}$: $\dim(\mathcal{X}_{\bar{r}o}) = 1$, spanned by $v_1 = \begin{bmatrix} 1 & -5 & 1 & 2 \end{bmatrix}^T$.
- Unreachable and unobservable subspace $\mathcal{X}_{\bar{r}\bar{o}}$: $\dim(\mathcal{X}_{\bar{r}\bar{o}}) = 2$, spanned by $\{v_2, v_3\} = \left\{ \begin{bmatrix} 0 & 1 & 1 & 0 \end{bmatrix}^T, \begin{bmatrix} 1 & 1 & 1 & 0 \end{bmatrix}^T \right\}$.

Ordering the basis vectors in standard Kalman canonical order $T_K = [\, v_4 \quad v_1 \quad v_2 \quad v_3 \,]$:

$$
x_K = T_K^{-1} x = \begin{bmatrix} x_{r\bar{o}} \\ x_{\bar{r}o} \\ x_{\bar{r}\bar{o}, 1} \\ x_{\bar{r}\bar{o}, 2} \end{bmatrix},
$$

the canonical block matrices are

$$
A_K = \begin{bmatrix} -1 & 0 & 0 & 0 \\ 0 & -4 & 0 & 0 \\ 0 & 0 & -3 & 0 \\ 0 & 0 & 0 & -2 \end{bmatrix}, \qquad B_K = \begin{bmatrix} 1 \\ 0 \\ 0 \\ 0 \end{bmatrix}, \qquad C_K = \begin{bmatrix} 0 & -6 & 0 & 0 \end{bmatrix}.
$$

Consequence for Input-Output Behavior:
Because the reachable and observable subsystem is empty ($\dim(\mathcal{X}_{ro}) = 0$), the transfer function from $u$ to $y$ is identically zero:

$$
G(s) = C(sI - A)^{-1} B = \tilde{C}(sI - \tilde{A})^{-1} \tilde{B} = 0.
$$

The input $u(t)$ can only excite the unobservable mode at $\lambda = -1$, while the output $y(t)$ can only observe the unreachable autonomous mode at $\lambda = -4$. Hence, $y(t) \equiv 0$ for all $t$ under any input starting from zero initial state.

### 1.49.hard

**Answer:**
1. Part (a): Solution Corresponding to a Pole ($y(t) = e^{\lambda t}$ when $u(t) = 0$):
Consider the linear differential equation with $u(t) \equiv 0$:

$$
\frac{d^n y}{dt^n} + a_1\frac{d^{n-1} y}{dt^{n-1}} + \cdots + a_{n-1}\frac{dy}{dt} + a_n y = 0.
$$

Define the differential polynomial operator $a(D) = D^n + a_1 D^{n-1} + \cdots + a_n$, where $D = \frac{d}{dt}$.
Let $\lambda \in \mathbb{C}$ be a root of the characteristic polynomial:

$$
a(s) = s^n + a_1 s^{n-1} + \cdots + a_{n-1} s + a_n = 0 \implies a(\lambda) = 0.
$$

Substitute the trial function $y(t) = e^{\lambda t}$ into the left-hand side of the differential equation. The $k$-th time derivative of $y(t)$ is

$$
\frac{d^k y}{dt^k} = \frac{d^k}{dt^k}\left(e^{\lambda t}\right) = \lambda^k e^{\lambda t} \qquad \text{for } k = 0, 1, \dots, n.
$$

Substituting these derivatives into the differential operator:

$$
\frac{d^n y}{dt^n} + a_1\frac{d^{n-1} y}{dt^{n-1}} + \cdots + a_n y = \left( \lambda^n + a_1 \lambda^{n-1} + \cdots + a_{n-1} \lambda + a_n \right) e^{\lambda t} = a(\lambda) e^{\lambda t}.
$$

Because $\lambda$ is a root of $a(s) = 0$, we have $a(\lambda) = 0$. Therefore,

$$
a(\lambda) e^{\lambda t} = 0 \cdot e^{\lambda t} = 0 \qquad \text{for all } t \in \mathbb{R}.
$$

The left-hand side vanishes identically, matching the right-hand side $0$. Thus, $y(t) = e^{\lambda t}$ is an exact solution of the differential equation under $u(t) = 0$.

2. Part (b): Identically Zero Solution for Input $u(t) = e^{\kappa t}$ at a Zero:
Let $\kappa \in \mathbb{C}$ be a zero of the numerator polynomial:

$$
b(s) = b_1 s^{n-1} + b_2 s^{n-2} + \cdots + b_n = 0 \implies b(\kappa) = 0.
$$

Consider the input $u(t) = e^{\kappa t}$, and evaluate whether $y(t) \equiv 0$ is a valid solution of the full differential equation:

$$
\frac{d^n y}{dt^n} + a_1\frac{d^{n-1} y}{dt^{n-1}} + \cdots + a_n y = b_1\frac{d^{n-1} u}{dt^{n-1}} + b_2\frac{d^{n-2} u}{dt^{n-2}} + \cdots + b_n u.
$$

- Left-hand side evaluation for $y(t) \equiv 0$:
If $y(t) = 0$ for all $t$, then all its time derivatives vanish identically: $\frac{d^k y}{dt^k} = 0$ for all $k \ge 0$.
The left-hand side evaluates to

$$
\text{LHS} = 0 + a_1 \cdot 0 + \cdots + a_n \cdot 0 = 0.
$$

- Right-hand side evaluation for $u(t) = e^{\kappa t}$:
The $m$-th time derivative of the input is $\frac{d^m u}{dt^m} = \kappa^m e^{\kappa t}$. The right-hand side evaluates to

$$
\text{RHS} = b_1 \kappa^{n-1} e^{\kappa t} + b_2 \kappa^{n-2} e^{\kappa t} + \cdots + b_n e^{\kappa t} = \left( b_1 \kappa^{n-1} + b_2 \kappa^{n-2} + \cdots + b_n \right) e^{\kappa t} = b(\kappa) e^{\kappa t}.
$$

Because $\kappa$ is a zero of $b(s)$, we have $b(\kappa) = 0$. Consequently,

$$
\text{RHS} = 0 \cdot e^{\kappa t} = 0 \qquad \text{for all } t \in \mathbb{R}.
$$

Thus, $\text{LHS} = 0 = \text{RHS}$ for all $t$.
Therefore, $y(t) \equiv 0$ is an exact solution of the differential equation for the nonzero input $u(t) = e^{\kappa t}$.

System-Theoretic Interpretation:
In state-space terms ($\dot{x} = Ax + Bu, y = Cx$), this corresponds to the concept of **transmission zeros** and **zero dynamics**. For a strictly proper realization with $\kappa\notin\sigma(A)$ and $C(\kappa I-A)^{-1}B=0$, when the input is chosen as $u(t) = u_0 e^{\kappa t}$, there exists a corresponding non-trivial state trajectory $x(t) = x_0 e^{\kappa t}$ (with initial state $x_0 = -(A - \kappa I)^{-1} B u_0$) that satisfies $y(t) = Cx(t) = 0$ identically for all $t \ge 0$. The transmission zero at $s = \kappa$ completely blocks transmission of the exponential signal $e^{\kappa t}$ to the output $y$.

### 1.50.hard

**Answer:**
1. Part (a): Bode Plot with Ideal Static Op-Amp ($k \gg R_2 > R_1$):
Simplifying the given transfer function:

$$
G(s) = -\left(R_2 + \frac{1}{Cs}\right)\frac{kCs}{(kR_1C + R_2C)s + 1} = -\frac{k(R_2Cs + 1)}{(kR_1C + R_2C)s + 1} = -\frac{k(R_2Cs + 1)}{[(kR_1 + R_2)C]s + 1}.
$$

Key features of the Bode plot under $k \gg R_2/R_1 > 1$:
- Break frequencies:
  - Low-frequency pole at $\omega_{p1} = \frac{1}{(kR_1 + R_2)C} \approx \frac{1}{k R_1 C}$ (extremely low frequency due to large gain $k$).
  - Lead zero at $\omega_{z1} = \frac{1}{R_2 C}$.
  Because $k R_1 \gg R_2$, the pole and zero are widely separated: $\omega_{p1} \ll \omega_{z1}$.
- Gain curve asymptotes:
  - Low frequencies ($\omega \ll \omega_{p1}$): $|G(j\omega)| \approx k$, flat slope ($0$ dB/decade) at magnitude $20\log_{10} k$ dB.
  - Intermediate frequencies ($\omega_{p1} < \omega < \omega_{z1}$): Integrator rolloff region, falling with slope $-20$ dB/decade.
  - High frequencies ($\omega \gg \omega_{z1}$): Zero flattens the response into the proportional plateau at $|G(j\omega)| \approx \frac{k R_2}{k R_1 + R_2} \approx \frac{R_2}{R_1}$, with slope $0$ dB/decade and magnitude $20\log_{10}(R_2/R_1)$ dB.
- Phase curve:
  - Low frequencies ($\omega \ll \omega_{p1}$): Phase begins at $-180^\circ$ (due to inverting sign).
  - Transition ($\omega_{p1} < \omega < \omega_{z1}$): Pole causes phase to lag towards $-270^\circ$ (or $-90^\circ$ relative to inverting base).
  - High frequencies ($\omega \gg \omega_{z1}$): Zero provides phase lead, restoring the phase to $-180^\circ$ at the midband plateau.

2. Part (b): Amplifier Dynamics $H(s) = \frac{k}{1 + sT}$ and Pole/Zero Computation:
Replacing $k$ by $H(s) = \frac{k}{1 + sT}$:

$$
G(s) = -\frac{R_2Cs + 1}{Cs} \frac{\frac{k}{1+sT} Cs}{\left(\frac{k}{1+sT} R_1 C + R_2 C\right)s + 1} = -\frac{k(R_2Cs + 1)}{R_2CT s^2 + (kR_1C + R_2C + T)s + 1}.
$$

Given parameter values:
$R_2/R_1 = 100$, $k = 10^6$, $R_2C = 1$, $T = 0.01$ s (which implies $R_1 C = 0.01$).
Substituting these values gives denominator polynomial coefficients:
1. $a = R_2 C T = 1 \times 0.01 = 0.01$
2. $b = k R_1 C + R_2 C + T = 10^6 \times 0.01 + 1 + 0.01 = 10000 + 1.01 = 10001.01$
3. $c = 1$

Denominator quadratic: $0.01 s^2 + 10001.01 s + 1 = 0$.
The roots give the two poles of $G(s)$:

$$
p_1 \approx -\frac{c}{b} = -\frac{1}{10001.01} \approx -9.99899 \times 10^{-5} \text{ rad/s} \approx -10^{-4} \text{ rad/s},
$$

$$
p_2 \approx -\frac{b}{a} = -\frac{10001.01}{0.01} \approx -1.000101 \times 10^6 \text{ rad/s} \approx -10^6 \text{ rad/s}.
$$

The zero of $G(s)$ is given by the numerator factor $R_2 C s + 1 = 0$:

$$
z_1 = -\frac{1}{R_2 C} = -1.0 \text{ rad/s}.
$$

3. Part (c): Straight-Line Bode Plot vs Exact Numerical Plot:
The transfer function has DC gain $k = 10^6$ ($120$ dB), zero at $\omega_{z1} = 1$ rad/s, and two poles at $\omega_{p1} \approx 10^{-4}$ rad/s and $\omega_{p2} \approx 10^6$ rad/s:

- Asymptotic Straight-Line Gain Approximation:
  - $\omega < 10^{-4}$ rad/s: Flat DC asymptote at $20\log_{10}(10^6) = 120$ dB, slope $0$ dB/dec.
  - $10^{-4} < \omega < 1$ rad/s: Pole $\omega_{p1}$ initiates integration rolloff with slope $-20$ dB/dec, descending from $120$ dB to $40$ dB.
  - $1 < \omega < 10^6$ rad/s: Zero $\omega_{z1}$ cancels integration slope; response is flat at the proportional gain plateau of $20\log_{10}(100) = 40$ dB, slope $0$ dB/dec.
  - $\omega > 10^6$ rad/s: Amplifier bandwidth pole $\omega_{p2}$ initiates high-frequency rolloff with slope $-20$ dB/dec.
- Asymptotic Phase Approximation:
  - $\omega < 10^{-5}$ rad/s: $-180^\circ$.
  - $10^{-4} \text{ rad/s}$: Phase lags toward $-270^\circ$, reaching $-225^\circ$ at $\omega_{p1}$.
  - $1 \text{ rad/s}$: Zero restores phase lead toward $-180^\circ$.
  - $10^2 < \omega < 10^4$ rad/s: Stable $-180^\circ$ plateau across the proportional region.
  - $10^6 \text{ rad/s}$: Amplifier lag drops phase toward $-270^\circ$, reaching $-225^\circ$ at $\omega_{p2}$.
- Comparison with Exact MATLAB / SciPy Frequency Response:
  - At true DC ($\omega = 0$): Exact magnitude is $120.00$ dB and phase is $-180.0^\circ$ on the continuous inverting branch. At the small but finite frequency $\omega = 10^{-6}$ rad/s, the same branch gives phase $-180.573^\circ$, rounded to $-180.6^\circ$.
  - At break frequencies $\omega = 10^{-4}, 1, 10^6$ rad/s: The exact curve deviates from the straight-line corners by $3.01$ dB. It lies $3$ dB below the asymptotes at the two poles ($117$ dB at $\omega_{p1}$, $37$ dB at $\omega_{p2}$) and $3$ dB above the asymptotes at the zero ($43$ dB at $\omega_{z1}$). The exact phase is $-225^\circ$ at each of the three break frequencies.
  - Across the midband proportional plateau ($\omega \in [10, 10^4]$ rad/s): Exact magnitude stays between $40.00$ and $40.04$ dB, matching the $R_2/R_1 = 100$ straight-line prediction within $0.05$ dB. The phase is within $0.6^\circ$ of $-180^\circ$ only on $[10^2, 10^4]$ rad/s. At $\omega = 10$ rad/s the zero's phase lead is still incomplete ($\arctan 10 \approx 84.3^\circ$), so the phase is $-185.7^\circ$.

### 1.51.hard

**Answer:**
For a linear time-invariant system $\dot{x} = Ax + Bu$, $y = Cx + Du$ partitioned in the Kalman canonical form:

$$
x = \begin{bmatrix} x_{ro} \\ x_{ru} \\ x_{uo} \\ x_{uu} \end{bmatrix},
$$

with system matrices

$$
A = \begin{bmatrix} A_{ro} & 0 & A_{13} & 0 \\ A_{21} & A_{ru} & A_{23} & A_{24} \\ 0 & 0 & A_{uo} & 0 \\ 0 & 0 & A_{43} & A_{uu} \end{bmatrix}, \qquad B = \begin{bmatrix} B_{ro} \\ B_{ru} \\ 0 \\ 0 \end{bmatrix}, \qquad C = \begin{bmatrix} C_{ro} & 0 & C_{uo} & 0 \end{bmatrix},
$$

the transfer function $G(s) = C(sI - A)^{-1} B + D$ depends exclusively on the reachable and observable subsystem $(A_{ro}, B_{ro}, C_{ro}, D)$ and is given by

$$
G(s) = C_{ro}(sI - A_{ro})^{-1} B_{ro} + D.
$$

Proof:
1. Block Triangular Partitioning of the Resolvent Matrix:
Partition the state into the reachable subspace $x_r = \begin{bmatrix} x_{ro} \\ x_{ru} \end{bmatrix}$ and the unreachable subspace $x_{\bar{r}} = \begin{bmatrix} x_{uo} \\ x_{uu} \end{bmatrix}$.
In this $2 \times 2$ block partition:

$$
sI - A = \begin{bmatrix} M_r & M_{12} \\ 0 & M_{\bar{r}} \end{bmatrix}, \qquad B = \begin{bmatrix} B_r \\ 0 \end{bmatrix}, \qquad C = \begin{bmatrix} C_r & C_{\bar{r}} \end{bmatrix},
$$

where

$$
M_r = \begin{bmatrix} sI - A_{ro} & 0 \\ -A_{21} & sI - A_{ru} \end{bmatrix}, \qquad M_{12} = \begin{bmatrix} -A_{13} & 0 \\ -A_{23} & -A_{24} \end{bmatrix}, \qquad M_{\bar{r}} = \begin{bmatrix} sI - A_{uo} & 0 \\ -A_{43} & sI - A_{uu} \end{bmatrix},
$$

and $B_r = \begin{bmatrix} B_{ro} \\ B_{ru} \end{bmatrix}$, $C_r = \begin{bmatrix} C_{ro} & 0 \end{bmatrix}$, $C_{\bar{r}} = \begin{bmatrix} C_{uo} & 0 \end{bmatrix}$.

Because the lower-left block of $sI - A$ is identically zero, $sI - A$ is block upper-triangular. Its inverse is also block upper-triangular:

$$
(sI - A)^{-1} = \begin{bmatrix} M_r^{-1} & -M_r^{-1} M_{12} M_{\bar{r}}^{-1} \\ 0 & M_{\bar{r}}^{-1} \end{bmatrix}.
$$

2. Decoupling of the Unreachable Subspace:
Multiplying the resolvent by the input matrix $B$:

$$
(sI - A)^{-1} B = \begin{bmatrix} M_r^{-1} & -M_r^{-1} M_{12} M_{\bar{r}}^{-1} \\ 0 & M_{\bar{r}}^{-1} \end{bmatrix} \begin{bmatrix} B_r \\ 0 \end{bmatrix} = \begin{bmatrix} M_r^{-1} B_r \\ 0 \end{bmatrix}.
$$

The unreachable state components ($x_{uo}, x_{uu}$) evaluate to zero for all $s$. Consequently, the output response is

$$
G(s) - D = C (sI - A)^{-1} B = \begin{bmatrix} C_r & C_{\bar{r}} \end{bmatrix} \begin{bmatrix} M_r^{-1} B_r \\ 0 \end{bmatrix} = C_r M_r^{-1} B_r.
$$

This eliminates all dependence on the unreachable blocks $M_{\bar{r}}$, $M_{12}$, and $C_{\bar{r}} = [\, C_{uo} \quad 0 \,]$.

3. Decoupling of the Unobservable Subspace:
Now consider the reachable block matrix $M_r$:

$$
M_r = \begin{bmatrix} sI - A_{ro} & 0 \\ -A_{21} & sI - A_{ru} \end{bmatrix}.
$$

This matrix is block lower-triangular because the upper-right block is $0$ (the unobservable states $x_{ru}$ do not feed back into the observable states $x_{ro}$). The inverse of a block lower-triangular matrix is block lower-triangular:

$$
M_r^{-1} = \begin{bmatrix} (sI - A_{ro})^{-1} & 0 \\ * & (sI - A_{ru})^{-1} \end{bmatrix}.
$$

Now multiply $M_r^{-1}$ by $B_r = \begin{bmatrix} B_{ro} \\ B_{ru} \end{bmatrix}$:

$$
M_r^{-1} B_r = \begin{bmatrix} (sI - A_{ro})^{-1} & 0 \\ * & (sI - A_{ru})^{-1} \end{bmatrix} \begin{bmatrix} B_{ro} \\ B_{ru} \end{bmatrix} = \begin{bmatrix} (sI - A_{ro})^{-1} B_{ro} \\ * \end{bmatrix}.
$$

Finally, multiply by $C_r = \begin{bmatrix} C_{ro} & 0 \end{bmatrix}$:

$$
C_r M_r^{-1} B_r = \begin{bmatrix} C_{ro} & 0 \end{bmatrix} \begin{bmatrix} (sI - A_{ro})^{-1} B_{ro} \\ * \end{bmatrix} = C_{ro}(sI - A_{ro})^{-1} B_{ro} + 0 \cdot (*) = C_{ro}(sI - A_{ro})^{-1} B_{ro}.
$$

Adding the direct feedthrough $D$ yields

$$
G(s) = C_{ro}(sI - A_{ro})^{-1} B_{ro} + D.
$$

Thus, the transfer function depends strictly and solely on the reachable and observable subspace blocks $(A_{ro}, B_{ro}, C_{ro}, D)$, completing the proof.

### 1.52.hard

**Answer:**
From the block diagram of lateral aircraft dynamics:

1. Transfer Function from Input $u_1$ to Pitch Angle $\theta$:
The input $u_1$ enters the rotational inertia block with transfer function $\frac{r}{Js^2}$ directly to produce the pitch angle $\theta$:

$$
\Theta(s) = \frac{r}{Js^2} U_1(s).
$$

Therefore, the transfer function from $u_1$ to $\theta$ is

$$
H_{\theta u_1}(s) = \frac{\Theta(s)}{U_1(s)} = \frac{r}{Js^2}.
$$

2. Transfer Function from Input $u_1$ to Lateral Displacement $x$:
The signal $\theta$ is multiplied by the gravitational coupling gain block $-mg$, yielding output $-mg \Theta(s) = -\frac{mgr}{Js^2} U_1(s)$ at the summing junction.
Concurrently, the upper feedforward branch takes $u_1$ directly into the same summing junction from above with a positive sign $+1$.
The output of the summing junction is the net lateral driving signal $\nu(s)$:

$$
\nu(s) = U_1(s) - mg \Theta(s) = U_1(s) - mg \left( \frac{r}{Js^2} \right) U_1(s) = \left( 1 - \frac{mgr}{Js^2} \right) U_1(s) = \frac{Js^2 - mgr}{Js^2} U_1(s).
$$

The net lateral signal $\nu(s)$ enters the lateral translation block with transfer function $\frac{1}{ms^2 + cs}$ to produce the lateral position $x$:

$$
X(s) = \frac{1}{ms^2 + cs} \nu(s) = \frac{1}{ms^2 + cs} \left( \frac{Js^2 - mgr}{Js^2} \right) U_1(s) = \frac{Js^2 - mgr}{Js^2 (ms^2 + cs)} U_1(s).
$$

Therefore, the transfer function from $u_1$ to $x$ is

$$
H_{x u_1}(s) = \frac{X(s)}{U_1(s)} = \frac{Js^2 - mgr}{Js^2(ms^2 + cs)}.
$$

Physical Significance:
The transfer function $H_{x u_1}(s)$ has a right-half-plane transmission zero at

$$
s = +\sqrt{\frac{mgr}{J}} > 0.
$$

This non-minimum phase zero reflects the physical kinematic coupling of vectored thrust: when a control force $u_1$ is applied to tilt the thruster, the direct horizontal thrust component immediately pushes the aircraft laterally in the positive direction ($x > 0$), but the resulting angular tilt $\theta$ redirects the main lift vector, causing a dominant gravitational/thrust drift in the opposite direction ($-mg \theta < 0$). This creates the characteristic initial undershoot and non-minimum phase behavior of vertical takeoff and landing (VTOL) aircraft.

### 1.53.hard

**Answer:**
Consider Newton's equations of motion for the quarter-car suspension model:

$$
m_b \ddot{x}_b = F, \qquad m_w \ddot{x}_w = -F + k_t(x_r - x_w),
$$

where $F$ is an arbitrary internal actuator force acting between the body and the wheel (using feedback of the rattle space $x_w - x_b$ or other local sensor measurements).

Taking the Laplace transform with zero initial conditions:

$$
m_b s^2 X_b(s) = F(s),
$$

$$
m_w s^2 X_w(s) = -F(s) + k_t X_r(s) - k_t X_w(s).
$$

Adding these two equations eliminates the internal actuator force $F(s)$ completely:

$$
m_b s^2 X_b(s) + m_w s^2 X_w(s) = k_t X_r(s) - k_t X_w(s).
$$

Collecting terms in $X_w(s)$ onto the left-hand side:

$$
m_b s^2 X_b(s) + (m_w s^2 + k_t) X_w(s) = k_t X_r(s).
$$

The body acceleration is $a(t) = \ddot{x}_b(t)$, so in the frequency domain $A(s) = s^2 X_b(s)$. Rewriting the relation in terms of acceleration $A(s)$:

$$
m_b A(s) + (m_w s^2 + k_t) X_w(s) = k_t X_r(s).
$$

Now evaluate this equation along the imaginary frequency axis at the tire-hop resonance frequency:

$$
s = i\omega_t, \qquad \omega_t = \sqrt{\frac{k_t}{m_w}}.
$$

At this frequency, the term $s^2$ evaluates to

$$
s^2 = (i\omega_t)^2 = -\omega_t^2 = -\frac{k_t}{m_w}.
$$

Substituting this into the coefficient multiplying $X_w(i\omega_t)$:

$$
m_w s^2 + k_t = m_w \left( -\frac{k_t}{m_w} \right) + k_t = -k_t + k_t = 0.
$$

Because the suspension loop is assumed to be well-posed and internally stable, the wheel displacement response $X_w(i\omega_t)$ is finite. Therefore, the product $(m_w s^2 + k_t) X_w(i\omega_t)$ vanishes identically:

$$
(m_w s^2 + k_t) X_w(i\omega_t) = 0 \cdot X_w(i\omega_t) = 0.
$$

The governing balance equation at $s = i\omega_t$ simplifies to

$$
m_b A(i\omega_t) + 0 = k_t X_r(i\omega_t) \implies m_b A(i\omega_t) = k_t X_r(i\omega_t).
$$

Dividing by $m_b X_r(i\omega_t)$ yields the transfer function from road height to body acceleration:

$$
G_{ax_r}(i\omega_t) = \frac{A(i\omega_t)}{X_r(i\omega_t)} = \frac{k_t}{m_b}.
$$

Fundamental Limitation:
This result proves that at the tire-hop frequency $\omega_t = \sqrt{k_t/m_w}$, the transfer function from road roughness to rider acceleration is fixed at the invariant constant $\frac{k_t}{m_b}$, completely independent of the damper or active suspension controller $F$. No linear, causal control law—whether passive spring-damper, skyhook damper, or advanced state-feedback active actuator—can reduce the acceleration transmission below $\frac{k_t}{m_b}$ at the tire-hop resonance.

### 1.54.hard

**Answer:**
1. Derivation of the Transfer Function $G_{x_1 F}(s)$:
Applying Newton's second law to the two masses:
- For primary mass $m_1$ (subjected to disturbance force $F$, base spring $k_1$, base damper $c_1$, and absorber spring $k_2$):

$$
m_1 \ddot{x}_1 = -c_1 \dot{x}_1 - k_1 x_1 - k_2 (x_1 - x_2) + F.
$$

- For absorber mass $m_2$ (connected to $m_1$ via spring $k_2$ without direct damping or external force):

$$
m_2 \ddot{x}_2 = -k_2 (x_2 - x_1).
$$

Taking the Laplace transform with zero initial conditions:

$$
(m_1 s^2 + c_1 s + k_1 + k_2) X_1(s) - k_2 X_2(s) = F(s),
$$

$$
-k_2 X_1(s) + (m_2 s^2 + k_2) X_2(s) = 0.
$$

From the second equation, the motion of the absorber mass is related to $X_1(s)$ by

$$
X_2(s) = \frac{k_2}{m_2 s^2 + k_2} X_1(s).
$$

Substituting $X_2(s)$ into the first equation:

$$
\left[ (m_1 s^2 + c_1 s + k_1 + k_2) - \frac{k_2^2}{m_2 s^2 + k_2} \right] X_1(s) = F(s).
$$

Multiplying through by $(m_2 s^2 + k_2)$ gives

$$
\left[ (m_1 s^2 + c_1 s + k_1 + k_2)(m_2 s^2 + k_2) - k_2^2 \right] X_1(s) = (m_2 s^2 + k_2) F(s).
$$

Expanding the bracketed characteristic polynomial:

$$
(m_1 s^2 + c_1 s + k_1 + k_2)(m_2 s^2 + k_2) - k_2^2 = m_1 m_2 s^4 + m_2 c_1 s^3 + m_2(k_1 + k_2) s^2 + m_1 k_2 s^2 + k_2 c_1 s + k_1 k_2 + k_2^2 - k_2^2
$$

$$
= m_1 m_2 s^4 + m_2 c_1 s^3 + \left[ m_1 k_2 + m_2 (k_1 + k_2) \right] s^2 + k_2 c_1 s + k_1 k_2.
$$

Dividing by the characteristic polynomial yields the transfer function from disturbance force $F$ to primary mass displacement $x_1$:

$$
G_{x_1 F}(s) = \frac{X_1(s)}{F(s)} = \frac{m_2 s^2 + k_2}{m_1 m_2 s^4 + m_2 c_1 s^3 + \left[ m_1 k_2 + m_2 (k_1 + k_2) \right] s^2 + k_2 c_1 s + k_1 k_2}.
$$

2. Absorber Tuning to Eliminate Sinusoidal Oscillation of Frequency $\omega_0$:
Under a sinusoidal disturbance force $F(t) = F_0 \sin(\omega_0 t)$, the steady-state vibration amplitude of $x_1(t)$ is $|G_{x_1 F}(i\omega_0)| F_0$.
Evaluating the transfer function numerator at $s = i\omega_0$:

$$
m_2 (i\omega_0)^2 + k_2 = k_2 - m_2 \omega_0^2.
$$

To completely eliminate the steady-state oscillation of mass $m_1$ ($x_1(t) \equiv 0$, or $G_{x_1 F}(i\omega_0) = 0$), the numerator must equal zero:

$$
k_2 - m_2 \omega_0^2 = 0 \implies \omega_0 = \sqrt{\frac{k_2}{m_2}} \iff k_2 = m_2 \omega_0^2 \quad \left( \text{or } \frac{k_2}{m_2} = \omega_0^2 \right).
$$

Thus, $m_2$ and $k_2$ must be chosen so that the uncoupled natural frequency of the absorber mass-spring subsystem matches the disturbance frequency:

$$
\omega_2 = \sqrt{\frac{k_2}{m_2}} = \omega_0.
$$

Physical Mechanism:
When tuned to $\omega_0 = \sqrt{k_2/m_2}$, the transmission zero at $s = \pm i\omega_0$ creates an anti-resonance notch. At this frequency, mass $m_1$ remains stationary ($x_1 \equiv 0$), while the absorber mass $m_2$ vibrates in anti-phase with amplitude $X_2 = -F_0 / k_2$. The spring force exerted by $k_2$ onto mass $m_1$ is $k_2 x_2 = -F(t)$, which exactly balances and cancels the external disturbance force $F(t)$ at every instant.

### 1.55.hard

**Answer:**
To guarantee a stability margin $s_m \ge 0.6$ for all values of the delay $\tau > 0$, the controller gain $k$ should be chosen inversely proportional to the measured round-trip delay:

$$
k = \frac{\kappa_0}{\tau}
$$

where $\kappa_0 > 0$ is a dimensionless design constant chosen such that $\kappa_0 \le \kappa_{\max} \approx 0.54396$. In particular, selecting $\kappa_0 = 0.5$ (or $k = \frac{1}{2\tau}$) achieves a robust stability margin:

$$
s_m \approx 0.62874 \ge 0.6
$$

for all delay values $\tau > 0$.

1. Frequency Scaling and Invariance Proof:
The loop transfer function is

$$
L(s) = \frac{k}{s} e^{-s\tau}.
$$

Evaluating along the imaginary axis $s = i\omega$ with frequency $\omega > 0$:

$$
L(i\omega) = \frac{k}{i\omega} e^{-i\omega\tau}.
$$

Define the dimensionless normalized frequency $\theta = \omega\tau > 0$ and the dimensionless loop parameter $\kappa = k\tau$. In terms of $\theta$ and $\kappa$, the loop frequency response is

$$
L(i\omega) = \frac{\kappa}{i\theta} e^{-i\theta} = -\frac{\kappa}{\theta}\sin\theta - i\frac{\kappa}{\theta}\cos\theta.
$$

The stability margin $s_m$ is defined as the shortest distance from the Nyquist curve $L(i\omega)$ to the critical point $-1 + 0i$:

$$
s_m = \inf_{\omega > 0} |1 + L(i\omega)| = \frac{1}{M_s}
$$

where $M_s = \sup_{\omega} |S(i\omega)|$ is the maximum sensitivity peak.

Computing the squared distance to $-1$:

$$
|1 + L(i\omega)|^2 = \left( 1 - \frac{\kappa}{\theta}\sin\theta \right)^2 + \left( \frac{\kappa}{\theta}\cos\theta \right)^2 = 1 - 2\kappa \frac{\sin\theta}{\theta} + \frac{\kappa^2}{\theta^2}.
$$

Notice that the physical delay $\tau$ does not appear explicitly in this distance expression; $\tau$ enters only through the change of variable $\theta = \omega\tau$. Since $\tau > 0$ maps $\omega \in (0, \infty)$ bijectively onto $\theta \in (0, \infty)$, the infimum over all positive frequencies is completely independent of $\tau$:

$$
s_m = \inf_{\theta > 0} \sqrt{1 - 2\kappa \frac{\sin\theta}{\theta} + \frac{\kappa^2}{\theta^2}} = f(\kappa).
$$

Consequently, by measuring $\tau$ in real time and scheduling the gain as $k = \frac{\kappa_0}{\tau}$, the dimensionless parameter $\kappa = k\tau = \kappa_0$ remains strictly constant, ensuring that the stability margin $s_m$ is identically constant for all $\tau > 0$.

2. Verification of Stability Margin Bound:
For the specific choice $\kappa_0 = 0.5$ ($k = \frac{1}{2\tau}$):

$$
d^2(\theta) = 1 - \frac{\sin\theta}{\theta} + \frac{1}{4\theta^2}.
$$

Setting the derivative $\frac{d}{d\theta}(d^2(\theta)) = 0$ yields

$$
-\frac{\theta\cos\theta - \sin\theta}{\theta^2} - \frac{1}{2\theta^3} = 0 \iff 2\theta(\sin\theta - \theta\cos\theta) = 1.
$$

This equation has several positive roots ($\theta \approx 1.14423, 4.468, 7.734, 10.90, \ldots$). The root giving the global minimum is $\theta^* \approx 1.14423$ rad. At the other stationary points $d \approx 1.109, 0.936, 1.046, \ldots$, all larger than $d(\theta^*)$. More generally, for $\theta \ge 2$ we have $d^2(\theta) \ge 1 - \frac{1}{\theta} \ge \frac{1}{2}$, and $d \to \infty$ as $\theta \to 0^+$. So the global minimum lies in $(0, 2)$, where $\theta^*$ is the only stationary point. Evaluating the distance at this minimizer:

$$
d^2(\theta^*) \approx 1 - \frac{\sin(1.14423)}{1.14423} + \frac{1}{4(1.14423)^2} \approx 1 - 0.79564 + 0.19095 = 0.39531
$$

$$
s_m = \sqrt{0.39531} \approx 0.62874 \ge 0.60.
$$

Evaluating the upper bound on $\kappa_0$: solving $f(\kappa) = 0.60$ yields $\kappa_{\max} \approx 0.54396$. Rounding the limiting gain downward gives a sufficient interval: every $0 < \kappa_0 \le 0.54395$ guarantees $s_m \ge 0.60$.

3. Classical Robustness Margins:
Under this design ($\kappa_0 = 0.5$):
- Gain Crossover Frequency: $|L(i\omega_{gc})| = 1 \implies \frac{\kappa_0}{\theta_{gc}} = 1 \implies \theta_{gc} = \kappa_0 = 0.5$, so $\omega_{gc} = \frac{0.5}{\tau}$.
- Phase Margin: $\phi_m = \pi + \arg L(i\omega_{gc}) = \pi - \frac{\pi}{2} - \theta_{gc} = \frac{\pi}{2} - 0.5 \approx 1.0708 \text{ rad} \approx 61.35^\circ$.
- Phase Crossover Frequency: $\arg L(i\omega_{pc}) = -\pi \implies -\frac{\pi}{2} - \theta_{pc} = -\pi \implies \theta_{pc} = \frac{\pi}{2}$, so $\omega_{pc} = \frac{\pi}{2\tau}$.
- Gain Margin: $|L(i\omega_{pc})| = \frac{\kappa_0}{\pi/2} = \frac{1}{\pi}$, giving $g_m = \frac{1}{|L(i\omega_{pc})|} = \pi \approx 3.1416$ (or $9.94$ dB).
- Closed-Loop Poles: The characteristic equation $s + k e^{-s\tau} = 0 \iff s\tau + 0.5 e^{-s\tau} = 0$ has principal root $s_0\tau = W_0(-0.5) \approx -0.7940 + 0.7701i$, placing all closed-loop poles strictly in the open left half-plane with decay rate $\operatorname{Re}(s_0) = -\frac{0.7940}{\tau} < 0$.

Therefore, measuring the delay $\tau$ and setting $k = \frac{\kappa_0}{\tau}$ with $\kappa_0 = 0.5$ rigorously guarantees $s_m \ge 0.6$ for all $\tau > 0$.

### 1.56.hard

**Answer:**
For a time delay $\tau > 0$, the pure delay transfer function is $G_1(s) = e^{-s\tau}$ and its first-order Padé approximation is

$$
G_2(s) = \frac{1 - s\tau/2}{1 + s\tau/2}.
$$

1. Comparison of Magnitudes on the Imaginary Axis:
Evaluating along the imaginary axis $s = i\omega$ for all $\omega \in \mathbb{R}$:

$$
|G_1(i\omega)| = |e^{-i\omega\tau}| = 1
$$

$$
|G_2(i\omega)| = \left| \frac{1 - i\omega\tau/2}{1 + i\omega\tau/2} \right| = \frac{\sqrt{1 + (\omega\tau/2)^2}}{\sqrt{1 + (\omega\tau/2)^2}} = 1.
$$

Both systems have identically unit magnitude across all frequencies ($|G_1(i\omega)| = |G_2(i\omega)| = 1$ for all $\omega$). Both systems are all-pass transfer functions.

2. Comparison of Unwrapped Phases on the Imaginary Axis:
Choosing continuous phase branches starting at zero for $\omega = 0$:

$$
\arg G_1(i\omega) = -\omega\tau
$$

$$
\arg G_2(i\omega) = \arg(1 - i\omega\tau/2) - \arg(1 + i\omega\tau/2) = -\arctan(\omega\tau/2) - \arctan(\omega\tau/2) = -2\arctan\left(\frac{\omega\tau}{2}\right).
$$

The two phases behave very differently at high frequency. The delay phase $\arg G_1(i\omega) = -\omega\tau$ decreases without bound. The Padé phase is bounded and tends to $-\pi$:

$$
\lim_{\omega \to \infty} \arg G_2(i\omega) = -\pi, \qquad \lim_{\omega \to \infty} \arg G_1(i\omega) = -\infty.
$$

The approximation is therefore good only for $\omega\tau \ll 1$. The phase error is about $0.6^\circ$ at $\omega\tau = 0.5$, $4.2^\circ$ at $\omega\tau = 1$, $24.6^\circ$ at $\omega\tau = 2$ and $65^\circ$ at $\omega\tau = \pi$.

3. Taylor Expansion, First-Order Agreement, and First Nonzero Error Term:
Using the Taylor series expansion for the arctangent function $\arctan(x) = x - \frac{x^3}{3} + \frac{x^5}{5} - \dots$ for $|x| < 1$, with $x = \frac{\omega\tau}{2}$:

$$
\arg G_2(i\omega) = -2 \left[ \frac{\omega\tau}{2} - \frac{1}{3}\left(\frac{\omega\tau}{2}\right)^3 + \frac{1}{5}\left(\frac{\omega\tau}{2}\right)^5 - \dots \right] = -\omega\tau + \frac{\tau^3}{12}\omega^3 - \frac{\tau^5}{80}\omega^5 + \dots
$$

The first-order term in $\omega$ is identically $-\omega\tau$, proving that the low-frequency phase of $G_2(i\omega)$ matches that of $G_1(i\omega)$ to first order. The difference between the two unwrapped phases is

$$
\arg G_2(i\omega) - \arg G_1(i\omega) = \frac{\tau^3}{12}\omega^3 - \mathcal{O}(\omega^5).
$$

Thus, the first nonzero phase-error term is

$$
\Delta\phi(\omega) = \frac{\tau^3}{12}\omega^3.
$$

4. Pole and Zero Locations of $G_2(s)$:
- Zero: The numerator vanishes when $1 - s\tau/2 = 0$, yielding a single real zero in the open right half-plane:

$$
z = +\frac{2}{\tau} > 0.
$$

- Pole: The denominator vanishes when $1 + s\tau/2 = 0$, yielding a single real pole in the open left half-plane:

$$
p = -\frac{2}{\tau} < 0.
$$

5. Relationship Between Delay and Nonminimum-Phase Behavior:
Nonminimum-phase (NMP) behavior is a global structural property of a dynamical system rather than a frequency-band property. By definition, a linear time-invariant system is minimum-phase if its transfer function has no zeros (and no poles) in the open right half-plane $\operatorname{Re}(s) > 0$ and contains no pure time delay. This is a statement about the location of zeros and the presence of delay, not about boundedness of the inverse: for example, $1/(s+1)$ is minimum phase even though its inverse $s + 1$ is unbounded.

For any stable, minimum-phase rational transfer function, Bode's phase-gain integral theorem establishes that the phase is determined by the logarithmic slope of the magnitude curve across the entire imaginary axis up to the constant gain sign. A stable minimum-phase system with unit gain at all frequencies and the normalization $G(0)=+1$ must possess identically zero phase ($\arg G(i\omega) \equiv 0$). Without this normalization, the constant transfer function $G(s)=-1$ has unit magnitude and phase $180^\circ$.

However, both $G_1(s)$ and $G_2(s)$ possess unit gain while introducing substantial negative phase lag ($\arg G(i\omega) < 0$). This phase lag without magnitude attenuation is the defining property of nonminimum-phase systems. The Padé approximation models this delay-induced lag in finite-dimensional rational form by placing a transmission zero in the right half-plane at $z = +2/\tau$. An RHP zero contributes the same magnitude as a mirror LHP zero but adds negative phase lag $-2\arctan(\omega/z)$, which approximates the delay's linear phase lag at low frequencies. The RHP zero also gives $G_2$ an initial undershoot ($y(0^+) = G_2(\infty) = -1$ under a unit step input). This undershoot is an artifact of the rational approximation, not a feature of the delay: the step response of the pure delay $G_1$ is $y(t) = 0$ for $t < \tau$ and $y(t) = 1$ for $t \ge \tau$, with no undershoot. Pure time delay is the infinite-dimensional limit of cascading such all-pass nonminimum-phase stages.

### 1.57.hard

**Answer:**
For the PI-controlled system with conditional integration under constant reference $r$ and parameters $k_p = k_i = u_0 = e_0 = 1$:

1. State Equations in Error-Integrator Coordinates:
With $e = r - x_1$ and constant reference $r$, $\dot{e} = -\dot{x}_1 = -u$. The control law and conditional integration give:

$$
\frac{de}{dt} = -\mathrm{sat}_1(e + x_2) = -\min(1, \max(-1, e + x_2))
$$

$$
\frac{dx_2}{dt} = \begin{cases} e & \text{if } |e| < 1 \\ 0 & \text{if } |e| \ge 1 \end{cases}
$$

2. Equilibrium Points and Spurious Equilibrium Sets:
Setting $\dot{e} = 0$ and $\dot{x}_2 = 0$:
- Intended Equilibrium: In the interior band $|e| < 1$, $\dot{x}_2 = e = 0 \implies e = 0$. Then $\dot{e} = -\mathrm{sat}_1(x_2) = 0 \implies x_2 = 0$. The origin $(e, x_2) = (0, 0)$ is the unique isolated equilibrium in $|e| < 1$.
- Spurious Equilibrium Sets: In the exterior regions $|e| \ge 1$, $\dot{x}_2 \equiv 0$ identically for all states. Therefore, any state satisfying $\dot{e} = -\mathrm{sat}_1(e + x_2) = 0$ is an equilibrium. This occurs whenever $e + x_2 = 0$. Consequently, the system possesses two continuous half-lines of non-isolated spurious equilibria:

$$
\mathcal{E}^+ = \{ (e, x_2) \in \mathbb{R}^2 : e \ge 1, \; x_2 = -e \}
$$

$$
\mathcal{E}^- = \{ (e, x_2) \in \mathbb{R}^2 : e \le -1, \; x_2 = -e \}.
$$

At every point along $\mathcal{E}^+$ and $\mathcal{E}^-$, both $\dot{e} = 0$ and $\dot{x}_2 = 0$.

3. Phase Portrait Properties Across Operating Regions:
The phase plane $(e, x_2)$ partitions into distinct behavioral zones:
- Interior Unsaturated Core ($|e| < 1$ and $|e + x_2| \le 1$): The linear dynamics $\dot{e} = -e - x_2, \dot{x}_2 = e$ have characteristic equation $s^2 + s + 1 = 0$, yielding complex conjugate eigenvalues:

$$
\lambda_{1,2} = -\frac{1}{2} \pm i \frac{\sqrt{3}}{2}.
$$

The origin is a stable focus with natural frequency $\omega_n = 1$ rad/s and damping ratio $\zeta = 0.5$. Trajectories spiral counterclockwise toward $(0, 0)$ (for example, the field at $(0.1, 0)$ is $(\dot{e}, \dot{x}_2) = (-0.1, 0.1)$).
- Interior Saturated Zones ($|e| < 1$ and $|e + x_2| > 1$): In the upper zone ($e + x_2 > 1$), $u = +1 \implies \dot{e} = -1, \dot{x}_2 = e$, producing parabolic paths $x_2(e) = -\frac{1}{2}e^2 + C$ moving leftward. In the lower zone ($e + x_2 < -1$), $u = -1 \implies \dot{e} = +1, \dot{x}_2 = e$, producing parabolic paths $x_2(e) = \frac{1}{2}e^2 + C$ moving rightward.
- Exterior Regions ($|e| \ge 1$): Because $\dot{x}_2 \equiv 0$, the integrator state is completely frozen, forcing all trajectories to move along horizontal lines $x_2(t) \equiv x_2(0)$.
  - In the right half-plane ($e \ge 1$): For $x_2 \le -1$, trajectories satisfy $\dot{e} = -(e + x_2)$ upon entering the linear band $|e + x_2| \le 1$, decaying exponentially as $e(t) = (e(0) + x_2) e^{-t} - x_2 \to -x_2 \ge 1$. Thus, every trajectory with $x_2 \le -1$ and $e \ge 1$ is permanently captured by the spurious equilibrium ray $\mathcal{E}^+$.
  - In the left half-plane ($e \le -1$): Symmetrically, for $x_2 \ge 1$, trajectories move horizontally and are captured by the spurious equilibrium ray $\mathcal{E}^-$.

4. Difficulties Caused by Ad Hoc Nonlinearities:
This system demonstrates several severe reliability and performance hazards:
- Limited Domain of Attraction: The intended setpoint equilibrium $(0, 0)$ is only locally asymptotically stable. Its basin of attraction is not confined to $|e| < 1$: it is unbounded in $e$. For $|x_2| < 1$ and $|e| \ge 1$ the frozen integrator drives $e$ horizontally toward $-x_2 \in (-1, 1)$, back into the strip, and simulations confirm that, for example, $(10, 0)$, $(10, \pm 0.9)$ and $(-10, 0.5)$ all converge to the origin. The basin is limited in $x_2$ instead. On the line $e = 0$ only initial states with roughly $|x_2| < 1.879$ converge, and $(0, 2)$ ends at the spurious equilibrium $(-1.383, 1.383)$.
- Integrator Hang-up and Steady-State Error: If a disturbance or step command transient causes the error to exceed $|e| \ge 1$ while the integrator carries an opposing charge ($e \cdot x_2 < 0$ with $|x_2| \ge 1$), the state is drawn into the false equilibrium rays $\mathcal{E}^\pm$. The integrator freezes at a constant nonzero value $x_2 = -e$, and the system remains trapped forever with a permanent, nonzero steady-state tracking error $e \neq 0$.
- Defeat of Integral Action: Integral action is introduced precisely to eliminate steady-state error; here, ad hoc conditional integration creates infinite persistent steady-state error states.
- Anti-Windup Requirement: Proper windup protection requires continuous back-calculation (tracking anti-windup) or clamping based on actuator saturation rather than crude open-loop threshold switching on tracking error.

### 1.58.hard

**Answer:**
The two control configurations in Figures 11.1 and 11.3 give the same closed-loop response to command signals $r$ if and only if

$$
F_m C + F_u = CF
$$

with plant identification $P = P_1 P_2$ under zero disturbances ($d = 0$) and zero measurement noise ($n = 0$).

1. Command Response of Figure 11.1 (Two-Degree-of-Freedom Architecture):
In Figure 11.1, the reference prefilter $F(s)$ filters the command signal $r$ before entering the feedback comparator with output $y$:

$$
e = F r - y.
$$

The feedback controller $C(s)$ generates the control signal $u$:

$$
u = C e = C(F r - y) = C F r - C y.
$$

With disturbance $d = 0$ and noise $n = 0$, the input to the plant $P(s)$ is $\nu = u$, and the output is $y = P \nu = P u$. Substituting the expression for $u$:

$$
y = P C (F r - y) = P C F r - P C y
$$

$$
(1 + P C) y = P C F r \implies y = \frac{P C F}{1 + P C} r.
$$

Thus, the closed-loop transfer function from command $r$ to plant output $y$ in Figure 11.1 is

$$
G_{yr}^{(11.1)}(s) = \frac{P(s) C(s) F(s)}{1 + P(s) C(s)}.
$$

The transfer function from command $r$ to control input $u$ is

$$
G_{ur}^{(11.1)}(s) = \frac{C(s) F(s)}{1 + P(s) C(s)}.
$$

2. Command Response of Figure 11.3 (Feedforward Architecture):
In Figure 11.3, the command signal $r$ splits into two parallel signal paths:
- Upper Feedforward Path: The feedforward filter $F_u(s)$ acts on $r$ to produce the feedforward control signal $u_{fr} = F_u r$. With measured disturbance $d = 0$, the disturbance feedforward signal is $u_{fd} = F_d(0) = 0$, so the net feedforward signal is $u_{ff} = u_{fr} = F_u r$.
- Lower Feedback Path: The reference model filter $F_m(s)$ shapes $r$ into the desired model output trajectory $y_m = F_m r$. The feedback error comparator forms $e = y_m - y = F_m r - y$, which is processed by the feedback controller $C(s)$ to produce $u_{fb} = C(F_m r - y) = C F_m r - C y$.

The net control signal $u$ entering the plant is the sum of feedforward and feedback commands:

$$
u = u_{ff} + u_{fb} = F_u r + C(F_m r - y) = (F_m C + F_u) r - C y.
$$

In Figure 11.3, the physical plant is partitioned as $P = P_1 P_2$. The control signal enters $P_1(s)$ to produce $\eta = P_1 u$. With disturbance $d = 0$, the input to $P_2(s)$ is $\eta + 0 = \eta$, and the output is $y = P_2 \eta = P_2 P_1 u = P u$.
Substituting $u = (F_m C + F_u) r - C y$ into $y = P u$:

$$
y = P [ (F_m C + F_u) r - C y ] = P (F_m C + F_u) r - P C y
$$

$$
(1 + P C) y = P (F_m C + F_u) r \implies y = \frac{P (F_m C + F_u)}{1 + P C} r.
$$

Thus, the closed-loop transfer function from command $r$ to output $y$ in Figure 11.3 is

$$
G_{yr}^{(11.3)}(s) = \frac{P(s) (F_m(s) C(s) + F_u(s))}{1 + P(s) C(s)}.
$$

The corresponding transfer function from command $r$ to control input $u$ is

$$
G_{ur}^{(11.3)}(s) = \frac{F_m(s) C(s) + F_u(s)}{1 + P(s) C(s)}.
$$

3. Proof of System Equivalence:
Comparing the closed-loop transfer functions:

$$
G_{yr}^{(11.1)}(s) - G_{yr}^{(11.3)}(s) = \frac{P(s) [ C(s) F(s) - (F_m(s) C(s) + F_u(s)) ]}{1 + P(s) C(s)}
$$

$$
G_{ur}^{(11.1)}(s) - G_{ur}^{(11.3)}(s) = \frac{C(s) F(s) - (F_m(s) C(s) + F_u(s))}{1 + P(s) C(s)}.
$$

Both output responses $y(t)$ and control inputs $u(t)$ are identically equal for all command signals $r(t)$ if and only if the numerator terms match identically:

$$
F_m(s) C(s) + F_u(s) = C(s) F(s).
$$

For linear SISO systems, multiplication of transfer functions commutes ($F_m C = C F_m$), yielding the required algebraic equivalence condition:

$$
F_m C + F_u = CF.
$$

4. Plant Factorization:
In Figure 11.3, the process dynamics are partitioned into two cascade stages $P_1(s)$ and $P_2(s)$ to permit disturbance entry $d$ between them. When evaluating command tracking performance ($d = 0$), the cascade blocks compose linearly as $y = P_2(P_1 \nu) = (P_1 P_2) \nu$, matching the lumped plant transfer function $P = P_1 P_2$ of Figure 11.1.

### 1.59.hard

**Answer:**
For the $n$-stage lead compensator

$$
C_n(s) = \left(\frac{s\sqrt[n]{k} + a}{s + a}\right)^n
$$

with $a > 0$, $k > 1$, and positive integer $n$:

1. Gain Needed for Maximum Phase Lead $\varphi$:
The total high-frequency gain $k$ required to achieve a maximum phase lead $\varphi \in (0, n\pi/2)$ is

$$
k = \left(1 + 2\tan^2(\varphi/n) + 2\tan(\varphi/n)\sqrt{1 + \tan^2(\varphi/n)}\right)^n.
$$

Proof:
Let $\beta = \sqrt[n]{k} > 1$. The compensator consists of $n$ identical cascaded first-order lead stages:

$$
C_n(s) = [C_1(s)]^n, \qquad C_1(s) = \frac{\beta s + a}{s + a}.
$$

Evaluating along the imaginary axis $s = i\omega$ with frequency $\omega > 0$:

$$
C_1(i\omega) = \frac{a + i\beta\omega}{a + i\omega}.
$$

The phase contribution of a single stage is

$$
\phi_1(\omega) = \arg C_1(i\omega) = \arctan\left(\frac{\beta\omega}{a}\right) - \arctan\left(\frac{\omega}{a}\right).
$$

To find the frequency $\omega_{\max}$ maximizing $\phi_1(\omega)$, differentiate with respect to $\omega$:

$$
\frac{d\phi_1}{d\omega} = \frac{\beta/a}{1 + (\beta\omega/a)^2} - \frac{1/a}{1 + (\omega/a)^2} = 0
$$

$$
\frac{\beta}{1 + \beta^2(\omega/a)^2} = \frac{1}{1 + (\omega/a)^2} \implies \beta + \beta(\omega/a)^2 = 1 + \beta^2(\omega/a)^2
$$

$$
(\beta^2 - \beta)(\omega/a)^2 = \beta - 1.
$$

Since $\beta > 1$, dividing both sides by $\beta - 1$ gives:

$$
\beta(\omega/a)^2 = 1 \implies \omega_{\max} = \frac{a}{\sqrt{\beta}} = \frac{a}{k^{1/(2n)}}.
$$

Because all $n$ stages are identical, the total compensator phase is $\Phi(\omega) = n \phi_1(\omega)$, which achieves its global maximum at the exact same frequency $\omega_{\max}$.
The maximum phase lead per stage is $\varphi_1 = \varphi / n$.
Evaluating $\tan(\varphi_1)$ using the tangent subtraction formula with $x = \omega_{\max}/a = 1/\sqrt{\beta}$:

$$
\tan(\varphi/n) = \tan(\phi_1(\omega_{\max})) = \frac{\beta x - x}{1 + \beta x^2} = \frac{\beta(1/\sqrt{\beta}) - 1/\sqrt{\beta}}{1 + \beta(1/\beta)} = \frac{\sqrt{\beta} - 1/\sqrt{\beta}}{2} = \frac{\beta - 1}{2\sqrt{\beta}}.
$$

Let $u = \tan(\varphi/n) > 0$. The equation becomes:

$$
2u = \sqrt{\beta} - \frac{1}{\sqrt{\beta}} \iff \beta - 2u\sqrt{\beta} - 1 = 0.
$$

Solving this quadratic equation for the positive root $\sqrt{\beta} > 0$:

$$
\sqrt{\beta} = \frac{2u + \sqrt{4u^2 + 4}}{2} = u + \sqrt{1 + u^2} = \tan(\varphi/n) + \sqrt{1 + \tan^2(\varphi/n)}.
$$

Squaring both sides to find $\beta$:

$$
\beta = \left( u + \sqrt{1 + u^2} \right)^2 = u^2 + 2u\sqrt{1 + u^2} + 1 + u^2 = 1 + 2u^2 + 2u\sqrt{1 + u^2}
$$

$$
\beta = 1 + 2\tan^2(\varphi/n) + 2\tan(\varphi/n)\sqrt{1 + \tan^2(\varphi/n)}.
$$

Since $k = \beta^n$, raising $\beta$ to the $n$-th power yields:

$$
k = \left(1 + 2\tan^2(\varphi/n) + 2\tan(\varphi/n)\sqrt{1 + \tan^2(\varphi/n)}\right)^n.
$$

2. Limit as $n \to \infty$:
To evaluate the asymptotic behavior as the number of stages $n \to \infty$ for a fixed desired phase lead $\varphi$:
As $n \to \infty$, the per-stage angle $\epsilon = \varphi/n \to 0$.
Using the Taylor series expansions $\tan(\epsilon) = \epsilon + \mathcal{O}(\epsilon^3)$, $\tan^2(\epsilon) = \epsilon^2 + \mathcal{O}(\epsilon^4)$, and $\sqrt{1 + \tan^2(\epsilon)} = 1 + \frac{1}{2}\epsilon^2 + \mathcal{O}(\epsilon^4)$:

$$
\beta = 1 + 2\epsilon^2 + 2(\epsilon + \mathcal{O}(\epsilon^3))\left(1 + \frac{1}{2}\epsilon^2 + \mathcal{O}(\epsilon^4)\right) = 1 + 2\epsilon + 2\epsilon^2 + \mathcal{O}(\epsilon^3) = 1 + \frac{2\varphi}{n} + \mathcal{O}\left(\frac{1}{n^2}\right).
$$

Taking the limit of $k = \beta^n$ as $n \to \infty$:

$$
\lim_{n \to \infty} k = \lim_{n \to \infty} \left( 1 + \frac{2\varphi}{n} + \mathcal{O}\left(\frac{1}{n^2}\right) \right)^n = \exp\left( \lim_{n \to \infty} n \ln\left(1 + \frac{2\varphi}{n} + \dots\right) \right) = \exp(2\varphi) = e^{2\varphi}.
$$

Therefore, in the limit of infinitely many infinitesimal lead stages, the minimum required high-frequency gain converges to $e^{2\varphi}$.

### 1.60.hard

**Answer:**
For the loop transfer function

$$
L(s) = k \frac{z - s}{s - p}, \qquad z, p > 0, \quad z \ne p
$$

under unity negative feedback:

1. Closed-Loop Stability Condition:
The closed-loop characteristic equation is

$$
1 + L(s) = 1 + k \frac{z - s}{s - p} = 0 \iff (s - p) + k(z - s) = 0 \iff (1 - k)s + (kz - p) = 0.
$$

For $k \ne 1$, the unique closed-loop pole is located at

$$
s_{cl} = \frac{p - kz}{1 - k}.
$$

For internal stability, the pole must reside strictly in the open left half-plane ($s_{cl} < 0$):
- If $p < z$: Stability requires $1 - k > 0$ and $p - kz < 0$, giving the stability interval:

$$
\frac{p}{z} < k < 1.
$$

- If $p > z$: Stability requires $1 - k < 0$ and $p - kz > 0$, giving the stability interval:

$$
1 < k < \frac{p}{z}.
$$

Combining both cases, the closed-loop system is internally stable if and only if

$$
\frac{p}{z} < k < 1 \quad (\text{if } p < z), \qquad \text{or} \qquad 1 < k < \frac{p}{z} \quad (\text{if } p > z).
$$

2. Largest Stability Margin and Optimal Gain:
The stability margin is defined as $s_m = \inf_{\omega} |1 + L(i\omega)|$.
Evaluating along the imaginary axis $s = i\omega$:

$$
1 + L(i\omega) = \frac{(kz - p) + i\omega(1 - k)}{-p + i\omega}.
$$

The squared distance from $-1$ is

$$
|1 + L(i\omega)|^2 = \frac{(kz - p)^2 + \omega^2(1 - k)^2}{p^2 + \omega^2} = (1 - k)^2 + \frac{(kz - p)^2 - p^2(1 - k)^2}{p^2 + \omega^2}.
$$

Because the derivative with respect to $\omega^2 \ge 0$ has constant sign, the distance function is monotonic across all frequencies $\omega \in [0, \infty)$, with the special optimal case becoming constant. Therefore, the infimum over all frequencies is attained at the frequency boundaries $\omega = 0$ or $\omega \to \infty$; in the constant case both boundaries and every intermediate frequency give the same value:

$$
s_m(k) = \min\left( |1 - k|, \; \frac{|kz - p|}{p} \right).
$$

Within the stability interval, as $k$ varies, one boundary distance monotonically increases while the other monotonically decreases. The maximum stability margin occurs at their unique intersection:

$$
|1 - k| = \frac{|kz - p|}{p} \implies p(1 - k) = kz - p \iff k(p + z) = 2p.
$$

Thus, the optimal controller gain is

$$
k^* = \frac{2p}{p + z}.
$$

Evaluating the stability margin at $k^*$:

$$
s_m = |1 - k^*| = \left| 1 - \frac{2p}{p + z} \right| = \frac{|p - z|}{p + z}.
$$

3. Pole-Zero Ratios for $s_m = 2/3$:
Setting the maximum stability margin equal to $2/3$:

$$
\frac{|p - z|}{p + z} = \frac{2}{3}.
$$

Dividing numerator and denominator by $z > 0$ and defining the ratio $r = p/z > 0$:

$$
\frac{|r - 1|}{r + 1} = \frac{2}{3}.
$$

- For $r > 1$ ($p > z$):

$$
\frac{r - 1}{r + 1} = \frac{2}{3} \implies 3(r - 1) = 2(r + 1) \implies 3r - 3 = 2r + 2 \implies r = 5.
$$

- For $r < 1$ ($p < z$):

$$
\frac{1 - r}{r + 1} = \frac{2}{3} \implies 3(1 - r) = 2(r + 1) \implies 3 - 3r = 2r + 2 \implies 5r = 1 \implies r = \frac{1}{5} = 0.2.
$$

Therefore, the pole-zero ratios giving $s_m = 2/3$ are

$$
\frac{p}{z} = 5 \qquad \text{or} \qquad \frac{p}{z} = \frac{1}{5} = 0.2.
$$

### 1.61.hard

**Answer:**
For an internally stabilizing linear time-invariant controller $C(s)$ operating on a plant $P(s)$:

1. Sensitivity Bound for Real RHP Pole $p > 0$ and Real RHP Zero $z > 0$ ($p \ne z$):

$$
\sup_{\omega} |S(i\omega)| \ge \frac{p + z}{|p - z|}.
$$

Proof via the Maximum Modulus Theorem:
The sensitivity function is $S(s) = \frac{1}{1 + P(s)C(s)}$ and the complementary sensitivity function is $T(s) = \frac{P(s)C(s)}{1 + P(s)C(s)}$.
Internal stability requires that the closed-loop transfer functions $S(s)$ and $T(s)$ be analytic and bounded in the closed right half-plane $\overline{\mathbb{C}^+} = \{s \in \mathbb{C} : \operatorname{Re}(s) \ge 0\}$.
At the unstable plant pole $s = p$, $P(p) = \infty$, so internal stability demands that the feedback loop not excite this pole, which enforces the interpolation conditions:

$$
S(p) = 0, \qquad T(p) = 1.
$$

At the nonminimum-phase plant zero $s = z$, $P(z) = 0$, which enforces the interpolation conditions:

$$
T(z) = 0, \qquad S(z) = 1 - T(z) = 1.
$$

To remove the zero of $S(s)$ at $s = p$, introduce the first-order all-pass Blaschke factor for the pole:

$$
B_p(s) = \frac{s - p}{s + p}.
$$

Along the imaginary axis $s = i\omega$:

$$
|B_p(i\omega)| = \left| \frac{i\omega - p}{i\omega + p} \right| = \frac{\sqrt{\omega^2 + p^2}}{\sqrt{\omega^2 + p^2}} = 1.
$$

Define the auxiliary function

$$
f(s) = \frac{S(s)}{B_p(s)} = S(s) \left( \frac{s + p}{s - p} \right).
$$

Because $S(s)$ is analytic in $\overline{\mathbb{C}^+}$ and possesses a zero at $s = p$ ($S(p) = 0$), the singularity at $s = p$ is removable. Hence $f(s)$ is analytic in the entire closed right half-plane $\overline{\mathbb{C}^+}$. It is also bounded there: $S$ is bounded in $\overline{\mathbb{C}^+}$, $|1/B_p(s)| = |s + p|/|s - p| \to 1$ as $|s| \to \infty$, and near $s = p$ the singularity is removable.
On the imaginary boundary $s = i\omega$:

$$
|f(i\omega)| = \frac{|S(i\omega)|}{|B_p(i\omega)|} = |S(i\omega)|.
$$

By the Maximum Modulus Theorem applied to $f(s)$ in the right half-plane, the magnitude of $f(s)$ at any point in the interior of the right half-plane is bounded above by its supremum on the boundary:

$$
|f(s_0)| \le \sup_{\omega} |f(i\omega)| = \sup_{\omega} |S(i\omega)| \qquad \forall s_0 \in \mathbb{C}^+.
$$

Evaluating $f(s)$ at the real RHP zero $s_0 = z > 0$, using the interpolation condition $S(z) = 1$:

$$
f(z) = S(z) \left( \frac{z + p}{z - p} \right) = 1 \cdot \left( \frac{p + z}{z - p} \right).
$$

Taking the absolute value:

$$
|f(z)| = \frac{p + z}{|p - z|}.
$$

Consequently:

$$
\sup_{\omega} |S(i\omega)| \ge \frac{p + z}{|p - z|}.
$$

2. Complementary Sensitivity Bound for Real RHP Pole $p > 0$ and Time Delay $\tau > 0$:

$$
\sup_{\omega} |T(i\omega)| \ge e^{p\tau}.
$$

Proof via the Maximum Modulus Theorem:
For a plant with time delay $P(s) = P_0(s) e^{-s\tau}$ where $P_0(s)$ has an unstable pole at $s = p > 0$:
The complementary sensitivity function is

$$
T(s) = \frac{P_0(s) C(s) e^{-s\tau}}{1 + P_0(s) C(s) e^{-s\tau}}.
$$

Internal stability requires that $T(s)$ be analytic in $\overline{\mathbb{C}^+}$, satisfying the interpolation condition $T(p) = 1$ at the unstable plant pole $s = p$.
Define the auxiliary function:

$$
g(s) = T(s) e^{s\tau}.
$$

Analyticity of $T$ alone is not enough here, because $e^{s\tau}$ is unbounded as $\operatorname{Re}(s) \to +\infty$ and the maximum modulus theorem on the unbounded half-plane needs a bounded function. Instead, factor out the delay:

$$
T(s) = e^{-s\tau} T_0(s), \qquad T_0(s) = \frac{P_0(s) C(s)}{1 + P_0(s) C(s) e^{-s\tau}} = P_0(s) C(s) S(s).
$$

Internal stability makes $S$ analytic and bounded in $\overline{\mathbb{C}^+}$. At each closed right-half-plane pole of $P_0 C$ (in particular at $s = p$), $S = 1/(1 + P_0 C e^{-s\tau})$ has a zero of the same order, because $e^{-s\tau} \ne 0$. So $T_0 = P_0 C S$ has only removable singularities there and is analytic in $\overline{\mathbb{C}^+}$. Because $P_0 C$ is proper, $|P_0(s) C(s)|$ is bounded for large $|s|$. Together with the boundedness of $S$, this makes $T_0$ bounded in $\overline{\mathbb{C}^+}$. Hence

$$
g(s) = T(s) e^{s\tau} = T_0(s)
$$

is analytic and bounded throughout $\overline{\mathbb{C}^+}$.
Evaluating $g(s)$ along the imaginary axis $s = i\omega$:

$$
|g(i\omega)| = |T(i\omega)| \cdot |e^{i\omega\tau}| = |T(i\omega)| \cdot 1 = |T(i\omega)|.
$$

Applying the Maximum Modulus Theorem to $g(s)$ in the right half-plane:

$$
|g(s_0)| \le \sup_{\omega} |g(i\omega)| = \sup_{\omega} |T(i\omega)| \qquad \forall s_0 \in \mathbb{C}^+.
$$

Evaluating $g(s)$ at the unstable pole $s_0 = p > 0$, using the interpolation condition $T(p) = 1$:

$$
g(p) = T(p) e^{p\tau} = 1 \cdot e^{p\tau} = e^{p\tau}.
$$

Taking the absolute value:

$$
|g(p)| = e^{p\tau}.
$$

Therefore:

$$
\sup_{\omega} |T(i\omega)| \ge e^{p\tau}.
$$

### 1.62.hard

**Answer:**
At the gain crossover frequency $\omega_{gc}$, the magnitudes of the sensitivity function $S(s) = \frac{1}{1 + L(s)}$ and complementary sensitivity function $T(s) = \frac{L(s)}{1 + L(s)}$ are equal and given in terms of the phase margin $\varphi_m$ by

$$
|S(i\omega_{gc})| = |T(i\omega_{gc})| = \frac{1}{2\sin(\varphi_m/2)}.
$$

1. Loop Gain Expression at Crossover:
By definition of the gain crossover frequency $\omega_{gc}$, the magnitude of the loop transfer function is unity:

$$
|L(i\omega_{gc})| = 1.
$$

The phase margin $\varphi_m$ is defined as the phase angle of $L(i\omega_{gc})$ relative to $-\pi$:

$$
\arg L(i\omega_{gc}) = -\pi + \varphi_m.
$$

Writing $L(i\omega_{gc})$ in polar and rectangular form:

$$
L(i\omega_{gc}) = |L(i\omega_{gc})| e^{i\arg L(i\omega_{gc})} = 1 \cdot e^{i(-\pi + \varphi_m)} = e^{-i\pi} e^{i\varphi_m} = -e^{i\varphi_m}.
$$

Using Euler's formula:

$$
L(i\omega_{gc}) = -(\cos\varphi_m + i\sin\varphi_m) = -\cos\varphi_m - i\sin\varphi_m.
$$

2. Derivation of the Denominator Magnitude $|1 + L(i\omega_{gc})|$:
Adding $1$ to $L(i\omega_{gc})$:

$$
1 + L(i\omega_{gc}) = 1 - e^{i\varphi_m} = (1 - \cos\varphi_m) - i\sin\varphi_m.
$$

Computing the squared Euclidean magnitude in the complex plane:

$$
|1 + L(i\omega_{gc})|^2 = (1 - \cos\varphi_m)^2 + (-\sin\varphi_m)^2 = 1 - 2\cos\varphi_m + \cos^2\varphi_m + \sin^2\varphi_m.
$$

Using the fundamental identity $\cos^2\varphi_m + \sin^2\varphi_m = 1$:

$$
|1 + L(i\omega_{gc})|^2 = 2 - 2\cos\varphi_m = 2(1 - \cos\varphi_m).
$$

Applying the trigonometric half-angle identity $1 - \cos\varphi_m = 2\sin^2(\varphi_m/2)$:

$$
|1 + L(i\omega_{gc})|^2 = 2 \cdot 2\sin^2(\varphi_m/2) = 4\sin^2(\varphi_m/2).
$$

Taking the positive square root (for standard stable feedback systems with $0 < \varphi_m < \pi$, $\sin(\varphi_m/2) > 0$):

$$
|1 + L(i\omega_{gc})| = 2\sin(\varphi_m/2).
$$

3. Evaluation of Sensitivity Functions:
For the sensitivity function:

$$
|S(i\omega_{gc})| = \left| \frac{1}{1 + L(i\omega_{gc})} \right| = \frac{1}{|1 + L(i\omega_{gc})|} = \frac{1}{2\sin(\varphi_m/2)}.
$$

For the complementary sensitivity function:

$$
|T(i\omega_{gc})| = \left| \frac{L(i\omega_{gc})}{1 + L(i\omega_{gc})} \right| = \frac{|L(i\omega_{gc})|}{|1 + L(i\omega_{gc})|}.
$$

Because $|L(i\omega_{gc})| = 1$:

$$
|T(i\omega_{gc})| = \frac{1}{|1 + L(i\omega_{gc})|} = \frac{1}{2\sin(\varphi_m/2)}.
$$

Therefore:

$$
|S(i\omega_{gc})| = |T(i\omega_{gc})| = \frac{1}{2\sin(\varphi_m/2)}.
$$

### 1.63.hard

**Answer:**
Let $T(s)$ be a real-rational, strictly proper transfer function with poles in the open left half-plane, no zeros on the imaginary axis, and $T(0) = 1$. Let $\{z_i\}$ denote its zeros in the open right half-plane $\operatorname{Re}(z_i) > 0$, listed with multiplicity.

1. Proof of the Complementary-Sensitivity Integral Formula:

$$
\int_0^\infty \frac{\log|T(i\omega)|}{\omega^2}\, d\omega = \frac{\pi}{2} T'(0) + \pi \sum_i \mathrm{Re}\,\frac{1}{z_i}.
$$

Proof via Blaschke Factorization and Contour Integration:
Factor $T(s)$ into a minimum-phase transfer function $T_{mp}(s)$ and an all-pass Blaschke product $B(s)$ containing all open right-half-plane zeros:

$$
T(s) = T_{mp}(s) B(s), \qquad B(s) = \prod_i \frac{1 - s/z_i}{1 + s/\bar{z}_i}.
$$

Because $B(0) = \prod_i 1 = 1$ and $T(0) = 1$, the minimum-phase factor satisfies $T_{mp}(0) = 1$.
Along the imaginary axis $s = i\omega$, each Blaschke factor satisfies:

$$
\left| \frac{1 - i\omega/z_i}{1 + i\omega/\bar{z}_i} \right| = \frac{|z_i - i\omega|/|z_i|}{|\bar{z}_i + i\omega|/|\bar{z}_i|} = \frac{|z_i - i\omega|}{|z_i - i\omega|} = 1.
$$

Thus $|B(i\omega)| = 1$ for all $\omega \in \mathbb{R}$, which implies:

$$
|T(i\omega)| = |T_{mp}(i\omega)| \implies \log|T(i\omega)| = \log|T_{mp}(i\omega)|.
$$

Taking the logarithmic derivative of $T(s) = T_{mp}(s) B(s)$:

$$
\frac{T'(s)}{T(s)} = \frac{T_{mp}'(s)}{T_{mp}(s)} + \sum_i \left( \frac{-1/z_i}{1 - s/z_i} - \frac{1/\bar{z}_i}{1 + s/\bar{z}_i} \right).
$$

Evaluating at $s = 0$ with $T(0) = T_{mp}(0) = 1$:

$$
T'(0) = T_{mp}'(0) - \sum_i \left( \frac{1}{z_i} + \frac{1}{\bar{z}_i} \right) = T_{mp}'(0) - 2 \sum_i \operatorname{Re}\frac{1}{z_i}.
$$

Rearranging gives the initial slope of the minimum-phase factor:

$$
T_{mp}'(0) = T'(0) + 2 \sum_i \operatorname{Re}\frac{1}{z_i}.
$$

Because $T_{mp}(s)$ has neither poles nor zeros in the closed right half-plane $\operatorname{Re}(s) \ge 0$, the function $h(s) = \log T_{mp}(s)$ is analytic in $\operatorname{Re}(s) \ge 0$.
Around $s = 0$, $T_{mp}(0) = 1 \implies h(0) = 0$, so $h(s)$ has Taylor expansion:

$$
h(s) = T_{mp}'(0) s + \mathcal{O}(s^2).
$$

Consider the complex function $F(s) = \frac{h(s)}{s^2} = \frac{\log T_{mp}(s)}{s^2}$.
It is analytic in $\operatorname{Re}(s) > 0$ with a simple pole at $s = 0$ having residue:

$$
\operatorname{Res}_{s=0} F(s) = T_{mp}'(0).
$$

Integrate $F(s)$ along a closed right-half-plane contour $\Gamma$ consisting of:
- The imaginary axis from $s = i\epsilon$ to $s = iR$,
- A large semicircle $C_R$ of radius $R \to \infty$ in $\operatorname{Re}(s) > 0$,
- The imaginary axis from $s = -iR$ to $s = -i\epsilon$,
- A small semicircle $C_\epsilon$ of radius $\epsilon \to 0$ in $\operatorname{Re}(s) > 0$ traversed from $-i\epsilon$ to $i\epsilon$, i.e. $s = \epsilon e^{i\theta}$ with $\theta$ increasing from $-\pi/2$ to $\pi/2$ (counterclockwise about the origin).

By Cauchy's theorem, $\oint_\Gamma F(s)\, ds = 0$.
Along $C_R$, since $T$ is strictly proper, $\log T_{mp}(s) \sim -k \log s$, so $\int_{C_R} \frac{\log T_{mp}(s)}{s^2}\, ds \to 0$ as $R \to \infty$.
Along the small semicircle $C_\epsilon$, by the fractional residue theorem (a half turn counterclockwise, $\int_{C_\epsilon} ds/s = \int_{-\pi/2}^{\pi/2} i\, d\theta = i\pi$):

$$
\int_{C_\epsilon} F(s)\, ds = i \pi \operatorname{Res}_{s=0} F(s) = i \pi T_{mp}'(0).
$$

Along the imaginary axis segments $s = i\omega$:

$$
\int_{\text{axis}} F(s)\, ds = \int_\epsilon^R \frac{h(i\omega)}{(i\omega)^2} i\, d\omega + \int_{-R}^{-\epsilon} \frac{h(i\omega)}{(i\omega)^2} i\, d\omega = -i \int_\epsilon^R \frac{h(i\omega) + h(-i\omega)}{\omega^2}\, d\omega.
$$

Since $T_{mp}(s)$ has real coefficients, $T_{mp}(-i\omega) = \overline{T_{mp}(i\omega)}$, so:

$$
h(i\omega) + h(-i\omega) = \log T_{mp}(i\omega) + \log \overline{T_{mp}(i\omega)} = \log|T_{mp}(i\omega)|^2 = 2\log|T_{mp}(i\omega)| = 2\log|T(i\omega)|.
$$

Therefore:

$$
\int_{\text{axis}} F(s)\, ds = -2i \int_0^\infty \frac{\log|T(i\omega)|}{\omega^2}\, d\omega.
$$

Combining all contour segments:

$$
-2i \int_0^\infty \frac{\log|T(i\omega)|}{\omega^2}\, d\omega + i \pi T_{mp}'(0) = 0 \implies \int_0^\infty \frac{\log|T(i\omega)|}{\omega^2}\, d\omega = \frac{\pi}{2} T_{mp}'(0).
$$

Substituting $T_{mp}'(0) = T'(0) + 2 \sum_i \operatorname{Re}\frac{1}{z_i}$ yields:

$$
\int_0^\infty \frac{\log|T(i\omega)|}{\omega^2}\, d\omega = \frac{\pi}{2} T'(0) + \pi \sum_i \operatorname{Re}\frac{1}{z_i}.
$$

2. Simplified Expression When $T'(0) = 0$:
When the system has zero slope at the origin ($T'(0) = 0$):

$$
\int_0^\infty \frac{\log|T(i\omega)|}{\omega^2}\, d\omega = \pi \sum_i \mathrm{Re}\,\frac{1}{z_i}.
$$

3. Importance of the Normalization and Derivative Term:
- The normalization $T(0) = 1$ corresponds to asymptotic tracking of step reference commands ($y(\infty) = r_0$, zero steady-state position error). Mathematically, $T(0) = 1$ ensures that $\log|T(0)| = 0$. If $|T(0)|\ne1$, the nonzero constant $\log|T(0)|$ causes a non-integrable $1/\omega^2$ term. The normalization $T(0)=1$ also fixes the logarithm branch and derivative convention used in this proof; $T(0)=-1$ can have a finite integral but requires the corresponding logarithmic derivative $T\prime(0)/T(0)$.
- The derivative $T'(0)$ is directly related to the steady-state tracking error for ramp inputs (the velocity error constant $K_v$):
$$
e_v = \lim_{s \to 0} \frac{1 - T(s)}{s} = -T'(0).
$$
A design with zero velocity error requires $T'(0) = 0$. If $T'(0) \ne 0$, the low-frequency ramp-tracking lag contributes an unavoidable bias term $\frac{\pi}{2} T'(0)$ to the integral trade-off.
- The summation term $\pi \sum_i \operatorname{Re}(1/z_i) > 0$ reveals the fundamental performance penalty of right-half-plane zeros: because every RHP zero has $\operatorname{Re}(z_i) > 0 \implies \operatorname{Re}(1/z_i) > 0$, nonminimum-phase zeros inject positive area under $\frac{\log|T(i\omega)|}{\omega^2}$. When $T'(0) = 0$ (or, more generally, whenever the right-hand side $\frac{\pi}{2} T'(0) + \pi \sum_i \operatorname{Re}(1/z_i)$ is positive), the integral is positive, which forces $|T(i\omega)| > 1$ over some frequency band, creating unavoidable complementary-sensitivity peaking and possible amplification of measurement noise. This frequency-domain peaking does not, by itself, imply step-response overshoot. Without the positive-integral condition, even frequency-domain peaking is not forced. For example, $T(s) = \frac{1 - s/10}{(s + 1)^2}$ has an RHP zero at $z = 10$ but $|T(i\omega)| \le 1$ for all $\omega$, because its negative slope $T'(0) = -2.1$ makes the right-hand side $\frac{\pi}{2}(-2.1) + \frac{\pi}{10} < 0$.

### 1.64.hard

**Answer:**
For nominal plant $P_1(s) = \frac{1}{s + 1}$ and perturbed plant $P_a(s) = \frac{s + a}{(s + 1)^2}$ with nonzero real $a$:

1. Mathematical Expressions and Pole Locations of the Uncertainties:
- Additive Uncertainty $\Delta_A(s)$:
Defined by $P_a = P_1 + \Delta_A$:

$$
\Delta_A(s) = P_a(s) - P_1(s) = \frac{s + a}{(s + 1)^2} - \frac{s + 1}{(s + 1)^2} = \frac{a - 1}{(s + 1)^2}.
$$

The poles of $\Delta_A(s)$ are located at $s = -1$ (a double pole). Because the poles are completely independent of the parameter $a$ and reside strictly in the open left half-plane ($\operatorname{Re}(s) = -1 < 0$), $\Delta_A(s)$ is stable and proper for all real $a \in \mathbb{R}$.

- Multiplicative Uncertainty $\Delta_M(s)$:
Defined by $P_a = P_1 (1 + \Delta_M)$:

$$
\Delta_M(s) = \frac{P_a(s)}{P_1(s)} - 1 = \frac{(s + a)/(s + 1)^2}{1/(s + 1)} - 1 = \frac{s + a}{s + 1} - 1 = \frac{a - 1}{s + 1}.
$$

The pole of $\Delta_M(s)$ is located at $s = -1$ (a single pole). Again, this pole is independent of $a$ and resides strictly in the open left half-plane ($\operatorname{Re}(s) = -1 < 0$). Thus $\Delta_M(s)$ is stable and strictly proper for all real $a \in \mathbb{R}$.

- Feedback Uncertainty $\Delta_F(s)$:
Defined by $P_a = \frac{P_1}{1 + \Delta_F P_1}$:

$$
1 + \Delta_F(s) P_1(s) = \frac{P_1(s)}{P_a(s)} = \frac{1/(s + 1)}{(s + a)/(s + 1)^2} = \frac{s + 1}{s + a}
$$

$$
\Delta_F(s) P_1(s) = \frac{s + 1}{s + a} - 1 = \frac{1 - a}{s + a}
$$

$$
\Delta_F(s) = \frac{(1 - a)(s + 1)}{s + a}.
$$

The pole of $\Delta_F(s)$ is located at $s = -a$.

2. Admissibility and Path Analysis:
By definition, an admissible uncertainty perturbation $\Delta(s)$ must be a proper real-rational transfer function with all poles strictly in the open left half-plane ($\operatorname{Re}(p) < 0$), and any admissible path $t \mapsto \Delta(t)$ connecting models must be continuous with bounded $\mathcal{H}_\infty$ norm $\|\Delta(t)\|_\infty < \infty$.

- Additive and Multiplicative Uncertainty Paths:
For both additive and multiplicative uncertainty, the poles remain fixed at $s = -1 \in \text{LHP}$ for all $a \in \mathbb{R}$.
For any target parameter $a^* \in \mathbb{R}$ (whether $a^* > 0$ or $a^* < 0$), consider the linear path $a(t) = 1 + t(a^* - 1)$ for $t \in [0, 1]$.
Along this path:
- $\|\Delta_A(t)\|_\infty = |a(t) - 1| = t |a^* - 1| \le |a^* - 1| < \infty$.
- $\|\Delta_M(t)\|_\infty = |a(t) - 1| = t |a^* - 1| \le |a^* - 1| < \infty$.
Both paths are continuous, remain in the space of stable proper rational functions, and have bounded $\mathcal{H}_\infty$ norm for all $t \in [0, 1]$. Therefore, additive and multiplicative uncertainties permit continuous admissible paths from $a = 1$ to ANY nonzero real value $a$, whether positive or negative.

- Feedback Uncertainty Path Limitation:
For feedback uncertainty, the pole of $\Delta_F(s)$ is $s = -a$.
- For $a > 0$: The pole $s = -a$ resides strictly in the open left half-plane ($\operatorname{Re}(s) = -a < 0$). For any $a^* > 0$, the path $a(t) = 1 + t(a^* - 1)$ maintains $-a(t) < 0$ and bounded $\mathcal{H}_\infty$ norm $\|\Delta_F(t)\|_\infty = |1 - a(t)| \max\left(1, \frac{1}{a(t)}\right) < \infty$, since $|\Delta_F(i\omega)| = |1 - a| \sqrt{(\omega^2 + 1)/(\omega^2 + a^2)}$ is monotone in $\omega$ between $|1 - a|/a$ at $\omega = 0$ and $|1 - a|$ as $\omega \to \infty$. The path is continuous in $\mathcal{H}_\infty$ because $\Delta_F(t)$ depends continuously on $a(t)$ while $a(t)$ stays bounded away from $0$. Thus feedback uncertainty permits an admissible path from $a = 1$ to any $a > 0$.
- For $a < 0$: The pole of $\Delta_F(s)$ is at $s = -a > 0$, which lies strictly in the open right half-plane. A perturbation with an RHP pole is internally unstable and inadmissible.
- Non-existence of Path from $a = 1$ to $a < 0$: The feedback uncertainty is uniquely determined by the plant: $P_a = P_1/(1 + \Delta_F P_1)$ is equivalent to $\Delta_F = 1/P_a - 1/P_1$, so the only $\Delta_F$ that represents $P_{a_1}$ is $\Delta_F = \frac{(1 - a_1)(s + 1)}{s + a_1}$. For $a_1 < 0$ this has its pole at $s = -a_1 > 0$ in the open right half-plane, so it is not admissible. Any admissible path consists of admissible uncertainties at every point, including its endpoint. Therefore no admissible path, continuous or not, can end at $P_{a_1}$ with $a_1 < 0$. (The same uniqueness also excludes $a = 0$, where the pole sits at $s = 0$ on the imaginary axis, and $\|\Delta_F\|_\infty \ge |\Delta_F(0)| = |1 - a|/a \to \infty$ as $a \to 0^+$.)
Consequently, feedback uncertainty does not permit a path from $a = 1$ to any $a < 0$.

### 1.65.hard

**Answer:**
For two linear processes $P_1(s)$ and $P_2(s)$ operating with the same feedback controller $C(s)$:

1. Difference in Complementary Sensitivity Functions:
The complementary sensitivity function is $T(P, C) = \frac{PC}{1 + PC}$. The difference between the complementary sensitivity functions for $P_1$ and $P_2$ is

$$
T(P_1, C) - T(P_2, C) = \frac{(P_1 - P_2)C}{(1 + P_1 C)(1 + P_2 C)}.
$$

Proof:
Express both transfer functions over their common denominator:

$$
T(P_1, C) - T(P_2, C) = \frac{P_1 C}{1 + P_1 C} - \frac{P_2 C}{1 + P_2 C} = \frac{P_1 C(1 + P_2 C) - P_2 C(1 + P_1 C)}{(1 + P_1 C)(1 + P_2 C)}.
$$

Expanding the numerator:

$$
P_1 C(1 + P_2 C) - P_2 C(1 + P_1 C) = (P_1 C + P_1 P_2 C^2) - (P_2 C + P_1 P_2 C^2) = P_1 C - P_2 C = (P_1 - P_2)C.
$$

Substituting this result into the numerator yields:

$$
T(P_1, C) - T(P_2, C) = \frac{(P_1 - P_2)C}{(1 + P_1 C)(1 + P_2 C)}.
$$

2. Difference in Sensitivity Functions:
The sensitivity function is $S(P, C) = \frac{1}{1 + PC}$. The difference between the sensitivity functions for $P_1$ and $P_2$ is

$$
S(P_1, C) - S(P_2, C) = -\frac{(P_1 - P_2)C}{(1 + P_1 C)(1 + P_2 C)}.
$$

Proof:
Express both transfer functions over their common denominator:

$$
S(P_1, C) - S(P_2, C) = \frac{1}{1 + P_1 C} - \frac{1}{1 + P_2 C} = \frac{(1 + P_2 C) - (1 + P_1 C)}{(1 + P_1 C)(1 + P_2 C)}.
$$

Simplifying the numerator:

$$
(1 + P_2 C) - (1 + P_1 C) = P_2 C - P_1 C = -(P_1 - P_2)C.
$$

Substituting back yields:

$$
S(P_1, C) - S(P_2, C) = -\frac{(P_1 - P_2)C}{(1 + P_1 C)(1 + P_2 C)}.
$$

Notice that because $S(P, C) + T(P, C) = 1$ identically for any plant $P$ and controller $C$:

$$
S(P_1, C) - S(P_2, C) = [1 - T(P_1, C)] - [1 - T(P_2, C)] = -(T(P_1, C) - T(P_2, C)).
$$

In terms of the individual sensitivity functions $S_1 = S(P_1, C) = \frac{1}{1 + P_1 C}$ and $S_2 = S(P_2, C) = \frac{1}{1 + P_2 C}$, both differences can be written concisely in product form:

$$
T(P_1, C) - T(P_2, C) = S_1 S_2 (P_1 - P_2) C
$$

$$
S(P_1, C) - S(P_2, C) = -S_1 S_2 (P_1 - P_2) C.
$$

### 1.66.hard

**Answer:**
For Bode's ideal loop transfer function

$$
L(s) = \left(\frac{\omega_c}{s}\right)^n, \qquad \omega_c > 0, \quad 1 < n < 2
$$

evaluated on its principal branch along the imaginary axis $s = i\omega$:

1. Gain-Crossover Frequency $\omega_{gc}$:
Evaluating the magnitude of $L(i\omega)$:

$$
|L(i\omega)| = \left| \left( \frac{\omega_c}{i\omega} \right)^n \right| = \left( \frac{\omega_c}{\omega} \right)^n.
$$

Setting $|L(i\omega_{gc})| = 1$:

$$
\left( \frac{\omega_c}{\omega_{gc}} \right)^n = 1 \implies \frac{\omega_c}{\omega_{gc}} = 1 \implies \omega_{gc} = \omega_c.
$$

The gain-crossover frequency is identically $\omega_{gc} = \omega_c$ for all exponents $n \in (1, 2)$ and is completely independent of $n$.

2. Phase Margin $\varphi_m$:
Since $i = e^{i\pi/2}$, the loop frequency response is

$$
L(i\omega) = \left( \frac{\omega_c}{\omega e^{i\pi/2}} \right)^n = \left( \frac{\omega_c}{\omega} \right)^n e^{-i n \pi/2}.
$$

The phase angle is strictly constant across all frequencies $\omega > 0$:

$$
\arg L(i\omega) \equiv -n \frac{\pi}{2} \text{ rad} = -90^\circ n.
$$

By definition, the phase margin is $\varphi_m = 180^\circ + \arg L(i\omega_{gc})$:

$$
\varphi_m = 180^\circ - 90^\circ n.
$$

In radians, this is

$$
\varphi_m = \pi - \frac{n\pi}{2} = \pi\left(1 - \frac{n}{2}\right).
$$

For $1 < n < 2$, the phase margin satisfies $0^\circ < \varphi_m < 90^\circ$.

3. Distance Stability Margin $s_m$:
The stability margin is defined as the shortest Euclidean distance from the critical point $-1 + 0i$ to the Nyquist curve:

$$
s_m = \inf_{\omega > 0} |1 + L(i\omega)|.
$$

Because the phase angle $\arg L(i\omega) \equiv -n\pi/2$ is completely independent of frequency, the entire Nyquist locus for $\omega \in (0, \infty)$ is a straight ray emanating from the origin in the direction of the constant angle $\theta = -n\pi/2$.
The critical point $-1$ lies on the negative real axis at distance $1$ from the origin, corresponding to angle $\pi$.
The angle between the negative real axis (vector pointing toward $-1$) and the Nyquist ray is

$$
\theta_{\text{ray}} = \pi - \frac{n\pi}{2} = \pi\left(1 - \frac{n}{2}\right) = \varphi_m.
$$

Because $1 < n < 2$, the orthogonal projection of the point $-1$ onto the ray falls along the ray at a positive distance $r^* = 1 \cdot \cos(\pi(1 - n/2)) > 0$ from the origin, corresponding to the minimizing frequency:

$$
\omega^* = \frac{\omega_c}{[\cos(\pi(1 - n/2))]^{1/n}} > 0.
$$

The shortest distance from $-1$ to this straight ray is the length of the perpendicular line segment connecting $-1$ to the ray. In the right triangle formed by the origin, the critical point $-1$, and the projection point on the ray, the hypotenuse has length $1$ and the angle at the origin is $\theta_{\text{ray}} = \pi(1 - n/2)$. The opposite perpendicular leg gives the distance stability margin:

$$
s_m = 1 \cdot \sin\left(\pi\left(1 - \frac{n}{2}\right)\right) = \sin\left(\pi\left(1 - \frac{n}{2}\right)\right) = \sin(\varphi_m).
$$

4. Geometry of the Straight Nyquist Ray:
- For an ordinary integer-order rational transfer function, phase varies with frequency, causing the Nyquist locus to curve through the complex plane.
- For Bode's ideal loop transfer function $L(s) = (\omega_c/s)^n$, the phase is strictly invariant with respect to frequency ($\arg L(i\omega) = -n\pi/2 = \text{const}$).
- Consequently, as $\omega$ varies from $0^+$ to $+\infty$, the point $L(i\omega)$ traverses a straight half-line (ray) from $\infty e^{-in\pi/2}$ to the origin $0$.
- Because the locus is a straight ray, a gain variation by a factor $k$ simply shifts points along the existing ray without altering the phase margin or the direction of the curve.
- Thus, Bode's ideal loop exhibits infinite gain margin and an invariant phase margin $\varphi_m = 180^\circ - 90^\circ n$ for all gain changes, making it the theoretical benchmark for robust feedback design.

### 1.67.hard

**Answer:**
For the process with pure time delay $P(s) = e^{-s\tau} P_0(s)$ and the Smith predictor controller
$$
C(s) = \frac{C_0(s)}{1 + C_0(s)P_0(s)(1 - e^{-s\tau})},
$$
where $C_0(s)$ is a given nominal controller for the delay-free model $P_0(s)$, the sensitivity function $S(s)$ is:
$$
S(s) = \frac{1 + (1 - e^{-s\tau})P_0(s)C_0(s)}{1 + P_0(s)C_0(s)},
$$
and the complementary sensitivity function $T(s)$ is:
$$
T(s) = \frac{P_0(s)C_0(s)}{1 + P_0(s)C_0(s)} e^{-s\tau} = T_0(s) e^{-s\tau},
$$
where $T_0(s) = \frac{P_0(s)C_0(s)}{1 + P_0(s)C_0(s)}$ is the complementary sensitivity of the nominal delay-free closed-loop system.

These transfer functions identically satisfy the fundamental complementarity relation:
$$
S(s) + T(s) = \frac{1 + P_0(s)C_0(s)(1 - e^{-s\tau}) + P_0(s)C_0(s)e^{-s\tau}}{1 + P_0(s)C_0(s)} = \frac{1 + P_0(s)C_0(s)}{1 + P_0(s)C_0(s)} = 1
$$
for all $s \in \mathbb{C}$ for which the loop is well-posed.


To derive these identities, put $Q=P_0C_0$ and $D=1+Q(1-e^{-s\tau})$. Then
$$
PC=\frac{e^{-s\tau}Q}{D},\qquad 1+PC=\frac{D+e^{-s\tau}Q}{D}=\frac{1+Q}{D}.
$$
Taking the reciprocal and multiplying by $PC$ gives the stated $S$ and $T$, respectively.

### 1.68.hard

**Answer:**
1. Nominal Closed-Loop Transfer Functions:
For nominal plant $P(s) = e^{-s}$ and ideal delay compensator $C(s) = \frac{1}{1 - e^{-s}}$ under unity negative feedback, the loop transfer function is $L(s) = \frac{e^{-s}}{1 - e^{-s}}$.
The return difference evaluates to:
$$
1 + L(s) = 1 + \frac{e^{-s}}{1 - e^{-s}} = \frac{1}{1 - e^{-s}}.
$$
The complementary sensitivity and sensitivity functions are:
$$
T(s) = \frac{L(s)}{1 + L(s)} = e^{-s},
$$
$$
S(s) = \frac{1}{1 + L(s)} = 1 - e^{-s}.
$$
These satisfy $S(s) + T(s) = 1$ identically for all $s \in \mathbb{C}$.

2. Instability Under Arbitrarily Small Changes in Delay:
Let the actual plant delay be perturbed to $\tau \ne 1$, so $P_\tau(s) = e^{-\tau s}$, with the controller unchanged. The perturbed closed-loop characteristic equation is:
$$
1 + P_\tau(s)C(s) = 0 \iff 1 - e^{-s} + e^{-\tau s} = 0.
$$
For each integer $m \ge 1$ take the perturbed delays
$$
\tau_m = 1 \pm \frac{1}{2m} \to 1 \quad (m \to \infty),
$$
and look for a root of the form $s_m = \sigma_m + 2\pi m i$. Since $e^{-2\pi m i} = 1$ and $e^{-\tau_m 2\pi m i} = e^{-2\pi m i} e^{\mp \pi i} = -1$, the substitution $x = e^{-\sigma_m}$ gives $e^{-s_m} = x$ and $e^{-\tau_m s_m} = -x^{\tau_m}$, so the characteristic equation becomes
$$
x + x^{\tau_m} = 1.
$$
The function $\varphi(x) = x + x^{\tau_m}$ is continuous and strictly increasing on $[0, 1]$, with $\varphi(0) = 0$ and $\varphi(1) = 2$. So there is a unique root $x_m \in (0, 1)$, and
$$
\sigma_m = -\ln x_m > 0.
$$
Thus $s_m = \sigma_m + 2\pi m i$ (and its conjugate) is a closed-loop pole in the open right half-plane. As $m \to \infty$, $\tau_m \to 1$ and $x_m \to \frac{1}{2}$ (the root of $2x = 1$), so $\sigma_m \to \ln 2 \approx 0.69315$. For example, $\tau = 1.1$ gives $\sigma = 0.6607$, $\tau = 0.9$ gives $\sigma = 0.7303$, and $\tau = 1.01$ gives $\sigma = 0.6897$.
Hence there are unstable perturbed delays $\tau_m$, both larger and smaller than $1$, arbitrarily close to the nominal delay, each with closed-loop poles whose real part is bounded away from zero. The closed-loop system is therefore unstable for arbitrarily small changes in delay.

### 1.69.hard

**Answer:**
1. Singular Values of $H(P, C)$:
The closed-loop transfer matrix
$$
H(P, C) = \frac{1}{1 + PC}\begin{bmatrix} 1 & P \\ C & PC \end{bmatrix}
$$
factors as $H=u v^{T}/(1+PC)$, where $u=(1,C)^T$ and $v=(1,P)^T$. Thus it has rank one wherever the expressions are finite, and the nonzero eigenvalue of $HH^*$ is $\|u\|_2^2\|v\|_2^2/|1+PC|^2$. Taking square roots proves the following singular values; at poles or zeros use continuous limits on the Riemann sphere:
$$
\sigma_2(\omega) = 0,
$$
and
$$
\bar{\sigma}(\omega) = \frac{\sqrt{(1 + |P(i\omega)|^2)(1 + |C(i\omega)|^2)}}{|1 + P(i\omega)C(i\omega)|}.
$$
The $\mathcal{H}_\infty$ norm is the peak maximum singular value across all frequencies:
$$
\|H(P, C)\|_\infty = \sup_{\omega \ge 0} \bar{\sigma}(\omega).
$$

2. Equivalence to the Reciprocal of Chordal Distance:
Let $d(z_1, z_2) = \frac{|z_1 - z_2|}{\sqrt{1 + |z_1|^2}\sqrt{1 + |z_2|^2}}$ denote the chordal metric on the Riemann sphere. For $z_1 = P(i\omega)$ and $z_2 = -1/C(i\omega)$, the chordal distance is:
$$
d(P(i\omega), -1/C(i\omega)) = \frac{|P(i\omega) - (-1/C(i\omega))|}{\sqrt{1 + |P(i\omega)|^2}\sqrt{1 + |-1/C(i\omega)|^2}} = \frac{|1 + P(i\omega)C(i\omega)|}{\sqrt{(1 + |P(i\omega)|^2)(1 + |C(i\omega)|^2)}} = \frac{1}{\bar{\sigma}(\omega)}.
$$
Defining the minimum chordal distance between the frequency responses as $d_v(P, -1/C) = \inf_{\omega \ge 0} d(P(i\omega), -1/C(i\omega))$, we obtain:
$$
\|H(P, C)\|_\infty = \frac{1}{d_v(P, -1/C)}.
$$

3. Generalization of the Distance to the Critical Point:
In classical SISO Nyquist analysis, stability robustness is governed by the shortest Euclidean distance from the loop frequency response $L(i\omega) = P(i\omega)C(i\omega)$ to the critical point $-1$:
$$
s_m = \inf_{\omega \ge 0} |1 + L(i\omega)| = \inf_{\omega \ge 0} |L(i\omega) - (-1)| = \frac{1}{M_s}.
$$
However, Euclidean distance in the $L$-plane distorts margins when the plant or controller has open-loop poles or zeros near the imaginary axis.
On the Riemann sphere, the critical condition $1 + PC = 0$ is equivalent to $P(i\omega) = -1/C(i\omega)$. The chordal distance $d(P(i\omega), -1/C(i\omega))$ measures the true geometric separation between the plant locus $P(i\omega)$ and the critical inverse controller locus $-1/C(i\omega)$ on the compact Riemann sphere. Its minimum value $d_v(P, -1/C) = 1/\|H(P, C)\|_\infty$ is therefore the spherically symmetric, coordinate-free generalization of the closest distance to the critical point.

### 1.70.hard

**Answer:**
For proper real-rational functions $P(s)$ and $C(s)$ forming an internally stable unity negative-feedback loop, the closed-loop Gang of Four transfer matrix is:
$$
H(P, C) = \frac{1}{1 + PC}\begin{bmatrix} 1 & P \\ C & PC \end{bmatrix}.
$$
The maximum singular value of $H(P, C)$ at frequency $\omega$ is:
$$
\bar{\sigma}(\omega) = \frac{\sqrt{(1 + |P(i\omega)|^2)(1 + |C(i\omega)|^2)}}{|1 + P(i\omega)C(i\omega)|},
$$
and the $\mathcal{H}_\infty$ norm is $\|H(P, C)\|_\infty = \sup_{\omega \ge 0} \bar{\sigma}(\omega)$.

The pointwise chordal separation between $P(i\omega)$ and $-1/C(i\omega)$ on the Riemann sphere is:
$$
d(P(i\omega), -1/C(i\omega)) = \frac{|P(i\omega) + 1/C(i\omega)|}{\sqrt{(1 + |P(i\omega)|^2)(1 + |1/C(i\omega)|^2)}} = \frac{|1 + P(i\omega)C(i\omega)|}{\sqrt{(1 + |P(i\omega)|^2)(1 + |C(i\omega)|^2)}} = \frac{1}{\bar{\sigma}(\omega)},
$$
valid wherever $P(i\omega)$ and $C(i\omega)$ are finite and $C(i\omega) \ne 0$.
Internal stability (with well-posedness) guarantees $1 + P(i\omega)C(i\omega) \ne 0$ on the extended imaginary axis. It also excludes imaginary-axis pole/zero cancellations, so $P = \infty$ never occurs together with $C = 0$, and $C = \infty$ never occurs together with $P = 0$. Hence $\bar{\sigma}(\omega)$ is finite and $d > 0$ at every frequency. At the remaining zeros and poles, the continuous extensions on the Riemann sphere also give $d = 1/\bar{\sigma}$:
- At controller zeros $C(i\omega) \to 0$ ($P$ finite): $H \to \begin{bmatrix} 1 & P \\ 0 & 0 \end{bmatrix}$, so $\bar{\sigma} \to \sqrt{1 + |P|^2}$ and $d(P, \infty) = \frac{1}{\sqrt{1 + |P|^2}} = \frac{1}{\bar{\sigma}(\omega)}$.
- At plant poles $P(i\omega) \to \infty$ ($C$ finite and nonzero): $\bar{\sigma} \to \frac{\sqrt{1 + |C|^2}}{|C|} = \sqrt{1 + |1/C|^2}$, so $d(\infty, -1/C) = \frac{1}{\sqrt{1 + |1/C|^2}} = \frac{1}{\bar{\sigma}(\omega)}$.
- At controller poles $C(i\omega) \to \infty$ ($P$ finite and nonzero), which includes integral action at $\omega = 0$ (for example $C = 2 + 1/s$): $-1/C \to 0$ and $H \to \frac{1}{P}\begin{bmatrix} 0 & 0 \\ 1 & P \end{bmatrix}$, so $\bar{\sigma} \to \frac{\sqrt{1 + |P|^2}}{|P|}$ and $d(P, 0) = \frac{|P|}{\sqrt{1 + |P|^2}} = \frac{1}{\bar{\sigma}(\omega)}$.
- If $P(i\omega) \to \infty$ and $C(i\omega) \to \infty$ together: $d(\infty, 0) = 1$ and $H \to \begin{bmatrix} 0 & 0 \\ 0 & 1 \end{bmatrix}$, so $\bar{\sigma} = 1 = 1/d$.
At $\omega = \infty$, properness makes $P(i\infty)$ and $C(i\infty)$ well-defined points on the Riemann sphere, and the same cases apply.

Taking the infimum over all $\omega \in [0, \infty]$, we obtain:
$$
d_{\min} = \inf_{\omega \ge 0} d(P(i\omega), -1/C(i\omega)) = \inf_{\omega \ge 0} \frac{1}{\bar{\sigma}(\omega)} = \frac{1}{\sup_{\omega \ge 0} \bar{\sigma}(\omega)} = \frac{1}{\|H(P, C)\|_\infty}.
$$
This proves $d_{\min} = 1/\|H(P, C)\|_\infty$.

### 1.71.hard

**Answer:**
1. State Feedback Gain $K$ and Observer Gain $L$:
For $a = 1.5$, $\omega_c = 5$, $\zeta_c = 0.6$, $\omega_o = 10$, and $\zeta_o = 0.6$, using the problem's convention $\det(sI - A - BK)$ and $\det(sI - A - LC)$, so that $u = K\hat{x}$ and $\dot{\hat{x}} = A\hat{x} + Bu + L(C\hat{x} - y)$:
$$
\det(sI - A - BK) = s^2 + \left(1 - \tfrac{1}{2}k_1 - k_2\right)s - \tfrac{3}{2}k_2 = s^2 + 6s + 25,
$$
$$
K = \left[ \frac{70}{3} \quad -\frac{50}{3} \right] \approx [\, 23.333 \quad -16.667 \,],
$$
$$
\det(sI - A - LC) = s^2 + (1 - l_2)s - (l_1 + l_2) = s^2 + 12s + 100,
$$
$$
L = \begin{bmatrix} -89 \\ -11 \end{bmatrix}.
$$

2. Perturbed Closed-Loop Eigenvalues (2% Process Gain Increase, $B \to 1.02 B$):
The nominal eigenvalues are the roots of $(s^2 + 6s + 25)(s^2 + 12s + 100) = 0$, namely $\lambda_{\text{nom}} \in \{-3 \pm 4i, \; -6 \pm 8i\}$.
Under a 2% gain increase ($B \to 1.02 B$), the perturbed closed-loop eigenvalues shift to:
$$
\lambda_{1,2} \approx -2.0958 \pm 6.5285i,
$$
$$
\lambda_{3,4} \approx -6.9042 \pm 2.5637i.
$$
The damping ratio of the dominant pole pair drops from the nominal design value of $\zeta = 0.60$ to:
$$
\zeta_{\text{pert}} = \frac{2.0958}{\sqrt{2.0958^2 + 6.5285^2}} \approx 0.306,
$$
which is reduced by nearly half from a mere 2% change in process gain.

3. Controller, Loop, and Sensitivity Transfer Functions:
The observer-based controller transfer function $u = -C(s)y$ is:
$$
C(s) = K\left(sI - A - BK - LC\right)^{-1}L = \frac{40(125 - 142s)}{3s^2 + 51s + 6220},
$$
which has an unstable (nonminimum phase) zero in the open right half-plane at $s_z = 125/142 \approx +0.8803$. The plant is
$$
P(s) = C(sI - A)^{-1}B = \frac{2s + 3}{2s(s + 1)}.
$$
The loop transfer function is:
$$
L(s) = P(s)C(s) = \frac{20(2s + 3)(125 - 142s)}{s(s + 1)(3s^2 + 51s + 6220)},
$$
and the numerator of $1 + L(s)$ is $3(s^2 + 6s + 25)(s^2 + 12s + 100)$, the designed closed-loop polynomial.
The nominal sensitivity function is:
$$
S(s) = \frac{1}{1 + L(s)} = \frac{s(s + 1)(3s^2 + 51s + 6220)}{3(s^2 + 6s + 25)(s^2 + 12s + 100)}.
$$
The nominal complementary sensitivity function is:
$$
T(s) = \frac{L(s)}{1 + L(s)} = \frac{20(2s + 3)(125 - 142s)}{3(s^2 + 6s + 25)(s^2 + 12s + 100)},
$$
with $S + T = 1$ and $T(0) = 1$.

4. Predicting High Sensitivity Beforehand:
Yes, this extreme sensitivity can be predicted before running simulations because:
- The reachability determinant is $a(a-1)$, so the mode at $-1$ becomes unreachable as $a\to1$. The chosen gains are large. Neither the determinant nor the gains alone quantify robustness.
- Evaluate the nominal sensitivity directly. Around $\omega=6.91$ rad/s, $|S(i\omega)|\approx21.12$ and the Nyquist distance $|1+L(i\omega)|$ is only about $0.047$. This predicts strong sensitivity before time simulation. The peak of $|T|$ is about $20.12$.
- For a real plant-gain multiplier $g$, the characteristic equation is $1+gL(s)=0$. The first upper stability boundary occurs at $g\approx1.0497$, so a gain increase of about five percent exhausts the nominal upper gain margin. Nominal pole placement alone gives no such margin guarantee.

### 1.72.hard

**Answer:**
1. Proof of Equivalence:
For a well-posed and internally stable perturbed loop with nominal plant $P$, controller $C$, $L = PC$, and additive perturbation $\Delta$, the perturbed return difference is $1 + \tilde{L}(i\omega) = 1 + L(i\omega) + C(i\omega)\Delta(i\omega) \ne 0$ for all $\omega \ge 0$.
The perturbed sensitivity function magnitude is:
$$
|\tilde{S}(i\omega)| = \left| \frac{1}{1 + \tilde{L}(i\omega)} \right| = \frac{1}{|1 + L(i\omega) + C(i\omega)\Delta(i\omega)|}.
$$
Since $S_{\max}(i\omega) > 0$ is a positive real bound, taking reciprocals on both sides yields the exact equivalence for every $\omega \ge 0$:
$$
|\tilde{S}(i\omega)| < S_{\max}(i\omega) \iff |1 + L(i\omega) + C(i\omega)\Delta(i\omega)| > \frac{1}{S_{\max}(i\omega)}.
$$

2. Forbidden Disk in the Nyquist Plane:
In the complex plane of the perturbed loop transfer function $\tilde{L}(i\omega)$, the quantity
$$
|1 + \tilde{L}(i\omega)| = |\tilde{L}(i\omega) - (-1)|
$$
represents the Euclidean distance from the loop locus $\tilde{L}(i\omega)$ to the critical point $-1$.
The performance condition $|1 + \tilde{L}(i\omega)| > \frac{1}{S_{\max}(i\omega)}$ requires that at each frequency $\omega \ge 0$, the locus $\tilde{L}(i\omega)$ must stay strictly outside the closed forbidden disk:
$$
\mathcal{D}_{\text{forbidden}}(\omega) = \left\{ z \in \mathbb{C} : |z - (-1)| \le \frac{1}{S_{\max}(i\omega)} \right\},
$$
which is centered at the critical point $-1$ and has radius $r(\omega) = \frac{1}{S_{\max}(i\omega)}$.

3. Why the Magnitude Condition Alone Does Not Prove Internal Stability:
The condition $|1 + \tilde{L}(i\omega)| > 1/S_{\max}(i\omega) > 0$ guarantees only that the perturbed return difference does not vanish on the imaginary axis $s = i\omega$. It cannot establish internal stability because:
- Nyquist Encirclement Requirement: with the usual Nyquist traversal closed through the right half-plane and the frequency sweep running from $-\infty$ to $+\infty$, closed-loop stability requires the Nyquist plot of $\tilde{L}(s)$ to encircle the critical point $-1$ exactly $P_{ol}$ times counterclockwise, where $P_{ol}$ is the number of open-loop unstable poles of $\tilde{L}$. Equivalently, using clockwise encirclements, the required count is $-P_{ol}$. Staying strictly outside the forbidden disk ensures the trajectory does not intersect the disk, but it does not verify whether the net winding number has the required value. If an open-loop plant is unstable ($P_{ol} \ge 1$) and the loop has $N = 0$ encirclements, the return difference remains strictly positive on the imaginary axis, yet the closed loop possesses unstable right-half-plane poles.
- Hidden Unstable Pole-Zero Cancellations: Internal stability requires all four transfer functions of the Gang of Four ($S, PS, CS, T$) to be analytic in the closed right half-plane. If an unstable plant pole is cancelled by an open-loop zero in $C(s)$ or $\Delta(s)$, that unstable mode drops out of $\tilde{L}(s) = C(s)\tilde{P}(s)$ and remains invisible to $\tilde{S}(s) = 1/(1+\tilde{L}(s))$. The magnitude $|\tilde{S}(i\omega)|$ will appear strictly bounded on the imaginary axis, while internal plant states diverge exponentially under input disturbances.

## Question 2

One entry per question-answer pair. Each pair must come from a single-shot
prompt: one prompt in, one response out, no follow-up turns and no worked
examples in the prompt.

A pair counts only if the model's answer is correct. Questions the model gets
wrong belong in Question 3.

Run the diversity-check prompt on this section and iterate until it passes.

### Q2-001

**Question:**
A spring has restoring force magnitude $F(x)=5x+5x^3$ N for extension $x\geq0$ in metres. A constant load of 50 N holds it at static equilibrium. Find the incremental stiffness, defined as the derivative of force magnitude with respect to extension at this load. Give the exact value in N/m.

**Model answer:**
At equilibrium, $5x+5x^3=50$, so $x^3+x=10$. The equilibrium extension is $x=2$ m, since $2^3+2=10$.

The incremental stiffness is $F'(x)=5+15x^2$, giving $F'(2)=5+15(2)^2=\boxed{65\ \mathrm{N/m}}$.

**Topic:**
Loaded spring linearization

### Q2-002

**Question:**
With zero initial states, a continuous-time system satisfies $\dot x_1=-2x_1+u$, $\dot x_2=x_1-8x_2$. Its measured output is $y=x_1+2x_2$. Using Laplace variable $s$, find the transfer from $u$ to $y$. Give $Y(s)/U(s)$ as one exact rational function.

**Model answer:**
$$
\boxed{\frac{Y(s)}{U(s)}=\frac{s+10}{s^2+10s+16}}
$$

**Topic:**
Transfer from state equations

### Q2-003

**Question:**
A continuous-time unity negative feedback loop has $L(s)=K/[s(s+5)(s+p)]$, where $p$ is constant but unknown in $[5,7]$. Find the range of real gains for which every characteristic root has strictly negative real part for every allowed $p$. The range has the form $0<K<U$, excluding both endpoints. Give the exact upper endpoint $U$.

**Model answer:**
The exact upper endpoint is $\boxed{U=250}$.

The characteristic equation $1+L(s)=0$ gives

$$
s^3+(5+p)s^2+5ps+K=0.
$$

Since $5+p$ and $5p$ are positive, the cubic Routh–Hurwitz criterion gives strict stability exactly when $0<K<5p(5+p)$. This upper bound increases with $p$ on $[5,7]$, so its minimum is $5\cdot5\cdot10=250$ at $p=5$. Thus the range valid for every allowed $p$ is $0<K<250$.

**Topic:**
Robust cubic stability interval

### Q2-004

**Question:**
In a continuous-time unity negative feedback loop, $L(s)=K(s+11)/[(s+7)(s+10)]$. Starting at $K=0$, increase the real gain. Where do the closed-loop poles first meet between the two open-loop poles and leave the real axis? Give the exact pole location in inverse seconds.

**Model answer:**
The poles first meet at $\boxed{s=-9\ \mathrm{s}^{-1}}$, when $K=1$.

The unity negative-feedback characteristic equation is

$$
(s+7)(s+10)+K(s+11)=s^2+(17+K)s+70+11K=0.
$$

Its discriminant is $(K-1)(K-9)$. As $K$ increases from zero, the discriminant first vanishes at $K=1$, where the polynomial becomes $(s+9)^2$. For $1<K<9$, the discriminant is negative, so the poles leave the real axis as a complex-conjugate pair.

**Topic:**
Positive-gain root locus

### Q2-005

**Question:**
A continuous-time unity negative feedback loop has $L(s)=5/[s(s+4)(s+16)]$. At positive angular frequency $\omega$ in rad/s, find the gain margin as a ratio, defined as $1/|L(j\omega)|$ where the loop response is negative real. Give the exact dimensionless ratio.

**Model answer:**
The gain margin is $\boxed{256}$. The denominator at $s=j\omega$ is

$$
-20\omega^2+j\omega(64-\omega^2).
$$

For $\omega>0$, its imaginary part vanishes only at $\omega=8\ \mathrm{rad/s}$, where the denominator is $-1280$. Thus $L(j8)=5/(-1280)=-1/256$, so $1/|L(j8)|=256$.

**Topic:**
Gain margin

### Q2-006

**Question:**
A continuous-time system with one real input $u$ obeys $\dot x_1=5x_1+u$, $\dot x_2=7x_1-2x_2+u$. Can static state feedback $u=-k_1x_1-k_2x_2$ with real gains make the state converge to zero from every initial state? Answer true or false.

**Model answer:**
**True.** Choose $k_1=6$ and $k_2=0$. The closed-loop matrix is $\begin{pmatrix}-1&0\\1&-2\end{pmatrix}$, with eigenvalues $-1$ and $-2$, so every trajectory converges to zero.

**Topic:**
Stabilizability

### Q2-007

**Question:**
A carriage initially at rest at the origin obeys $\ddot x=u$ with $x$ in metres. A zero-order hold of period 3 seconds applies acceleration $+h$ for one interval, then $-h$ for one interval of equal duration. Choose $h$ so the carriage stops at $x=15$ m at the second interval's end. Give the exact acceleration amplitude in metres per second squared.

**Model answer:**
$\boxed{h=\tfrac{5}{3}\ \mathrm{m/s^2}}$.

The velocity rises linearly from $0$ to $h(3\,\mathrm{s})$, then falls linearly back to $0$. The displacement is the triangular area under the velocity–time graph, so $\tfrac12(6\,\mathrm{s})h(3\,\mathrm{s})=15\,\mathrm{m}$, giving the stated amplitude.

**Topic:**
Rest-to-rest sampled motion

### Q2-008

**Question:**
A minimal continuous-time SISO transfer function is biproper, with one simple pole at -8 and one simple zero at 2 in inverse seconds. Its high-frequency gain is one. Is its exact causal inverse BIBO stable (all inverse poles strictly in the left half-plane)? Answer true or false.

**Model answer:**
False.

**Topic:**
Stability of an inverse system

### Q2-009

**Question:**
A continuous-time autonomous system has $\dot x_1=-4x_1-5x_2$, $\dot x_2=5x_1-4x_2$. Use forward Euler: at each step add $T$ times the current derivative to the state. For which positive step sizes does every initial state converge to zero? Write the range as $0<T<U$, excluding both boundaries. Give only the exact $U$ in seconds.

**Model answer:**
$\frac{8}{41}\,\mathrm{s}$

**Topic:**
Euler stability of an oscillatory mode

### Q2-010

**Question:**
A continuous-time plant with zero initial state has $Y(s)/U(s)=1/(s+5)$. The sensor reports $2y$ and the controller uses $u=5(Nr-2y)$. For a unit step in reference $r$, choose the real prefilter gain $N$ so the physical output $y$ tends to one. Give the exact dimensionless gain.

**Model answer:**
$\boxed{N=3}$ (dimensionless). The plant satisfies $\dot y+5y=u$, so substituting the controller gives $\dot y+15y=5Nr$. For a unit step, the stable steady-state physical output is $y(\infty)=5N/15=N/3$.

**Topic:**
Reference scaling with a sensor gain

### Q2-011

**Question:**
A mass-spring system with no external force other than the actuator force $u$ obeys $5\ddot x+2\dot x+125x=u$, with displacement $x$ in metres, force in newtons and time in seconds. The actuator opposes velocity: $u=-k\dot x$. Find the nonnegative gain $k$ for which the closed loop has a repeated negative pole. Give the exact $k$ in N s/m.

**Model answer:**
$\boxed{k=48\ \mathrm{N\,s/m}}$. Substituting $u=-k\dot x$ gives the characteristic polynomial $5s^2+(2+k)s+125$. A repeated pole requires its discriminant to vanish:

$$
(2+k)^2=4(5)(125)=2500.
$$

Since $k\ge 0$, this gives $2+k=50$. The polynomial then factors as $5(s+5)^2$, confirming the repeated negative pole at $s=-5\ \mathrm{s}^{-1}$.

**Topic:**
Velocity-feedback design

### Q2-012

**Question:**
A continuous-time first-order sensor has a single real mode. Its unforced deviation from equilibrium, initially nonzero, has a time constant of 5 s (the deviation falls to its initial value divided by $e$). Give the exact pole in inverse seconds.

**Model answer:**
The pole is $\boxed{-\tfrac{1}{5}\,\mathrm{s}^{-1}}$. For a real pole $p$, the deviation is $x(t)=x(0)e^{pt}$, so $x(5\,\mathrm{s})=x(0)/e$ gives $p(5\,\mathrm{s})=-1$.

**Topic:**
Pole from a measured time constant

### Q2-013

**Question:**
A continuous-time unity negative feedback loop has $L(s)=K/[(s+5)(s+7)(s+9)]$, with $s$ in inverse seconds. Does the real point $s=-6$ belong to the root locus for a strictly positive real gain $K$? Answer true or false.

**Model answer:**
True.

**Topic:**
Real-axis root-locus membership

### Q2-014

**Question:**
A continuous-time negative feedback loop has a unique unity-gain crossover at 10 rad/s. There the unwrapped open-loop phase is -130 degrees. What additional phase lag at that crossover would bring the phase to minus 180 degrees? Give the phase margin as a positive number of degrees.

**Model answer:**
The phase margin is **50°**: at 10 rad/s, an additional 50° of lag takes the phase from −130° to −180°.

**Topic:**
Phase margin at a measured crossover

### Q2-015

**Question:**
A continuous-time system initially at rest satisfies $\dot x=-5x+u$, $y=x-6u$ with time in seconds and dimensionless signals. At time zero $u$ jumps from zero to two and stays there. Give the exact right-hand output $y(0^+)$.

**Model answer:**
The finite step in $u$ leaves the state continuous, so $x(0^+)=x(0^-)=0$. The output depends directly on $u$, giving $y(0^+)=0-6(2)=\boxed{-12}$.

**Topic:**
Direct feedthrough at a step

### Q2-016

**Question:**
At initial rest a discrete-time filter has transfer $H(z)=z^{-5}$, using $z^{-1}$ for one sample of delay. The input is the unit sample at $k=0$, with integer sample index $k$. Give the exact impulse response $h[k]$ as a shifted Kronecker delta (the two indices must coincide).

**Model answer:**
$h[k]=\delta_{k,5}=\delta[k-5]$, which is $1$ when $k=5$ and $0$ otherwise.

**Topic:**
Impulse sequence of a pure delay

### Q2-017

**Question:**
A massless spring of stiffness 10 N/m is in series with an ideal viscous dashpot of coefficient 5 N s/m. Both are initially unloaded with zero elongation. Total extension jumps to 1 m at time zero and is held fixed. Tensile force is positive. For time $t>0$ in seconds, give the exact tensile force $F(t)$ in newtons.

**Model answer:**
$$
\boxed{F(t)=10e^{-2t}\ \mathrm{N},\qquad t>0.}
$$

The dashpot cannot elongate instantaneously under a finite force, so the spring initially takes the full $1\,\mathrm m$ extension, giving $F(0^+)=10\,\mathrm N$. After the jump, the total extension is fixed. Since the elements share the same force, their elongation rates sum to zero: $\dot F/10+F/5=0$. Thus $\dot F=-2F$, giving the force above.

**Topic:**
Relaxation of a series spring and dashpot

### Q2-018

**Question:**
A lead network has $C(s)=(s+z)/(s+20)$ with $0<z<20$ in inverse seconds. Choose $z$ so that the phase lead relative to DC is greatest at 10 rad/s. Give the exact positive zero parameter $z$ in inverse seconds.

**Model answer:**
$\boxed{z=5\ \mathrm{s}^{-1}}$

The phase lead relative to DC is $\phi(\omega)=\arctan(\omega/z)-\arctan(\omega/20)$. Its derivative changes from positive to negative at $\omega=\sqrt{20z}$, so this is the peak frequency. Setting $\sqrt{20z}=10$ gives $z=10^2/20=5\ \mathrm{s}^{-1}$.

**Topic:**
Lead zero for a specified peak-phase frequency

### Q2-019

**Question:**
A stable real filter has $G(s)=(s+5)/(s+7)$ with time in seconds. In sinusoidal steady state at angular frequency $w$ in rad/s, find the square of the output-to-input amplitude ratio. Give an exact rational function of $w$.

**Model answer:**
The squared amplitude ratio is

$$
|G(iw)|^2=\frac{|5+iw|^2}{|7+iw|^2}
=\boxed{\frac{w^2+25}{w^2+49}}.
$$

**Topic:**
Squared sinusoidal gain

### Q2-020

**Question:**
In normalized continuous time, $\dot x_1=-5x_1+x_2+u$ and $\dot x_2=-x_2+g u$. From the zero state, the same unconstrained real input $u$ drives both equations. For which positive real $g$ does the reachable subspace have dimension less than two? Give the exact exceptional value.

**Model answer:**
The unique exceptional value is $\boxed{g=4}$. The reachable subspace has dimension $\operatorname{rank}[B\ AB]$, and

$$
[B\ AB]=\begin{pmatrix}1&g-5\\ g&-g\end{pmatrix},
\qquad \det[B\ AB]=g(4-g).
$$

For $g>0$, the determinant vanishes only at $g=4$. There $AB=-B$ and $B\ne 0$, so the reachable subspace has dimension one.

**Topic:**
Exceptional actuator direction

### Q2-021

**Question:**
A standard underdamped second-order low-pass servo has unit DC gain, no zeros, natural frequency 5 rad/s and zero initial state. For a unit step, require fractional overshoot (peak excess divided by final value) at most $e^{-\pi/5}$. Within $0<\zeta<1$ the admissible range is $b\leq\zeta<1$. Give the exact lower endpoint $b$; radicals are allowed.

**Model answer:**
$$
\boxed{b=\frac{1}{\sqrt{26}}}
$$

The fractional overshoot is $M_p=\exp\!\left(-\pi\zeta/\sqrt{1-\zeta^2}\right)$, independent of the natural frequency. Thus $M_p\le e^{-\pi/5}$ requires

$$
\frac{\zeta}{\sqrt{1-\zeta^2}}\ge\frac15.
$$

Both sides are positive, so squaring gives $25\zeta^2\ge 1-\zeta^2$, or $\zeta\ge 1/\sqrt{26}$.

**Topic:**
Damping threshold for relative overshoot

### Q2-022

**Question:**
From initial rest the normalized system $\dot x_1=-5x_1+u$, $\dot x_2=-5x_2+x_1$, $\dot x_3=-5x_3+x_2$ measures $y=-x_2+10x_3$. For a unit step, which argument correctly explains whether the output must take both signs? Use right derivatives at zero. A: the initial slope is negative and the final value positive. B: the slope is zero, the initial curvature negative and the final value positive. C: real negative poles force a nonnegative step response. Give only A, B, or C.

**Model answer:**
B

**Topic:**
Reason for a step-response sign reversal

### Q2-023

**Question:**
In normalized continuous time, $G(s)=1/(s-5)$ starts at zero initial state. The input for $t\geq0$ is $u(t)=1-2e^{-5t}$. Which explanation correctly assesses this experiment and BIBO stability? A: bounded response to this input proves stability. B: an unstable pole forces divergence for this particular input. C: this input suppresses the growing mode, but another bounded input excites it. Give only A, B, or C.

**Model answer:**
C

**Topic:**
Why a bounded experiment can mask instability

### Q2-024

**Question:**
A vessel has nonnegative dimensionless level $x$ and constant inflow $q>0$. In normalized time its level satisfies $\dot x=q-5x/(1+x)^2$. For which inflows are there two distinct positive equilibrium levels? The interval is $0<q<U$ with both endpoints excluded. Give the exact upper endpoint.

**Model answer:**
The upper endpoint is $\boxed{U=\tfrac54}$. At equilibrium, $q=5x/(1+x)^2$. This function rises from $0$ to its maximum $5/4$ at $x=1$, then decreases to $0$ as $x\to\infty$. Thus exactly $0<q<5/4$ gives two positive equilibria, one on each side of $x=1$.

**Topic:**
Two positive equilibria of a pumped vessel

### Q2-025

**Question:**
A dimensionless sampled system obeys $x[k+1]=-5x[k]+u[k]$, one update per second. Only even ticks are measured. At each even tick set $u=-g x[k]$ and keep it held unchanged for that update and the next. For arbitrary initial $x[0]$, choose the real gain that makes $x[2]=0$. Give the exact signed gain.

**Model answer:**
$\boxed{g=-\frac{25}{4}}$. Since $u[0]=u[1]=-g x[0]$, the first update gives $x[1]=(-5-g)x[0]$. The second gives

$$
x[2]=-5(-5-g)x[0]-g x[0]=(25+4g)x[0].
$$

For this to vanish for every $x[0]$, $25+4g$ must be zero.

**Topic:**
Deadbeat gain with a two-tick hold

### Q2-026

**Question:**
In normalized units a unity negative feedback loop uses $P(s)=1/(s+5)$ and $C(s)=k_p+k_i/s$, with zero initial conditions. For a unit-slope ramp require steady tracking error $1/5$. Also require a closed-loop characteristic pole at $s=-10$. Select positive PI gains satisfying both requirements. Give only the exact proportional gain $k_p$.

**Model answer:**
$\frac{15}{2}$

**Topic:**
PI design from tracking and pole placement

### Q2-027

**Question:**
A continuous-time unity negative feedback loop has $L(s)=10e^{-sT}/(s+5)$, where $T\geq0$ is a pure delay in seconds. With frequencies in rad/s, determine the delay interval from zero to the first loss of strict characteristic-root stability. It has the form $0\leq T<U$. Give the exact endpoint $U$ in seconds; radicals and pi are allowed.

**Model answer:**
The strict stability interval is $\displaystyle 0\le T<\boxed{\frac{2\pi}{15\sqrt3}}$ seconds.

The characteristic equation is $s+5+10e^{-sT}=0$. For an imaginary-axis root $s=i\omega$ with $\omega>0$, taking magnitudes gives $25+\omega^2=100$, so $\omega=5\sqrt3$. The real and imaginary parts then require

$$
\cos(\omega T)=-\tfrac12,\qquad \sin(\omega T)=\tfrac{\sqrt3}{2}.
$$

The first such phase is $\omega T=2\pi/3$, giving the stated endpoint.

At $T=0$ the only root is $-15$. Any root with $\Re s\ge0$ must satisfy $|s+5|=10e^{-T\Re s}\le10$, so no root can enter the right half-plane from infinity as $T$ increases. Thus stability persists until the first imaginary-axis roots occur, and their presence excludes the endpoint from strict stability.

**Topic:**
First delay-induced loss of stability

### Q2-028

**Question:**
With zero input the normalized system obeys $\dot x_1=-5x_1+15x_2$, $\dot x_2=-5x_2$. A claim says Euclidean energy $E=x_1^2+x_2^2$ can never increase for any initial states because the eigenvalues are negative. Which reasoning is valid? A: the negative eigenvalues prove monotone decay. B: energy initially grows at $(1,1)$ even though every trajectory decays. C: this matrix has a positive eigenvalue because energy initially grows. Give only A, B, or C.

**Model answer:**
B

**Topic:**
Transient energy growth in a stable system

### Q2-029

**Question:**
A lossless gear makes load speed equal motor speed divided by 5. The load inertia is 75 kg m squared and motor inertia is 2 kg m squared. Neglect other inertia. Using kinetic energy equivalence, give the exact total inertia referred to the motor in kg m squared.

**Model answer:**
The total inertia referred to the motor is **$5\ \mathrm{kg\,m^2}$**. By kinetic energy equivalence, the load inertia is scaled by the square of the speed ratio:

$$
J_{\mathrm{eq}}=J_{\mathrm{motor}}+J_{\mathrm{load}}\left(\frac{\omega_{\mathrm{load}}}{\omega_{\mathrm{motor}}}\right)^2
=2+75\left(\frac15\right)^2=5\ \mathrm{kg\,m^2}.
$$

**Topic:**
Motor-side equivalent inertia

### Q2-030

**Question:**
Two bodies are thermally isolated from their surroundings. Their heat capacities are 2 and 10 J/K. Heat flows from body 1 to body 2 at a rate of 3 W/K times their temperature difference. Justify the existence of a conserved mean by finding the linear invariant $aT_1+bT_2$ that equals the common temperature when $T_1=T_2$. Show the heat balance and end with the exact coefficient $b$.

**Model answer:**
The heat balance is

$$
2\dot T_1=-3(T_1-T_2),\qquad 10\dot T_2=3(T_1-T_2).
$$

Adding the equations gives $\frac{d}{dt}(2T_1+10T_2)=0$: the heat lost by body 1 is exactly the heat gained by body 2.

When $T_1=T_2=T$, this conserved sum equals $12T$. Dividing by $12$ therefore gives the conserved mean

$$
aT_1+bT_2=\frac{2T_1+10T_2}{12}
=\frac16T_1+\frac56T_2.
$$

Thus $\boxed{b=\frac56}$.

**Topic:**
Conservation in a two-body thermal model

### Q2-031

**Question:**
A pendulum with angle $\theta$ measured from downward vertical obeys $2\ddot\theta+3\dot\theta+10\sin\theta=u$ in SI units, with positive torque as written. Choose the constant actuator torque to hold it at rest at $\theta=\pi/6$. Give the exact torque in N m.

**Model answer:**
The required torque is $\boxed{+5\ \mathrm{N\,m}}$, since holding the pendulum at rest gives $\dot\theta=\ddot\theta=0$ and hence $u=10\sin(\pi/6)=5\ \mathrm{N\,m}$.

**Topic:**
Equilibrium actuator bias

### Q2-032

**Question:**
A moving mass obeys $5\dot v+10v=u$ in SI units, where $v$ is velocity and $u$ is input force. Define normalized time $\tau=t/5$ and retain the same velocity and force units. Give $dv/d\tau$ as an exact expression in $u$ and $v$.

**Model answer:**
$$
\boxed{\frac{dv}{d\tau}=u-10v}
$$

Since $t=5\tau$, the chain rule gives $dv/d\tau=5\,dv/dt$, and the original equation gives $5\,dv/dt=u-10v$.

**Topic:**
Normalized-time viscous dynamics

### Q2-033

**Question:**
A minimal causal continuous-time rational SISO transfer has 7 finite poles and 5 finite zeros, counting multiplicities, and a nonzero numerator. Can it have a nonzero instantaneous feedthrough from input to output? Answer true or false.

**Model answer:**
False.

**Topic:**
Strict properness from relative degree

### Q2-034

**Question:**
At initial rest a continuous-time plant has $G(s)=(s+8)/[(s+5)(s+7)]$ in normalized units. For a unit impulse, what coefficient multiplies $e^{-5t}$ in the output for $t>0$? Give the exact signed coefficient.

**Model answer:**
The coefficient is $\boxed{+\tfrac{3}{2}}$. For a unit impulse at initial rest, $Y(s)=G(s)$, so the coefficient of $e^{-5t}$ is the residue at $s=-5$:

$$
\left.(s+5)G(s)\right|_{s=-5}=\frac{-5+8}{-5+7}=\frac{3}{2}.
$$

**Topic:**
Residue of a real mode

### Q2-035

**Question:**
In normalized time $\dot x_1=x_2$, $\dot x_2=-10x_1-7x_2+u$, and $y=6x_1+x_2$. Seek a nonzero exponential motion $(x_1,x_2,u)=(1,b,c)e^{zt}$ with identically zero output. Give the exact input waveform $u(t)$, allowing exponentials.

**Model answer:**
$$
\boxed{u(t)=4e^{-6t}}.
$$

Zero output requires $6+b=0$, so $b=-6$. Since $\dot x_1=x_2$, we have $z=b=-6$. Matching coefficients in the second state equation gives $bz=-10-7b+c$, hence $36=32+c$ and $c=4$.

**Topic:**
Transmission zero from a zero-output trajectory

### Q2-036

**Question:**
A stable underdamped second-order low-pass servo has positive DC gain, no zeros, and damped angular frequency 5 rad/s. Starting from rest, apply a positive unit step. Give the first peak time in seconds in exact form; pi is allowed.

**Model answer:**
$\boxed{\pi/5\text{ s}}$. The step-response slope is a positive decaying exponential times $\sin(5t)$, so it first changes from positive to negative at $5t=\pi$.

**Topic:**
First peak time of a standard underdamped step

### Q2-037

**Question:**
A continuous-time filter at initial rest has $G(s)=5/(s+5)$, with time in seconds. Its input is one from $t=0$ until the pulse ends at $t=2$ s, and zero thereafter. Give the exact output as a function of elapsed time $h=t-2>0$, allowing exponentials.

**Model answer:**
$$
\boxed{y(2+h)=(1-e^{-10})e^{-5h},\qquad h>0.}
$$

During the pulse, the output follows the unit-step response $1-e^{-5t}$, reaching $1-e^{-10}$ at $t=2$. Once the input is zero, the output decays from that value by the factor $e^{-5h}$.

**Topic:**
Output after a finite rectangular pulse

### Q2-038

**Question:**
An unforced mass obeys $\ddot x+10\dot x+25x=0$ in normalized units. Initially $x=1$ and the velocity $v$ is an integer between $-10$ and $10$, inclusive. Find all $v$ for which $x(t)$ is nonnegative and never increasing for every $t\geq0$. Give the complete integer set in increasing order, including any admissible endpoints.

**Model answer:**
The complete integer set is $\boxed{\{-5,-4,-3,-2,-1,0\}}$.

The characteristic equation has a repeated root $-5$, so the solution satisfying $x(0)=1$ and $\dot x(0)=v$ is

$$
x(t)=\bigl(1+(v+5)t\bigr)e^{-5t}.
$$

Since the exponential is positive, $x(t)\ge0$ for every $t\ge0$ exactly when $v+5\ge0$; otherwise the linear factor eventually becomes negative.

Differentiating gives

$$
\dot x(t)=\bigl(v-5(v+5)t\bigr)e^{-5t}.
$$

When $v+5\ge0$, the linear factor is largest at $t=0$, where it equals $v$. Thus $\dot x(t)\le0$ for all $t\ge0$ exactly when $v\le0$. Together these conditions give $-5\le v\le0$, including both endpoints.

**Topic:**
Initial velocities for a monotone mechanical release

### Q2-039

**Question:**
A servo initially at rest has a pure delay of 5 seconds followed by a stable first-order lag of time constant 2 s and unit DC gain. A unit step is commanded at time zero. For dimensionless tracking error (command minus output), give the exact integral of absolute error from zero to infinity in seconds.

**Model answer:**
The integral of absolute error is **$7\ \mathrm{s}$**. The error is $1$ during the $5$-second delay and decays as $e^{-(t-5)/2}$ afterward. Since it never becomes negative,

$$
\int_0^\infty |e(t)|\,dt
=\int_0^5 1\,dt+\int_5^\infty e^{-(t-5)/2}\,dt
=5+2=7\ \mathrm{s}.
$$

**Topic:**
Integrated absolute error with transport lag

### Q2-040

**Question:**
A dimensionless autonomous sampled system updates $(x,y)$ to $(g y,x/5)$, with real $g\geq0$. For every nonzero state require the Euclidean energy $x^2+y^2$ to decrease strictly on each tick. The admissible gains are $0\leq g<U$. Give the exact excluded upper endpoint $U$.

**Model answer:**
$\boxed{U=1}$. The energy drop on each tick is

$$
(x^2+y^2)-\bigl((gy)^2+(x/5)^2\bigr)
=\frac{24}{25}x^2+(1-g^2)y^2.
$$

This is positive for every nonzero state exactly when $0\le g<1$. At $g=1$, the state $(0,1)$ has no energy drop, so the endpoint is excluded.

**Topic:**
One-step quadratic contraction bound

### Q2-041

**Question:**
An unforced unit mass obeys $\ddot x+5\dot x+7x=0$ in normalized units. Its mechanical energy satisfies $\dot E=-5\dot x^2$. Explain why examining instants with zero energy derivative alone is insufficient. For the derivative to remain zero for all future time, what must the initial displacement be? Justify using the equation of motion and end with its exact value.

**Model answer:**
An instant with $\dot E=0$ tells us only that $\dot x=0$ at that instant. It may be a turning point: if $x\ne 0$, the equation of motion gives $\ddot x=-7x\ne 0$, so the mass starts moving again and $\dot E$ becomes negative.

For $\dot E$ to remain zero for all future time, $\dot x$ must remain zero, so $\ddot x$ must also remain zero. The equation of motion then reduces to $7x=0$. Thus, together with zero initial velocity, the required initial displacement is $\boxed{x(0)=0}$.

**Topic:**
Invariant set under viscous dissipation

### Q2-042

**Question:**
A real two-state unforced continuous-time linear system has simple eigenvalues plus and minus 5 times the imaginary unit, in inverse seconds. Is the origin Lyapunov stable, meaning sufficiently small initial states remain uniformly small for all future time? Answer true or false.

**Model answer:**
True.

**Topic:**
Lyapunov stability of a simple oscillatory pair

### Q2-043

**Question:**
For a continuous-time closed-loop transfer with constant nonzero numerator the denominator is $s^3+2s^2+25s+50$, with time in seconds. Its Routh array has a zero row. Use the preceding row to find the sustained sinusoidal mode. Give the positive frequency in rad/s exactly.

**Model answer:**
The row preceding the zero row is the $s^2$ row, $(2,50)$, so its auxiliary polynomial is $2s^2+50$. Setting it to zero gives $s=\pm 5i$, corresponding to a sustained sinusoidal mode with positive angular frequency $\boxed{5\ \mathrm{rad/s}}$.

**Topic:**
Oscillation frequency from a Routh auxiliary polynomial

### Q2-044

**Question:**
A normalized unity negative feedback loop has $L(s)=K/[(s+7)((s+5)^2+1)]$. As positive gain increases from zero, does the pole initially at $-5+j$ move toward larger real part? Answer true or false.

**Model answer:**
True.

**Topic:**
Initial motion of an upper complex pole

### Q2-045

**Question:**
For normalized unity negative feedback let $L(s)=K/[s(s+5)(s+10)]$. At positive gain $K_0=750$ there is a simple conjugate pair on the imaginary axis. Explain which way it crosses as gain increases: does the pair enter the right half-plane just above $K_0$? Justify with a local derivative or a stability test and end with true or false.

**Model answer:**
The closed-loop characteristic equation is $s^3+15s^2+50s+K=0$. At $K=750$, it factors as $(s+15)(s^2+50)=0$, so the conjugate poles are $s=\pm i\sqrt{50}$.

Implicit differentiation gives $\frac{ds}{dK}=-1/(3s^2+30s+50)$. At either conjugate pole,

$$
\operatorname{Re}\frac{ds}{dK}
=\frac{100}{100^2+30^2\cdot 50}
=\frac{1}{550}>0.
$$

Thus both poles cross into the right half-plane as $K$ increases through $750$. **True.**

**Topic:**
Direction of an imaginary-axis root crossing

### Q2-046

**Question:**
At 2 rad/s a stable real LTI device has an in-phase gain of 5 and a quadrature gain of minus 2, i.e. the imaginary part of its frequency response is $-2$ using a cosine reference. In steady state with dimensionless input $u(t)=3\cos(2t)$, give the exact real output in sine and cosine terms for time in seconds.

**Model answer:**
The steady-state output is

$$
\boxed{y_{\mathrm{ss}}(t)=15\cos(2t)+6\sin(2t)},\qquad t\text{ in seconds}.
$$

With a cosine reference, $y_{\mathrm{ss}}(t)=\operatorname{Re}\{3(5-2i)e^{i2t}\}$, so the negative imaginary gain gives a positive sine coefficient.

**Topic:**
Sinusoidal output from quadrature data

### Q2-047

**Question:**
A real stable causal device has positive DC gain, one pole at $-7$ and one real zero of unknown sign with absolute value 5 in inverse seconds. Only its magnitude at every angular frequency and its positive DC gain are measured. Can those data determine the sign of the zero? Justify by comparing the two candidate numerator magnitudes and end with true or false.

**Model answer:**
Let $G_0>0$ be the measured DC gain. The two candidates are

$$
H_L(s)=\frac{7G_0}{5}\frac{5+s}{s+7},
\qquad
H_R(s)=\frac{7G_0}{5}\frac{5-s}{s+7},
$$

with zeros at $-5$ and $+5$, respectively. Both are stable and causal, and both have DC gain $G_0$.

At $s=j\omega$, the numerator factors have equal magnitudes:

$$
|5+j\omega|=|5-j\omega|=\sqrt{25+\omega^2}.
$$

Since the gain factor and denominator are also identical, the magnitude responses agree at every frequency. The claim that these data determine the zero’s sign is **false**.

**Topic:**
Phase ambiguity in magnitude-only identification

### Q2-048

**Question:**
A dimensionless state-space sensor has no feedthrough and reads $y=x_1+5x_2$. The new coordinates are $z_1=x_1+x_2$ and $z_2=x_1-x_2$. Give the exact expression for $y$ in terms of $z_1,z_2$.

**Model answer:**
$$
\boxed{y=3z_1-2z_2}
$$

Adding and subtracting the coordinate equations gives $x_1=(z_1+z_2)/2$ and $x_2=(z_1-z_2)/2$. Substituting into $y=x_1+5x_2$ yields the result.

**Topic:**
Output map in transformed coordinates

### Q2-049

**Question:**
A dimensionless sampled system has zero initial state and updates $p[k+1]=p[k]+v[k]$, $v[k+1]=v[k]+u[k]$. Reach $p[3]=10$, $v[3]=0$ using three real commands. Minimize input energy $u[0]^2+u[1]^2+u[2]^2$. Give the exact optimal first command $u[0]$.

**Model answer:**
The optimal first command is $\boxed{u[0]=5}$.

From the zero initial state, the terminal constraints are $2u[0]+u[1]=10$ and $u[0]+u[1]+u[2]=0$. Subtracting gives $u[0]-u[2]=10$, so

$$
u[0]^2+u[1]^2+u[2]^2\ge \tfrac12\bigl(u[0]-u[2]\bigr)^2=50.
$$

The feasible commands $(5,0,-5)$ attain this bound.

**Topic:**
Minimum-energy finite-horizon input

### Q2-050

**Question:**
A continuous-time LTI plant has one unobservable mode, a simple pole at minus 5 per second. Every other mode is observable. With exact measurements and a known input, is the pair detectable, so an observer can asymptotically eliminate every initial estimation error? Answer true or false.

**Model answer:**
True.

**Topic:**
Detectability of an unseen stable mode

### Q2-051

**Question:**
An unforced normalized system obeys $\dot x_1=x_2$, $\dot x_2=14x_1+5x_2$. For which positive slope $m$ is $x_2=m x_1$ an invariant line for all initial states on that line? Give the exact $m$.

**Model answer:**
The positive slope is $\boxed{m=7}$. For the line to be invariant, $\dot x_2=m\dot x_1$ must hold at every point on it. Substituting $x_2=mx_1$ gives

$$
(14+5m)x_1=m^2x_1
$$

for all $x_1$. Thus $(m-7)(m+2)=0$, and only $m=7$ is positive.

**Topic:**
Invariant state direction

### Q2-052

**Question:**
A damped stage in SI units obeys $2\ddot x+3\dot x+5x=F+u$. A constant load $F=15$ N is applied from rest, and position feedback gives $u=-kx$ with $k\geq0$. Require final displacement at most 1 m, inclusive. Give the exact smallest admissible $k$ in N/m.

**Model answer:**
The smallest admissible gain is $\boxed{k=10\ \mathrm{N/m}}$. With feedback, the stiffness is $5+k$, so the damped stage settles at $x_\infty=15/(5+k)$. Requiring $x_\infty\le 1$ gives $k\ge 10$, with equality yielding exactly $1\ \mathrm m$.

**Topic:**
Proportional stiffness against a constant load

### Q2-053

**Question:**
A PID loop uses a proportional path on error and an ideal differentiator of gain 5 on the negative measurement only. A reference step of amplitude 2 occurs while the measured position is continuous and has bounded derivative. Does the derivative path produce an impulse at the step instant? Answer true or false.

**Model answer:**
False.

**Topic:**
Derivative kick on a reference change

### Q2-054

**Question:**
A normalized unity negative feedback servo has zero initial conditions. Near $s=0$ its loop gain is a finite positive constant times $s^{-m}$ to leading order, where $m$ is the nonnegative number of uncancelled integrators. Other dynamics may be designed to ensure strict closed-loop stability. To make tracking error tend to zero for $r(t)=5t^2$ applied from time zero, choose the smallest feasible $m$. Give one integer.

**Model answer:**
3

**Topic:**
Internal model for parabolic tracking

### Q2-055

**Question:**
A cosine at 15 Hz is sampled at a uniform rate of 20 samples/s starting at time zero, with zero phase. Give the frequency in Hz of the identical sampled cosine in the closed baseband from zero to 10 Hz as one integer.

**Model answer:**
5

**Topic:**
Baseband alias

### Q2-056

**Question:**
A normalized tank level satisfies $\dot x=-5x+u$ with time in seconds. The command is held constant over each sampling interval of length $T>0$ seconds. For arbitrary initial level write the exact coefficient multiplying the current command in the one-step update as a function of $T$. Give a single expression; exponentials allowed.

**Model answer:**
$\displaystyle \frac{1-e^{-5T}}{5}$

**Topic:**
Exact hold input weight

### Q2-057

**Question:**
A sampled servo uses a causal moving average of consecutive samples with equal weights summing to one. Reject two additive sinusoidal sensor disturbances, of periods 5 and 6 samples, exactly for every phase. Give the smallest positive integer window length in samples.

**Model answer:**
**30 samples.** For a sinusoid of period $P$, the moving average rejects it for every phase exactly when its window spans a whole number of cycles. Thus the window length must be divisible by both 5 and 6, and their least common multiple is 30.

**Topic:**
Moving-average notch design

### Q2-058

**Question:**
With unity negative feedback around $G(s,a)=a/(s+a)$, let $T$ be the reference-to-output transfer. The scalar $a>0$ varies in both occurrences. Evaluate the normalized parameter sensitivity $(a/T)\partial T/\partial a$ at $a=5$. Give an exact rational function of $s$.

**Model answer:**
Unity negative feedback gives $T=\frac{G}{1+G}=\frac{a}{s+2a}$. Differentiating both the numerator and denominator with respect to $a$ gives

$$
\frac{\partial T}{\partial a}=\frac{(s+2a)-2a}{(s+2a)^2}=\frac{s}{(s+2a)^2}.
$$

Since $a/T=s+2a$, the normalized sensitivity at $a=5$ is

$$
\left.\frac{a}{T}\frac{\partial T}{\partial a}\right|_{a=5}
=\boxed{\frac{s}{s+10}}.
$$

**Topic:**
Sensitivity functions for parameter variation

### Q2-059

**Question:**
A position servo commands a valve with upper limit 5 V. Its unsaturated command is 6 V and instantaneous error is negative. Under conditional integration the integrator freezes only when the proposed integral increment drives the command farther beyond the active limit. Integral gain is positive and the proposed increment has the sign of the error. Is the integrator enabled at this instant? Answer true or false.

**Model answer:**
True.

**Topic:**
PID implementation and anti-windup

### Q2-060

**Question:**
A normalized relay actuator has dead zone $d=5$ and describing function $N(A)=4\sqrt{1-(d/A)^2}/(\pi A)$ for sinusoid amplitude $A>d$. At the only eligible phase crossing the plant gain is $-k$, $k>0$. Under harmonic balance the amplitude equation is $kN(A)=1$. Give the exact least admissible $k$, allowing $\pi$ and including tangency.

**Model answer:**
The least admissible gain is $\boxed{k_{\min}=\frac{5\pi}{2}}$, attained at tangency when $A=5\sqrt{2}$.

To see this, set $x=5/A\in(0,1)$. Then

$$
N(A)=\frac{4}{5\pi}x\sqrt{1-x^2}\le \frac{2}{5\pi},
$$

since $2x\sqrt{1-x^2}\le x^2+(1-x^2)=1$, with equality at $x=1/\sqrt{2}$. Thus $k=1/N(A)$ is minimized at that amplitude.

**Topic:**
Describing functions of a physical relay

### Q2-061

**Question:**
At one specified frequency the nominal open-loop Nyquist point is $-1+15j$. Additive uncertainty permits every complex perturbation in the closed disk of radius $r\geq0$ centered at zero. Justify whether every allowed perturbed point stays at least 5 units from the critical point $-1$ by finding the limiting perturbation direction. End with the largest admissible $r$ as one integer.

**Model answer:**
The limiting perturbation direction is straight down ($-j$), from the nominal point toward $-1$. For any allowed perturbation $\delta$, the distance to $-1$ is $|15j+\delta|$. By the reverse triangle inequality, this is at least $\max(15-r,0)$, and the downward perturbation $\delta=-j\min(r,15)$ attains that bound.

Thus every allowed point stays at least 5 units away exactly when $r\le 10$, with equality permitted.

10

**Topic:**
Additive model uncertainty in the Nyquist plane

### Q2-062

**Question:**
In normalized units a unity negative feedback system has open-loop transfer $L(s)=10(s+z)/[s(s+10)]$. The loop gain is fixed at exactly 10. Choose the positive zero parameter $z$ so that $s=-5$ is a pole of the closed-loop reference-to-output transfer $L(s)/(1+L(s))$. Give the exact value of $z$.

**Model answer:**
$\boxed{z=\tfrac{15}{2}}$. The closed-loop denominator is

$$
s(s+10)+10(s+z)=s^2+20s+10z.
$$

Setting $s=-5$ gives $25-100+10z=0$, so $z=15/2$. The numerator at $s=-5$ is $10(-5+15/2)=25\ne 0$, so the pole is not canceled.

**Topic:**
Zero placement at fixed loop gain

### Q2-063

**Question:**
A causal sampled servo at initial rest has one-sided z-transform $Y(z)/U(z)=(2z-1)/(z-1/6)$ for dimensionless input and output. A unit step is applied at sample $k=0$ and held thereafter. Does the first output sample $y[0]$ strictly exceed the limiting output as $k$ tends to infinity? Answer true or false.

**Model answer:**
True.

**Topic:**
Initial and limiting samples of a step response

### Q2-064

**Question:**
A normalized motor speed servo has negligible inductance. With speed $v$, current $i$ and command $r$, the balances are $2i+6v=r-v$ and $\dot v=i-2v$. Give the exact expression for $\dot v$ in terms of $r$ and $v$ only.

**Model answer:**
From $2i+6v=r-v$, we get $i=(r-7v)/2$. Substituting into the speed balance gives

$$
\dot v=\frac{r-7v}{2}-2v=\boxed{\frac{r-11v}{2}}.
$$

**Topic:**
Eliminating motor current in a speed servo

### Q2-065

**Question:**
A normalized angle servo obeys $\ddot q+2\dot q+6\sin q=u$ with torque limits $-2\leq u\leq2$, inclusive. At a constant commanded angle, zero tracking error requires a static equilibrium. Which integers $m=6\sin q$ permit such an equilibrium? Give the complete integer set in increasing order.

**Model answer:**
$\boxed{\{-2,-1,0,1,2\}}$. At equilibrium, $\dot q=\ddot q=0$, so $u=6\sin q=m$. The inclusive torque limits require $-2\le m\le 2$, and each listed integer is attainable because $m/6\in[-1,1]$.

**Topic:**
Static feasibility under actuator limits

### Q2-066

**Question:**
A reverse-acting valve lowers pressure when its command increases. At fixed reference, its controller increases the valve command when measured pressure rises. The positive pressure sensor gain is 6. True or false: this controller action opposes a small upward pressure perturbation because the valve drives pressure downward. Answer true or false.

**Model answer:**
True.

**Topic:**
Feedback sign with a reverse-acting actuator

### Q2-067

**Question:**
A normalized cart obeys $6\ddot x=u+d$, where $d$ is an arbitrary smooth disturbance. An ideal acceleration feedback path sets $u=(6-2)\ddot x-x$. True or false: with this path connected, arbitrary initial position and velocity still define a unique second-order trajectory for every such disturbance. Answer true or false.

**Model answer:**
True.

**Topic:**
Physical order under acceleration feedback

### Q2-068

**Question:**
A unity negative feedback servo has a strictly proper coprime open-loop transfer with 6 finite zeros counting multiplicity. The reference enters only at the error summing junction. Give the number of finite zeros of the reference-to-output transfer, counting multiplicity, as one integer.

**Model answer:**
6

**Topic:**
Counting finite closed-loop zeros

### Q2-069

**Question:**
At initial rest a normalized servo has $P(s)=1/(s+6)$, $C(s)=2/s$, $U=C(R-Y)$ and $Y=PU$. Give the exact reference-to-actuator transfer $U(s)/R(s)$ as a single rational function.

**Model answer:**
$$
\boxed{\frac{U(s)}{R(s)}=\frac{2s+12}{s^2+6s+2}}
$$

**Topic:**
Control effort due to a reference

### Q2-070

**Question:**
The normalized reference-to-output transfer of a servo with a parallel reference path is $T(s)=1/(s+2)+k/(s+6)$. For which integer $k$ between $-2$ and $2$ inclusive is the mode $e^{-6t}$ absent from the zero-state unit-step output? Give the complete integer set.

**Model answer:**
For a unit step, $Y(s)=T(s)/s$, so

$$
y(t)=\frac{1-e^{-2t}}{2}+\frac{k}{6}\bigl(1-e^{-6t}\bigr).
$$

The coefficient of $e^{-6t}$ is $-k/6$, which vanishes only when $k=0$. Thus the complete integer set is $\boxed{\{0\}}$.

**Topic:**
Parameter condition for an absent reference mode

### Q2-071

**Question:**
At initial rest a stable inner servo has command-to-position transfer $T(s)=6/(s+6)$. Design a stable proper series command compensator $F(s)$ so that $T(s)F(s)=1/(s+1)$ identically. Give the reduced rational function $F(s)$.

**Model answer:**
$$
\boxed{F(s)=\frac{1/(s+1)}{T(s)}=\frac{s+6}{6(s+1)}.}
$$

It is stable because its only pole is at $s=-1$, and proper because its numerator and denominator have equal degree.

**Topic:**
Model matching in the command channel

### Q2-072

**Question:**
A positioning loop includes a pure transport delay of 6 seconds on its command link. True or false: a finite-dimensional continuous-time LTI state-space block can realize that link exactly for all inputs because a sufficiently long finite chain of first-order lags is itself an exact delay. Answer true or false.

**Model answer:**
False.

**Topic:**
Finite-dimensional realizability of servo transport delay

### Q2-073

**Question:**
A stable unity-gain first-order position servo starts at rest and has closed-loop time constant 6 seconds. Its rise time for a positive reference step is measured from 10 to 90 percent of the final displacement. Give the exact rise time in seconds, allowing natural logarithms.

**Model answer:**
The exact rise time is $\boxed{6\ln 9\ \text{seconds}}$.

For a first-order step response, the fraction of displacement remaining is $e^{-t/6}$. Between 10% and 90% completion, that fraction falls from $0.9$ to $0.1$, so $e^{-t_r/6}=0.1/0.9=1/9$. Taking natural logarithms gives the result.

**Topic:**
Rise interval of a closed-loop servo

### Q2-074

**Question:**
A normalized closed-loop tracking error starts with zero initial error and obeys $\dot e+6e=e^{-6t}$ for $t\geq0$, where the right side is an injected load waveform. Give the exact expression for $e(t)$ in normalized time.

**Model answer:**
$$
\boxed{e(t)=t e^{-6t},\qquad t\ge 0.}
$$

Multiplying the equation by $e^{6t}$ gives $\frac{d}{dt}(e^{6t}e(t))=1$. Integrating from $0$ to $t$ and using $e(0)=0$ yields $e^{6t}e(t)=t$.

**Topic:**
Servo transient under pole-matched forcing

### Q2-075

**Question:**
A normalized position servo commands velocity directly, $\dot x=u$, with $|u|\leq2$. It starts at $x(0)=0$. For which integer deadlines $T$ from zero through 8, inclusive, can it reach $x=12$ by time $T$ using a piecewise constant command? Give the complete integer set in increasing order.

**Model answer:**
$\boxed{\{6,7,8\}}$. The speed bound limits displacement by time $T$ to $2T$, so reaching $x=12$ requires $T\ge 6$. Setting $u=2$ for six time units reaches the target, and setting $u=0$ afterward holds it there.

**Topic:**
Time domain feasibility under speed saturation

### Q2-076

**Question:**
A normalized flywheel speed servo follows $\dot v=u$. A controller applies $u=6(1-v)$ from rest until $t=1$, after which its commanded torque is zero forever. True or false: the speed still converges to the original unit reference as $t$ tends to infinity. Answer true or false.

**Model answer:**
False.

**Topic:**
Tracking after actuator disconnection

### Q2-077

**Question:**
A stable linear position servo starts from rest and has nonzero positive final gain. Its step response has a finite peak above its final value. True or false: multiplying a positive reference step by 6 preserves percent overshoot because both peak excess and final change scale by the same factor. Answer true or false.

**Model answer:**
True.

**Topic:**
Scale invariance of normalized overshoot

### Q2-078

**Question:**
The poles of a continuous-time closed-loop system are a real pole at minus 8 and a conjugate pair with real part minus 6 and imaginary parts plus and minus two, all in inverse seconds. Define the decay margin as minus the spectral abscissa. Give the decay margin in inverse seconds as one integer.

**Model answer:**
6

**Topic:**
Exponential decay margin of a closed loop

### Q2-079

**Question:**
An unforced normalized mass obeys $\ddot x=u$ and the servo applies $u=-6x-2\dot x$. Write $v=\dot x$ and use $V=(v^2+6x^2)/2$. Give the exact expression for $\dot V$ in terms of $x,v$.

**Model answer:**
$$
\dot V=v\dot v+6x\dot x=v(-6x-2v)+6xv=\boxed{-2v^2}.
$$

**Topic:**
Closed-loop energy dissipation law

### Q2-080

**Question:**
A normalized positioning actuator obeys $\dot x=u$ and nonlinear feedback applies $u=-6x^3$. True or false: the Jacobian at the origin satisfies the sufficient test for local exponential stability that every eigenvalue have strictly negative real part. Answer true or false.

**Model answer:**
False.

**Topic:**
Limits of the linearization stability test

### Q2-081

**Question:**
A normalized autonomous closed loop has state equations $\dot x=-x+2y$, $\dot y=-y$. Test the candidate $V=x^2+k y^2$. For which positive integers $k$ through 6, inclusive, is $\dot V$ negative definite? Give the integer set in increasing order.

**Model answer:**
$$
\dot V=2x(-x+2y)+2ky(-y)=-2\bigl[(x-y)^2+(k-1)y^2\bigr].
$$

This is negative at every nonzero state exactly when $k>1$. At $k=1$, it vanishes along $x=y$. Thus the requested set is $\boxed{\{2,3,4,5,6\}}$.

**Topic:**
Admissible Lyapunov certificate weights

### Q2-082

**Question:**
A normalized servo alternates between two closed-loop matrices, each for one second, forever. Mode 1 has rows $(-1,6)$ and $(0,-1)$; mode 2 has rows $(-1,0)$ and $(6,-1)$. Start with mode 1. True or false: this periodic system is asymptotically stable because each mode has both poles at minus one. Answer true or false.

**Model answer:**
False.

**Topic:**
Stability under periodic controller switching

### Q2-083

**Question:**
A unity negative feedback loop has 8 finite open-loop poles and 6 finite open-loop zeros counting multiplicities, with no cancellations. Along the positive gain root locus, give the number of branches that escape to infinity as one integer.

**Model answer:**
2

**Topic:**
Counting unbounded root-locus branches

### Q2-084

**Question:**
A normalized unity negative feedback loop has $L(s)=K(s+6)/s^2$, with positive real gain. Write a nonreal locus point as $s=x+jy$. Eliminate $K$ using the root-locus angle condition. Give $y^2$ as an exact polynomial in $x$ on the nonreal branches.

**Model answer:**
The angle condition requires $s^2/(s+6)$ to be negative real. For $s=x+jy$, its imaginary part is

$$
\operatorname{Im}\!\left(\frac{s^2}{s+6}\right)
=\frac{y(x^2+12x+y^2)}{(x+6)^2+y^2}=0.
$$

Since $y\ne0$ on the nonreal branches, this gives

$$
\boxed{y^2=-x^2-12x,\qquad -12<x<0.}
$$

The interval follows from $y^2>0$. On this curve $s^2/(s+6)=2x<0$, so the angle condition is satisfied.

**Topic:**
Implicit geometry of curved locus branches

### Q2-085

**Question:**
A normalized unity negative feedback servo has $L(s)=K/[s(s+12)]$. Follow both positive-gain locus branches. At which integer gains $K$ from $32$ to $40$ inclusive do both roots lie in the strict vertical strip $-7<\mathrm{Re}(s)<-5$? Give the integer set in increasing order.

**Model answer:**
$\boxed{\{36,37,38,39,40\}}$

The closed-loop equation $s^2+12s+K=0$ gives $s=-6\pm\sqrt{36-K}$. For $K<36$, both roots lie in the strict strip only if $\sqrt{36-K}<1$, or $K>35$. At $K=35$, the roots are exactly $-7$ and $-5$, so neither qualifies. For $K\ge36$, both roots have real part $-6$.

**Topic:**
Integer gains in a root-locus settling strip

### Q2-086

**Question:**
A normalized unity negative feedback loop has $L(s)=K/[(s+6)^2(s+8)]$. True or false: at the double pole $s=-6$, both positive gain root-locus branches have vertical tangents as they leave at $K=0$. Answer true or false.

**Model answer:**
True.

**Topic:**
Local directions at a repeated starting pole

### Q2-087

**Question:**
A strictly proper rational unity negative feedback loop has three more poles than zeros and all its finite poles and zeros lie strictly to the left of minus 6 in normalized units. Its leading numerator and denominator coefficients are positive. True or false: all sufficiently large positive gain settings must stabilize the loop because every finite branch endpoint is stable. Answer true or false.

**Model answer:**
False.

**Topic:**
High-gain stability from root-locus asymptotes

### Q2-088

**Question:**
A stable unity negative feedback loop has peak sensitivity magnitude 6 over all frequencies. Define the modulus margin as the minimum distance of its Nyquist curve from minus one. Give the exact dimensionless modulus margin as a ratio.

**Model answer:**
The modulus margin is $\boxed{\tfrac{1}{6}}$. For unity negative feedback, $S(j\omega)=1/(1+L(j\omega))$, so the minimum Nyquist distance $\min_\omega |1+L(j\omega)|$ is the reciprocal of the peak sensitivity magnitude.

**Topic:**
Modulus margin from peak sensitivity

### Q2-089

**Question:**
A servo has normalized open-loop transfer $L(s)=6g/s^2$, with scalar gain multiplier $g>0$ and angular frequency in rad/s. Give the unique positive unity-magnitude crossover frequency as an exact expression in $g$, allowing square roots.

**Model answer:**
The unique positive crossover frequency is $\boxed{\omega_c=\sqrt{6g}\ \text{rad/s}}$, since $\lvert L(j\omega_c)\rvert=6g/\omega_c^2=1$.

**Topic:**
Crossover displacement along a fixed loop slope

### Q2-090

**Question:**
A continuous-time servo has 6 right-half-plane open-loop poles, counting multiplicities, and none on the imaginary axis. The full Nyquist curve for unity negative feedback avoids minus one and winds around it 6 times counterclockwise. Using the convention that the signed clockwise count equals closed-loop minus open-loop right-half-plane pole count, True or false: the closed loop has no right-half-plane poles. Answer true or false.

**Model answer:**
True.

**Topic:**
Nyquist count with unstable open-loop poles

### Q2-091

**Question:**
A feedback loop has exactly one phase crossing at minus 180 degrees, where its magnitude is minus 12 dB. A gain adjustment adds an integer number $m$ of dB uniformly at every frequency. Require at least 6 dB of gain margin after the change. Give the set of admissible integers from zero through 12 inclusive in increasing order.

**Model answer:**
The admissible integers are $\boxed{\{0,1,2,3,4,5,6\}}$. At the $-180^\circ$ crossing, the adjusted magnitude is $-12+m$ dB, so the gain margin is $12-m$ dB. Requiring $12-m\ge 6$ gives $m\le 6$.

**Topic:**
Gain-change budget from a measured loop magnitude

### Q2-092

**Question:**
A stable unity negative feedback servo has $L(s)=6/(s+1)$. True or false: increasing frequency toward infinity moves the Nyquist point closer to the critical point than it is at the unity-magnitude crossover, even though the high-frequency loop magnitude is smaller. Answer true or false.

**Model answer:**
True.

**Topic:**
Distinguishing return difference and gain crossover

### Q2-093

**Question:**
A fully observable plant has 8 independent state coordinates. Two independent coordinates are measured directly with no noise. A reduced-order observer uses one observer state per unmeasured coordinate and copies the two measurements directly. Give the order of this observer as one integer.

**Model answer:**
6

**Topic:**
Reduced-order observer dimension

### Q2-094

**Question:**
A normalized three-state control model starts at the zero state and obeys $\dot x_1=u$, $\dot x_2=x_1$, $\dot x_3=6x_1+2u$. For every reachable endpoint give $x_3$ as an exact expression in $x_1,x_2$.

**Model answer:**
Every reachable endpoint satisfies $\boxed{x_3=2x_1+6x_2}$, since $\dot x_3=2\dot x_1+6\dot x_2$ and all three states start at zero.

**Topic:**
Reachable plane equation

### Q2-095

**Question:**
A normalized plant has $\dot x=-6x+u$ with known input $u$. The only measurement is $y=x+b$ with unknown constant bias $b$. True or false: the augmented state $(x,b)$ is observable from ideal output history even when both initial values are unknown. Answer true or false.

**Model answer:**
True.

**Topic:**
Joint estimation of a sensor bias and a stable state

### Q2-096

**Question:**
A normalized two-state plant has $\dot x_1=-x_1$, $\dot x_2=-2x_2+u$. The feedback hardware permits $u=-k x_2$ for integer $k$ from zero through 6, inclusive. For which settings is the sum of the real parts of the two closed-loop poles strictly below $-5$? Give the integer set in increasing order.

**Model answer:**
$\boxed{\{3,4,5,6\}}$. The closed-loop poles are $-1$ and $-2-k$, so their sum is $-3-k<-5$ exactly when $k>2$.

**Topic:**
Pole-sum feasibility with structured state feedback

### Q2-097

**Question:**
An exact-model observer-based continuous-time regulator has a single plant state. Both state feedback and observer error feedback place their individual poles at minus 6 per second. In plant-state and estimate error coordinates the joint system is triangular. True or false: the repeated joint pole guarantees two independent eigenvectors for every such regulator. Answer true or false.

**Model answer:**
False.

**Topic:**
Separation principle with coincident poles

### Q2-098

**Question:**
A speed servo uses a parallel PI controller. Its proportional gain is two in normalized units. Choose the positive integral gain so the proportional and integral contributions have equal magnitudes for sinusoidal error at 6 rad/s. Give the integral gain as one integer in normalized units.

**Model answer:**
12

**Topic:**
Design of a PI integral corner

### Q2-099

**Question:**
A normalized position plant has $\dot x=v$, $\dot v=-6v+u$. Design negative state feedback $u=-a x-b v$ so the closed-loop poles are $-p$ and $-2p$ for any specified $p>0$. Give the single controller law $u(x,v)$ as an exact expression in $x,v,p$.

**Model answer:**
$$
\boxed{u(x,v)=-2p^2x+(6-3p)v}
$$

**Topic:**
State feedback for a parameterized pole pair

### Q2-100

**Question:**
At initial rest a normalized plant is $P(s)=1/s$. The controller is $U=(6+1)(bR-Y)+6(R-Y)/s$, with scalar setpoint weight $b$. Design the reference path so the mode at $s=-6$ is absent from the reference response and the DC gain stays one. Give the resulting reduced reference controller $U/R$ with $Y$ held at zero, as a rational function of $s$.

**Model answer:**
Set $b=\tfrac17$. With $Y$ held at zero, the reference controller is

$$
\boxed{\left.\frac{U}{R}\right|_{Y=0}=7b+\frac{6}{s}=\frac{s+6}{s}.}
$$

To see why, substitute $U=sY$ into the controller equation. The closed-loop reference response is

$$
\frac{Y}{R}=\frac{7bs+6}{(s+1)(s+6)}.
$$

At $b=\tfrac17$, the numerator is $s+6$, so the $-6$ mode cancels and $Y/R=1/(s+1)$, with DC gain one.

**Topic:**
Two-degree-of-freedom PI setpoint design

### Q2-101

**Question:**
A normalized stage obeys $2\ddot x+6\dot x+x=u$. Its stabilizing feedback contributes zero command at zero tracking error and zero velocity error. Design a feedforward command for exact tracking of $x_d(t)=t^2$ with matching initial state. Give the exact feedforward input as a polynomial in $t$.

**Model answer:**
$$
\boxed{u_{\mathrm{ff}}(t)=t^2+12t+4.}
$$

Along the desired trajectory, the feedback command is zero, so $u_{\mathrm{ff}}=2\ddot x_d+6\dot x_d+x_d$. Substituting $x_d=t^2$, $\dot x_d=2t$, and $\ddot x_d=2$ gives the stated polynomial and exact tracking from the matching initial state.

**Topic:**
Trajectory feedforward for a damped servo

### Q2-102

**Question:**
A normalized loop-shaping design requires a first-order compensator $C(s)=k(s+2)/(s+p)$, $k,p>0$. Impose high-frequency gain one and DC gain 6. Give the designed compensator $C(s)$ as one reduced rational function.

**Model answer:**
The high-frequency gain fixes $k=1$, and the DC gain then gives $2/p=6$, so $p=1/3$. Thus

$$
\boxed{C(s)=\frac{3s+6}{3s+1}}.
$$

**Topic:**
Lag compensator from two gain plateaus

### Q2-103

**Question:**
A continuous-time servo has an unforced closed-loop mode at minus 6 per second. With exact sampling at intervals of one second, give the corresponding discrete pole as an exact real number, allowing exponentials.

**Model answer:**
The discrete pole is exactly $\boxed{e^{-6}}$, since exact sampling maps $s$ to $z=e^{sT}$ with $s=-6\,\mathrm{s}^{-1}$ and $T=1\,\mathrm{s}$.

**Topic:**
Exact sample image of a closed-loop pole

### Q2-104

**Question:**
A sampled servo uses a controller with one-sided transfer $U(z)/E(z)=2+6/(1-z^{-1})$, with zero prehistory. Let $a=e[k]$ and $b=e[k-1]$. Give the exact command increment $u[k]-u[k-1]$ as an expression in $a,b$.

**Model answer:**
$$
u[k]-u[k-1]=2(a-b)+6a=\boxed{8a-2b}.
$$

**Topic:**
Digital PI controller in incremental form

### Q2-105

**Question:**
A sampled servo stores its commands in a shift register. At every tick it can output one delayed command, with the delay fixed at a nonnegative integer number of whole samples. True or false: this device alone implements an exact delay of 13 half-sample periods for arbitrary continuous command waveforms. Answer true or false.

**Model answer:**
False.

**Topic:**
Implementation of a fractional sample delay

### Q2-106

**Question:**
A scalar sampled plant follows $x[k+1]=2x[k]+u[k]$. On reception the controller sets $u[k]=-(2-1/64)x[k]$. For lost packets the actuator applies zero. Each repeated cycle consists of one reception followed by $m$ losses. For which integers $0\leq m\leq 7$ do all states tend to zero as time advances? Give the integer set in increasing order.

**Model answer:**
$\boxed{\{0,1,2,3,4,5\}}$

A reception multiplies the state by $1/64$, and each loss doubles it. The multiplier over one cycle is therefore $2^m/64=2^{m-6}$. All states tend to zero exactly when this multiplier is less than $1$, which requires $m<6$.

**Topic:**
Closed-loop stability under periodic missing commands

### Q2-107

**Question:**
A normalized cart obeys $\dot x=u$. Every second a sampled controller measures $x$ exactly and holds $u$ at the nearest integer to $-6x$ until the next tick. Initially $x=1/24$. True or false: this nonzero initial position persists at every sample and throughout every hold interval. Answer true or false.

**Model answer:**
True.

**Topic:**
Equilibria under quantized sampled feedback

### Q2-108

**Question:**
In a PI anti-windup loop the ordinary error integral input is zero. The actual actuator output is 6 V below the unsaturated controller command. The anti-windup correction to the integral contribution obeys the tracking time constant rule: actual minus commanded output divided by two seconds. Give the signed instantaneous rate of the integral contribution in V/s as an exact number.

**Model answer:**
$-3\ \text{V/s}$

**Topic:**
Anti-windup back-calculation rate

### Q2-109

**Question:**
A normalized unity negative feedback system has nominal loop $L(s)=6/s$ and actual loop $L(s)(1+d)$ with scalar perturbation $d$. Divide the actual return difference by the nominal return difference to obtain $1+d M(s)$. Give the exact rational coefficient $M(s)$.

**Model answer:**
$$
\frac{1+(6/s)(1+d)}{1+6/s}
=\frac{s+6+6d}{s+6}
=1+d\,\frac{6}{s+6}.
$$

Thus $\boxed{M(s)=\frac{6}{s+6}}$.

**Topic:**
Multiplicative plant uncertainty and return difference

### Q2-110

**Question:**
A feedback actuator passes its normalized input unchanged between minus 6 and plus 6 and clips to the nearest limit outside that interval. True or false: the actuator belongs to the closed sector from zero to one, where sector means the output-to-input ratio is in that interval for every nonzero real input. Answer true or false.

**Model answer:**
True.

**Topic:**
Sector bound of an actuator saturation

### Q2-111

**Question:**
A normalized thermostat switches instantaneously at temperatures $-h$ and $+h$. It heats at constant rate 2 from the lower to the upper threshold and cools at constant rate 1 on the return. Require every complete on or off interval in the resulting cycle to last at least 6 time units. Which integer half-widths $1\leq h\leq 8$ qualify? Give the integer set in increasing order.

**Model answer:**
$\boxed{\{6,7,8\}}$. The temperature changes by $2h$ on each leg, so heating takes $h$ time units and cooling takes $2h$. Both intervals last at least 6 exactly when $h\ge 6$.

**Topic:**
Hysteresis feedback and minimum dwell time

### Q2-112

**Question:**
A stable continuous-time feedback design satisfies the Bode sensitivity integral: the integral of the natural logarithm of sensitivity magnitude over all positive angular frequencies is zero. Below 6 rad/s this logarithm has strictly negative integrated area. True or false: sensitivity magnitude must exceed one somewhere above 6 rad/s to satisfy the stated integral. Answer true or false.

**Model answer:**
True.

**Topic:**
Bode sensitivity integral constraint

### Q2-113

**Question:**
A zero-input system starts at $(x_0,y_0)=(1,0)$. At even ticks $k$ update $(x,y)$ to $(x/2+(5/4)y,y/2)$; at odd ticks update to $(x/2,-(5/4)x+y/2)$. Both coordinates on the right are pre-update values. Let $v_k=(x_k,y_k)$. Find the least positive integer $m$ for which $\|v_{k+m}-v_k\|$ tends to zero as $k$ tends to infinity, using the Euclidean norm. Give the integer, or give zero if no such integer exists.

**Model answer:**
The least such integer is $\boxed{4}$.

Let $A$ and $B$ be the even- and odd-tick update matrices, respectively. The two-tick map is

$$
v_{2n+2}=BA\,v_{2n},\qquad
BA=\begin{pmatrix}1/4&5/8\\-5/8&-21/16\end{pmatrix}.
$$

Decompose the initial state as

$$
v_0=\underbrace{(-1/3,\,2/3)}_{w}+\underbrace{(4/3,\,-2/3)}_{u}.
$$

Direct multiplication gives $BAw=-w$ and $BAu=-u/16$. Thus $v_{2n}=(-1)^n w+(-1/16)^n u$, and $v_{2n+1}=Av_{2n}$.

The decaying term vanishes, so the four residue classes of $k$ modulo $4$ have respective limits

$$
w,\quad Aw=(2/3,\,1/3),\quad -w,\quad -Aw.
$$

A shift by $4$ therefore has vanishing difference. Since the four limits are distinct, shifts by $1,2,$ or $3$ have nonvanishing difference even along $k=4n$.

**Topic:**
Periodic discrete state transitions

### Q2-114

**Question:**
A continuous-time system with zero input and arbitrary real initial state satisfies $\dot x_1=x_2$, $\dot x_2=x_3$, $\dot x_3=x_4$, $\dot x_4=0$. Its only measurement is $y=x_2+2x_3$. At time zero you know $y(0)$ and its exact right derivatives through order $m$. What is the smallest nonnegative $m$ that uniquely determines $x_2(0)$ for every initial state? Give the integer, or give $-1$ if impossible.

**Model answer:**
2

**Topic:**
Partial-state reconstruction

### Q2-115

**Question:**
A discrete-time unity negative feedback loop has $L(z)=4(z-1/2)/(z-2)^2$ and sensitivity $S(z)=1/(1+L(z))$. Traverse $z=e^{j\theta}$ once counterclockwise as $\theta$ increases from zero to $2\pi$. What is the signed winding number of the curve $S(z)$ about the point $+1$ in the complex plane? Count counterclockwise turns positively. Give one integer.

**Model answer:**
+1

**Topic:**
Discrete-time Nyquist winding

### Q2-116

**Question:**
Let $D=d/dt$. A scalar continuous-time system with zero input obeys $(D^{7} + 3 D^{6} + 2 D^{5} + 2 D^{4} + D^{3} - 5 D^{2} - 4)y=0$. At $t=0$, the real initial data consist of $y$ and its first six derivatives. What is the dimension of the linear subspace of these data for which $y(t)$ stays bounded on $t\geq0$? Bounded oscillations count even if they never decay. Give one integer.

**Model answer:**
4

**Topic:**
Bounded zero-input motions

### Q2-117

**Question:**
For normalized continuous-time unity negative feedback let $L(s)=K/[s(s^2+15s+75)]$. Compare the distinct real poles of the closed loop at $K=124$ and $K=126$. A stationary root-locus point occurs at $s=-5$ for $K=125$. Does the number of distinct real poles decrease between the first and second gain? Answer true or false.

**Model answer:**
**False.** The closed-loop characteristic equation is $(s+5)^3=125-K$. At $K=124$, the only real pole is $s=-4$; at $K=126$, it is $s=-6$. The triple pole at $K=125$ does not change the count: there is one distinct real pole at each gain.

**Topic:**
Real branch through a triple root

### Q2-118

**Question:**
An unforced scalar system in normalized units obeys $\dot x=-5x^3$. At the equilibrium zero take $V=x^2$. Does there exist a single constant $c>0$ such that $\dot V\leq-cV$ for all sufficiently small nonzero real states? Answer true or false.

**Model answer:**
False. For $x\ne 0$, the inequality requires $c\le -\dot V/V=10x^2$, which tends to zero as $x\to 0$.

**Topic:**
Local exponential bound for a nonlinear equilibrium

### Q2-119

**Question:**
A noiseless scalar plant multiplies its dimensionless state by 6 each tick and reports the current state divided by 5. An observer makes its correction before prediction: it adds gain $g$ times the current measurement minus its predicted measurement (the entire innovation is multiplied by $g$) to the current prior estimate, then multiplies the corrected estimate by 6. Choose the gain that makes the next prior estimate exact for every prior error. Give the exact integer $g$.

**Model answer:**
$\boxed{g=5}$

**Topic:**
Observer gain for correction before prediction

### Q2-120

**Question:**
In a normalized continuous-time unity negative feedback loop the plant is $P(s)=(s+5)/[(s+10)(s+15)]$. The only controller is a finite real constant $K$. Design $K$ to place a closed-loop characteristic root exactly at $s=-5$. If every finite gain works, answer ALL; if no finite gain works, answer NONE; otherwise give the exact gain.

**Model answer:**
NONE

**Topic:**
Finite gain for a pole target at a plant zero

### Q2-121

**Question:**
In normalized continuous time, two blocks at initial rest obey $v=G_1 u$, $y=G_2(v+d)$, $u=-10y$, where $G_1=(s+5)/(s-5)$ and $G_2=1/(s+5)$ in Laplace notation. Derive the reduced transfer from the interstage disturbance $d$ to the output $y$. Give the exact ratio $Y(s)/D(s)$ as a single fraction in $s$.

**Model answer:**
Substituting $V=-10G_1Y$ into $Y=G_2(V+D)$ gives $(1+10G_1G_2)Y=G_2D$. Since $G_1G_2=1/(s-5)$,

$$
\frac{Y(s)}{D(s)}
=\frac{1/(s+5)}{1+10/(s-5)}
=\boxed{\frac{s-5}{(s+5)^2}}.
$$

**Topic:**
Interstage disturbance transfer after cancellation

### Q2-122

**Question:**
In normalized continuous time a causal system at initial rest for $t<0$ obeys $y''+10y'+25y=\delta'(t)$, where the right side is the derivative of the unit Dirac impulse. Derive the response at strictly positive time. Give the exact expression for $y(t)$ for $t>0$.

**Model answer:**
Taking the Laplace transform from $0^-$, initial rest gives $(s+5)^2Y(s)=s$, since $\mathcal L\{\delta'(t)\}=s$. Thus

$$
Y(s)=\frac{s}{(s+5)^2}
=\frac{1}{s+5}-\frac{5}{(s+5)^2}.
$$

Inverting term by term gives

$$
\boxed{y(t)=(1-5t)e^{-5t},\qquad t>0.}
$$

**Topic:**
Causal response to an impulse derivative

### Q2-123

**Question:**
A unit-gain discrete delay reproduces its input exactly $d$ ticks later, where the integer delay lies in $0\leq d\leq 59$, inclusive. In separate steady runs apply unit cosines of phase zero at tick zero, at frequencies $2\pi/3$ and $\pi/2$ radians per tick. In each run only the output sample at tick zero is recorded: respectively $-1/2$ and zero. Which residues modulo 12 give all admissible delays? Give the complete set of least nonnegative residues as comma-separated integers in increasing order, enclosed in braces.

**Model answer:**
{1,5,7,11}

**Topic:**
Delay identification from cosine-only measurements

### Q2-124

**Question:**
A normalized actuator obeys $\dot x=u x$. Its nominal command is $u_0=0$ until time zero and $u_0=1$ thereafter, with $x_0(0)=5$. Linearize for $t>0$ about the resulting nominal trajectory. In the first-order perturbation equation for $\delta\dot x$, give the exact coefficient of $\delta u$ as a function of $t$.

**Model answer:**
The coefficient of $\delta u$ is $\boxed{5e^t}$ for $t>0$. Since $u_0=1$, the nominal trajectory satisfies $\dot x_0=x_0$ with $x_0(0)=5$, so $x_0(t)=5e^t$. Linearizing $ux$ gives

$$
\delta\dot x=u_0\,\delta x+x_0(t)\,\delta u
=\delta x+5e^t\,\delta u.
$$

**Topic:**
Linearization along a moving trim

### Q2-125

**Question:**
A normalized continuous-time plant satisfies $\dot x=-x+u$, $y=x+5u$ and instantaneous positive feedback $u=r+y/5$. At time zero $x(0)=0$ and $r(0)=1$. Does this interconnection admit a finite real pair of simultaneous values for $u(0),y(0)$? Answer true or false.

**Model answer:**
False.

**Topic:**
Well-posedness of instantaneous interconnections

### Q2-126

**Question:**
The causal zero-state output has Laplace transform $Y(s)=1/s+5/(s^2+25)$. A prediction gives 1 for the ordinary limit of $y(t)$ as $t$ tends to infinity. Is that prediction valid? Answer true or false.

**Model answer:**
False.

**Topic:**
Existence of an ordinary final value

### Q2-127

**Question:**
In normalized time an unforced scalar system satisfies $\dot x=(-1+5\cos t)x$. Call it uniformly exponentially stable if some finite $M$ and $\alpha>0$ give $|x(t)|\leq M e^{-\alpha(t-t_0)}|x(t_0)|$ for every $t\geq t_0$. Is the zero solution uniformly exponentially stable? Answer true or false.

**Model answer:**
True.

**Topic:**
Uniform exponential stability with periodic coefficients

### Q2-128

**Question:**
The normalized positive-feedback model $\dot x=x^2$ starts at integer $x(0)=m$ with $-2\leq m\leq 6$. For which $m$ does its forward trajectory stay finite throughout the closed interval $0\leq t\leq 1/5$, including its endpoint? Give the set of integers in increasing order.

**Model answer:**
$\boxed{\{-2,-1,0,1,2,3,4\}}$

The solution $x(t)=\frac{m}{1-mt}$ stays finite for all $t\ge 0$ when $m\le 0$. For $m>0$, it blows up at $t=1/m$, so finiteness on the closed interval requires $1/m>1/5$, or $m<5$. Thus $m=5$ is excluded because it blows up exactly at the endpoint.

**Topic:**
Finite escape of nonlinear trajectories

### Q2-129

**Question:**
A stable low-pass cascade has $G(s)=(5/(s+5))^6$, with time in seconds. Continue its unwrapped phase continuously from zero degrees at zero frequency along positive angular frequencies. At 5 rad/s give the signed phase in degrees as one integer.

**Model answer:**
-270

**Topic:**
Continuous phase accumulation

### Q2-130

**Question:**
A normalized linear mechanical impedance has force-to-velocity ratio $Z(s)=1+k/(s+5)$. For sinusoidal velocity of unit peak amplitude the mean absorbed power is $\mathrm{Re}(Z(j\omega))/2$. Which integer gains in $-7\leq k\leq0$ give nonnegative mean power at every $\omega\geq0$, including zero under the stated formula? Give the integer set in increasing order.

**Model answer:**
$\boxed{\{-5,-4,-3,-2,-1,0\}}$

For $k\le 0$, $\operatorname{Re} Z(j\omega)=1+\frac{5k}{25+\omega^2}$ is minimized at $\omega=0$. The minimum mean power is therefore $\frac12(1+k/5)$, which is nonnegative exactly when $k\ge -5$.

**Topic:**
Frequency-domain dissipativity of an impedance

### Q2-131

**Question:**
An unforced normalized two-state model obeys $\dot x_1=-5x_1+x_2$, $\dot x_2=-5x_2$. A second model obeys $\dot z_i=-5z_i$ for both states. Can an invertible constant linear change of state coordinates transform the first dynamics into the second? Answer true or false.

**Model answer:**
False. The second system’s matrix is $-5I$, which is similar only to itself. The first system’s matrix has a nonzero off-diagonal entry.

**Topic:**
Similarity of repeated-pole models

### Q2-132

**Question:**
A normalized sampled plant obeys $p[k+1]=p[k]+v[k]+u[k]$, $v[k+1]=v[k]$, with same-index sensor $y[k]=p[k]+2u[k]$. Commands are $u[0]=5$, $u[1]=0$ and measurements are $y[0]=11$, $y[1]=11$. Initialize a plant-copy observer at $k=0$ to reproduce both measurements exactly under these commands. Give its required initial velocity as one signed integer.

**Model answer:**
+5

**Topic:**
Estimator synchronization from measurements with feedthrough

### Q2-133

**Question:**
A sampled PI servo transfers from manual output 15 V to automatic mode. In normalized signal units the first automatic command before integration is $u=2(r/2-y)+I$, in volts. The reference and measurement are both 5. Choose the stored integral contribution so that the switch produces no command jump. Give $I$ in volts as one integer.

**Model answer:**
20

**Topic:**
Bumpless switching with weighted proportional action

### Q2-134

**Question:**
A normalized controller applies $u=5(r-y_m)-K s y_m/(1+s/5)$ in the Laplace domain. During a sensor bench test both the true output and reference are held at zero and measurement noise is added to $y_m$. Choose $K>0$ so the limiting magnitude from noise to command at infinite frequency equals 15. Give $K$ as one integer.

**Model answer:**
2

**Topic:**
Filtered derivative high-frequency noise specification

### Q2-135

**Question:**
Discretize $G(s)=25/(s+5)^2$ by the bilinear substitution $s=5(z-1)/(z+1)$, with no further gain scaling. Write the reduced result as a ratio of polynomials in $z$ with monic denominator. Give only the exact numerator as a polynomial in $z$.

**Model answer:**
$\frac14 z^2+\frac12 z+\frac14$

**Topic:**
Bilinear image of zeros at infinity

### Q2-136

**Question:**
An ideal undamped stage satisfies $\ddot x+25x=u$ in normalized time and starts from rest at zero position. A zero-order hold applies $u=1$ continuously, with sampling period $2\pi/5$. The sampled positions all equal zero. Is the continuous position identically zero throughout the first hold interval? Answer true or false.

**Model answer:**
False.

**Topic:**
Intersample forced motion

### Q2-137

**Question:**
A displacement sensor with backlash has half-gap 5 mm. Its output stays fixed while the input is within 5 mm of the current output, then follows the moving input at exactly that separation. Input and output start at zero. The input moves continuously and monotonically to 15 mm, then reverses and moves monotonically to 9 mm. Give the final sensor output in mm as one integer.

**Model answer:**
10

**Topic:**
Mechanical backlash with memory

### Q2-138

**Question:**
In normalized continuous time with zero initial conditions, a feedback test sets the plant input to $U(s)=R(s)-2Y(s)$, where $R$ is the reference and $Y$ is the physical output before the sensor gain. The exact measured reference-to-output transfer is $Y(s)/R(s)=8/(s+16)$. Give the plant transfer $Y(s)/U(s)$ as one reduced rational function of $s$.

**Model answer:**
$$
\boxed{\frac{Y(s)}{U(s)}=\frac{8}{s}}
$$

**Topic:**
Plant identification with calibrated sensor feedback

### Q2-139

**Question:**
A normalized feedback test displaces the plant state and setpoint together: the local measurement is $y=x^2+xr$, and the test injects a signed perturbation $h$ along $(x,r)=(6+h,-6-2h)$. Give the exact coefficient of the term linear in $h$ in the actuator law $u=-g y$ as an expression in $g$.

**Model answer:**
The coefficient is $\boxed{6g}$. Along the perturbation, $x+r=-h$, so $u=-g\,x(x+r)=-g(6+h)(-h)=6gh+gh^2$.

**Topic:**
Directional derivative along a linked perturbation

### Q2-140

**Question:**
In normalized units a flywheel has prescribed inertia $J(t)=6+t$ and angular momentum $J(t)v(t)$. Net torque equals its time derivative. A servo commands torque $u=-2(v-1)+1$, with no other torques. For two trajectories subjected to this same control law, their initial speed difference at $t=0$ is one. Give their exact signed speed difference at $t\geq0$ as a function of $t$, using the same trajectory order as initially.

**Model answer:**
The signed speed difference is $\displaystyle \boxed{\Delta v(t)=\left(\frac{6}{6+t}\right)^3}$ for $t\ge 0$.

Subtracting the two torque equations in the initial trajectory order gives $\frac{d}{dt}[(6+t)\Delta v]=-2\Delta v$. By the product rule, $(6+t)\Delta v'=-3\Delta v$. Integrating with $\Delta v(0)=1$ gives the stated result, which remains positive.

**Topic:**
Momentum balance in a variable-inertia servo

### Q2-141

**Question:**
At initial rest a normalized feedback experiment obeys $Y=(U+D)/(s+6)$ and $U=-2(Y+N)$. Here $D$ adds at the physical input and $N$ is an arbitrary unknown sensor disturbance. The logger provides $U$ and $M=Y+U/(s+1)$, not the controller's sensor reading. To recover $D$ exactly as $D=A(s)M+B(s)U$, give only the reduced rational coefficient $B(s)$.

**Model answer:**
$-\dfrac{2s+7}{s+1}$

**Topic:**
Disturbance reconstruction from actuator and sensor records

### Q2-142

**Question:**
A normalized servo has $P(s)=1/s$, $C(s)=s/(s+6)$, $Y=PU$ and $U=C E-2Y$. Normally $E=R-3Y$. In a loop test the outer junction is opened, an independent $E$ is injected, and the inner loop stays closed. The analyzer reports the signed signal that would be subtracted, defined here as $-3Y/E$. Give that exact signed rational function of $s$.

**Model answer:**
With the outer junction open, $E$ is independent. Substituting $U=sY$ into the inner-loop equation gives $(s+2)Y=C(s)E$. The analyzer therefore reports

$$
\boxed{-\frac{3Y}{E}=-\frac{3s}{(s+6)(s+2)}}.
$$

**Topic:**
Opening one loop in a nested servo

### Q2-143

**Question:**
A position regulator has signed final value $-60$ mm. Its specified band is the closed interval whose endpoints are 90 and 105 percent of that signed final value, sorted after multiplication. At indices 0 through 5 respectively the recorded positions in mm are $-64,-63,-60,-54,-53,-61$. Give the integer set of indices whose samples lie inside the band; both endpoints count.

**Model answer:**
The indices are $\boxed{\{1,2,3,5\}}$. The sorted band is $[-63,-54]$ mm, so the samples at indices 1 and 3 count as endpoints.

**Topic:**
Asymmetric settling-band membership

### Q2-144

**Question:**
A normalized servo actuator reports $u=2(r-y)+6\,d(r/2-y)/dt$. At a switch the reference jumps from $-2$ to $2$. The plant position is continuous, but the measured $y$ also includes a sensor reset and jumps from $1$ to $4$. All ordinary signals are bounded on each side. Give the signed area of the impulse in $u$ at that switch as one integer.

**Model answer:**
-6

**Topic:**
Impulse contribution at a servo switching instant

### Q2-145

**Question:**
A normalized position actuator has $\dot x=u$ and feedback $u=-(x+1)(x-2)(x-8)$. Before feedback starts a fixture sets the initialization $x(0^+)=2-x(0^-)$. Which integer pre-reset positions from $-2$ through 6, inclusive, lead to convergence to $-1$ under the post-reset dynamics? Give the integer set in increasing order.

**Model answer:**
$\boxed{\{1,2,3,4,5,6\}}$

The basin of attraction of $-1$ is $x(0^+)<2$: the dynamics move right for $x<-1$ and left for $-1<x<2$, while $x=2$ is an equilibrium that trajectories cannot cross. The reset therefore requires $2-x(0^-)<2$, or $x(0^-)>0$.

**Topic:**
Attraction basin after a controller reset

### Q2-146

**Question:**
A normalized unity negative feedback servo has $L(s)=(s+2)/(s+6)$. An external multiplier $K$ scales this entire loop. The finite dial $d$ sets $K=1/d$; integer settings $-4\leq d\leq4$ are allowed except zero. Exclude settings at which the characteristic polynomial loses degree. For which settings is the finite pole on the root locus strictly to the left of $s=-6$? Give the integer set in increasing order.

**Model answer:**
The settings are $\boxed{\{-4,-3,-2\}}$.

With $K=1/d$, the unity negative feedback characteristic equation becomes $d(s+6)+(s+2)=0$. The polynomial loses degree at $d=-1$; otherwise its pole satisfies

$$
s+6=\frac{4}{d+1}.
$$

Thus $s<-6$ exactly when $d<-1$, giving the three settings above.

**Topic:**
Branch location with reciprocal gain calibration

### Q2-147

**Question:**
A normalized servo has $1+K L(s)=0$ with strictly negative real $K$ and $L(s)=(s+6)/[s(s+12)]$. At the candidate pole $s=-6+6j$ an adjustable series network supplies phase. Its magnitude can be chosen freely. Give the required added phase in degrees, with clockwise rotation positive and the representative in $(-180,180]$. Give one signed integer.

**Model answer:**
-90

**Topic:**
Signed angle deficit on a negative-gain locus

### Q2-148

**Question:**
At a test frequency a feedback analyzer reports the reciprocal loop value as two minus 6 times the imaginary unit. Its phasors use the opposite time convention to the controller, so the controller's reciprocal loop value is the complex conjugate of the report. Unity negative feedback reaches its critical point when the actual loop equals minus one. A complex gain error multiplies the nominal loop by one plus that error. Give the signed imaginary part of the critical gain error in the controller convention as one integer.

**Model answer:**
-6

**Topic:**
Multiplicative error at a Nyquist stability boundary

### Q2-149

**Question:**
In normalized time a unity negative feedback delay loop has $L(s)=(-6+2e^{-s}+2e^{-2s})/m$. For integers $1\leq m\leq 10$, identify all settings for which the Nyquist curve passes exactly through $-1$ at some angular frequency $0<\omega\leq\pi$. Use only those positive frequencies. Give the integer set in increasing order.

**Model answer:**
The integer set is $\boxed{\{6,8\}}$.

For $L(j\omega)=-1$, its imaginary part must vanish, so

$$
\sin\omega+\sin 2\omega=\sin\omega(1+2\cos\omega)=0.
$$

On $0<\omega\le\pi$, the only solutions are $\omega=\pi$ and $\omega=2\pi/3$. The loop values are $L(j\pi)=-6/m$ and $L(j\,2\pi/3)=-8/m$, giving $m=6$ and $m=8$, respectively.

**Topic:**
Gain settings for delay-loop critical-point contacts

### Q2-150

**Question:**
A closed-loop regulator in normalized state coordinates has a simple mode with right eigenvector $(2,0)^T$ and left eigenvector $(3,-36)$; the other mode is distinct. A reset changes the state from $(1,2)^T$ to $(5,1)^T$. Give the signed change in the modal coefficient multiplying the displayed right eigenvector, after minus before, as one integer for this instance.

**Model answer:**
8

**Topic:**
Modal amplitude after a regulator state reset

### Q2-151

**Question:**
A sampled observer has normalized estimation error $e[k+1]=F e[k]$ and reported residual $r[k]=c e[k]$. The rows of $F$ are $(0,1,0),(0,0,6),(0,0,0)$ and $c=(0,1,-6)$. A logger stamps $r[k]$ with integer time $j=k+1$. For which stamps $1\leq j\leq5$ is the logged residual guaranteed zero for every initial error? Give the integer set in increasing order.

**Model answer:**
$\{3,4,5\}$

**Topic:**
Deadbeat error visibility at individual sample indices

### Q2-152

**Question:**
A normalized plant follows $\dot x=-x+u$, $y=x+6u$, with known command $u=1$. Its observer obeys $\dot h=-h+u+2(y-h)$ and starts with $h(0)=x(0)$. True or false: because the autonomous error pole is minus three and the command is known, $h(t)-x(t)$ tends to zero. Answer true or false.

**Model answer:**
False.

**Topic:**
Forced observer error under command feedthrough

### Q2-153

**Question:**
A normalized flywheel obeys $\dot v=u$ and starts at $v(0)=2$. Design a velocity regulator $u=-k v$ with integer $0\leq k\leq 6$. It must bring speed asymptotically to zero and satisfy the inclusive energy limit $\int_0^\infty u(t)^2\,dt\leq 10$. Give all admissible integer gains in increasing order.

**Model answer:**
The admissible gains are $\boxed{1,\,2,\,3,\,4,\,5}$.

The speed $v(t)=2e^{-kt}$ tends to zero only for $k>0$. For those gains, the control energy is

$$
\int_0^\infty u(t)^2\,dt
=4k^2\int_0^\infty e^{-2kt}\,dt
=2k.
$$

Thus $2k\le 10$ requires $k\le 5$, with $k=5$ included because it meets the limit exactly.

**Topic:**
Admissible regulator designs under a braking energy limit

### Q2-154

**Question:**
At initial rest the normalized disturbance and command channels to a regulated output are $Y=e^{-3s}U/(s+1)+D/(s+1)$. A preview sensor gives $M=e^{6s}D$, where preview time is measured in seconds. Retain the stabilizing feedback path $U=-Y/2+F(s)M$. Derive the unique compensator that makes $Y/D$ identically zero. Give $F(s)$ as one exact expression.

**Model answer:**
Substituting $U=-Y/2+F(s)e^{6s}D$ into the output equation gives

$$
\left(s+1+\tfrac12 e^{-3s}\right)Y
=\left(1+e^{3s}F(s)\right)D.
$$

Thus $Y/D$ is identically zero exactly when $1+e^{3s}F(s)\equiv 0$, which uniquely gives

$$
\boxed{F(s)=-e^{-3s}}.
$$

**Topic:**
Exact preview compensation through a delayed actuator

### Q2-155

**Question:**
A plant with a pure transport delay is controlled with a proportional gain $K>0$ in unity negative feedback, so the loop transfer function is $L(s)=\dfrac{K e^{-0.5 s}}{s(s+1)}$ with time in seconds. The closed loop is stable for all sufficiently small $K>0$. Find the supremum of the gains $K$ for which the closed loop is stable. Give $K$ to 4 significant figures.

**Model answer:**
The supremum is $\boxed{K=2.150}$ to four significant figures. The loop is not stable at the supremum itself.

The characteristic equation is $s(s+1)+Ke^{-s/2}=0$. Setting $s=i\omega$ with $\omega>0$ and equating real and imaginary parts gives

$$
K\cos(\omega/2)=\omega^2,\qquad K\sin(\omega/2)=\omega.
$$

Thus the crossing frequencies and gains satisfy

$$
\frac{\omega}{2}+\arctan\omega=\frac{\pi}{2}+2\pi n,\qquad
K=\omega\sqrt{1+\omega^2},\qquad n=0,1,\ldots
$$

Both the phase on the left and the gain increase with $\omega$, so the first crossing occurs at $n=0$. Numerically, $\omega\approx1.306542$, giving $K\approx2.14967$.

To rule out stability returning at a higher gain, differentiate $K=-e^{s/2}s(s+1)$ along a root branch:

$$
\frac{ds}{dK}=\frac{1}{K\left(\tfrac12+\tfrac1s+\tfrac1{s+1}\right)}.
$$

At $s=i\omega$, the parenthesized term has real part $\tfrac12+1/(1+\omega^2)>0$, so $\operatorname{Re}(ds/dK)>0$. Every crossing therefore moves roots into the right half-plane as $K$ increases. Since the loop starts stable and $s=0$ is not a root for $K>0$, the first crossing is the stability limit.

**Topic:**
Stability of a loop with time delay

### Q2-156

**Question:**
A continuous plant $P(s)=\dfrac{1}{s(s+1)}$ (time in seconds) is driven through a zero-order hold and its output is sampled every $T=0.5$ s. A discrete proportional controller $u[k]=K\,e[k]$ closes a unity negative feedback loop at the sampling instants. The sampled closed loop is stable for all sufficiently small $K>0$. Find the supremum of the gains $K>0$ for which it is stable. Give $K$ to 4 significant figures.

**Model answer:**
The supremum is $\boxed{K=4.362}$ (4 significant figures). The stability bound is strict.

Let $a=e^{-T}$. The plant’s unit-step response is $t-1+e^{-t}$, so taking the first difference of its sampled step response gives the zero-order-hold transfer function

$$
G(z)=\frac{T}{z-1}-\frac{1-a}{z-a}
=\frac{b_0z+b_1}{(z-1)(z-a)},
\qquad b_0=T-1+a,\quad b_1=1-(1+T)a.
$$

The closed-loop characteristic polynomial is therefore

$$
p(z)=z^2+\bigl(Kb_0-1-a\bigr)z+(a+Kb_1).
$$

For a real monic quadratic, the Jury stability conditions are $p(1)>0$, $p(-1)>0$, and $p(0)<1$. Here $p(1)=KT(1-a)>0$ for every $K>0$. With $T=0.5$, the other two conditions give

$$
p(-1)>0 \iff K<\frac{2(1+a)}{b_0-b_1}\approx196.8,
\qquad
p(0)<1 \iff K<\frac{1-a}{b_1}
=\frac{1-e^{-0.5}}{1-1.5e^{-0.5}}\approx4.362.
$$

The smaller bound determines the supremum.

**Topic:**
Sampled-data stability with zero-order hold

### Q2-157

**Question:**
A plant $P(s)=\dfrac{s+2}{s(s-1)(s+6)}$ is controlled by a proportional gain $K>0$ in unity negative feedback (error $e=r-y$). Let $K^*$ be the gain such that the closed loop is asymptotically stable exactly when $K>K^*$. Report the ordered triple $(a,b,c)$ where $a=K^*$, $b>0$ is the frequency in rad/s of the closed-loop poles on the imaginary axis when $K=K^*$, and $c$ is the signed steady-state value of $e(t)$ for a unit ramp reference when $K=20$. Give exact values.

**Model answer:**
$$
\boxed{(a,b,c)=\left(10,\;2,\;-\frac{3}{20}\right)}
$$

The closed-loop characteristic polynomial is

$$
D_K(s)=s(s-1)(s+6)+K(s+2)=s^3+5s^2+(K-6)s+2K.
$$

Its Routh first column is $1,\,5,\,(3K-30)/5,\,2K$. For $K>0$, all entries are positive exactly when $K>10$, so $K^*=10$. At the threshold, $D_{10}(s)=(s+5)(s^2+4)$, giving poles at $\pm 2i$ and frequency $2\ \mathrm{rad/s}$.

For a unit ramp, $E(s)=1/[s^2(1+20P(s))]$. Since $K=20$ gives a stable closed loop, the final-value theorem yields

$$
e(\infty)=\lim_{s\to0}sE(s)
=\lim_{s\to0}\frac{(s-1)(s+6)}{D_{20}(s)}
=\frac{-6}{40}=-\frac{3}{20}.
$$

**Topic:**
Stability range and steady-state error

### Q2-158

**Question:**
A sampled plant has state update $x[k+1]=Ax[k]+Bu[k]$ with $A$ having rows $(1,2)$ and $(0,1/2)$ and $B=(0,1)^T$. Design state feedback $u[k]=-k_1x_1[k]-k_2x_2[k]$ that is deadbeat (both closed-loop eigenvalues at $z=0$). Report the ordered triple $(k_1,k_2,N)$, where $N$ is the smallest number of steps after which $x[N]=0$ for every initial state. Give exact values as an ordered triple.

**Model answer:**
$\displaystyle \left(\frac12,\frac32,2\right)$

**Topic:**
Deadbeat state feedback

### Q2-159

**Question:**
A plant $P(s)=\dfrac{1}{s(s+2)}$ is controlled by $C(s)=\dfrac{K(s+1)}{s+p}$ in unity negative feedback. Choose real $K$ and $p$ so that two of the three closed-loop poles are exactly $-2\pm 2j$. Report the ordered triple $(K,p,s_3)$ where $s_3$ is the remaining closed-loop pole. Give exact values.

**Model answer:**
$$
\boxed{(K,p,s_3)=\left(\frac{16}{3},\,\frac{8}{3},\,-\frac{2}{3}\right)}
$$

The poles $-2\pm 2j$ give the factor $(s+2)^2+4=s^2+4s+8$. Writing $s_3=-a$, the closed-loop characteristic polynomial must satisfy

$$
s(s+2)(s+p)+K(s+1)=(s^2+4s+8)(s+a).
$$

Matching the $s^2$, $s$, and constant coefficients gives

$$
p+2=4+a,\qquad 2p+K=8+4a,\qquad K=8a.
$$

Substituting $p=2+a$ and $K=8a$ into the middle equation yields $6a=4$, so $a=2/3$.

**Topic:**
Lead compensator design by pole placement

### Q2-160

**Question:**
A closed-loop system has characteristic polynomial $p(s)=s^6+4s^4+5s^3-6s^2+20s-24$. Counting multiplicity, report the ordered triple $(a,b,c)$ where $a$ is the number of roots with positive real part, $b$ the number on the imaginary axis, and $c$ the number with negative real part. Give three integers.

**Model answer:**
$(3,\,2,\,1)$

**Topic:**
Routh-Hurwitz root location count

### Q2-161

**Question:**
With zero initial conditions, the output of a feedback system has Laplace transform $Y(s)=\dfrac{s+3}{(s+1)^2(s^2+2s+5)}$, with time in seconds. Find $y(2)$, the output at $t=2$ s. Give it to 4 significant figures.

**Model answer:**
$$
\boxed{y(2)=0.2169}\qquad\text{(4 significant figures)}
$$

Let $u=s+1$, so $s^2+2s+5=u^2+4$. Partial fractions give

$$
Y(s)=\frac{u+2}{u^2(u^2+4)}
=\frac14\left(\frac1u-\frac{u}{u^2+4}\right)
+\frac12\left(\frac1{u^2}-\frac1{u^2+4}\right).
$$

Taking the inverse Laplace transform, the shift $u=s+1$ gives

$$
y(t)=\frac{e^{-t}}4\bigl(1-\cos(2t)+2t-\sin(2t)\bigr).
$$

Thus $y(2)=\tfrac{e^{-2}}4(5-\cos 4-\sin 4)$, which rounds to the value above.

**Topic:**
Inverse Laplace transform by partial fractions

### Q2-162

**Question:**
A servo has closed-loop transfer function $T(s)=\dfrac{26}{(s+2)(s^2+2s+13)}$ with time in seconds, zero initial conditions and a unit step reference. Define the 2% settling time as the smallest $t_s$ such that $|y(t)-y_\infty|\leq 0.02\,|y_\infty|$ for all $t\geq t_s$, where $y_\infty$ is the final value. Compute this exact definition (not an envelope approximation). Give $t_s$ in seconds to 3 significant figures.

**Model answer:**
The 2% settling time is $\boxed{t_s=3.25\ \mathrm{s}}$ to 3 significant figures.

The final value is $y_\infty=T(0)=1$. For the unit step, the error $e(t)=1-y(t)$ has transform

$$
E(s)=\frac{1-T(s)}{s}
=\frac{1}{s+2}+\frac{2}{(s+1)^2+12},
$$

so

$$
e(t)=e^{-2t}+\frac{e^{-t}}{\sqrt3}\sin(2\sqrt3\,t).
$$

Solving $e(t)=-0.02$ numerically on $[3.25,3.50]$ gives $t\approx 3.253\ \mathrm{s}$.

This is the **last** band crossing: on that interval, $\sin(2\sqrt3\,t)<0$ and $\cos(2\sqrt3\,t)>e^{-t}$, so $e'(t)>0$. For all $t\ge 3.50$, the decreasing bound

$$
|e(t)|\le e^{-2t}+\frac{e^{-t}}{\sqrt3}
\le e^{-7}+\frac{e^{-3.5}}{\sqrt3}<0.02
$$

rules out any later exit.

**Topic:**
Settling time of a third-order system

### Q2-163

**Question:**
A small satellite carries a reaction wheel of inertia $2\times10^{-3}$ kg m$^2$ and a star tracker accurate to $5$ arcseconds that updates at $10$ Hz; the attitude controller itself was designed separately and is not part of this question. In normalized units one attitude axis is modeled as $\dot x=Ax+Bu$, $y=Cx$ with $A$ having rows $(0,1)$ and $(0,0)$, $B=(0,1)^T$ and $C=(1,0)$. A full-order observer $\dot{\hat x}=A\hat x+Bu+L(y-C\hat x)$ with $L=(l_1,l_2)^T$ must place both estimation-error eigenvalues at $-4$ and $-5$. Report the ordered pair $(l_1,l_2)$. Give exact values.

**Model answer:**
$\boxed{(l_1,l_2)=(9,20)}$. The estimation-error matrix $A-LC$ has characteristic polynomial $s^2+l_1s+l_2$. Matching it to $(s+4)(s+5)=s^2+9s+20$ gives the stated gains.

**Topic:**
Observer design by pole placement

### Q2-164

**Question:**
A quadcopter weighs $1.2$ kg, has four rotors, and runs on a $14.8$ V battery; its design brief asked for an overshoot below $10\%$, and an extra filter pole at $s=-20$ was considered during design but was not installed. After tuning, the altitude loop from commanded to actual altitude has closed-loop transfer function exactly $T(s)=\dfrac{13}{s^2+4s+13}$, with time in seconds and zero initial conditions. For a unit step command, compute the percent overshoot, defined as $100\,(y_{\max}-y_\infty)/y_\infty$. Give it to 4 significant figures.

**Model answer:**
The percent overshoot is $\boxed{12.31\%}$ (4 significant figures), which exceeds the $10\%$ design target.

The denominator is $(s+2)^2+3^2$, so the decay rate is $2\,\mathrm{s}^{-1}$ and the damped angular frequency is $3\,\mathrm{rad/s}$. For this underdamped second-order step response, the first peak occurs at $t_p=\pi/3$ seconds, giving a percent overshoot of $100e^{-2t_p}=100e^{-2\pi/3}$.

**Topic:**
Percent overshoot

### Q2-165

**Question:**
A packaging conveyor uses a belt of mass $40$ kg on rollers of radius $5$ cm; an earlier PI tuning gave $12\%$ overshoot and was replaced, and the position sensor has a bandwidth of $200$ Hz, far above the loop bandwidth. In normalized units the belt position obeys $Y(s)=\dfrac{4}{s(s+5)}\,(U(s)+D(s))$, where $D$ is a load at the plant input, and the current controller is the pure gain $U=10\,E$ with unity negative feedback, $E=R-Y$. Starting at time zero the reference is the ramp $r(t)=3t$ and a constant load $d(t)=0.5$ acts from the same instant. Find the steady-state value of $e(t)$, signed, to 3 significant figures.

**Model answer:**
The signed steady-state error is $\boxed{+0.325}$.

Let $G(s)=4/[s(s+5)]$. Substituting $Y=G(10E+D)$ into $E=R-Y$ gives

$$
E(s)=\frac{s(s+5)R(s)-4D(s)}{s^2+5s+40}.
$$

The closed-loop poles have negative real parts, so with $R(s)=3/s^2$ and $D(s)=0.5/s$, the final-value theorem gives

$$
e_{\mathrm{ss}}=\lim_{s\to0}sE(s)
=\lim_{s\to0}\frac{3(s+5)-2}{s^2+5s+40}
=\frac{13}{40}=+0.325.
$$

The positive load adds to the plant input, reducing the error needed to sustain the ramp.

**Topic:**
Steady-state error with a load disturbance

### Q2-166

**Question:**
A municipal water tank is monitored by a level sensor with $1$ mm resolution that reports every $2$ s, its inlet valve has a $2$ s stroke time, and the site logs show the pump was replaced last year. In dimensionless units (level and time both normalized, with all tank constants absorbed so the equation already includes them) the level obeys $\dot h=-2\sqrt{h}+u$ with $h>0$. The tank is to be held at the equilibrium level $h=4$. Report the ordered pair $(a,b)$ where $a$ is the constant inflow $u$ that holds this equilibrium and $b$ is the pole of the linearized model $\delta\dot h=b\,\delta h+\delta u$ about it. Give exact values.

**Model answer:**
$\boxed{(a,b)=\left(4,-\tfrac12\right)}$.

At equilibrium, $0=-2\sqrt{4}+a$, so $a=4$. The linearized pole is the derivative of $-2\sqrt h$ with respect to $h$, evaluated at $h=4$: $b=-1/\sqrt{4}=-\tfrac12$.

**Topic:**
Linearization about an equilibrium

### Q2-167

**Question:**
A pump-speed loop was first designed with a lead compensator that gave $45^\circ$ phase margin at $3$ rad/s; that compensator was removed, and the plant's actuator also has a speed rate limit of $50$ rpm per second that is never reached in small-signal operation. With only a positive gain $K$ in unity negative feedback, the root locus is that of $1+K\,L(s)=0$ with $L(s)=\dfrac{1}{s(s+3)(s+6)}$. As $K$ increases from zero, two branches cross into the right half-plane. Report the ordered pair $(a,b)$ with $a$ the gain at which they cross the imaginary axis and $b>0$ the crossing frequency in rad/s. Give exact values.

**Model answer:**
$$
\boxed{(a,b)=(162,\;3\sqrt{2})}
$$

The gain-only characteristic equation is $s(s+3)(s+6)+K=0$. At a crossing, $s=j b$ with $b>0$. Separating real and imaginary parts gives

$$
K-9b^2=0,\qquad b(18-b^2)=0.
$$

Thus the crossing frequency is $b=3\sqrt{2}\,\mathrm{rad/s}$, and the gain is $a=9b^2=162$.

**Topic:**
Root locus imaginary-axis crossing

### Q2-168

**Question:**
A unity negative feedback loop has loop transfer function $L(s)=\dfrac{4}{s(s+2)}$. The sensitivity function is $S(s)=1/(1+L(s))$. Find the peak sensitivity $M_s=\max_{\omega\geq 0}|S(j\omega)|$. Give $M_s$ to 4 significant figures.

**Model answer:**
The peak sensitivity is $\boxed{M_s=1.468}$ to four significant figures.

Since $S(s)=\dfrac{s(s+2)}{s^2+2s+4}$, setting $x=\omega^2$ gives

$$
|S(j\omega)|^2=\frac{x^2+4x}{(4-x)^2+4x}
=\frac{x^2+4x}{x^2-4x+16}.
$$

Its derivative with respect to $x$ is

$$
\frac{-8(x^2-4x-8)}{(x^2-4x+16)^2}.
$$

For $x\ge 0$, the derivative changes from positive to negative at $x=2+2\sqrt3$, so this is the global maximum. Substituting and taking the square root yields $M_s=\sqrt{1+2\sqrt3/3}\approx 1.468$.

**Topic:**
Sensitivity function peak

### Q2-169

**Question:**
A servo has closed-loop transfer function $T(s)=\dfrac{16}{s^2+4\sqrt{2}\,s+16}$, time in seconds. Define the bandwidth as the lowest frequency $\omega_B>0$ at which $|T(j\omega_B)|=|T(0)|/\sqrt{2}$. Give the exact bandwidth in rad/s.

**Model answer:**
The exact bandwidth is $\boxed{\omega_B=4\ \mathrm{rad/s}}$.

Since $T(0)=1$, the bandwidth condition is $|T(j\omega_B)|^2=1/2$. Substituting $s=j\omega$ gives

$$
|T(j\omega)|^2
=\frac{256}{(16-\omega^2)^2+32\omega^2}
=\frac{256}{256+\omega^4}.
$$

Setting this equal to $1/2$ yields $\omega_B^4=256$, whose unique positive root is $4$.

**Topic:**
Closed-loop bandwidth

### Q2-170

**Question:**
A unity negative feedback loop has $L(s)=\dfrac{10}{s+1}$, time in seconds. An output disturbance at $1$ rad/s is attenuated by the factor $|S(j1)|$, where $S=1/(1+L)$. Give $|S(j1)|$ exactly.

**Model answer:**
Since $S(s)=\dfrac{s+1}{s+11}$, the exact attenuation factor is

$$
|S(j1)|=\frac{|1+j|}{|11+j|}
=\frac{\sqrt{2}}{\sqrt{122}}
=\boxed{\frac{1}{\sqrt{61}}}.
$$

**Topic:**
Disturbance attenuation by feedback

### Q2-171

**Question:**
A stable plant $G(s)=\dfrac{2}{s+1}$ is connected in feedback with an unknown stable linear block $\Delta$. By the small-gain theorem, the loop is stable for every such $\Delta$ whose H-infinity norm (peak gain over frequency) is strictly less than a bound $\gamma$. Give the largest bound $\gamma$ that this small-gain argument guarantees, exactly.

**Model answer:**
The largest bound is $\boxed{\gamma=\tfrac12}$. The plant gain $\lvert G(j\omega)\rvert=2/\sqrt{1+\omega^2}$ peaks at $2$ when $\omega=0$. Thus the small-gain condition $\|G\|_\infty\|\Delta\|_\infty<1$ reduces to $\|\Delta\|_\infty<\tfrac12$.

**Topic:**
Small-gain theorem

### Q2-172

**Question:**
A DC motor obeys $J\dot\omega=K i-b\omega$ and $L\dot i=V-Ri-K\omega$ with $J=0.01$, $b=0.1$, $K=0.01$, $R=1$ and $L=0.5$ in SI units. For a constant voltage $V$, the speed settles to $\omega_\infty=G_0 V$. Give the exact steady-state gain $G_0$ in rad/s per volt.

**Model answer:**
$$
\boxed{G_0=\frac{K}{Rb+K^2}=\frac{0.01}{0.1+0.01^2}=\frac{100}{1001}\ \frac{\mathrm{rad/s}}{\mathrm V}}
$$

At steady state, both derivatives vanish, so $i=b\omega_\infty/K$. Substituting into $V=Ri+K\omega_\infty$ gives $V=(Rb/K+K)\omega_\infty$.

**Topic:**
DC motor modeling

### Q2-173

**Question:**
An input voltage $u$ drives a resistor $R$ into node 1, which has capacitor $C$ to ground; node 1 connects through a second resistor $R$ to node 2, which has a second capacitor $C$ to ground, and the output is the node 2 voltage with no load. In normalized units $R=C=1$. Give the exact slower (closer to zero) pole of the transfer function from $u$ to the output.

**Model answer:**
The slower pole is $\boxed{s=\frac{-3+\sqrt5}{2}}$.

With $R=C=1$, the node equations are $(s+2)V_1-V_2=U$ and $V_1=(s+1)V_2$. Substitution gives

$$
\frac{V_2}{U}=\frac{1}{(s+2)(s+1)-1}=\frac{1}{s^2+3s+1}.
$$

The denominator roots are $(-3\pm\sqrt5)/2$, and the plus sign gives the root closer to zero.

**Topic:**
Electrical circuit modeling

### Q2-174

**Question:**
A $2$ kg cart moving on a level track is pushed by a constant force of $3$ N and resisted by viscous friction $0.5\,v$ N, where $v$ is its velocity in m/s. Starting from rest, report the ordered pair $(a,b)$ where $a$ is the terminal velocity in m/s and $b$ is the time constant of the velocity response in seconds. Give exact values.

**Model answer:**
$\boxed{(a,b)=(6,4)}$.

At terminal velocity, the forces balance: $3=0.5a$, so $a=6\,\mathrm{m/s}$. The time constant is the mass divided by the viscous friction coefficient: $b=2/0.5=4\,\mathrm{s}$.

**Topic:**
First-order mechanical model

### Q2-175

**Question:**
A system with zero initial conditions has $G(s)=\dfrac{2-s}{(s+1)(s+3)}$. For a unit step input, give the exact initial slope $\dot y(0^+)$ of the output.

**Model answer:**
$\boxed{\dot y(0^+)=-1}$. For a unit step, $Y(s)=G(s)/s$. Since $G(s)$ is strictly proper, $y(0^+)=\lim_{s\to\infty}sY(s)=0$. Applying the initial value theorem to $\dot y$ gives

$$
\dot y(0^+)=\lim_{s\to\infty}s^2Y(s)
=\lim_{s\to\infty}\frac{s(2-s)}{(s+1)(s+3)}=-1.
$$

**Topic:**
Initial value theorem

### Q2-176

**Question:**
A system with zero initial conditions has impulse response $h(t)=3e^{-2t}-e^{-5t}$ for $t\geq 0$. Its transfer function has exactly one finite zero. Give that zero exactly.

**Model answer:**
Taking the Laplace transform gives

$$
H(s)=\frac{3}{s+2}-\frac{1}{s+5}
=\frac{2s+13}{(s+2)(s+5)}.
$$

Setting the numerator to zero gives the finite zero $\boxed{s=-\tfrac{13}{2}}$.

**Topic:**
Transfer function from impulse response

### Q2-177

**Question:**
For the positive gain root locus of $1+K\,\dfrac{s+3}{s(s+1)(s+5)}=0$, consider the parts of the real axis that belong to the locus between finite poles and zeros (exclude any segment extending to minus infinity). Give their total length exactly.

**Model answer:**
The total length is $\boxed{3}$. For positive gain, a real-axis point lies on the root locus when an odd number of real poles and zeros lie to its right. This holds on $(-5,-3)$, with three to the right, and on $(-1,0)$, with one. Their lengths are $2$ and $1$, respectively.

**Topic:**
Root locus real-axis segments

### Q2-178

**Question:**
The plant $G(s)=\dfrac{3}{s+2}$ is discretized with a zero-order hold and sampling period $T=0.1$ s to obtain $G_d(z)$. Give the exact DC gain $G_d(1)$.

**Model answer:**
$\boxed{G_d(1)=\tfrac{3}{2}}$. A zero-order hold preserves the steady-state response to a constant input, so the discrete DC gain equals $G(0)=\tfrac{3}{2}$.

**Topic:**
Zero-order hold discretization

### Q2-179

**Question:**
A discrete-time plant $G(z)=\dfrac{1}{z-0.9}$ is controlled by the gain $K=0.25$ in unity negative feedback. For a unit step reference, give the exact final value of the output.

**Model answer:**
The exact final value is $\boxed{\tfrac57}$. The closed-loop transfer function is $T(z)=\frac{KG(z)}{1+KG(z)}=\frac{0.25}{z-0.65}$. Its pole at $0.65$ is inside the unit circle, so the unit-step response converges to $T(1)=\frac{0.25}{1-0.65}=\frac57$.

**Topic:**
Discrete final value theorem

### Q2-180

**Question:**
A discrete-time closed loop has a complex pole pair $0.8\,e^{\pm j\pi/4}$. Its free response is a decaying sinusoid. Give the oscillation period measured in samples, exactly.

**Model answer:**
The oscillation period is **8 samples**: the phase advances by $\pi/4$ radians per sample, so a full cycle takes $2\pi/(\pi/4)=8$ samples. The factor $0.8$ affects only the decay.

**Topic:**
Discrete pole locations

### Q2-181

**Question:**
A system has $G(s)=\dfrac{1}{(s+1)(s+3)}$ with time in seconds and zero initial conditions. Its impulse response rises from zero, peaks once and decays. Give the exact time of the peak in seconds.

**Model answer:**
The peak occurs at $\boxed{t=\frac{\ln 3}{2}\ \text{seconds}}$.

Taking the inverse Laplace transform gives the impulse response $g(t)=\tfrac12(e^{-t}-e^{-3t})$ for $t\ge 0$. Its derivative is $g'(t)=\tfrac12 e^{-3t}(3-e^{2t})$, which changes from positive to negative when $e^{2t}=3$.

**Topic:**
Impulse response peak

### Q2-182

**Question:**
A plant $P(s)=\dfrac{1}{s+1}$ is controlled by the gain $C=4$ in unity negative feedback. The reference is zero and a step output disturbance of size $2$ is added to the plant output, so the measured output is $y=Pu+d$. Give the exact steady-state value of $y$.

**Model answer:**
$\boxed{y_{\mathrm{ss}}=\tfrac{2}{5}}$. The closed loop is stable (its pole is $-5$), and $P(0)=1$. Thus at steady state, $y_{\mathrm{ss}}=u_{\mathrm{ss}}+2=-4y_{\mathrm{ss}}+2$, giving $5y_{\mathrm{ss}}=2$.

**Topic:**
Steady-state disturbance response

### Q2-183

**Question:**
For $G(s)=\dfrac{100}{s+10}$ with time in seconds, give the exact magnitude $|G(j10)|$ of the frequency response at $10$ rad/s.

**Model answer:**
$$
|G(j10)|=\frac{100}{|10+j10|}=\frac{100}{\sqrt{10^2+10^2}}=\boxed{5\sqrt{2}}.
$$

**Topic:**
Frequency response magnitude

### Q2-184

**Question:**
A closed loop has $T(s)=\dfrac{1}{s^2+0.4s+1}$, time in seconds. Give the exact frequency in rad/s at which $|T(j\omega)|$ is largest.

**Model answer:**
The peak occurs at $\boxed{\omega=\frac{\sqrt{23}}{5}\ \mathrm{rad/s}}$. Maximizing the magnitude is equivalent to minimizing

$$
|T(j\omega)|^{-2}=(1-\omega^2)^2+(0.4\omega)^2
=\left(\omega^2-\frac{23}{25}\right)^2+\frac{96}{625},
$$

which is smallest when $\omega^2=23/25$.

**Topic:**
Resonant frequency

### Q2-185

**Question:**
A lead compensator is $C(s)=\dfrac{s+1}{s+9}$. Its phase lead is the phase of $C(j\omega)$ for $\omega>0$. Give the maximum phase lead in degrees to 4 significant figures.

**Model answer:**
The maximum phase lead is $\boxed{53.13^\circ}$, attained at $\omega=3\ \mathrm{rad/s}$.

The phase is $\phi(\omega)=\arctan(\omega)-\arctan(\omega/9)$. Its derivative,

$$
\phi'(\omega)=\frac{1}{1+\omega^2}-\frac{9}{81+\omega^2},
$$

changes from positive to negative at $\omega=3$, so the maximum is $\arctan(3)-\arctan(1/3)=53.13^\circ$ to four significant figures.

**Topic:**
Lead compensator phase

### Q2-186

**Question:**
A plant $P(s)=\dfrac{1}{s+3}$ is controlled by a PI controller $C(s)=K_p+\dfrac{K_i}{s}$ in unity negative feedback. Choose the gains so the controller zero cancels the plant pole and the closed loop is first order with time constant $0.2$ s. Report the ordered pair $(K_p,K_i)$. Give exact values.

**Model answer:**
The ordered pair is $\boxed{(K_p,K_i)=(5,15)}$.

The controller zero is at $s=-K_i/K_p$, so canceling the plant pole at $s=-3$ requires $K_i=3K_p$. After cancellation, $C(s)P(s)=K_p/s$, giving the closed-loop transfer function $K_p/(s+K_p)$. Its time constant is $1/K_p=1/5$ s, so $K_p=5$ and $K_i=15$.

**Topic:**
PI controller design

### Q2-187

**Question:**
An ideal relay with output $\pm 1$ drives the plant $G(s)=\dfrac{6}{s(s+1)(s+2)}$, and the plant output is fed back through negative feedback to the relay input. Use the describing function $N(A)=\dfrac{4}{\pi A}$ of the relay for a sinusoidal input of amplitude $A$. Harmonic balance $1+N(A)G(j\omega)=0$ predicts a limit cycle. Give the predicted amplitude $A$ exactly.

**Model answer:**
The predicted amplitude is $\boxed{A=\dfrac{4}{\pi}}$.

Since $N(A)>0$, harmonic balance requires $G(j\omega)$ to be negative real. Its denominator is $-3\omega^2+j\omega(2-\omega^2)$, whose imaginary part vanishes at the positive frequency $\omega=\sqrt{2}$. There $G(j\sqrt{2})=6/(-6)=-1$, so harmonic balance gives $N(A)=4/(\pi A)=1$.

**Topic:**
Describing function analysis

### Q2-188

**Question:**
A chemical dosing skid has two metering pumps, a stainless mixing chamber and a flow meter calibrated to $0.5\%$; the plant operators log the dosing rate every minute. None of this enters the model below. In normalized units with zero initial conditions the block diagram is: $V=G_1(s)\,(R-2Y)$ with $G_1(s)=\dfrac{2}{s+1}$, and an inner loop with positive feedback $Y=G_2(s)\,(V+Y)$ with $G_2(s)=\dfrac{1}{s+3}$. An earlier layout used negative feedback in the inner loop, giving $Y=G_2(s)\,(V-Y)$, but it was rewired last month; the outer sensor gain of $2$ was kept. For the current wiring described above, give $Y(s)/R(s)$ as a single reduced fraction in $s$.

**Model answer:**
$$
\boxed{\frac{Y(s)}{R(s)}=\frac{2}{s^2+3s+6}}
$$

The current positive inner feedback gives $(s+3)Y=V+Y$, so $V=(s+2)Y$. Substituting into the outer equation $(s+1)V=2(R-2Y)$ yields $\bigl[(s+1)(s+2)+4\bigr]Y=2R$.

**Topic:**
Block diagram reduction

### Q2-189

**Question:**
A magnetic levitation rig uses an electromagnet driven by a $48$ V amplifier and a Hall-effect position sensor, and the steel ball has a mass of $30$ g; none of these details enter the model below. In normalized units the linearized model is $\dot x_1=x_2$, $\dot x_2=x_3$, $\dot x_3=2x_1+x_2-2x_3+u$, with state feedback $u=-k_1x_1-k_2x_2-k_3x_3$. An earlier controller placed all three closed-loop eigenvalues at $-2$ and was abandoned because it saturated the amplifier, and an observer for this rig is designed separately. For closed-loop eigenvalues exactly $-1$, $-2$ and $-3$, report the ordered triple $(k_1,k_2,k_3)$. Give exact values.

**Model answer:**
$$
\boxed{(k_1,k_2,k_3)=(8,12,4)}
$$

**Topic:**
State feedback by pole placement

### Q2-190

**Question:**
A remotely operated pan stage is controlled over a wireless link whose radio uses a $2.4$ GHz carrier, and the stage motor has a $100{:}1$ gearbox; none of these details enter the model below. With time in seconds, the loop transfer function including the network delay is $L(s)=\dfrac{8\,e^{-0.1s}}{(s+1)(s+2)}$, closed with unity negative feedback, and it has a single gain crossover. Over a wired link the same loop has no delay, and a slower radio mode adds $0.3$ s of delay instead, but neither of those configurations is the one asked about; the operators require a phase margin of at least $30^\circ$. For the loop with the $0.1$ s delay given above, compute the phase margin in degrees, $180^\circ+\angle L(j\omega_c)$ with the phase taken continuously from $0^\circ$ at zero frequency, to 4 significant figures.

**Model answer:**
The delay has unit magnitude, so the gain crossover satisfies

$$
(1+\omega_c^2)(4+\omega_c^2)=8^2
\quad\Rightarrow\quad
\omega_c=\sqrt{\frac{\sqrt{265}-5}{2}}\approx 2.37474\ \mathrm{rad/s}.
$$

The two poles contribute phase lags of $\arctan(\omega_c)$ and $\arctan(\omega_c/2)$, and the delay adds a lag of $0.1\omega_c$ radians. Thus the phase margin is

$$
180^\circ-\frac{180^\circ}{\pi}
\left[\arctan(\omega_c)+\arctan(\omega_c/2)+0.1\omega_c\right]
=\boxed{49.33^\circ},
$$

which meets the $30^\circ$ requirement.

**Topic:**
Phase margin with time delay

### Q2-191

**Question:**
A winch for a research vessel is driven by a hydraulic motor rated at $15$ kW, with a drum of diameter $0.6$ m; none of these details enter the model below. In normalized units the loop is $1+K\,L(s)=0$ with $L(s)=\dfrac{1}{s(s+4)(s+8)}$ in unity negative feedback and $K>0$. The design places the complex pair of closed-loop poles on the branch leaving the real axis between $0$ and $-4$, at damping ratio exactly $0.5$. A second candidate with damping ratio $0.7$ was also evaluated and rejected as too slow, and for the chosen design the third closed-loop pole lies to the left of $-8$. For damping ratio exactly $0.5$, report the ordered pair $(K,\sigma)$, where $\sigma$ is the common real part of that complex pair. Give exact values.

**Model answer:**
$$
\boxed{(K,\sigma)=\left(\frac{1792}{27},-\frac43\right)}
$$

At damping ratio $1/2$, the complex poles have real part $\sigma<0$ and magnitude $-2\sigma$, so their quadratic factor is $s^2-2\sigma s+4\sigma^2$. Writing $p$ for the third pole gives

$$
(s-p)(s^2-2\sigma s+4\sigma^2)=s^3+12s^2+32s+K.
$$

Matching the $s^2$ coefficient yields $p=-12-2\sigma$. The $s$ coefficient then gives

$$
32=4\sigma^2+2\sigma p=-24\sigma,
$$

so $\sigma=-4/3$ and $p=-28/3<-8$. The constant term is $K=-4p\sigma^2=1792/27$.

**Topic:**
Root locus gain for a damping ratio

### Q2-192

**Question:**
A double integrator $\dot x_1=x_2$, $\dot x_2=u$ is controlled by state feedback $u=-2x_1-3x_2$. Give the closed-loop characteristic polynomial in $s$, monic.

**Model answer:**
Substitute the feedback into the plant: $\dot x_2 = u = -2x_1 - 3x_2$.

The closed-loop system is

$$
\dot x = \begin{bmatrix} 0 & 1 \\ -2 & -3 \end{bmatrix} x .
$$

The characteristic polynomial is $\det(sI - A_{cl})$:

$$
\det\begin{bmatrix} s & -1 \\ 2 & s+3 \end{bmatrix} = s(s+3) + 2 = s^2 + 3s + 2 .
$$

This is monic. It factors as $(s+1)(s+2)$, so the closed-loop poles are $-1$ and $-2$.

**Final Answer**

$$
s^2 + 3s + 2
$$

**Topic:**
State feedback

### Q2-193

**Question:**
Realize $G(s)=\dfrac{2s+1}{s^2+4s+7}$ in controllable canonical form, with $A$ having rows $(0,1)$ and $(-a_0,-a_1)$, $B=(0,1)^T$ and $y=c_0x_1+c_1x_2$. Report the ordered pair $(c_0,c_1)$. Give exact values.

**Model answer:**
The denominator is $s^2+4s+7$, so $a_1=4$ and $a_0=7$. Hence

$$
A=\begin{pmatrix}0&1\\-7&-4\end{pmatrix},\qquad B=\begin{pmatrix}0\\1\end{pmatrix}.
$$

For this form, $(sI-A)^{-1}B=\dfrac{1}{s^2+4s+7}\begin{pmatrix}1\\ s\end{pmatrix}$. Therefore

$$
C(sI-A)^{-1}B=\frac{c_0+c_1 s}{s^2+4s+7}.
$$

Matching this to the numerator $2s+1$ gives $c_0=1$ and $c_1=2$.

**Final Answer**

$$
(c_0,c_1)=(1,\,2)
$$

**Topic:**
Canonical forms

### Q2-194

**Question:**
For $\dot x=Ax$ with $A$ having rows $(0,1)$ and $(-2,-3)$, give the (1,2) entry (row 1, column 2) of the state-transition matrix $e^{At}$ as an exact function of $t$.

**Model answer:**
The characteristic polynomial is $s^2+3s+2=(s+1)(s+2)$, so the eigenvalues are $-1$ and $-2$.

Since $A$ is in companion form, $e^{At}=\alpha_0(t)I+\alpha_1(t)A$. Requiring $e^{\lambda t}=\alpha_0+\alpha_1\lambda$ at $\lambda=-1,-2$ gives:

$$
\alpha_0+\alpha_1(-1)=e^{-t},\qquad \alpha_0+\alpha_1(-2)=e^{-2t}
$$

Subtracting the second from the first gives $\alpha_1=e^{-t}-e^{-2t}$.

The (1,2) entry of $e^{At}$ is $\alpha_1\cdot A_{12}=\alpha_1\cdot 1$. (Check: $\Phi(0)$ has (1,2) entry $0$, and its derivative at $0$ equals $A_{12}=1$. Both hold.)

Final Answer

$$
[e^{At}]_{12}=e^{-t}-e^{-2t}
$$

**Topic:**
State-transition matrix

### Q2-195

**Question:**
A damped pendulum obeys $\ddot\theta+\dot\theta+\sin\theta=u$ in normalized units. A constant input holds it at rest at $\theta=\pi/6$. Linearize about this equilibrium and write the result as $\delta\ddot\theta+\delta\dot\theta+k\,\delta\theta=\delta u$. Give $k$ exactly.

**Model answer:**
At rest, $\dot\theta=\ddot\theta=0$, so the constant input is $u_0=\sin(\pi/6)=\tfrac12$.

Let $\theta=\pi/6+\delta\theta$ and $u=u_0+\delta u$. Expanding $\sin\theta$ to first order about $\theta_0=\pi/6$ gives
$$
\sin\theta\approx\sin\theta_0+\cos\theta_0\,\delta\theta .
$$

Substituting into the equation of motion and cancelling the equilibrium terms $\sin\theta_0=u_0$ gives
$$
\delta\ddot\theta+\delta\dot\theta+\cos(\pi/6)\,\delta\theta=\delta u .
$$

Therefore $k=\cos(\pi/6)$.

**Final Answer**

$$
k=\cos\frac{\pi}{6}=\frac{\sqrt{3}}{2}
$$

**Topic:**
Linearization

### Q2-196

**Question:**
A scalar plant $\dot x=x+u$ is regulated by the state feedback $u=-kx$ that minimizes the quadratic cost $J=\int_0^\infty (x^2+u^2)\,dt$. Give the optimal gain $k$ exactly.

**Model answer:**
For the plant $\dot x = x + u$ we have $A=1$, $B=1$, $Q=1$, $R=1$.

The scalar algebraic Riccati equation is
$$
2AP - \frac{B^2P^2}{R} + Q = 0 \;\Rightarrow\; 2P - P^2 + 1 = 0 \;\Rightarrow\; P^2 - 2P - 1 = 0.
$$

The stabilizing solution must be positive, so $P = 1+\sqrt2$.

The optimal gain is $k = R^{-1}BP = P = 1+\sqrt2$.

Check: the closed-loop pole is $1-k = -\sqrt2$, which is stable.

**Final Answer**

$$
k = 1+\sqrt{2} \approx 2.414
$$

**Topic:**
Linear quadratic regulator

### Q2-197

**Question:**
Two interacting tanks with unit cross-sections obey $\dot h_1=q-(h_1-h_2)$ and $\dot h_2=(h_1-h_2)-h_2$ in normalized units, where $q$ is the inflow to tank 1. The model has two real negative poles $-1/\tau_1$ and $-1/\tau_2$. Give the exact sum $\tau_1+\tau_2$ of the two time constants.

**Model answer:**
**Setup.** In state form with $x=(h_1,h_2)^T$:

$$
\dot h_1=-h_1+h_2+q,\qquad \dot h_2=h_1-2h_2,
$$

so

$$
A=\begin{pmatrix}-1&1\\1&-2\end{pmatrix}.
$$

**Characteristic polynomial.** $\operatorname{tr}A=-3$ and $\det A=2-1=1$, so

$$
s^2+3s+1=0,\qquad s=\frac{-3\pm\sqrt5}{2}.
$$

Both roots are real and negative. They are $p_{1,2}=-1/\tau_{1,2}$, with $p_1+p_2=-3$ and $p_1p_2=1$.

**Sum of time constants.**

$$
\tau_1+\tau_2=-\frac1{p_1}-\frac1{p_2}=-\frac{p_1+p_2}{p_1p_2}=\frac{3}{1}=3.
$$

**Numeric check.** $\tau_1=2/(3-\sqrt5)\approx 2.618$ and $\tau_2=2/(3+\sqrt5)\approx 0.382$. Their sum is $3$.

**Final Answer**

$$
\tau_1+\tau_2=3
$$

**Topic:**
Fluid system modeling

### Q2-198

**Question:**
An undamped pendulum obeys $\ddot\theta+4\sin\theta=0$ in normalized units, with $\theta$ measured from the hanging position. Linearize about the upright equilibrium $\theta=\pi$. Give the positive eigenvalue of the linearized model exactly.

**Model answer:**
Let x = theta - pi. Then sin(theta) = sin(x + pi) = -sin x, so the dynamics become

$$
\ddot x - 4\sin x = 0 .
$$

For small x, sin x is approximately x, giving the linearized model $\ddot x = 4x$. In state form with $z=(x,\dot x)$:

$$
\dot z = \begin{pmatrix} 0 & 1 \\ 4 & 0 \end{pmatrix} z .
$$

The characteristic polynomial is $\lambda^2 - 4 = 0$, so $\lambda = \pm 2$.

Final answer:

$$
\lambda = 2
$$

**Topic:**
Linearization

### Q2-199

**Question:**
An oscillator $\dot x=Ax$ with $A$ having rows $(0,1)$ and $(-1,0)$ is measured by $y=x_1$. An observer with gain $L=(4,3)^T$ gives estimation error dynamics $\dot e=(A-LC)e$ with $C=(1,0)$. The error matrix has a repeated eigenvalue. Give it exactly.

**Model answer:**
With $A=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$, $L=(4,3)^T$ and $C=(1,0)$, the product is $LC=\begin{pmatrix}4&0\\3&0\end{pmatrix}$.

So
$$
A-LC=\begin{pmatrix}-4&1\\-4&0\end{pmatrix}.
$$

Its trace is $-4$ and its determinant is $(-4)(0)-(1)(-4)=4$.

The characteristic polynomial is therefore
$$
\det(sI-(A-LC))=s^2+4s+4=(s+2)^2.
$$

Final Answer

$$
\lambda_1=\lambda_2=-2
$$

**Topic:**
Observer error dynamics

### Q2-200

**Question:**
A system has $\dot x_1=x_1+u$ and $\dot x_2=-x_2$, and uses the state feedback $u=-kx_1$ with real $k$. The closed loop is asymptotically stable exactly when $k$ exceeds a threshold. Give that threshold exactly.

**Model answer:**
Substituting $u=-kx_1$ gives the closed loop

$$
\dot x_1=(1-k)x_1,\qquad \dot x_2=-x_2.
$$

The system is decoupled and the closed-loop matrix is $\mathrm{diag}(1-k,\,-1)$, so its eigenvalues are $1-k$ and $-1$.

The eigenvalue $-1$ is always stable. The eigenvalue $1-k$ is stable exactly when $1-k<0$, that is, when $k>1$. At $k=1$ the eigenvalue is $0$, which gives only marginal stability and not asymptotic stability.

Final answer:

$$
k>1,\ \text{so the threshold is } k^*=1.
$$

**Topic:**
Stabilization by state feedback

### Q2-201

**Question:**
An ideal op-amp has its non-inverting input grounded. The input voltage $v_i$ drives the inverting input through a $10$ k$\Omega$ resistor, and a $1\ \mu$F capacitor connects the output to the inverting input. Give the transfer function $V_o(s)/V_i(s)$ exactly, with time in seconds.

**Model answer:**
The op-amp is ideal with its non-inverting input grounded, so the inverting input is a virtual ground (0 V). The input current is

$$
I = \frac{V_i(s)}{R}
$$

An ideal op-amp draws no input current, so this current flows through the feedback capacitor, whose impedance is $1/(sC)$. The output voltage is then

$$
V_o(s) = 0 - I\cdot\frac{1}{sC} = -\frac{V_i(s)}{RCs}
$$

With $R = 10\ \text{k}\Omega = 10^4\ \Omega$ and $C = 1\ \mu\text{F} = 10^{-6}$ F, the product is $RC = 10^{-2}$ s.

$$
\frac{V_o(s)}{V_i(s)} = -\frac{1}{RCs} = -\frac{1}{0.01\,s}
$$

Final Answer

$$
\frac{V_o(s)}{V_i(s)} = -\frac{100}{s}
$$

This is an inverting integrator with gain $-100\ \text{s}^{-1}$.

**Topic:**
Electronic modeling

### Q2-202

**Question:**
An ideal PID controller $C(s)=K_p+K_i/s+K_d s$ has $K_p=5$, $K_i=6$ and $K_d=1$. Give the set of its finite zeros in increasing order.

**Model answer:**
Combine terms over a common denominator:

$$
C(s)=\frac{K_d s^2+K_p s+K_i}{s}=\frac{s^2+5s+6}{s}=\frac{(s+2)(s+3)}{s}.
$$

The numerator is a degree-2 polynomial with roots $s=-2$ and $s=-3$. The pole at $s=0$ does not cancel with either root, so both roots are zeros of $C$. The only other zero would be at infinity, because the numerator degree exceeds the denominator degree. That zero is not finite, so it is excluded.

Check: $(-2)^2+5(-2)+6=0$ and $(-3)^2+5(-3)+6=0$.

Final answer:

$$
\{-3,\,-2\}
$$

**Topic:**
PID controller zeros

### Q2-203

**Question:**
A series RLC circuit with $R=2\ \Omega$, $L=1$ H and $C=0.25$ F is driven by a source voltage $v_s$, and the output is the capacitor voltage $v_C$. Writing $V_C/V_s=\dfrac{\omega_n^2}{s^2+2\zeta\omega_n s+\omega_n^2}$, report the ordered pair $(\omega_n,\zeta)$ with $\omega_n$ in rad/s. Give exact values.

**Model answer:**
For a series RLC circuit with the output taken across the capacitor, KVL gives

$$
L C \ddot v_C + R C \dot v_C + v_C = v_s
$$

Taking the Laplace transform with zero initial conditions:

$$
\frac{V_C}{V_s} = \frac{1/(LC)}{s^2 + (R/L)s + 1/(LC)}
$$

With $R=2$, $L=1$, $C=0.25$, we have $LC = 0.25$, so $1/(LC)=4$ and $R/L=2$:

$$
\frac{V_C}{V_s} = \frac{4}{s^2 + 2s + 4}
$$

Matching to $\omega_n^2/(s^2+2\zeta\omega_n s+\omega_n^2)$:

$\omega_n^2 = 4$, so $\omega_n = 2$ rad/s.

$2\zeta\omega_n = 2$, so $\zeta = 1/2$.

Check: $\zeta = \dfrac{R}{2}\sqrt{C/L} = 1\cdot\sqrt{0.25} = 0.5$. This agrees.

Final answer:

$$
(\omega_n,\zeta) = \left(2\ \text{rad/s},\ \tfrac{1}{2}\right)
$$

**Topic:**
Electrical circuit modeling

### Q2-204

**Question:**
A plant $P(s)=\dfrac{1}{s(s+1)}$ is controlled by a proportional gain $K>0$ in unity negative feedback. Choose $K$ so that the phase margin is exactly $45^\circ$. Give $K$ exactly.

**Model answer:**
The loop transfer function is $L(j\omega)=\dfrac{K}{j\omega(j\omega+1)}$.

Its phase is $\angle L(j\omega)=-90^\circ-\arctan\omega$.

A phase margin of $45^\circ$ requires $\angle L(j\omega_c)=-180^\circ+45^\circ=-135^\circ$ at the gain crossover frequency $\omega_c$.

So $\arctan\omega_c=45^\circ$, which gives $\omega_c=1$.

The gain crossover condition is $|L(j\omega_c)|=1$:

$$
\frac{K}{\omega_c\sqrt{1+\omega_c^2}}=\frac{K}{\sqrt2}=1
$$

This gives $K=\sqrt2$.

Final answer:

$$
K=\sqrt{2}
$$

**Topic:**
Gain adjustment for phase margin

### Q2-205

**Question:**
A plant $P(s)=\dfrac{1}{s(s+2)}$ is controlled by $C(s)=K(s+3)$ in unity negative feedback. Choose $K$ so that $s=-4$ is a closed-loop pole. Give $K$ exactly.

**Model answer:**
The closed-loop characteristic equation is $1+C(s)P(s)=0$:

$$
s(s+2)+K(s+3)=0 \;\Longrightarrow\; s^2+(2+K)s+3K=0.
$$

Requiring $s=-4$ to be a root:

$$
16-4(2+K)+3K = 8-K = 0 \;\Longrightarrow\; K=8.
$$

Check: with $K=8$ the polynomial is $s^2+10s+24=(s+4)(s+6)$, so the poles are $-4$ and $-6$. Both are in the left half-plane.

**Final Answer**

$$
K=8
$$

**Topic:**
PD controller design

### Q2-206

**Question:**
A system $G(s)=\dfrac{s+3}{s+1}$ with zero initial state receives a unit step. Report the ordered pair $(y(0^+),\,y(\infty))$. Give exact values.

**Model answer:**
The step response has Laplace transform

$$
Y(s)=\frac{s+3}{s(s+1)}=\frac{3}{s}-\frac{2}{s+1}.
$$

So for $t\ge 0$

$$
y(t)=3-2e^{-t}.
$$

Initial value theorem: $y(0^+)=\lim_{s\to\infty} sY(s)=\lim_{s\to\infty}\frac{s+3}{s+1}=1$.

Final value theorem (the pole at $s=-1$ is stable): $y(\infty)=\lim_{s\to 0} sY(s)=\frac{3}{1}=3$.

Both values agree with $y(t)=3-2e^{-t}$, which gives $y(0)=1$ and $y(\infty)=3$.

Final Answer

$$
(y(0^+),\,y(\infty))=(1,\,3)
$$

**Topic:**
Initial and final value theorems

### Q2-207

**Question:**
An integrating plant $P(s)=1/s$ is controlled by $C(s)=4+K_i/s$ in unity negative feedback. Choose $K_i$ so the closed loop is critically damped (a repeated real pole). Give $K_i$ exactly.

**Model answer:**
The loop transfer function is $L(s)=C(s)P(s)=\dfrac{4s+K_i}{s^2}$.

The closed-loop characteristic equation is $1+L(s)=0$, which gives
$$
s^2+4s+K_i=0.
$$

The poles are $s=-2\pm\sqrt{4-K_i}$. They are repeated and real exactly when the discriminant is zero: $16-4K_i=0$.

This gives $K_i=4$, with a double pole at $s=-2$. For $K_i<4$ the poles are distinct and real, and for $K_i>4$ they are complex, so $K_i=4$ is the critically damped case.

The closed-loop transfer function is $T(s)=\dfrac{4s+4}{(s+2)^2}$.

**Final Answer**

$$
K_i = 4
$$

**Topic:**
PI controller design

### Q2-208

**Question:**
A loop $L(s)=\dfrac{K}{(s+1)^3}$ with $K>0$ is closed in unity negative feedback. Define the gain margin as $1/|L(j\omega_{180})|$ at the frequency where the phase is $-180^\circ$. Choose $K$ so the gain margin is exactly $2$. Give $K$ exactly.

**Model answer:**
The phase of $L(j\omega)$ is $-3\arctan\omega$. Setting it equal to $-180^\circ$ gives $\arctan\omega_{180}=60^\circ$, so $\omega_{180}=\sqrt{3}$.

The magnitude there is
$$
|L(j\sqrt{3})| = \frac{K}{(1+3)^{3/2}} = \frac{K}{8}.
$$

The gain margin is $1/|L(j\omega_{180})| = 8/K$. Setting $8/K = 2$ gives $K=4$.

Final answer:

$$
K = 4
$$

**Topic:**
Gain margin design

### Q2-209

**Question:**
A system $G(s)=\dfrac{1-s}{(s+1)^2}$ with zero initial conditions receives a unit step. Its output first dips below zero before rising to $1$. Give the exact minimum value of the output.

**Model answer:**
The step response has transform $Y(s)=\dfrac{1-s}{s(s+1)^2}$.

Partial fractions give
$$
Y(s)=\frac{1}{s}-\frac{1}{s+1}-\frac{2}{(s+1)^2}.
$$

The constants are found as follows. The residue at $s=0$ is $1$. The coefficient of $(s+1)^{-2}$ is $\left.\dfrac{1-s}{s}\right|_{s=-1}=-2$. Since $Y(s)\sim -1/s^2$ for large $s$, the $1/s$ coefficients must cancel, so the coefficient of $1/(s+1)$ is $-1$.

Inverting gives
$$
y(t)=1-e^{-t}-2te^{-t}=1-(1+2t)e^{-t}.
$$

Differentiating gives
$$
y'(t)=e^{-t}(2t-1).
$$

This is zero only at $t=\tfrac12$. It is negative for $t<\tfrac12$ and positive for $t>\tfrac12$, so $t=\tfrac12$ is the minimum.

Evaluating there,
$$
y\!\left(\tfrac12\right)=1-2e^{-1/2}\approx -0.2131.
$$

The minimum occurs at $t=\tfrac12$.

**Final Answer**

$$
y_{\min}=1-\frac{2}{\sqrt{e}}\approx -0.2131
$$

**Topic:**
Inverse response

### Q2-210

**Question:**
A stable, minimum phase, rational $G(s)$ with positive DC gain has squared magnitude $|G(j\omega)|^2=\dfrac{1}{\omega^2+4}$ for all real $\omega$. Give $G(s)$ exactly.

**Model answer:**
Spectral factorization: with $s=j\omega$, $\omega^2=-s^2$, so
$$
G(s)G(-s)=\frac{1}{4-s^2}=\frac{1}{(2+s)(2-s)}.
$$
The factor with the pole in the open left half-plane is $\frac{1}{s+2}$, which is stable. It has no zeros, so it is minimum phase. Any other choice would be $\pm\frac{1}{s+2}$ times an all-pass factor, and an all-pass factor that is stable and rational must add poles and zeros that give non-minimum phase or extra dynamics. Minimality and positive DC gain fix the sign: $G(0)=\tfrac12>0$.

Check: $|G(j\omega)|^2=\dfrac{1}{|j\omega+2|^2}=\dfrac{1}{\omega^2+4}$.

**Final Answer**

$$
G(s)=\frac{1}{s+2}
$$

**Topic:**
Transfer function from magnitude response

### Q2-211

**Question:**
A PI controller is written $C(s)=K_p\left(1+\dfrac{1}{T_i s}\right)$ with gain $K_p=2$ and reset time $T_i=0.5$ s. Give the location of its zero in the $s$-plane exactly.

**Model answer:**
Combine the terms over a common denominator:

$$
C(s)=K_p\left(1+\frac{1}{T_i s}\right)=K_p\,\frac{T_i s+1}{T_i s}=\frac{K_p}{T_i}\cdot\frac{s+1/T_i}{s}
$$

The numerator vanishes when $T_i s+1=0$, so $s=-1/T_i$. The zero does not depend on $K_p$ (it only scales the gain). With $T_i=0.5$ s:

$$
s=-\frac{1}{0.5}=-2
$$

The controller also has a pole at the origin, $s=0$, from the integrator.

Final Answer

The zero is at

$$
s=-2\ \text{rad/s}
$$

that is, on the negative real axis at $s=-1/T_i=-2$. This is independent of $K_p=2$.

**Topic:**
PI controller parameters

### Q2-212

**Question:**
A plant $P(s)=\dfrac{1}{s+1}$ is controlled by $C(s)=2+\dfrac{3}{s}$ in unity negative feedback with zero reference. A unit step disturbance enters at the plant input at $t=0$. The output returns to zero. Give the exact value of $\int_0^\infty y(t)\,dt$.

**Model answer:**
With zero reference and a disturbance $d$ at the plant input, the output is

$$
Y(s)=\frac{P(s)}{1+P(s)C(s)}D(s),\qquad D(s)=\frac{1}{s}.
$$

Here $C(s)=\dfrac{2s+3}{s}$, so

$$
\frac{P}{1+PC}=\frac{\frac{1}{s+1}}{1+\frac{2s+3}{s(s+1)}}=\frac{s}{s(s+1)+2s+3}=\frac{s}{s^2+3s+3}.
$$

Therefore

$$
Y(s)=\frac{1}{s^2+3s+3}.
$$

The closed-loop poles are the roots of $s^2+3s+3$, which have real part $-3/2$. The system is stable, so $y(t)$ decays exponentially and $\int_0^\infty y\,dt$ converges. It equals $Y(0)$.

Check by direct integration: $y(t)=\frac{2}{\sqrt3}e^{-3t/2}\sin\!\big(\tfrac{\sqrt3}{2}t\big)$. Its integral is $\frac{2}{\sqrt3}\cdot\frac{\sqrt3/2}{(3/2)^2+3/4}=\frac{1}{3}$.

Final answer:

$$
\int_0^\infty y(t)\,dt=\frac{1}{3}
$$

**Topic:**
Integrated disturbance response

### Q2-213

**Question:**
A servo has closed-loop transfer function $T(s)=\dfrac{5}{s^2+2s+5}$ with time in seconds and zero initial conditions. For a unit step, give the exact time at which the output first reaches its final value.

**Model answer:**
Here ω_n² = 5 and 2ζω_n = 2, so σ = ζω_n = 1 and ω_d = sqrt(5 − 1) = 2. The system is underdamped.

Unit step response (partial fractions):

Y(s) = 5/(s(s²+2s+5)) = 1/s − (s+2)/((s+1)²+4) = 1/s − (s+1)/((s+1)²+4) − (1/2)·2/((s+1)²+4)

y(t) = 1 − e^{−t}( cos 2t + (1/2) sin 2t ), t ≥ 0.

The output equals its final value 1 when e^{−t}(cos 2t + (1/2) sin 2t) = 0. Since e^{−t} > 0, this requires cos 2t + (1/2) sin 2t = 0, i.e. tan 2t = −2.

For 0 < t, y(t) < 1 until the first zero of this factor. The factor is 1 at t = 0 and stays positive until the first root. The smallest positive solution of tan 2t = −2 has 2t in (π/2, π), so 2t = π − arctan 2.

t = (π − arctan 2)/2 ≈ (3.14159 − 1.10715)/2 ≈ 1.0172 s.

Check: y'(t) = 5 e^{−t} sin(2t)/2 is zero first at t = π/2 ≈ 1.571 (the peak), so the output is still rising at t ≈ 1.017 and crosses 1 on the way up. Consistent.

$$
t = \frac{\pi - \arctan 2}{2} \approx 1.017\ \text{s}
$$

**Topic:**
Rise time

### Q2-214

**Question:**
A plant $P(s)=\dfrac{10}{s+1}$ is driven by a unit gain controller acting on $r-2y$, because the sensor in the negative feedback path has gain $2$. For a unit step reference, give the exact steady-state value of $r-y$, the error measured against the true output.

**Model answer:**
The controller output is $u = r - 2y$ (unit gain), and the plant is $Y(s) = \dfrac{10}{s+1}U(s)$.

Closed loop: $(s+1)Y = 10(R - 2Y)$, so $(s+21)Y = 10R$, giving

$$
\frac{Y(s)}{R(s)} = \frac{10}{s+21}.
$$

The only pole is at $s=-21$, so the loop is stable and the final value theorem applies. For a unit step, $R(s)=1/s$:

$$
y_{ss} = \lim_{s\to 0} s\cdot\frac{10}{s+21}\cdot\frac1s = \frac{10}{21}.
$$

The error against the true output is

$$
e_{ss} = r - y_{ss} = 1 - \frac{10}{21} = \frac{11}{21}.
$$

Check: $E = R - Y = \dfrac{s+11}{s+21}R$, and $\lim_{s\to0} s\cdot\dfrac{s+11}{s+21}\cdot\dfrac1s = \dfrac{11}{21}$.

**Final Answer**

$$
\lim_{t\to\infty}\bigl(r-y\bigr)=\frac{11}{21}\approx 0.524
$$

**Topic:**
Steady-state error

### Q2-215

**Question:**
A continuous closed-loop pole at $s=-2$ is sampled with period $T$, so it maps to $z=e^{sT}$. Choose the sampling period so the discrete pole is $e^{-0.2}$. Give $T$ in seconds exactly.

**Model answer:**
The pole at $s=-2$ maps to $z = e^{sT} = e^{-2T}$.

Set this equal to the target discrete pole:

$$
e^{-2T} = e^{-0.2}
$$

The exponential is one-to-one on the reals, so the exponents are equal:

$$
-2T = -0.2
$$

Solving for $T$:

$$
T = \frac{0.2}{2} = 0.1
$$

Check: $e^{-2(0.1)} = e^{-0.2}$, as required.

Final Answer

$$
T = 0.1\ \text{s} = \frac{1}{10}\ \text{s}
$$

**Topic:**
Pole mapping under sampling

### Q2-216

**Question:**
A sampled loop with period $T=0.1$ s has $L(z)=\dfrac{0.5}{z-1}$ in unity negative feedback. The reference is the sampled unit ramp $r[k]=kT$ (one unit per second). Give the steady-state error exactly.

**Model answer:**
The error transfer function is

$$
E(z)=\frac{R(z)}{1+L(z)}=R(z)\,\frac{z-1}{z-0.5}.
$$

The sampled unit ramp with $T=0.1$ has $R(z)=\dfrac{Tz}{(z-1)^2}$, so

$$
E(z)=\frac{Tz}{(z-1)(z-0.5)}.
$$

The closed-loop pole is at $z=0.5$, which is inside the unit circle, so the loop is stable and the final value theorem applies:

$$
e_{ss}=\lim_{z\to1}(z-1)E(z)=\lim_{z\to1}\frac{Tz}{z-0.5}=\frac{T}{0.5}=\frac{0.1}{0.5}.
$$

Check with $K_v$: $K_v=\lim_{z\to1}\frac{(z-1)L(z)}{T}=\frac{0.5}{0.1}=5$, so $e_{ss}=1/K_v=0.2$.

Final Answer

$$
e_{ss}=\frac{1}{5}=0.2
$$

**Topic:**
Discrete steady-state error

### Q2-217

**Question:**
A discrete closed loop has characteristic polynomial $z^2+az+0.5$ with real $a$. Both roots lie strictly inside the unit circle exactly when $|a|$ is below a bound. Give that bound exactly.

**Model answer:**
Let $p(z)=z^2+az+0.5$. For a real monic quadratic $z^2+a_1z+a_0$, both roots lie strictly inside the unit circle exactly when the Jury conditions hold:

$$
p(1)=1+a+0.5>0,\qquad p(-1)=1-a+0.5>0,\qquad |a_0|=0.5<1 .
$$

The third condition holds. The first gives $a>-1.5$ and the second gives $a<1.5$.

Check at the boundary: for $a=\pm 1.5$ the roots are $\mp 0.5$ and $\mp 1$, so one root sits on the unit circle. For $|a|<1.5$ the roots are either complex with $|z|^2=0.5<1$, or real and inside the circle.

Check at the discriminant: when $a^2<2$ the roots are complex with modulus $\sqrt{0.5}$. For $\sqrt2\le |a|<1.5$ the roots are real. For $a=1.4$ the roots are $(-1.4\pm\sqrt{1.96-2})/2$, which are complex, so take $a=1.45$ instead. The discriminant is $2.1025-2=0.1025$, so the roots are $(-1.45\pm0.32)/2$, giving $-0.565$ and $-0.885$. Both lie inside the circle.

$$
|a|<\frac{3}{2}
$$

Final Answer

$$
\frac{3}{2}
$$

**Topic:**
Jury stability test

### Q2-218

**Question:**
A cart obeys $\ddot x=u$ with state $(x,\dot x)$. It is discretized with a zero-order hold and period $T=0.2$ s, giving $x[k+1]=A_dx[k]+B_du[k]$. Give the first entry of $B_d$ exactly.

**Model answer:**
With state $(x,\dot x)$: $A=\begin{bmatrix}0&1\\0&0\end{bmatrix}$, $B=\begin{bmatrix}0\\1\end{bmatrix}$.

Since $A^2=0$, $e^{A\tau}=I+A\tau=\begin{bmatrix}1&\tau\\0&1\end{bmatrix}$, so $e^{A\tau}B=\begin{bmatrix}\tau\\1\end{bmatrix}$.

Zero-order hold: 
$$
B_d=\int_0^T e^{A\tau}B\,d\tau=\begin{bmatrix}T^2/2\\ T\end{bmatrix}.
$$

With $T=0.2$: first entry $=0.04/2=0.02$.

**Final Answer**

$$
(B_d)_1=\frac{T^2}{2}=\frac{1}{50}=0.02
$$

**Topic:**
Exact discretization

### Q2-219

**Question:**
For $G(s)=\dfrac{5(s+2)}{(s+1)(s+4)}$, give the DC gain $G(0)$ exactly.

**Model answer:**
The DC gain is the transfer function evaluated at $s=0$. The pole at $s=-1$ and the pole at $s=-4$ are both in the open left half-plane, so $G(0)$ is finite and is the steady-state gain of the stable system.

$$
G(0)=\frac{5(0+2)}{(0+1)(0+4)}=\frac{10}{4}=\frac{5}{2}
$$

Final Answer

$$
G(0)=\frac{5}{2}
$$

**Topic:**
Steady-state gain

### Q2-220

**Question:**
A zero-order hold with period $T=0.02$ s is approximated as a pure half-sample delay $e^{-sT/2}$. Give the phase lag it adds at $10$ rad/s, in degrees, to 4 significant figures.

**Model answer:**
The delay $e^{-sT/2}$ evaluated at $s=j\omega$ is $e^{-j\omega T/2}$. It has unit magnitude and phase $-\omega T/2$.

With $\omega = 10$ rad/s and $T = 0.02$ s, the delay is $T/2 = 0.01$ s, so the phase is $-10 \times 0.01 = -0.1$ rad.

In degrees: $0.1 \times 180/\pi = 5.72958^\circ$.

Final answer:

$$
\phi = -\frac{\omega T}{2}\cdot\frac{180}{\pi} \approx -5.730^\circ
$$

The phase lag is about $5.730^\circ$.

**Topic:**
Sampling delay

### Q2-221

**Question:**
A realization of the root-locus plant $1/[s(s+1)(s+5)]$ has state $(x,\dot x,\ddot x)$ and dynamics $\dddot x+6\ddot x+5\dot x=u$. An observer uses the known input $u$ and only the velocity output $y=\dot x$. Can a constant output injection make every state estimation error decay exponentially? Justify by identifying an indistinguishable error trajectory.

**Model answer:**
No. Consider two plant trajectories driven by the same input whose initial positions differ by $c\ne 0$ and whose initial velocities and accelerations agree. Their state difference stays at $(c,0,0)^\top$ for all time, so they produce identical velocity measurements.

For this error trajectory, the output residual is identically zero. Any constant output injection therefore vanishes, leaving the position error fixed at $c$. The unobservable mode at $s=0$ prevents exponential convergence of the full state error.

**Topic:**
Detecting motion in a root-locus plant

### Q2-222

**Question:**
Write $G(s)=\dfrac{8}{2s+4}$ in the form $\dfrac{K}{\tau s+1}$. Report the ordered pair $(K,\tau)$ with $\tau$ in seconds. Give exact values.

**Model answer:**
Divide numerator and denominator by 4 so the constant term in the denominator becomes 1:

$$
G(s)=\frac{8}{2s+4}=\frac{8/4}{(2/4)s+1}=\frac{2}{0.5s+1}
$$

So the DC gain is $K=2$ and the time constant is $\tau=\tfrac12$ s.

Check: $G(0)=8/4=2$, and the pole is at $s=-2=-1/\tau$, so $\tau=1/2$. Both agree.

**Final answer**

$$
(K,\tau)=\left(2,\ \tfrac{1}{2}\ \text{s}\right)
$$

**Topic:**
First-order transfer functions

### Q2-223

**Question:**
A control loop contains a pure time delay $e^{-0.1s}$ (time in seconds). Give the phase lag the delay adds at $5$ rad/s, in degrees, to 4 significant figures.

**Model answer:**
The delay $e^{-0.1s}$ evaluated at $s=j\omega$ is $e^{-j0.1\omega}$. Its magnitude is 1 and its phase is $-0.1\omega$ radians.

At $\omega = 5$ rad/s the phase is $-0.1 \times 5 = -0.5$ rad.

Converting to degrees:

$$
0.5\ \text{rad} \times \frac{180^\circ}{\pi} = 28.6479^\circ
$$

The delay adds a phase lag of

$$
28.65^\circ
$$

**Topic:**
Time delay

### Q2-224

**Question:**
A plant $P(s)=\dfrac{1}{s+2}$ is controlled by $C(s)=\dfrac{4}{s}$ in unity negative feedback, and a disturbance $d$ adds at the plant input. With the reference at zero, give $Y(s)/D(s)$ as a single reduced fraction in $s$.

**Model answer:**
With the reference at zero and the disturbance $d$ entering at the plant input, the loop gives

$$
Y = P\,(d - C\,Y) \;\Rightarrow\; Y(1 + PC) = P\,D \;\Rightarrow\; \frac{Y}{D} = \frac{P}{1+PC}.
$$

Substitute $P = \dfrac{1}{s+2}$ and $C = \dfrac{4}{s}$:

$$
\frac{Y}{D} = \frac{\dfrac{1}{s+2}}{1 + \dfrac{4}{s(s+2)}} = \frac{\dfrac{1}{s+2}}{\dfrac{s(s+2)+4}{s(s+2)}} = \frac{s}{s^2+2s+4}.
$$

The numerator $s$ and the denominator $s^2+2s+4$ share no common factor, so the fraction is already reduced.

**Final Answer**

$$
\frac{Y(s)}{D(s)} = \frac{s}{s^2+2s+4}
$$

**Topic:**
Disturbance transfer function

### Q2-225

**Question:**
Call a stable rational transfer function minimum phase when all its poles and zeros lie in the open left half-plane. True or false: $G(s)=\dfrac{s-2}{(s+1)(s+3)}$ is minimum phase because both of its poles are in the open left half-plane. Answer true or false.

**Model answer:**
The definition given requires all poles AND all zeros to lie in the open left half-plane.

For $G(s)=\dfrac{s-2}{(s+1)(s+3)}$:

- Poles: $s=-1$ and $s=-3$. Both are in the open left half-plane, so $G$ is stable.
- Zero: $s=2$. This is in the right half-plane, so the zero condition fails.

Having both poles in the open left half-plane is necessary but not sufficient. The zero at $s=2$ makes $G$ non-minimum phase. The stated reason ("because both of its poles are in the open left half-plane") is therefore insufficient, and the claim is false.

**Final Answer**

False.

$$
\text{False: the zero at } s=2 \text{ lies in the right half-plane, so } G \text{ is not minimum phase.}
$$

**Topic:**
Minimum-phase systems

### Q2-226

**Question:**
A unity negative feedback loop has DC loop gain $L(0)=4$. Give the DC value of the complementary sensitivity $T=L/(1+L)$ exactly.

**Model answer:**
At DC, $s=0$, so the loop gain is $L(0)=4$. Substitute it into the definition of the complementary sensitivity:

$$
T(0)=\frac{L(0)}{1+L(0)}=\frac{4}{1+4}
$$

$$
T(0)=\frac{4}{5}
$$

Check: the sensitivity is $S(0)=\frac{1}{1+L(0)}=\frac{1}{5}$, and $S+T=1$ gives $T(0)=1-\frac{1}{5}=\frac{4}{5}$, which agrees.

Final answer:

$$
T(0)=\frac{4}{5}
$$

**Topic:**
Sensitivity functions

### Q2-227

**Question:**
A measured disturbance $d$ affects the output through $P_d(s)=\dfrac{1}{s+3}$ and the control input acts through $P(s)=\dfrac{2}{s+1}$, so $Y=Pu+P_dd$. The ideal feedforward $u=F(s)d$ with $F=-P_d/P$ cancels $d$. Give $F(0)$ exactly.

**Model answer:**
Perfect cancellation requires $Pu + P_d d = 0$ with $u = Fd$, so $PF + P_d = 0$ and

$$
F(s) = -\frac{P_d(s)}{P(s)} = -\frac{1/(s+3)}{2/(s+1)} = -\frac{s+1}{2(s+3)}.
$$

Evaluating at $s=0$:

$$
F(0) = -\frac{1}{2\cdot 3} = -\frac{1}{6}.
$$

**Final Answer**

$$
F(0) = -\frac{1}{6}
$$

**Topic:**
Feedforward from measured disturbances

### Q2-228

**Question:**
Blocks $G_1=\dfrac{1}{s+1}$ and $G_2=\dfrac{2}{s+3}$ are connected in parallel (their outputs add), and the sum drives $G_3=\dfrac{1}{s}$ in series. Give the overall transfer function as a single reduced fraction in $s$.

**Model answer:**
The parallel connection adds the outputs, so the parallel sum is

$$
G_1+G_2=\frac{1}{s+1}+\frac{2}{s+3}=\frac{(s+3)+2(s+1)}{(s+1)(s+3)}=\frac{3s+5}{(s+1)(s+3)}.
$$

The series connection with $G_3=\frac{1}{s}$ multiplies by $\frac{1}{s}$:

$$
G(s)=\frac{3s+5}{s(s+1)(s+3)}.
$$

Reduction check: the numerator $3s+5$ has its root at $s=-5/3$. That is not a root of $s$, $s+1$ or $s+3$, so there is no common factor and the fraction is fully reduced.

Expanded denominator: $s(s+1)(s+3)=s(s^2+4s+3)=s^3+4s^2+3s$.

Final Answer

$$
G(s)=\frac{3s+5}{s^3+4s^2+3s}
$$

**Topic:**
Block diagram reduction

### Q2-229

**Question:**
The scalar system $\dot x=-x+x^3$ has the equilibrium $x=0$. Find the largest $r>0$ such that every initial condition with $|x(0)|<r$ gives a solution that tends to zero. Give $r$ exactly.

**Model answer:**
Factor the vector field: $\dot x = -x + x^3 = x(x^2-1) = x(x-1)(x+1)$.

Equilibria: $x=0$, $x=1$, $x=-1$.

Sign analysis:
- For $0<x<1$: $x>0$ and $x^2-1<0$, so $\dot x<0$. The solution decreases monotonically toward $0$.
- For $-1<x<0$: $x<0$ and $x^2-1<0$, so $\dot x>0$. The solution increases monotonically toward $0$.
- For $|x|>1$: $\dot x$ has the same sign as $x$, so the solution moves away from the origin, and it blows up in finite time. Explicitly, $x(t)^2 = \dfrac{x_0^2 e^{-2t}}{1 - x_0^2(1-e^{-2t})}$, whose denominator vanishes at a finite time when $x_0^2>1$.
- For $|x_0|=1$: the solution stays at the equilibrium $\pm1$ and does not tend to zero.

Solutions starting in $(-1,1)$ cannot cross the equilibria $\pm1$. They are bounded and monotone, so they converge to an equilibrium in $[-1,1]$. Since $\dot x \neq 0$ on $(-1,0)\cup(0,1)$, the limit must be $0$.

Hence every initial condition with $|x(0)|<1$ tends to zero. For any $r>1$, the initial condition $x(0)=1$ (with $|x(0)|<r$) does not tend to zero. So the largest such $r$ is $1$.

Final answer:

$$
r = 1
$$

**Topic:**
Region of attraction

### Q2-230

**Question:**
A forward path $G(s)=\dfrac{10}{s(s+2)}$ is closed by negative feedback through a sensor $H(s)=\dfrac{1}{s+5}$. Give the closed-loop characteristic polynomial as a monic polynomial in $s$.

**Model answer:**
With negative feedback through the sensor, the loop transfer function is $L(s)=G(s)H(s)=\dfrac{10}{s(s+2)(s+5)}$.

The closed-loop characteristic equation is $1+G(s)H(s)=0$. Clearing denominators gives $s(s+2)(s+5)+10=0$.

Expand the product: $s(s+2)(s+5)=s(s^2+7s+10)=s^3+7s^2+10s$.

Adding 10 gives the characteristic polynomial. It is already monic.

The closed-loop characteristic polynomial is

$$
s^3+7s^2+10s+10
$$

**Topic:**
Feedback with sensor dynamics

### Q2-231

**Question:**
A system with zero initial conditions has transfer function $G(s)=\dfrac{1}{(s+1)^2}$. Every bounded input with $|u(t)|\leq 1$ for all $t$ produces an output with $|y(t)|\leq M$ for all $t$. Give the smallest such constant $M$ exactly.

**Model answer:**
The impulse response is $h(t)=t e^{-t}$ for $t\ge 0$, which is nonnegative.

With zero initial conditions, $y(t)=\int_0^t h(\tau)u(t-\tau)\,d\tau$. So $|y(t)|\le \int_0^t h(\tau)\,d\tau \le \int_0^\infty h(\tau)\,d\tau=\|h\|_1$.

Because $h\ge 0$, the integral equals $G(0)$:

$$
\|h\|_1=\int_0^\infty t e^{-t}\,dt = 1 = G(0).
$$

The bound is sharp. Take $u(t)=1$ for $t\ge 0$. Then $y(t)=1-(1+t)e^{-t}$, which tends to 1 as $t\to\infty$. No finite $M<1$ works, since $y(t)$ gets arbitrarily close to 1. The supremum is not attained, because $y(t)<1$ for every $t$. The smallest valid constant is still $M=1$.

Final answer:

$$
M=1
$$

**Topic:**
BIBO stability gain

### Q2-232

**Question:**
A stable system has $\dot x=Ax+Bu$, $y=Cx$ with $A$ having rows $(-1,0)$ and $(1,-2)$, $B=(1,0)^T$ and $C=(0,1)$. Give its DC gain exactly.

**Model answer:**
The DC gain is $G(0) = -CA^{-1}B$, which exists because $A$ is stable (eigenvalues $-1$ and $-2$).

Steady state for a constant input $u$ means $\dot x = 0$:

- Row 1: $-x_1 + u = 0$, so $x_1 = u$.
- Row 2: $x_1 - 2x_2 = 0$, so $x_2 = u/2$.

The output is $y = x_2 = u/2$.

Check with the formula. $\det A = 2$ and
$$
A^{-1} = \begin{pmatrix} -1 & 0 \\ -\tfrac12 & -\tfrac12 \end{pmatrix}.
$$
Then $A^{-1}B = (-1, -\tfrac12)^T$, so $CA^{-1}B = -\tfrac12$ and $-CA^{-1}B = \tfrac12$.

Check with the transfer function: $G(s) = \dfrac{1}{(s+1)(s+2)}$, so $G(0) = \tfrac12$.

**Final Answer**

$$
G(0) = -CA^{-1}B = \frac{1}{2}
$$

**Topic:**
State-space steady-state gain

### Q2-233

**Question:**
A loop $L(s)=K/s$ with $K>0$ must satisfy the sensitivity specification $|S(j1)|\leq 0.1$ at $1$ rad/s, where $S=1/(1+L)$. Give the smallest admissible $K$ exactly.

**Model answer:**
With $L(s)=K/s$, the sensitivity is
$$
S(s)=\frac{1}{1+K/s}=\frac{s}{s+K}.
$$

At $s=j1$:
$$
|S(j1)|=\frac{|j|}{|K+j|}=\frac{1}{\sqrt{K^2+1}}.
$$

The specification $|S(j1)|\le 0.1$ becomes
$$
\frac{1}{\sqrt{K^2+1}}\le \frac{1}{10}
\iff K^2+1\ge 100
\iff K^2\ge 99.
$$

Since $K>0$, this gives $K\ge\sqrt{99}$. The bound is attained at equality, so the smallest admissible gain exists.

Final answer:
$$
K_{\min}=\sqrt{99}=3\sqrt{11}\approx 9.95
$$

**Topic:**
Sensitivity specification

### Q2-234

**Question:**
A scalar sampled system obeys $x[k+1]=\frac{1}{2}x[k]$. Its quadratic Lyapunov function $V=Px^2$ satisfies the discrete Lyapunov equation $aPa-P=-1$ with $a=\frac{1}{2}$. Give the exact value of $P$.

**Model answer:**
With $a=\frac{1}{2}$, the discrete Lyapunov equation $aPa-P=-1$ becomes

$$
a^2P-P=-1 \;\Rightarrow\; \left(\tfrac{1}{4}-1\right)P=-1 \;\Rightarrow\; -\tfrac{3}{4}P=-1 .
$$

Solving for $P$:

$$
P=\frac{4}{3}
$$

Check: $V[k+1]-V[k]=P\left(\tfrac14-1\right)x^2=-x^2$, as required, and $P>0$.

**Topic:**
Discrete Lyapunov equation

### Q2-235

**Question:**
Block $G_1=\dfrac{1}{s+1}$ has its own negative feedback loop with gain $H_1=2$, and block $G_2=\dfrac{1}{s}$ has its own negative feedback loop with gain $H_2=3$. The two closed inner loops are connected in cascade with no outer loop. Give the overall transfer function as a single reduced fraction in $s$.

**Model answer:**
Each inner loop has negative feedback, so its closed-loop transfer function is $G/(1+GH)$.

Loop 1:

$$
T_1=\frac{\frac{1}{s+1}}{1+\frac{2}{s+1}}=\frac{1}{s+1+2}=\frac{1}{s+3}
$$

Loop 2:

$$
T_2=\frac{\frac{1}{s}}{1+\frac{3}{s}}=\frac{1}{s+3}
$$

The loops are in cascade with no outer loop, so the overall transfer function is the product:

$$
T=T_1T_2=\frac{1}{(s+3)^2}
$$

Final answer:

$$
T(s)=\frac{1}{s^2+6s+9}
$$

**Topic:**
Block diagram reduction

### Q2-236

**Question:**
A closed loop has characteristic polynomial $s^3+a s^2+4s+2$ with real parameter $a>0$. Find the infimum of the values of $a$ for which the closed loop is asymptotically stable. Give the exact value.

**Model answer:**
For the cubic $s^3+a_2 s^2+a_1 s+a_0$ with $a_2=a$, $a_1=4$, $a_0=2$, the Routh-Hurwitz conditions for asymptotic stability are $a_2>0$, $a_0>0$ and $a_2 a_1 > a_0$.

The first two hold for $a>0$. The third gives $4a>2$, so $a>\tfrac12$.

Routh array check:

- Row $s^3$: $1,\ 4$
- Row $s^2$: $a,\ 2$
- Row $s^1$: $(4a-2)/a$
- Row $s^0$: $2$

The first column is positive exactly when $a>\tfrac12$.

At $a=\tfrac12$ the polynomial is $s^3+\tfrac12 s^2+4s+2=(s+\tfrac12)(s^2+4)$. It has roots $\pm 2j$ on the imaginary axis, so it is not asymptotically stable. The stable set is therefore $a>\tfrac12$, and its infimum is not attained.

Final Answer

$$
\inf a = \frac{1}{2}
$$

**Topic:**
Routh-Hurwitz coefficient condition

### Q2-237

**Question:**
A pure integrator has transfer function $G(s)=1/s$ and impulse response $h(t)=1$ for $t\geq 0$. True or false: the integrator is BIBO stable because its impulse response is bounded. Answer true or false.

**Model answer:**
BIBO stability requires the impulse response to be absolutely integrable:

$$
\int_0^\infty |h(t)|\,dt < \infty .
$$

Boundedness of $h(t)$ alone is not sufficient. For the integrator, $h(t)=1$ for $t\ge 0$, so

$$
\int_0^\infty |h(t)|\,dt = \int_0^\infty 1\,dt = \infty .
$$

The integral diverges, so the integrator is not BIBO stable. A concrete counterexample is the bounded input $u(t)=1$ (a unit step). It produces the output

$$
y(t)=\int_0^t u(\tau)\,d\tau = t ,
$$

which grows without bound. Equivalently, the pole at $s=0$ lies on the imaginary axis, not in the open left half-plane.

The statement is false.

**Final Answer**

$$
\text{False}
$$

**Topic:**
BIBO stability

### Q2-238

**Question:**
For $\dot x=Ax$ with $A$ having rows $(0,1)$ and $(-2,-3)$, let $P$ be the symmetric solution of the Lyapunov equation $A^TP+PA=-I$. Give the exact value of the entry $P_{11}$ (first row, first column).

**Model answer:**
Let $P=\begin{pmatrix}a&b\\b&c\end{pmatrix}$ and $A=\begin{pmatrix}0&1\\-2&-3\end{pmatrix}$.

Compute $PA=\begin{pmatrix}-2b & a-3b\\ -2c & b-3c\end{pmatrix}$, and $A^TP=(PA)^T$.

So $A^TP+PA$ has entries:
- (1,1): $-4b=-1$, so $b=\tfrac14$.
- (1,2): $a-3b-2c=0$.
- (2,2): $2b-6c=-1$, so $c=\tfrac14$.

Then $a=3b+2c=\tfrac34+\tfrac12=\tfrac54$.

Check: $A$ has eigenvalues $-1,-2$ (stable), so the solution is unique. Also $P\succ0$, since $\det P=\tfrac{5}{16}-\tfrac1{16}=\tfrac14>0$.

Final Answer

$$
P_{11}=\frac{5}{4}
$$

**Topic:**
Lyapunov equation

### Q2-239

**Question:**
A DC motor has armature resistance $2\ \Omega$, armature inductance $0.5$ H and torque constant $0.1$ N m/A, and is driven by a constant $12$ V supply. Its armature equation is $L\,di/dt=V-Ri-K\omega$ and its torque is $\tau=Ki$. With the shaft held at stall ($\omega=0$), give the steady torque in N m exactly.

**Model answer:**
At stall, $\omega = 0$, so the armature equation becomes

$$
L\frac{di}{dt} = V - Ri.
$$

This is a first-order linear equation with time constant $L/R = 0.5/2 = 0.25$ s. It is stable, so the current settles to a steady value. In steady state $di/dt = 0$, which gives

$$
i_{ss} = \frac{V}{R} = \frac{12}{2} = 6\ \text{A}.
$$

The steady torque is then

$$
\tau = K i_{ss} = 0.1 \times 6 = \frac{3}{5}\ \text{N m}.
$$

Final answer:

$$
\tau = \frac{3}{5}\ \text{N m} = 0.6\ \text{N m}
$$

**Topic:**
DC motor modeling

### Q2-240

**Question:**
A first-order system starting at rest receives a step input. Its output settles at $8$ and passes through $4$ at $t=2$ s. Assuming the first-order form $y(t)=y_\infty(1-e^{-t/\tau})$, give the exact time constant $\tau$ in seconds.

**Model answer:**
Given $y_\infty = 8$ and $y(2)=4$:

$$
4 = 8\left(1-e^{-2/\tau}\right) \;\Rightarrow\; e^{-2/\tau} = \tfrac{1}{2} \;\Rightarrow\; \frac{2}{\tau} = \ln 2 .
$$

Therefore

$$
\tau = \frac{2}{\ln 2}\ \text{s} \approx 2.885\ \text{s}
$$

**Topic:**
System identification from a step

### Q2-241

**Question:**
A stable minimum phase first-order system with positive DC gain has an asymptotic Bode magnitude plot that is flat at $20$ dB below $2$ rad/s and falls at $-20$ dB/decade above $2$ rad/s. Give its transfer function $G(s)$ exactly.

**Model answer:**
A stable, minimum phase, first-order system with positive DC gain has the form

$$
G(s) = \frac{K}{\tau s + 1}, \qquad K > 0,\ \tau > 0.
$$

The low-frequency asymptote is flat at $20\log_{10}K$ dB. Setting this equal to $20$ dB gives $K = 10$.

The magnitude starts falling at $-20$ dB/decade at the corner frequency $1/\tau$. The corner is at $2$ rad/s, so $\tau = 1/2$.

Therefore

$$
G(s) = \frac{10}{\frac{s}{2} + 1} = \frac{20}{s + 2}.
$$

Check: $G(0) = 10$, which is $20$ dB. The pole is at $s=-2$, so the system is stable. There are no zeros, so it is minimum phase. Above $2$ rad/s, $|G| \approx 20/\omega$, which falls at $-20$ dB/decade.

**Final Answer**

$$
G(s) = \frac{20}{s+2}
$$

**Topic:**
Transfer function from Bode plot

### Q2-242

**Question:**
An integrating plant $\dot y=w$ is driven through an actuator with a dead zone: $w=0$ when $|v|\leq 0.5$, $w=v-0.5$ when $v>0.5$, and $w=v+0.5$ when $v<-0.5$. The controller is $v=2(r-y)$ with a constant reference. The output can come to rest anywhere the actuator output is zero. Give the largest possible magnitude of the steady-state error $r-y$ exactly.

**Model answer:**
At rest, $\dot y = w = 0$, which requires $|v| \leq 0.5$ (the dead zone).

With $v = 2(r-y) = 2e$, the condition is $|2e| \leq 0.5$, so $|e| \leq 0.25$.

Every error in this range is an equilibrium, because $w=0$ there and $y$ stays put. Outside the range, $w \neq 0$ and $y$ keeps moving toward $r$ (for $e>0.25$, $w = 2e - 0.5 > 0$ and $\dot y > 0$ reduces $e$). The error therefore converges to the edge of the dead zone at worst, and the largest possible steady-state error magnitude is the boundary value.

**Final Answer**

$$
\max |r-y|_{ss} = \frac{1}{4}
$$

**Topic:**
Dead-zone nonlinearity

### Q2-243

**Question:**
An unforced nonlinear system obeys $\dot x=x-x^3$. How many equilibria does it have on the real line? Give one integer.

**Model answer:**
Equilibria satisfy $f(x)=x-x^3=0$.

Factor:

$$
x - x^3 = x(1-x^2) = x(1-x)(1+x) = 0
$$

The real roots are $x=-1$, $x=0$ and $x=1$. Each is a simple root, and there are no other real roots.

**Final answer**

$$
3
$$

**Topic:**
Nonlinear equilibria

### Q2-244

**Question:**
A static actuator has output $y=u^3$. At the operating point $u_0=2$ its local gain is $dy/du$. A scheduled controller gain $K_c$ in series must make the local loop gain $K_c\,dy/du$ equal to $6$. Give $K_c$ exactly.

**Model answer:**
The local gain of the actuator is

$$
\frac{dy}{du} = 3u^2
$$

At $u_0 = 2$ this gives $3(2)^2 = 12$.

The loop gain condition is $K_c \cdot 12 = 6$, so $K_c = 6/12 = 1/2$.

Final answer:

$$
K_c = \frac{1}{2}
$$

**Topic:**
Gain scheduling

### Q2-245

**Question:**
A digital controller computes $y[k]=0.6\,y[k-1]+0.2\,u[k]+0.4\,u[k-1]$ with zero initial conditions. Give its transfer function $Y(z)/U(z)$ as a single ratio of polynomials in $z$.

**Model answer:**
Take the z-transform of the difference equation with zero initial conditions, using the delay property that x[k-1] maps to z^{-1}X(z).

$$
Y(z) = 0.6\,z^{-1}Y(z) + 0.2\,U(z) + 0.4\,z^{-1}U(z)
$$

Collect the Y terms on the left.

$$
\left(1 - 0.6\,z^{-1}\right)Y(z) = \left(0.2 + 0.4\,z^{-1}\right)U(z)
$$

Divide, then multiply the numerator and denominator by z to clear the negative powers.

$$
\frac{Y(z)}{U(z)} = \frac{0.2 + 0.4\,z^{-1}}{1 - 0.6\,z^{-1}} = \frac{0.2z + 0.4}{z - 0.6}
$$

Check: the pole is at z = 0.6 and the zero is at z = -2. The DC gain is H(1) = 0.6/0.4 = 1.5. Setting y and u constant in the difference equation gives y = 0.6y + 0.6u, so y = 1.5u. The two agree.

**Final Answer**

$$
\frac{Y(z)}{U(z)} = \frac{0.2z + 0.4}{z - 0.6}
$$

**Topic:**
Difference equations

### Q2-246

**Question:**
A discrete system $H(z)=\dfrac{0.5}{z-0.5}$ with zero initial conditions is driven by a unit step applied at $k=0$. Give the output $y[3]$ exactly.

**Model answer:**
Since $H(z)=\dfrac{0.5}{z-0.5}$, the difference equation is
$$
y[k+1]=0.5\,y[k]+0.5\,u[k],\qquad y[0]=0 .
$$

Recursion with $u[k]=1$ for $k\ge 0$:

- $y[1]=0.5\cdot 0+0.5=0.5$
- $y[2]=0.5\cdot 0.5+0.5=0.75$
- $y[3]=0.5\cdot 0.75+0.5=0.875$

Check with the z-transform. For a unit step, $U(z)=\dfrac{z}{z-1}$, so
$$
\frac{Y(z)}{z}=\frac{0.5}{(z-0.5)(z-1)}=\frac{1}{z-1}-\frac{1}{z-0.5}.
$$
This gives $y[k]=1-0.5^k$, and $y[3]=1-\tfrac18=\tfrac78$, which matches the recursion.

**Final Answer**

$$
y[3]=\frac{7}{8}
$$

**Topic:**
Discrete step response

### Q2-247

**Question:**
A system matrix $A$ has rows $(1,2)$ and $(3,4)$. After a change of coordinates $z=T^{-1}x$ with an invertible $T$, the new system matrix is $T^{-1}AT$. Give $\det(T^{-1}AT)$ exactly.

**Model answer:**
Determinant is multiplicative, so

$$
\det(T^{-1}AT)=\det(T^{-1})\det(A)\det(T)=\frac{1}{\det T}\det(A)\det T=\det A .
$$

For $A=\begin{pmatrix}1&2\\3&4\end{pmatrix}$, $\det A = 1\cdot 4 - 2\cdot 3 = -2$.

Final Answer

$$
\det(T^{-1}AT) = -2
$$

**Topic:**
Similarity transformations

### Q2-248

**Question:**
For $G(s)=\dfrac{100}{(s+1)(s+10)}$, give the low-frequency (DC) gain in dB, exactly.

**Model answer:**
The DC gain is G(0) = 100/((0+1)(0+10)) = 100/10 = 10.

In dB: 20 log10(10) = 20 dB.

Both poles (s = -1 and s = -10) are in the open left half-plane, so the system is stable and G(0) is the true steady-state gain. There are no integrators, so the low-frequency asymptote is flat.

**Final Answer**

$$
20\log_{10}|G(0)| = 20\log_{10}(10) = 20\ \text{dB}
$$

**Topic:**
Bode magnitude at DC

### Q2-249

**Question:**
For $G(s)=\dfrac{10(s+1)}{s^2(s+10)}$, give the slope of the asymptotic Bode magnitude plot at very high frequency, in dB/decade, as an exact integer.

**Model answer:**
At very high frequency, $G(s)=\dfrac{10(s+1)}{s^2(s+10)}$ behaves like $\dfrac{10\,s}{s^3}=\dfrac{10}{s^2}$.

The relative degree is the denominator degree minus the numerator degree, which is $3-1=2$. Each pole in excess of the zeros contributes $-20$ dB/decade, so the high-frequency slope is $-40$ dB/decade.

Check with the asymptotes. Below $\omega=1$ the double integrator gives $-40$ dB/decade. The zero at $1$ adds $+20$, so the slope is $-20$ between $\omega=1$ and $\omega=10$. The pole at $10$ adds $-20$, so the slope is $-40$ for $\omega>10$.

$$
-40
$$

**Topic:**
Bode magnitude asymptotes

### Q2-250

**Question:**
A compensator is $C(s)=\dfrac{10(s+1)}{s+10}$. Give its high-frequency gain, the limit of $|C(j\omega)|$ as $\omega\to\infty$, as an exact number.

**Model answer:**
For $C(s)=\dfrac{10(s+1)}{s+10}$, the numerator and denominator have the same degree. As $s=j\omega$ with $\omega\to\infty$, the dominant terms are $10s$ over $s$, so

$$
\lim_{\omega\to\infty} C(j\omega) = 10.
$$

Check with the magnitude:

$$
|C(j\omega)| = \frac{10\sqrt{\omega^2+1}}{\sqrt{\omega^2+100}} \to 10 \quad (\omega\to\infty).
$$

(The DC gain is $C(0)=1$, so the compensator is a lead compensator whose gain rises from 1 to 10.)

**Final Answer**

$$
\lim_{\omega\to\infty}|C(j\omega)| = 10
$$

**Topic:**
Compensator frequency response

### Q2-251

**Question:**
The type-1 loop $L(s)=\dfrac{20}{s(s+5)}$ has a low-frequency asymptote on its Bode magnitude plot that is a straight line of slope $-20$ dB/decade. At what frequency, in rad/s, does this low-frequency asymptote cross $0$ dB? Give the exact value.

**Model answer:**
For $\omega \ll 5$, the factor $(s+5)$ is approximately $5$, so

$$
L(j\omega) \approx \frac{20}{5\, j\omega} = \frac{4}{j\omega}.
$$

The low-frequency asymptote therefore has magnitude

$$
|L|_{\text{asym}} = \frac{4}{\omega},
$$

which is a line of slope $-20$ dB/decade. It crosses $0$ dB when $4/\omega = 1$.

**Final Answer**

$$
\omega = 4\ \text{rad/s}
$$

**Topic:**
Bode low-frequency asymptote

### Q2-252

**Question:**
A unity negative feedback loop has $L(s)=\dfrac{100}{(s+1)(s+2)(s+3)}$, which has no open-loop right half-plane poles. Give the net number of clockwise encirclements of the point $-1$ by the Nyquist plot of $L$ over the full Nyquist contour.

**Model answer:**
**Setup.** The closed-loop characteristic polynomial is

$$
(s+1)(s+2)(s+3)+100 = s^3+6s^2+11s+106 .
$$

**Routh test.** For a cubic $s^3+a_2s^2+a_1s+a_0$, stability needs $a_2a_1>a_0$. Here $6\cdot 11=66<106$, so the closed loop is unstable. The first column of the Routh array is $1,\ 6,\ (66-106)/6<0,\ 106$. It has two sign changes, so there are $Z=2$ closed-loop poles in the right half-plane.

**Nyquist plot check.** The phase of $L(j\omega)$ reaches $-180^\circ$ when $\omega^2=11$. There $|L| = 100/\sqrt{(1+11)(4+11)(9+11)} = 100/60 \approx 1.667$, so the plot crosses the negative real axis at $-1.667$, to the left of $-1$. Also $L(0)=100/6\approx 16.7$. The plot therefore encircles $-1$.

**Nyquist criterion.** $N = Z - P$, with $N$ counted clockwise, $Z=2$ and $P=0$. This gives $N = 2$.

The Nyquist plot makes two net clockwise encirclements of $-1$, which matches the two unstable closed-loop poles.

**Final Answer**

$$
N = 2
$$

**Topic:**
Nyquist criterion

### Q2-253

**Question:**
A standard second-order closed loop $T(s)=\dfrac{\omega_n^2}{s^2+2\zeta\omega_n s+\omega_n^2}$ has damping ratio $\zeta=0.3$. Give its resonant peak, the maximum of $|T(j\omega)|$ over $\omega$, as a plain ratio to 4 significant figures.

**Model answer:**
1.747

**Topic:**
Resonant peak

### Q2-254

**Question:**
For the positive gain root locus of $1+K\,\dfrac{s^2+4s+8}{s(s+4)}=0$, define the arrival angle at the zero $z_0=-2+2j$ as the angle of $s-z_0$, measured counterclockwise from the positive real axis in degrees in $(-180,180]$, for locus points $s$ approaching $z_0$ as $K\to\infty$. Give the exact arrival angle.

**Model answer:**
The exact arrival angle is $\boxed{-90^\circ}$.

Since $s^2+4s+8=(s-z_0)(s-\overline{z_0})$, the characteristic equation gives

$$
K(s-z_0)=-\frac{s(s+4)}{s-\overline{z_0}}
\;\longrightarrow\;
\frac{8}{4j}=-2j.
$$

Because $K>0$, $s-z_0$ has the same angle as $K(s-z_0)$, which tends to the negative imaginary direction.

**Topic:**
Root locus arrival angle

### Q2-255

**Question:**
For the positive gain root locus of $1+\dfrac{K}{s(s+4)}=0$, the two branches meet on the real axis and break away. Give the exact value of $K$ at the breakaway point.

**Model answer:**
The breakaway gain is $\boxed{K=4}$.

The characteristic equation is $s^2+4s+K=0$, or $(s+2)^2=4-K$. The two roots coincide at $s=-2$ when $K=4$.

**Topic:**
Root locus breakaway gain

### Q2-256

**Question:**
A negative gain root locus ($K<0$) has three open-loop poles and no finite zeros. Give the smallest positive angle, in degrees measured from the positive real axis, of its asymptotes.

**Model answer:**
$\boxed{120^\circ}$

For a negative-gain root locus with three poles and no finite zeros, the asymptote angles are $0^\circ$, $120^\circ$, and $240^\circ$. The smallest strictly positive angle is $120^\circ$.

**Topic:**
Complementary root locus asymptotes

### Q2-257

**Question:**
For the positive gain root locus of $1+\dfrac{K}{s(s^2+2s+2)}=0$, define the departure angle at the pole $p_0=-1+j$ as the angle of $s-p_0$, measured counterclockwise from the positive real axis in degrees in $(-180,180]$, for locus points $s$ leaving $p_0$ as $K$ increases from zero. Give the exact departure angle.

**Model answer:**
The exact departure angle is $\boxed{-45^\circ}$.

Factoring the characteristic equation gives $s(s-p_0)(s-\overline{p_0})=-K$. Along the branch approaching $p_0=-1+j$,

$$
\lim_{K\to0^+}\frac{s-p_0}{K}
=-\frac{1}{p_0(p_0-\overline{p_0})}
=\frac{1-j}{4}.
$$

Since $K>0$, the departure direction is the argument of $1-j$, which is $-45^\circ$.

**Topic:**
Root locus departure angle

### Q2-258

**Question:**
Consider $s(s+3)+K(s+1)=0$ with $K<0$. Prove that the two closed-loop poles are real and of opposite signs for every such $K$, without solving for the poles explicitly. Explain what this implies for asymptotic stability.

**Model answer:**
Let $p(s)=s(s+3)+K(s+1)=s^2+(3+K)s+K$. Since $K<0$, we have $p(0)=K<0$. The leading coefficient is positive, so $p(s)\to+\infty$ as $s\to\pm\infty$.

By continuity, $p$ has a root in $(-\infty,0)$ and another in $(0,\infty)$. A quadratic has at most two roots, so these are the two closed-loop poles.

The positive pole produces an exponentially growing mode. Thus the closed-loop system is unstable for every $K<0$.

**Topic:**
Negative-gain branch ordering

### Q2-259

**Question:**
A unity negative feedback loop has $L(s)=\dfrac{K(s-1)}{(s+2)(s+3)}$ with positive gain $K$. Choose $K$ so that a closed-loop pole lies exactly at $s=0$. Give the exact $K$.

**Model answer:**
The exact gain is $\boxed{K=6}$. A closed-loop pole at $s=0$ requires $1+L(0)=0$. Since $L(0)=-K/6$, this gives $1-K/6=0$.

**Topic:**
Root locus with a right-half-plane zero

### Q2-260

**Question:**
A unity negative feedback loop has $L(s)=\dfrac{K}{s(s+2)(s+5)}$. With $K=10$, give the exact sum of the three closed-loop poles.

**Model answer:**
The exact sum is $\boxed{-7}$.

The closed-loop characteristic equation is $s(s+2)(s+5)+10=0$, which expands to $s^3+7s^2+10s+10=0$. By Vieta’s formula, the sum of its three roots is $-7$.

**Topic:**
Root locus pole sum

### Q2-261

**Question:**
Let $D(s),N(s)$ be real polynomials with $\deg D=5$, $\deg N=1$. The unique zero $z$ of $N$ satisfies $D(z)\ne0$. A root $s(K)$ of $D(s)+KN(s)=0$ tends to $z$ as $K\to+\infty$. Derive $\lim_{K\to\infty} K[s(K)-z]$ in terms of the polynomial data. Give the signed expression.

**Model answer:**
Since $N$ is linear and $N(z)=0$, we have $N(s)=N'(z)(s-z)$, with $N'(z)\ne 0$. The root equation therefore gives

$$
K[s(K)-z]=-\frac{D(s(K))}{N'(z)}.
$$

As $s(K)\to z$, continuity of $D$ yields

$$
\boxed{\lim_{K\to+\infty}K[s(K)-z]=-\frac{D(z)}{N'(z)}}.
$$

**Topic:**
Root-locus finite-zero convergence

### Q2-262

**Question:**
A unity negative feedback loop has $L(s)=\dfrac{K(s+1)}{s(s+2)}$. True or false: the closed loop is asymptotically stable for every positive gain $K>0$. Answer true or false.

**Model answer:**
True.

**Topic:**
Effect of a zero on the root locus

### Q2-263

**Question:**
An undamped closed loop has characteristic polynomial $s^4+5s^2+4$. True or false: the closed loop is asymptotically stable. Answer true or false.

**Model answer:**
False.

**Topic:**
Stability classification

### Q2-264

**Question:**
A closed-loop state matrix $A$ has rows $(-1,10)$ and $(0,-2)$. True or false: every eigenvalue of $A$ lies in the open left half-plane, so $\dot x=Ax$ is asymptotically stable. Answer true or false.

**Model answer:**
True.

**Topic:**
Eigenvalue stability test

### Q2-265

**Question:**
A loop $P(s)=\dfrac{4}{s(s+2)}$ is augmented with the lag compensator $C(s)=\dfrac{s+0.1}{s+0.01}$, so $L=CP$. Give the velocity error constant $K_v=\lim_{s\to 0} sL(s)$ exactly.

**Model answer:**
$$
K_v=\lim_{s\to 0}\frac{4(s+0.1)}{(s+0.01)(s+2)}
=\frac{4(0.1)}{(0.01)(2)}
=\boxed{20}.
$$

**Topic:**
Lag compensation

### Q2-266

**Question:**
A stable unity negative feedback loop has $L(s)=\dfrac{10(s+1)}{s^2(s+5)}$. The reference is the parabolic input $r(t)=t^2/2$. Give the exact steady-state value of the error $e=r-y$.

**Model answer:**
The steady-state error is $\boxed{\tfrac12}$.

For unity negative feedback, $E(s)=R(s)/(1+L(s))$. Since $R(s)=1/s^3$, the final value theorem gives

$$
e_{\mathrm{ss}}
=\lim_{s\to0}sE(s)
=\lim_{s\to0}\frac{s+5}{s^2(s+5)+10(s+1)}
=\frac{5}{10}
=\frac12.
$$

**Topic:**
Steady-state error

### Q2-267

**Question:**
An integrator controller $K/s$ with $K>0$ must have magnitude $0$ dB at $10$ rad/s. Give the exact gain $K$.

**Model answer:**
$K=10$. A magnitude of $0$ dB is unity, so at $\omega=10$ rad/s, $\left|K/(j10)\right|=K/10=1$.

**Topic:**
Gain crossover design

### Q2-268

**Question:**
A signal-flow graph has nodes n1 to n6. The input R is applied at node n1 (n1 = R) and the output is Y = n6. Its directed branches, written from -> to: gain, are n1 -> n2: 1; n2 -> n3: $1/(s+1)$; n3 -> n4: $2/s$; n4 -> n5: $1/(s+2)$; n5 -> n6: 4; n6 -> n2: $-1$; n5 -> n3: $-2$; n2 -> n4: 1. Every node other than n1 takes the sum of the signals on its incoming branches. Give $Y(s)/R(s)$ as a single reduced fraction in $s$.

**Model answer:**
$$
\boxed{\frac{Y(s)}{R(s)}=\frac{4(s^2+s+2)}{s^3+7s^2+10s+12}}
$$

The incoming branches give $n_2=R-Y$, $n_3=\frac{n_2}{s+1}-2n_5$, and $s(s+2)n_5=2n_3+sn_2$. Eliminating $n_3$ yields

$$
(s+1)(s^2+2s+4)n_5=(s^2+s+2)n_2.
$$

Substituting $n_5=Y/4$ and $n_2=R-Y$, then collecting the $Y$ terms, gives the fraction above.

**Topic:**
Signal-flow graph reduction

### Q2-269

**Question:**
A plant is known to have the form $G(s)=\dfrac{K}{s(s+a)}$ with positive constants $K$ and $a$. Two points read exactly off its Bode magnitude plot are $|G(j1)|=2\sqrt{5}$ and $|G(j2)|=5\sqrt{2}/4$, with frequencies in rad/s. Report the ordered pair $(K,a)$. Give exact values.

**Model answer:**
$\boxed{(K,a)=(10,2)}$.

Since $|G(j\omega)|=\dfrac{K}{\omega\sqrt{\omega^2+a^2}}$, squaring the two given magnitudes gives

$$
K^2=20(1+a^2)=\frac{25}{2}(4+a^2).
$$

Solving yields $a^2=4$ and $K^2=100$. Both constants are positive, so $K=10$ and $a=2$.

**Topic:**
System identification from frequency response

### Q2-270

**Question:**
Two parallel feedback paths have transfer functions $G_1=s/(s+a)$ and $G_2=a/(s+a)$, $a>0$. Each individual straight-line Bode magnitude has a corner at $a$. Explain, by adding complex transfer functions, whether the parallel sum must retain a corner there and why adding the two magnitudes in dB would give a different operation.

**Model answer:**
The parallel sum has **no corner** at $\omega=a$. Parallel paths add as complex transfer functions, so

$$
G_1(j\omega)+G_2(j\omega)
=\frac{j\omega}{j\omega+a}+\frac{a}{j\omega+a}
=\frac{j\omega+a}{j\omega+a}=1.
$$

The numerator cancels the shared denominator, leaving a magnitude of $1$, or $0$ dB, at every frequency.

Adding the two dB magnitudes instead gives

$$
20\log_{10}|G_1|+20\log_{10}|G_2|
=20\log_{10}|G_1G_2|.
$$

That is the magnitude in dB of a **cascade**. In the parallel sum, the relative phase matters. At $\omega=a$, the two contributions are $(1+j)/2$ and $(1-j)/2$. Each is about $-3$ dB, but their imaginary parts cancel and their real parts add to $1$, giving $0$ dB.

**Topic:**
Asymptotic Bode corners in a parallel sum

### Q2-271

**Question:**
For $L(s)=2(s+3)/[s(s-1)]$, indent the Nyquist contour around the origin by $s=\epsilon e^{j\theta}$, with $\theta$ increasing from $-\pi/2$ to $+\pi/2$. Derive the finite limiting curve $\lim_{\epsilon\downarrow0}\epsilon L(\epsilon e^{j\theta})$ as a function of $\theta$. State whether its continuously unwrapped argument increases or decreases.

**Model answer:**
Substituting $s=\epsilon e^{j\theta}$ gives

$$
\epsilon L(\epsilon e^{j\theta})
=2e^{-j\theta}\frac{\epsilon e^{j\theta}+3}{\epsilon e^{j\theta}-1}
\;\longrightarrow\;-6e^{-j\theta}.
$$

The limiting curve is the left semicircle of radius $6$, running clockwise from $-6j$ through $-6$ to $+6j$. A continuous choice of argument is $\pi-\theta$, which **decreases** from $3\pi/2$ to $\pi/2$.

**Topic:**
Nyquist image of an origin indentation

### Q2-272

**Question:**
Consider the positive gain root locus of $1+K\,\dfrac{(s+1)^2}{s^3(s+10)}=0$, $K>0$. For small $K$ some closed-loop poles lie in the right half-plane, and the closed loop is asymptotically stable exactly when $K>K^*$. Report the ordered pair $(a,b)$ with $a=K^*$ and $b>0$ the frequency in rad/s at which branches cross the imaginary axis when $K=K^*$. Give exact values.

**Model answer:**
$$
\boxed{(a,b)=\left(\frac{25}{4},\,\frac{\sqrt{5}}{2}\right)}
$$

The characteristic polynomial is $s^4+10s^3+Ks^2+2Ks+K$. The first column of its Routh array is

$$
1,\quad 10,\quad \frac{4K}{5},\quad 2K-\frac{25}{2},\quad K.
$$

For $K>0$, all entries are positive exactly when $K>25/4$.

At $K=25/4$, the imaginary part of the characteristic equation at $s=j\omega$ gives $2K\omega-10\omega^3=0$. The positive crossing frequency is therefore $\omega=\sqrt{K/5}=\sqrt{5}/2\ \mathrm{rad/s}$.

**Topic:**
Root locus imaginary-axis crossing

### Q2-273

**Question:**
A thermal loop obeys $C\dot T=-h(T-T_a)+u$ with known positive $C,h$ and measured ambient temperature $T_a(t)$. For a differentiable reference $r(t)$ set $u=u_f-k(T-r)$, $k>0$. Design the unique $u_f(t)$ independent of $T$ for which $T=r$ is an exact trajectory whenever initialized on it.

**Model answer:**
The unique feedforward input is

$$
\boxed{u_f(t)=C\dot r(t)+h\bigl(r(t)-T_a(t)\bigr).}
$$

On the desired trajectory $T=r$, the feedback term vanishes. Substituting $T=r$ and $\dot T=\dot r$ into the plant forces this value of $u_f$ at each time.

With this input, the tracking error $e=T-r$ obeys $C\dot e=-(h+k)e$. Thus $e(t_0)=0$ implies $e(t)=0$ for all $t\ge t_0$.

**Topic:**
Thermal feedforward

### Q2-274

**Question:**
An ideal gear imposes $\theta_m=n\theta_L$ with $n>0$. A torsional spring at the load stores $k\theta_L^2/2$; the motor angle is the generalized coordinate. Derive the signed motor-side restoring torque as a function of $\theta_m$, $k$, and $n$.

**Model answer:**
Since $\theta_L=\theta_m/n$, the spring potential in the motor coordinate is

$$
U(\theta_m)=\frac{k}{2}\left(\frac{\theta_m}{n}\right)^2.
$$

The signed motor-side restoring torque is the negative derivative of this potential:

$$
\boxed{\tau_m=-\frac{dU}{d\theta_m}=-\frac{k}{n^2}\theta_m.}
$$

The negative sign means the torque acts toward $\theta_m=0$.

**Topic:**
Compliant transmission reflection

### Q2-275

**Question:**
A gravity tank satisfies $A\dot h=u-c\sqrt h$ with $A,c>0$. At a positive equilibrium inflow $u_0$, derive the small-signal time constant from inflow perturbation to level perturbation as a function of $A,c,u_0$.

**Model answer:**
At equilibrium, $u_0=c\sqrt{h_0}$, so $\sqrt{h_0}=u_0/c$. Linearizing about $h_0$ gives

$$
A\,\delta\dot h=\delta u-\frac{c}{2\sqrt{h_0}}\,\delta h.
$$

Dividing by the coefficient of $\delta h$ puts the equation in first-order form. The small-signal time constant is

$$
\boxed{\tau=\frac{2A\sqrt{h_0}}{c}=\frac{2Au_0}{c^2}}.
$$

**Topic:**
Draining tank operating-point family

### Q2-276

**Question:**
At rest, dry friction can take any torque in $[-F,F]$, $F>0$. A position servo applies $K(r-x)$ and a constant disturbance adds $d$, with $K>0$. In terms of $F,K,d$, give the closed interval of errors $e=r-x$ at which rest equilibrium is possible.

**Model answer:**
The closed interval is

$$
\boxed{\left[\frac{-F-d}{K},\,\frac{F-d}{K}\right]}.
$$

At rest, friction must supply torque $-(Ke+d)$. This is possible exactly when $|Ke+d|\le F$.

**Topic:**
Static friction at a servo target

### Q2-277

**Question:**
Two opposed cables provide net force $F=t_1-t_2$ and are preloaded by the exact constraint $t_1+t_2=P$. The limits are $0\le t_i\le M$ with $M<P<2M$. Give the closed interval of achievable $F$ in terms of $P,M$.

**Model answer:**
The achievable net force is $F\in[P-2M,\;2M-P]$.

Since $t_2=P-t_1$, the cable limits give $P-M\le t_1\le M$. Then $F=2t_1-P$ increases continuously from $P-2M$ to $2M-P$.

**Topic:**
Cable-driven unilateral actuation

### Q2-278

**Question:**
A servo must generate a specified real torque $v=u_1+u_2$ with two unconstrained actuators. Given $a,b>0$, derive the unique allocation $(u_1,u_2)$ minimizing $a u_1^2+b u_2^2$.

**Model answer:**
The unique minimizing allocation is

$$
(u_1,u_2)=\left(\frac{b}{a+b}v,\;\frac{a}{a+b}v\right).
$$

Substitute $u_2=v-u_1$ and complete the square:

$$
a u_1^2+b(v-u_1)^2
=(a+b)\left(u_1-\frac{b}{a+b}v\right)^2
+\frac{ab}{a+b}v^2.
$$

Since $a+b>0$, the objective is minimized uniquely when the squared term vanishes. The constraint then determines $u_2$, and the minimum cost is $\frac{ab}{a+b}v^2$.

**Topic:**
Parallel actuator allocation

### Q2-279

**Question:**
A unity negative feedback loop is internally stable and $P(s)=(s-z)/(s+a)^2$, $z,a>0$. A proper controller $C(s)$ has no pole at $z$. For the unit-step response $y$ at initial rest assume $y(t)$ tends to a positive limit. Explain why $y(t)$ must be negative at some time, using the Laplace transform evaluated at $z$.

**Model answer:**
The closed-loop transfer function is $T(s)=P(s)C(s)/(1+P(s)C(s))$. Since $P(z)=0$ and $C$ has no pole at $z$, we have $T(z)=0$. For a unit step from rest, $Y(s)=T(s)/s$, so

$$
0=Y(z)=\int_0^\infty e^{-zt}y(t)\,dt.
$$

The positive limit makes $y(t)$ bounded below by a positive constant for all sufficiently large $t$. That tail therefore contributes strictly positively to the integral. Since $e^{-zt}>0$ at every time, the integral can vanish only if $y(t)$ is negative at some earlier time.

**Topic:**
Reference shaping at a plant zero

### Q2-280

**Question:**
For continuous-time $\dot x=Ax$, $y=Cx$, suppose $Av=\lambda v$ and $Cv=0$ for nonzero $v$. Prove in one line that no constant observer injection $L$ can move the error eigenvalue associated with $v$. Use error matrix $A-LC$.

**Model answer:**
For every constant $L$, $(A-LC)v=Av-L(Cv)=\lambda v$, so $v\neq 0$ remains an error eigenvector with eigenvalue $\lambda$.

**Topic:**
Unobservable output injection

### Q2-281

**Question:**
Starting at zero, $\dot x=Ax+Bu$ with $A$ real and $B$ a column. A nonzero real row $w^T$ satisfies $w^TA=\lambda w^T$ and $w^TB=0$. Is any target $x_f$ with $w^Tx_f=1$ reachable in finite time by a piecewise continuous input? Give yes or no and justify using a scalar differential equation.

**Model answer:**
No. Let $y(t)=w^Tx(t)$. Then

$$
\dot y(t)=w^TAx(t)+w^TBu(t)=\lambda y(t),\qquad y(0)=0.
$$

The unique solution is $y(t)=0$ for all $t$, regardless of the input. Thus every reachable state satisfies $w^Tx=0$, so no target with $w^Tx_f=1$ is reachable.

**Topic:**
Finite-horizon unreachable target

### Q2-282

**Question:**
Let $P(s)=s/(s+1)$ and $C(s)=k/s$ with $k>0$ in unity negative feedback at initial rest. For a unit step reference, can the controller output converge to a finite constant? Decide and justify from the unreduced reference-to-control map.

**Model answer:**
No. For unity negative feedback, the unreduced reference-to-control map is

$$
\frac{U(s)}{R(s)}
=\frac{C(s)}{1+P(s)C(s)}
=\frac{k(s+1)}{s(s+1)+ks}
=\frac{k(s+1)}{s(s+1+k)}.
$$

The pole at $s=0$ remains because the numerator is nonzero there. With $R(s)=1/s$, $U(s)$ has a double pole at the origin. Its $1/s^2$ coefficient is $k/(1+k)>0$, so

$$
u(t)=\frac{k}{1+k}t+\frac{k^2}{(1+k)^2}\bigl(1-e^{-(1+k)t}\bigr).
$$

The controller output therefore grows without bound.

**Topic:**
Integral tracking feasibility

### Q2-283

**Question:**
With zero initial conditions take $u=k_d s e$, $y=u/(s+a)$, $e=r-y$, $a,k_d>0$. For a unit step $r$, derive the coefficient of the Dirac impulse in $u(t)$ as a function of $k_d$. Use the ideal differentiator as written.

**Model answer:**
The Dirac impulse in $u(t)$ has coefficient $\boxed{\dfrac{k_d}{1+k_d}}$.

For a unit step, $R(s)=1/s$. Substituting the feedback relation into the ideal differentiator gives

$$
U(s)=k_d s\left(\frac1s-\frac{U(s)}{s+a}\right),
$$

so

$$
U(s)=\frac{k_d(s+a)}{(1+k_d)s+a}
=\frac{k_d}{1+k_d}
+\frac{a k_d^2}{(1+k_d)^2}\frac{1}{s+a/(1+k_d)}.
$$

The constant term in $s$ inverts to $\dfrac{k_d}{1+k_d}\delta(t)$, and the strictly proper term gives a causal exponential.

**Topic:**
Control effort derivative kick area

### Q2-284

**Question:**
A measured disturbance enters through $Y=P U+D W$ where $P=1/(s+a)$, $D=1/[(s+b)(s+c)]$, and $a,b,c>0$. With $U=-K Y+F W$, $K>0$, derive the unique transfer $F$ which cancels the disturbance-to-output response at zero initial conditions.

**Model answer:**
Substituting $U=-KY+FW$ into the plant equation gives

$$
(1+PK)Y=(PF+D)W.
$$

At zero initial conditions, the disturbance-to-output transfer is therefore

$$
\frac{Y}{W}=\frac{PF+D}{1+PK}.
$$

Since $1+PK=(s+a+K)/(s+a)$ is nonzero as a rational function, cancellation for every disturbance requires $PF+D\equiv 0$. Thus the unique feedforward transfer is

$$
\boxed{F(s)=-\frac{D(s)}{P(s)}=-\frac{s+a}{(s+b)(s+c)}}.
$$

The cancellation is independent of $K$.

**Topic:**
Weighted disturbance cancellation

### Q2-285

**Question:**
Let $P(s)=1/(s-p)$, $p>0$, and let $C$ internally stabilize unity negative feedback. Explain why $T(p)=1$ for the complementary sensitivity $T=PC/(1+PC)$, using stability of the plant-input-disturbance map $P/(1+PC)$.

**Model answer:**
Let $D=P/(1+PC)$ be the closed-loop map from a disturbance at the plant input to the plant output. Internal stability makes $D$ analytic at $s=p$, since $p>0$. The identity

$$
1-T=\frac{1}{1+PC}=(s-p)D(s)
$$

then gives $1-T(p)=0$, so $\boxed{T(p)=1}$.

**Topic:**
Unstable plant reference interpolation

### Q2-286

**Question:**
A loop includes $A(s)=(a-s)/(a+s)$ with $a>0$. Derive the continuous unwrapped phase of this factor at $s=j\omega$, $\omega\ge0$, in radians with phase zero at DC.

**Model answer:**
At $s=j\omega$, the numerator $a-j\omega$ and denominator $a+j\omega$ have phases $-\arctan(\omega/a)$ and $+\arctan(\omega/a)$, respectively. Subtracting gives the continuous unwrapped phase

$$
\phi(\omega)=-2\arctan\!\left(\frac{\omega}{a}\right),\qquad \omega\ge 0.
$$

It starts at $0$ at DC, equals $-\pi/2$ at $\omega=a$, and approaches $-\pi$ radians as $\omega\to\infty$.

**Topic:**
Phase of a stable all-pass factor

### Q2-287

**Question:**
For a feedback oscillator $H(s)=1/(s^2+2\zeta\omega_n s+\omega_n^2)$, $\zeta,\omega_n>0$, derive the local log-magnitude slope $d\ln|H(j\omega)|/d\ln\omega$ as a function of the normalized frequency $x=\omega/\omega_n>0$ and $\zeta$.

**Model answer:**
Since $H(j\omega)=1/(\omega_n^2-\omega^2+j\,2\zeta\omega_n\omega)$, its magnitude is

$$
|H(j\omega)|=\frac{1}{\omega_n^2\sqrt{(1-x^2)^2+4\zeta^2x^2}},
\qquad x=\frac{\omega}{\omega_n}.
$$

With $\omega_n$ fixed, $d/d\ln\omega=x\,d/dx$. Defining $D(x)=(1-x^2)^2+4\zeta^2x^2$, we have $\ln|H|=-2\ln\omega_n-\tfrac12\ln D(x)$. Thus

$$
\boxed{
\frac{d\ln|H(j\omega)|}{d\ln\omega}
=-\frac{xD'(x)}{2D(x)}
=\frac{2x^2(1-2\zeta^2-x^2)}
{(1-x^2)^2+4\zeta^2x^2}
}.
$$

**Topic:**
Magnitude slope at a pole pair

### Q2-288

**Question:**
A real-rational strictly proper loop $L(s)$ has no imaginary-axis pole and its complete Nyquist curve avoids $-1$. Explain whether replacing it by $L(\tau s)$ for real $\tau>0$ changes the signed encirclement count of $-1$. Use the frequency parametrization.

**Model answer:**
The signed encirclement count of $-1$ is unchanged. On the imaginary axis, the scaled loop traces

$$
L(\tau j\omega)=L(j\Omega),\qquad \Omega=\tau\omega.
$$

Since $\tau>0$, as $\omega$ runs from $-\infty$ to $+\infty$, so does $\Omega$, in the same order. The curve therefore visits the same points in the same direction.

Strict properness gives $L(j\Omega)\to 0$ at both ends, and the large closing semicircle maps to $0$ in the limit for both loops. Thus the complete Nyquist curve has the same winding number about $-1$.

**Topic:**
Nyquist invariance under time scaling

### Q2-289

**Question:**
Two sensors in a control loop see the same periodic motion at angular frequency $\omega>0$, but one has a pure delay $\tau\ge0$. From their exact relative phase at this frequency alone, measured modulo $2\pi$, is $\tau$ uniquely identifiable over all nonnegative delays? Give yes or no and an explicit ambiguity.

**Model answer:**
No. The relative phase is $-\omega\tau$ modulo $2\pi$. For example, the distinct delays $0$ and $2\pi/\omega$ both give relative phase $0$ modulo $2\pi$.

**Topic:**
Delay-free relative measurement

### Q2-290

**Question:**
At one frequency the nominal loop value is the negative real number $-a$, $a>0$, and additive complex uncertainty fills the closed disk of radius $r$ centered there, $0<r<a$. For positive real gain $k$, find all $k$ for which the scaled disk excludes $-1$ strictly.

**Model answer:**
The allowable gains are

$$
\boxed{0<k<\frac{1}{a+r}\quad\text{or}\quad k>\frac{1}{a-r}.}
$$

Scaling by $k>0$ gives a closed disk centered at $-ka$ with radius $kr$. Thus $-1$ lies strictly outside exactly when $|ka-1|>kr$. This is equivalent to $1>k(a+r)$ or $1<k(a-r)$. At either endpoint, $-1$ lies on the disk boundary.

**Topic:**
Positive gain sector for a shifted disk

### Q2-291

**Question:**
A regulated state satisfies $\dot x=(a-bk)x$, with independent uncertain $a\in[a_-,a_+]$, $b\in[b_-,b_+]$, $0<b_-<b_+$, and gain $k\ge0$. Given $\rho>0$ and $a_++\rho>0$, find all gains that ensure $|x(t)|\le e^{-\rho t}|x(0)|$ for every uncertainty and $t\ge0$.

**Model answer:**
All gains

$$
\boxed{k\ge \frac{a_++\rho}{b_-}}
$$

ensure the required decay.

The solution is $x(t)=e^{(a-bk)t}x(0)$, so the bound holds for every initial state and all $t\ge0$ exactly when $a-bk\le-\rho$ for every admissible pair. Since $k\ge0$, the largest value of $a-bk$ occurs at $a=a_+$ and $b=b_-$. Thus the necessary and sufficient condition is $a_+-b_-k\le-\rho$, with equality allowed.

**Topic:**
Robust decay for scalar uncertain plant

### Q2-292

**Question:**
For the positive-gain root locus $1+K/[s(s+a)]=0$, $a>0$, let $K_*=a^2/4$. Derive the exact displacements of both closed-loop roots relative to $-a/2$ at $K=K_*+\epsilon$, $\epsilon>0$, in terms of $\epsilon$.

**Model answer:**
At $K=a^2/4+\epsilon$, the characteristic equation becomes

$$
s^2+as+\frac{a^2}{4}+\epsilon=0
\quad\Longrightarrow\quad
\left(s+\frac a2\right)^2=-\epsilon.
$$

Thus the exact displacements from $-a/2$ are

$$
\boxed{s_\pm-\left(-\frac a2\right)=\pm i\sqrt{\epsilon}}.
$$

One root moves straight up and the other straight down, each by $\sqrt{\epsilon}$.

**Topic:**
Root locus at coalescing branches

### Q2-293

**Question:**
For $L(s)=K/(s+a)^2$, $a>0$, $K>0$, can a real point strictly to the left of $-a$ lie on the closed-loop root locus? Give yes or no and justify with the sign of the gain required there.

**Model answer:**
No. The closed-loop characteristic equation is $(s+a)^2+K=0$. For real $s<-a$, $(s+a)^2>0$, so the required gain is $K=-(s+a)^2<0$. The root locus for $K>0$ therefore contains no such point.

**Topic:**
Root locus inverse gain feasibility

### Q2-294

**Question:**
The characteristic equation is $D(s)+K N(s)=0$ for real polynomials $D,N$. At gain $K_0$ a simple pole is $s_0$. Derive $ds/dK$ there in terms of $D,N$, their derivatives, $K_0$ and $s_0$.

**Model answer:**
Differentiate $D(s(K))+K N(s(K))=0$ with respect to $K$. By the chain and product rules,

$$
\bigl[D'(s)+K N'(s)\bigr]\frac{ds}{dK}+N(s)=0.
$$

Since $s_0$ is a simple root at $K_0$, $D'(s_0)+K_0N'(s_0)\ne 0$. Therefore

$$
\boxed{\left.\frac{ds}{dK}\right|_{K=K_0}
=-\frac{N(s_0)}{D'(s_0)+K_0N'(s_0)}.}
$$

**Topic:**
Pole sensitivity under gain perturbation

### Q2-295

**Question:**
For $\dot x=Ax$, take $P=P^T>0$, $Q=-(A^TP+PA)>0$, and $V=x^TPx$. Give the largest real $\gamma$ satisfying $\dot V\le-\gamma V$ for all states, in terms of the eigenvalues of a symmetric matrix formed from $P,Q$.

**Model answer:**
The largest such constant is

$$
\boxed{\gamma=\lambda_{\min}\!\left(P^{-1/2}QP^{-1/2}\right)}.
$$

Since $\dot V=-x^TQx$, the inequality requires $\gamma\le x^TQx/(x^TPx)$ for every $x\ne0$. With $y=P^{1/2}x$, this ratio is the Rayleigh quotient of the symmetric matrix $P^{-1/2}QP^{-1/2}$. Its minimum is attained at an eigenvector for the smallest eigenvalue, so the bound is sharp.

**Topic:**
Lyapunov decay certification

### Q2-296

**Question:**
A loop uses a stable biproper transfer $G(s)=(s-z)/(s+a)$ with $a,z>0$. Can an exactly inverse, causal, BIBO-stable rational prefilter $F$ satisfy $FG=1$ identically? Answer yes or no and identify the forced pole.

**Model answer:**
No. The identity $FG=1$ forces $F(s)=(s+a)/(s-z)$. Its pole at $s=z>0$ lies in the right half-plane, so the causal inverse is not BIBO stable.

**Topic:**
Stability of an inverse realization

### Q2-297

**Question:**
A differentiable input drives $\dot x=Ax+Bu$, $y=Cx+Du$ with constant compatible matrices. Derive the exact sensor derivative $\dot y$ as a linear combination of $x,u,\dot u$; keep all feedthrough terms.

**Model answer:**
Since $C$ and $D$ are constant, differentiating $y=Cx+Du$ gives $\dot y=C\dot x+D\dot u$. Substituting $\dot x=Ax+Bu$ yields

$$
\boxed{\dot y=CAx+CBu+D\dot u.}
$$

The direct feedthrough $Du$ contributes $D\dot u$.

**Topic:**
Output derivative with sensor feedthrough

### Q2-298

**Question:**
For $\dot x=Ax+Bu+Ew$, $y=Cx+v$ and $\dot{\hat x}=A\hat x+Bu+L(y-C\hat x)$, derive the error dynamics in terms of $e=\hat x-x$, process disturbance $w$ and measurement error $v$.

**Model answer:**
Since $e=\hat x-x$, the measurement residual is $y-C\hat x=-Ce+v$. Subtracting the plant dynamics from the observer dynamics gives

$$
\dot e=A(\hat x-x)+L(-Ce+v)-Ew
      =\boxed{(A-LC)e-Ew+Lv}.
$$

The $Bu$ terms cancel because the plant and observer use the same input.

**Topic:**
Observer noise injection sign

### Q2-299

**Question:**
For a continuous-time LTI plant on $[0,T]$ with fixed $A$, let $W$ be its reachability Gramian for input matrix $B$. Replace $B$ by $\beta B$ with nonzero real $\beta$. Express the new Gramian in terms of $W,\beta$.

**Model answer:**
The new reachability Gramian is $\boxed{\beta^2 W}$. The Gramian integrand contains $BB^\top$, and scaling $B$ gives $(\beta B)(\beta B)^\top=\beta^2BB^\top$.

**Topic:**
Input scaling in a reachability Gramian

### Q2-300

**Question:**
A noiseless position encoder samples $x(t)$ every $T>0$. Design the unique causal three-tap estimate of instantaneous velocity at $kT$ using $x[k],x[k-1],x[k-2]$ that is exact for every quadratic position trajectory. Return the weight vector in that order.

**Model answer:**
$$
\boxed{\frac{1}{2T}(3,-4,1)}
$$

For a quadratic, the Taylor expansion about $kT$ is exact. Matching the constant, linear, and quadratic terms gives $w_0+w_1+w_2=0$, $-T(w_1+2w_2)=1$, and $w_1+4w_2=0$. These equations uniquely determine the weights.

**Topic:**
Kinematic velocity from a sampled encoder

### Q2-301

**Question:**
In $x[k+1]=Ax[k]+Bu[k]$, a slow controller issues $v[m]$ and the actuator applies $u[2m]=v[m]$, $u[2m+1]=-v[m]$. With $X[m]=x[2m]$, derive the lifted model in terms of $A,B$.

**Model answer:**
The lifted model is

$$
X[m+1]=A^2X[m]+(AB-B)v[m].
$$

The first fast step gives $x[2m+1]=AX[m]+Bv[m]$. Substituting into the second step gives

$$
X[m+1]=A\bigl(AX[m]+Bv[m]\bigr)-Bv[m]
      =A^2X[m]+(AB-B)v[m].
$$

**Topic:**
Multirate actuator lifting

### Q2-302

**Question:**
For $\dot x=-ax+u$, $a>0$, the actuator applies $u(kT+t)=v_k e^{-at}$, $0\le t<T$. Derive the exact coefficient of $v_k$ in the sampled state update, as a function of $a,T$.

**Model answer:**
By variation of constants,

$$
x((k+1)T)
=e^{-aT}x(kT)+v_k\int_0^T e^{-a(T-t)}e^{-at}\,dt.
$$

The two exponential factors multiply to $e^{-aT}$ for every $t$, so the exact coefficient of $v_k$ is $\boxed{T e^{-aT}}$.

**Topic:**
Exponential hold in a scalar servo

### Q2-303

**Question:**
Let $A$ generate an undamped planar rotation at frequency $\omega>0$ and let $B$ be a fixed nonzero input column. Under zero-order hold at $T=2\pi/\omega$, explain why the sampled input cannot change the state at sample times, despite the continuous system being controllable.

**Model answer:**
Under zero-order hold, the input $u_k$ is constant over each sampling interval. The sampled dynamics are

$$
x_{k+1}=e^{AT}x_k+\left(\int_0^T e^{As}B\,ds\right)u_k.
$$

At $T=2\pi/\omega$, $e^{AT}=I$. Since $A$ is invertible, the integral equals $A^{-1}(e^{AT}-I)B=0$. Thus $x_{k+1}=x_k$ for every input sequence. The input can move the state between samples, but its net contribution over each full rotation is zero.

In continuous time, $B$ and $AB$ span the plane, so the system is controllable. A time-varying input can weight different phases of the rotation differently and avoid the cancellation imposed by holding the input constant for a full period.

**Topic:**
Controllability after full-period sampling

### Q2-304

**Question:**
Under the bilinear map $s=(2/T)(z-1)/(z+1)$, $T>0$, let $z=x+jy\ne-1$. For prescribed $\sigma>0$, give a real inequality in $x,y,T,\sigma$ equivalent to $\Re(s)<-\sigma$; leave it as a polynomial inequality.

**Model answer:**
The equivalent polynomial inequality is

$$
\boxed{(2+\sigma T)(x^2+y^2)+2\sigma T x+\sigma T-2<0.}
$$

Multiplying the fraction by the conjugate of $z+1$ gives

$$
\Re(s)=\frac{2}{T}\frac{x^2+y^2-1}{(x+1)^2+y^2}.
$$

Since $T>0$ and $z\ne-1$, clearing the denominator preserves the inequality. Expanding gives the polynomial above.

**Topic:**
Bilinear mapping of damping boundary

### Q2-305

**Question:**
A sampled scalar plant satisfies $x[k+1]=a x[k]+b u[k-1]$ with $b\ne0$. At sample $k$, $x[k]$, $u[k-1]$, and the desired value $r[k+2]$ are known. Derive the unique command $u[k]$ that enforces $x[k+2]=r[k+2]$ in the nominal model.

**Model answer:**
Apply the plant equation twice:

$$
x[k+2]=a x[k+1]+b u[k]
      =a^2x[k]+ab\,u[k-1]+b\,u[k].
$$

Setting $x[k+2]=r[k+2]$ and solving gives

$$
\boxed{u[k]=\frac{r[k+2]-a^2x[k]-ab\,u[k-1]}{b}}.
$$

The command is unique because $b\ne 0$.

**Topic:**
Deadbeat tracking with actuator latency

### Q2-306

**Question:**
A scalar digital servo has errors $e[k+1]=(1-g)e[k]$ at constant reference, with real $g$. Find the full set of gains for which every positive initial error converges monotonically to zero without ever becoming negative. Permit reaching zero in a finite number of steps.

**Model answer:**
The full set is $\boxed{0<g\le 1}$.

Since $e[k]=(1-g)^k e[0]$, a nonnegative error after the first step requires $1-g\ge 0$. Convergence to zero then requires $1-g<1$. Together, these give $0\le 1-g<1$, which also guarantees that the error never increases. At $g=1$, the error reaches zero in one step and stays there.

**Topic:**
Monotone sampled tracking

### Q2-307

**Question:**
An ideal unsaturated integrator in a position loop obeys $\dot z=r-y$. At constant $r$, a mechanical stop holds $y$ constant with $y\ne r$. Can this condition be an equilibrium of the full controller-plus-plant state? Give yes or no and explain using $z$.

**Model answer:**
No. An equilibrium requires every state to be constant, including $z$. Since $r-y$ is a nonzero constant, $z(t)=z(0)+(r-y)t$ keeps changing even while the stop holds $y$ fixed.

**Topic:**
Contact sticking under integral control

### Q2-308

**Question:**
A relay-controlled planar plant has modes $(\dot x,\dot y)=(a,b)$ for $x<0$ and $(-c,d)$ for $x>0$, $a,c>0$. At $x=0$ use the convex combination of the two mode velocities whose normal component is zero. Derive the tangential sliding velocity $\dot y$.

**Model answer:**
Let $\lambda$ be the weight on the $x<0$ mode. The zero normal velocity condition gives

$$
\lambda a-(1-\lambda)c=0
\quad\Longrightarrow\quad
\lambda=\frac{c}{a+c},\qquad 1-\lambda=\frac{a}{a+c}.
$$

Applying these weights to the tangential components yields

$$
\boxed{\dot y=\frac{cb+ad}{a+c}}.
$$

**Topic:**
Relay sliding velocity

### Q2-309

**Question:**
A reset compensator obeys $\dot z=e_0$ between events $T>0$ apart, where $e_0$ is a fixed real constant. At each event $z^+=q z^-$ with $|q|<1$. Derive the asymptotic post-reset state as a function of $e_0,T,q$.

**Model answer:**
The asymptotic post-reset state is

$$
z_\infty^+=\frac{q e_0T}{1-q}.
$$

Let $z_n^+$ be the state immediately after the $n$th reset. Over the next interval, $\dot z=e_0$ adds $e_0T$ to the state, so

$$
z_{n+1}^+=q(z_n^++e_0T).
$$

The fixed point satisfies $(1-q)z_\infty^+=q e_0T$. Subtracting it from the recurrence gives $z_{n+1}^+-z_\infty^+=q(z_n^+-z_\infty^+)$, so the post-reset state converges to this value from any initial state because $|q|<1$.

**Topic:**
Reset controller periodic state

### Q2-310

**Question:**
An integrator uses back-calculation $\dot z=k_i e+k_b(u-v)$, $v=k_p e+z$ with $k_i,k_b,k_p>0$. Suppose $e=e_0>0$ remains fixed and the actuator is held at its upper limit $u=M$. Derive the stationary integrator state in this regime.

**Model answer:**
At stationarity, $\dot z=0$. Substituting $e=e_0$, $u=M$, and $v=k_p e_0+z$ gives

$$
0=k_i e_0+k_b(M-k_p e_0-z^\star).
$$

Solving for the stationary integrator state yields

$$
\boxed{z^\star=M-k_p e_0+\frac{k_i}{k_b}e_0.}
$$

The corresponding command is $v^\star=M+\frac{k_i}{k_b}e_0>M$, consistent with upper saturation.

**Topic:**
Anti-windup tracking equilibrium

### Q2-311

**Question:**
An actuator has ideal backlash of half-width $b>0$. At reversal it is in contact on the positive flank with motor position $m=y+b$ and fixed load position $y$. Ignoring elasticity and inertia during take-up, for what reverse motor travel distances $d\ge0$ has contact with the negative flank not yet occurred? Exclude the instant of first contact.

**Model answer:**
The negative flank has not yet been reached for $\boxed{0\le d<2b}$. After reverse travel $d$, the motor position is $m=y+b-d$. First contact occurs at $m=y-b$, which gives $d=2b$.

**Topic:**
Backlash take-up after reversal

### Q2-312

**Question:**
A plant obeys $\dot y=-a y+u$, $a>0$, and the actuator limits $|\dot u|\le S$, $S>0$, with no amplitude bound. With consistent initial conditions and sinusoidal target $y=A\sin(\omega t)$, $\omega>0$, give all amplitudes $A\ge0$ admitting exact tracking for all time.

**Model answer:**
Exact tracking is possible precisely for

$$
\boxed{0\le A\le \frac{S}{\omega\sqrt{a^2+\omega^2}}.}
$$

The plant equation uniquely determines the required input:

$$
u(t)=\dot y(t)+ay(t)
=A\bigl(\omega\cos(\omega t)+a\sin(\omega t)\bigr).
$$

Its derivative is

$$
\dot u(t)=A\omega\bigl(a\cos(\omega t)-\omega\sin(\omega t)\bigr),
$$

so its peak absolute value is $A\omega\sqrt{a^2+\omega^2}$. With consistent initial conditions, this input gives exact tracking whenever that peak is at most $S$, including equality.

**Topic:**
First-order command feasibility under slew limit

### Q2-313

**Question:**
For $\dot x=Ax+Bu$, $y=Cx$ with no direct feedthrough, use $u=v-Kx$. Show by an invertible block column operation why the values of $s$ at which the Rosenbrock matrix $[sI-A,-B;C,0]$ loses normal rank are unchanged by this feedback. Give the right multiplier.

**Model answer:**
The feedback $u=v-Kx$ gives the closed-loop state matrix $A-BK$. Its Rosenbrock matrix satisfies

$$
\begin{bmatrix}
sI-(A-BK)&-B\\
C&0
\end{bmatrix}
=
\begin{bmatrix}
sI-A&-B\\
C&0
\end{bmatrix}
\underbrace{\begin{bmatrix}
I_n&0\\
-K&I_m
\end{bmatrix}}_{\text{right multiplier}}.
$$

The multiplier is invertible, with inverse obtained by replacing $-K$ with $K$. Thus the two matrices have the same rank at every $s$, so they have the same normal rank and lose rank at exactly the same values of $s$.

**Topic:**
State feedback and invariant zeros

### Q2-314

**Question:**
A square rational two-input two-output plant $G(s)$ has full normal rank. Swapping the two sensor channels gives $G_m=JG$ with $J=[0,1;1,0]$. At any finite $s_0$ where $G$ has no pole, explain whether this rewiring can create or remove a transmission zero defined by rank loss.

**Model answer:**
Swapping the sensor channels can neither create nor remove a transmission zero defined by rank loss. At every finite $s_0$ where $G$ has no pole, $J$ is invertible ($J^{-1}=J$), so

$$
\operatorname{rank}G_m(s_0)=\operatorname{rank}\bigl(JG(s_0)\bigr)=\operatorname{rank}G(s_0).
$$

Both plants have normal rank $2$, so $G_m$ loses rank at $s_0$ exactly when $G$ does.

**Topic:**
Determinant under sensor interchange

### Q2-315

**Question:**
A digital tracking compensator uses an internal model with a monic polynomial in the forward shift $E$, where $(Er)[k]=r[k+1]$. Design the lowest-degree monic polynomial $p(E)$ that annihilates every quadratic reference sequence $r[k]=a+bk+ck^2$ identically.

**Model answer:**
The lowest-degree monic polynomial is

$$
\boxed{p(E)=(E-1)^3=E^3-3E^2+3E-1.}
$$

Each application of $E-1$ takes a forward difference, so three applications annihilate every quadratic sequence.

To see why degree three is necessary, write $p(E)=\sum_j p_j E^j$. Applying it to $1$, $k$, and $k^2$ and evaluating at $k=0$ gives

$$
\sum_j p_j=0,\qquad \sum_j j p_j=0,\qquad \sum_j j^2 p_j=0.
$$

These conditions imply $p(1)=p'(1)=p''(1)=0$, so any such polynomial must contain $(E-1)^3$.

**Topic:**
Polynomial reference annihilation

### Q2-316

**Question:**
A periodic switched linear system spends $t_1>0$ in mode $A_1$, then $t_2>0$ in mode $A_2$, without resets. Assume the matrices commute. Give a necessary and sufficient eigenvalue condition on $t_1A_1+t_2A_2$ for exponential stability, and justify using the one-period transition matrix.

**Model answer:**
The system is exponentially stable if and only if every eigenvalue $\lambda$ of $t_1A_1+t_2A_2$ satisfies $\operatorname{Re}\lambda<0$.

The one-period transition matrix is

$$
M=e^{t_2A_2}e^{t_1A_1}=e^{t_1A_1+t_2A_2},
$$

where the second equality follows from commutativity. At period boundaries the state evolves by powers $M^k$, which decay exponentially exactly when $\rho(M)<1$. The transition within each period is uniformly bounded, so this decay extends to all times. By spectral mapping, the eigenvalues of $M$ are $e^\lambda$, and $|e^\lambda|<1$ exactly when $\operatorname{Re}\lambda<0$.

**Topic:**
Switching two commuting modes

### Q2-317

**Question:**
A nonlinear servo equilibrates where $x^3+b x=u$ with $b>0$. Let $x_*$ be its equilibrium at a fixed command $u$. Derive the local sensitivity $\partial x_*/\partial b$ at fixed $u$, expressed using $x_*,b$.

**Model answer:**
At fixed $u$, implicitly differentiate $x_*^3+b x_*=u$ with respect to $b$:

$$
(3x_*^2+b)\frac{\partial x_*}{\partial b}+x_*=0.
$$

Since $3x_*^2+b>0$, the local sensitivity is

$$
\boxed{\left.\frac{\partial x_*}{\partial b}\right|_u=-\frac{x_*}{3x_*^2+b}}.
$$

**Topic:**
Parametric equilibrium sensitivity

### Q2-318

**Question:**
A complex-conjugate closed-loop pole pair has negative real part. All pole coordinates are multiplied by the same positive scalar $c$ through a change of time scale. Explain algebraically whether the damping ratio of the pair changes.

**Model answer:**
The damping ratio is unchanged. For poles $s=-\sigma\pm j\omega_d$, with $\sigma>0$, the damping ratio is

$$
\zeta=\frac{\sigma}{\sqrt{\sigma^2+\omega_d^2}}.
$$

After scaling both coordinates by $c>0$, it becomes

$$
\zeta'=\frac{c\sigma}{\sqrt{c^2\sigma^2+c^2\omega_d^2}}
=\frac{c\sigma}{c\sqrt{\sigma^2+\omega_d^2}}
=\zeta.
$$

The real-part magnitude and the pole magnitude scale by the same factor, so their ratio stays constant.

**Topic:**
Damping ratio under modal time rescaling

### Q2-319

**Question:**
A nonlinear process obeys $\dot x=f(x)+g(x)u$, $y=h(x)$ on an interval where $h'(x)g(x)\ne0$. Design the unique static state feedback $u(x,v)$ that yields $\dot y=v$ for every virtual input $v$.

**Model answer:**
By the chain rule, $\dot y=h'(x)f(x)+h'(x)g(x)u$. Setting $\dot y=v$ and solving gives

$$
\boxed{u(x,v)=\frac{v-h'(x)f(x)}{h'(x)g(x)}}.
$$

Since $h'(x)g(x)\ne 0$ throughout the interval, this is the unique solution for each $x$ and $v$.

**Topic:**
Output linearization with actuator sign

### Q2-320

**Question:**
Let $\dot x=Ax$ with a finite constant real matrix $A$ and nonzero initial state. Can the full state become exactly zero at a finite positive time? Justify using the state transition matrix, even when $A$ is Hurwitz.

**Model answer:**
No. The state transition matrix is $\Phi(t)=e^{At}$, which is invertible at every finite time with inverse $e^{-At}$. If $x(T)=e^{AT}x(0)=0$ for some finite $T>0$, then

$$
x(0)=e^{-AT}x(T)=0,
$$

contradicting the nonzero initial state.

When $A$ is Hurwitz, $e^{At}\to 0$ as $t\to\infty$, so the state approaches zero asymptotically and remains nonzero at every finite time.

**Topic:**
No finite settling of an autonomous linear state

### Q2-321

**Question:**
A discrete plant with a constant actuator bias has $x[k+1]=a x[k]+u[k]+b$, $b[k+1]=b[k]$, and only $y[k]=x[k]$ is measured without noise. The scalar $a$ and applied commands are known. Prove that any two consecutive outputs determine the unknown bias uniquely and give the reconstruction formula.

**Model answer:**
For any $k$ with both $y[k]$ and $y[k+1]$ available, substitute $x[j]=y[j]$ into the plant equation and solve for the bias:

$$
\boxed{b=y[k+1]-a\,y[k]-u[k].}
$$

Every term on the right is known. If two biases $b_1$ and $b_2$ produced the same two outputs under the same applied command, subtracting their plant equations would give $b_1-b_2=0$. Thus the bias is uniquely determined for every value of $a$, and its constancy makes the reconstructed value valid at every time step.

**Topic:**
Sampled actuator bias offset

### Q2-322

**Question:**
For an asymptotically stable unforced continuous-time plant $\dot x=Ax$, $y=Cx$, suppose $A^TW+WA=-C^TC$. Prove the identity between $\int_0^\infty y^Ty\,dt$ and a quadratic form in $x(0)$, by differentiating the stored quadratic form.

**Model answer:**
Let $V(x)=x^TWx$. Along a trajectory of $\dot x=Ax$,

$$
\frac{d}{dt}V(x(t))
=x(t)^T(A^TW+WA)x(t)
=-x(t)^TC^TCx(t)
=-y(t)^Ty(t).
$$

Integrating from $0$ to $T$ gives

$$
\int_0^T y(t)^Ty(t)\,dt
=x(0)^TWx(0)-x(T)^TWx(T).
$$

Asymptotic stability implies $x(T)\to 0$, so the terminal quadratic form tends to zero. Taking $T\to\infty$ yields

$$
\boxed{\int_0^\infty y(t)^Ty(t)\,dt=x(0)^TWx(0).}
$$

**Topic:**
Output energy identity

### Q2-323

**Question:**
In $u=k(br-y)$, $y=P(s)(u+d)$, $k>0$, $b$ is a scalar command weight and $d$ a plant-input disturbance. At initial rest, explain algebraically whether changing only $b$ can alter the transfer from $d$ to $y$. Assume the closed loop is well posed.

**Model answer:**
Changing only $b$ cannot alter the transfer from $d$ to $y$. At initial rest, substituting $U=k(bR-Y)$ into the plant equation gives

$$
(1+kP(s))Y=kbP(s)R+P(s)D.
$$

Setting $R=0$ to isolate the disturbance response yields

$$
\frac{Y(s)}{D(s)}\bigg|_{R=0}=\frac{P(s)}{1+kP(s)}.
$$

The command weight $b$ multiplies only the reference term.

**Topic:**
Feedback with a constant command weight

### Q2-324

**Question:**
A stable plant has $P(s)=1/(s+a)^m$, $a>0$, where $m$ is a positive integer. The desired reference map is $M(s)=1/(s+b)^n$, $b>0$, with positive integer $n$. For which $n$, in terms of $m$, can a causal proper rational feedforward $F$ achieve $PF=M$ identically from rest? Permit direct feedthrough.

**Model answer:**
Exactly when $n\ge m$. The identity $PF=M$ uniquely determines

$$
F(s)=\frac{M(s)}{P(s)}=\frac{(s+a)^m}{(s+b)^n}.
$$

Its relative degree is $n-m$, so it is proper precisely when $n\ge m$. At $n=m$, it has direct feedthrough of gain $1$. For $n>m$, it is strictly proper.

**Topic:**
Relative degree and causal command inversion

### Q2-325

**Question:**
A unit mass obeys $\ddot y=u$ with locally bounded actuator force. At a switching instant a continuous reference position has a nonzero jump in its first derivative. Can the output track that reference exactly on open intervals immediately before and after the switch as well as at the switch itself? Give yes or no and justify using the integral of force.

**Model answer:**
No. If the switch occurs at $t_s$, then

$$
\dot y(t_s+\varepsilon)-\dot y(t_s-\varepsilon)
=\int_{t_s-\varepsilon}^{t_s+\varepsilon}u(t)\,dt.
$$

Local boundedness gives $|u(t)|\le M$ near the switch, so the integral has magnitude at most $2M\varepsilon$ and tends to zero. Exact tracking on both open intervals would make the left-hand side tend to the reference’s nonzero velocity jump. Matching the position at the switch cannot resolve that contradiction.

**Topic:**
Tracking error across a velocity jump

### Q2-326

**Question:**
In a digital controller the optimization variable is $v[k]=u[k]-u[k-1]$. Given $x[k+1]=Ax[k]+Bu[k]$, derive both block matrices of the augmented update for $z[k]=(x[k]^T,u[k-1]^T)^T$ with input $v[k]$.

**Model answer:**
Since $u[k]=u[k-1]+v[k]$, the next augmented state is

$$
z[k+1]
=\begin{bmatrix}x[k+1]\\u[k]\end{bmatrix}
=\begin{bmatrix}
Ax[k]+Bu[k-1]+Bv[k]\\
u[k-1]+v[k]
\end{bmatrix}.
$$

Collecting the coefficients of $z[k]$ and $v[k]$ gives

$$
\boxed{
z[k+1]
=\underbrace{\begin{bmatrix}A&B\\0&I_m\end{bmatrix}}_{A_{\mathrm{aug}}}z[k]
+\underbrace{\begin{bmatrix}B\\I_m\end{bmatrix}}_{B_{\mathrm{aug}}}v[k]
}
$$

where $m=\dim u$ and $I_m$ is the $m\times m$ identity.

**Topic:**
Incremental input regulator

### Q2-327

**Question:**
Two parallel controller states obey $\dot z_1=e$, $\dot z_2=e$ and influence the plant only through $u=z_1+z_2$. At constant reference the closed loop has an equilibrium. Explain why no individual equilibrium of the full state can be asymptotically stable, by constructing neighboring equilibria.

**Model answer:**
Let $(x^*,z_1^*,z_2^*)$ be an equilibrium, with $x^*$ the plant state. For any small $\delta\ne 0$, consider

$$
(x^*,\,z_1^*+\delta,\,z_2^*-\delta).
$$

The shifts cancel in $u=z_1+z_2$, so the plant sees the same input and stays at $x^*$. At the same constant reference, the error remains zero, so both controller derivatives are zero. The shifted state is therefore also an equilibrium.

These distinct equilibria lie arbitrarily close to the original one. A trajectory initialized at any of them stays there forever, so the original equilibrium cannot attract a whole neighborhood. The same argument applies to every equilibrium, ruling out asymptotic stability of any individual full-state equilibrium.

**Topic:**
Equilibrium of two integrators sharing an error

### Q2-328

**Question:**
A scalar plant obeys $\dot x=u$. At sample times a controller applies held input $u=-kx$ until the next sample. The interval can vary independently in $[h_-,h_+]$ with $0<h_-<h_+$. Find all real gains $k$ guaranteeing a single constant $q<1$ with $|x_{j+1}|\le q|x_j|$ for every interval and state.

**Model answer:**
Exactly the gains $\boxed{0<k<2/h_+}$ guarantee uniform contraction.

Over an interval of length $h$, the held input is $u=-kx_j$, so $x_{j+1}=(1-kh)x_j$. Since $h\mapsto |1-kh|$ is convex, its maximum on $[h_-,h_+]$ is

$$
q=\max\{|1-kh_-|,\ |1-kh_+|\}.
$$

Necessity follows from the longest interval alone: $|1-kh_+|<1$ requires $0<kh_+<2$. Conversely, if $0<k<2/h_+$, then $0<kh_-\le kh_+<2$, so both terms in the maximum are strictly below $1$.

**Topic:**
Uncertainty in a clocked control update

### Q2-329

**Question:**
A pressure tank at a single measured steady point follows $0=u-a\sqrt h-bh$, with measured $h>0,u>0$ and unknown positive $a,b$. Can both leak coefficients be identified uniquely from that single operating point? Answer yes or no with a symbolic family of indistinguishable positive coefficients.

**Model answer:**
No. For any $t\in(0,1)$, the positive coefficients

$$
a=\frac{tu}{\sqrt h},\qquad b=\frac{(1-t)u}{h}
$$

satisfy $a\sqrt h+bh=u$. Thus infinitely many distinct pairs fit the same measured operating point.

**Topic:**
Pressure tank leak distinguishability

### Q2-330

**Question:**
For a real-rational loop transfer $L$, suppose $L(j\omega)$ is finite and nonzero throughout $[-\Omega,\Omega]$, with $L(0)>0$. Explain why the continuous unwrapped phase anchored to zero at DC is odd on that interval, including the role of the anchor.

**Model answer:**
Because $L$ is real-rational, $L(-j\omega)=\overline{L(j\omega)}$. The finite, nonzero frequency response therefore has a continuous unit phasor $u(\omega)=L(j\omega)/|L(j\omega)|$ satisfying $u(-\omega)=\overline{u(\omega)}$. Since $L(0)>0$, we have $u(0)=1$, so the unwrapped phase can be anchored at $\phi(0)=0$.

Writing $u(\omega)=e^{j\phi(\omega)}$, conjugate symmetry gives

$$
\phi(-\omega)+\phi(\omega)\in 2\pi\mathbb Z.
$$

This sum is continuous on a connected interval and takes values in a discrete set, so it is constant. At DC it equals $2\phi(0)=0$. Thus $\phi(-\omega)=-\phi(\omega)$ throughout the interval.

The anchor fixes which continuous phase lift is used. With $\phi(0)=2\pi k$, the same argument gives $\phi(-\omega)+\phi(\omega)=4\pi k$, so it is the phase **relative to its DC value** that is odd.

**Topic:**
Phase of a conjugate-symmetric loop

### Q2-331

**Question:**
For $\dot e=-ae+d(t)$ with $a>0$ and arbitrary piecewise continuous disturbances $|d(t)|\le D$, $D>0$, find all $R\ge0$ such that the interval $[-R,R]$ is forward invariant for every allowed disturbance. Include equality.

**Model answer:**
The interval $[-R,R]$ is forward invariant for every allowed disturbance **if and only if $R\ge D/a$**, including $R=D/a$.

For any $|e(0)|\le R$, the solution satisfies

$$
|e(t)|\le e^{-at}R+\frac Da(1-e^{-at}).
$$

If $R\ge D/a$, this bound is at most $R$ for every $t\ge0$.

If $R<D/a$, choose $e(0)=R$ and $d(t)\equiv D$. Then

$$
e(t)-R=\left(\frac Da-R\right)(1-e^{-at})>0
$$

for every $t>0$, so the trajectory leaves the interval immediately.

**Topic:**
Error envelopes for a leaky integrator

### Q2-332

**Question:**
A closed-loop equation is $(s+a)^2+K=0$ with $a>0$ and $K\ge0$. Explain whether either root branch has a finite one-sided derivative $ds/dK$ at $K=0$; justify using a difference quotient.

**Model answer:**
Neither root branch has a finite right-hand derivative at $K=0$. The roots are $s_\pm(K)=-a\pm i\sqrt K$, and both equal $-a$ at $K=0$. For $h>0$, the difference quotient is

$$
\frac{s_\pm(h)-s_\pm(0)}{h}
=\frac{\pm i\sqrt h}{h}
=\pm\frac{i}{\sqrt h}.
$$

Its magnitude tends to infinity as $h\to0^+$, so neither quotient has a finite limit.

**Topic:**
Sensitivity of a repeated pole

### Q2-333

**Question:**
A plant is a cascade of two blocks. The actuator block maps the plant input $u_p$ to an internal signal $v$ by
$$
V(s)=\dfrac{1}{s-0.25}U_p(s)
$$
and the output block maps $v$ to the measured output $y$ by
$$
Y(s)=\dfrac{2(s-0.25)}{(s+1)(s+5)}V(s)
$$
A proportional controller closes a unity negative feedback loop: $u=3(r-y)$, and an input disturbance $d$ enters at the plant input, so $u_p=u+d$. With $r(t)=0$ for all $t$, zero initial conditions in every block, and $d(t)$ a unit step applied at $t=0$, find the value of the internal signal $v(t)$ at $t=5$ s. Give $v(5)$ as a single number to 4 significant figures.

**Model answer:**
**v(5) ≈ 5.475**

**Closed loop.** With r = 0, the plant input is u_p = d − 3y. The actuator block gives (s − 0.25)V = D − 3Y, and the output block gives Y = [2(s − 0.25)/((s+1)(s+5))]V.

Substituting Y into the first equation, the factor (s − 0.25) multiplies the whole left side:

(s − 0.25)·[(s+1)(s+5) + 6]/((s+1)(s+5)) · V = 1/s

Since (s+1)(s+5) + 6 = s² + 6s + 11, this gives

V(s) = (s+1)(s+5) / [ s (s − 0.25)(s² + 6s + 11) ]

The pole at s = 0.25 is cancelled in the transfer function to y, but it remains in v, so v grows.

**Partial fractions.** The residue at s = 0 is 5/(−0.25·11) = −20/11 ≈ −1.8182. The residue at s = 0.25 is 6.5625/3.140625 = 140/67 ≈ 2.0896. The remaining terms come from s² + 6s + 11, whose roots are −3 ± j√2, so they decay as e^(−3t).

**Time response.**

v(t) = −20/11 + (140/67)e^{0.25t} + e^{−3t}[C cos(√2 t) + E sin(√2 t)]

Evaluating at t = 5:

- The decaying term is of order e^{−15} ≈ 3×10⁻⁷, which is negligible at 4 significant figures.
- (140/67)·e^{1.25} = 2.089552 × 3.490343 ≈ 7.2933.
- v(5) ≈ 7.2933 − 1.8182 ≈ 5.475

**v(5) ≈ 5.475**

**Topic:**
Internal stability with a hidden unstable mode

### Q2-334

**Question:**
A signal flow graph has a source node $R$, internal nodes $X_{1}$, $X_{2}$, $X_{3}$, $X_{4}$ and an output node $Y$. It is given only by the following list of directed edges; there are no other edges.

- $(X_{1}\rightarrow X_{4})$ with gain $0.5$
- $(X_{3}\rightarrow X_{4})$ with gain $\dfrac{2}{s+2}$
- $(X_{2}\rightarrow X_{3})$ with gain $2$
- $(Y\rightarrow X_{4})$ with gain $-0.5$
- $(X_{4}\rightarrow Y)$ with gain $1$
- $(X_{2}\rightarrow X_{1})$ with gain $-0.5$
- $(X_{3}\rightarrow X_{2})$ with gain $0.2$
- $(X_{1}\rightarrow X_{2})$ with gain $\dfrac{1}{s+1}$
- $(R\rightarrow X_{1})$ with gain $1$

Each node signal other than $R$ is the sum of the signals on its incoming edges, and an edge carries its gain times the signal at its tail node. Let $T(s)=Y(s)/R(s)$; the closed loop is stable. Find the DC gain $T(0)$. Give $T(0)$ as a single number to 4 significant figures.

**Model answer:**
At s=0, the equations are:

X1 = R − 0.5·X2
X2 = 1·X1 + 0.2·X3
X3 = 2·X2
X4 = 0.5·X1 + 1·X3 − 0.5·Y
Y = X4

**Solve for X2 and X3:**
X3 = 2·X2, so X2 = X1 + 0.2·(2·X2) = X1 + 0.4·X2, giving 0.6·X2 = X1 and X2 = X1/0.6 = 5X1/3.

**Solve for X1:**
X1 = R − 0.5·(5X1/3) = R − (5/6)X1, so (11/6)X1 = R and X1 = 6R/11.

**Compute X2, X3:**
X2 = (5/3)(6/11)R = 10R/11
X3 = 20R/11

**Solve for Y:**
Y = 0.5·X1 + X3 − 0.5·Y, so 1.5·Y = 0.5·(6/11)R + 20R/11 = (3/11 + 20/11)R = 23R/11.

Y = (23/11)/1.5 · R = 46/33 R ≈ 1.3939 R

(The X3→X4 gain is 2/(s+2) = 1 at s=0, and the X1→X2 gain is 1/(s+1) = 1 at s=0, as used above.)

**T(0) ≈ 1.394**

**Topic:**
Signal flow graph reduction

### Q2-335

**Question:**
A signal flow graph has a source node $R$, internal nodes $X_{1}$, $X_{2}$, $X_{3}$ and an output node $Y$. It is given only by the following list of directed edges; there are no other edges.

- $(X_{3}\rightarrow Y)$ with gain $\dfrac{1}{s}$
- $(X_{2}\rightarrow X_{3})$ with gain $2$
- $(R\rightarrow X_{3})$ with gain $0.7$
- $(X_{1}\rightarrow X_{2})$ with gain $\dfrac{1}{s+0.5}$
- $(X_{2}\rightarrow X_{1})$ with gain $-1$
- $(Y\rightarrow X_{3})$ with gain $-0.5$
- $(R\rightarrow X_{1})$ with gain $1$
- $(X_{3}\rightarrow X_{2})$ with gain $-0.2$

Each node signal other than $R$ is the sum of the signals on its incoming edges, and an edge carries its gain times the signal at its tail node. Written in lowest terms, $T(s)=Y(s)/R(s)$ has exactly one finite zero. Find that zero. Give it as a single real number to 4 significant figures.

**Model answer:**
The finite zero is at **s ≈ -4.357**.

**Node equations** (let a = s + 0.5):

- X₁ = R − X₂
- X₂ = X₁/a − 0.2X₃
- X₃ = 0.7R + 2X₂ − 0.5Y
- Y = X₃/s

**Eliminate X₁.** Substituting X₁ = R − X₂ into the X₂ equation gives X₂(a + 1) = R − 0.2a·X₃, so X₂ = (R − 0.2a·X₃)/(a + 1).

**Solve for X₃.** Substituting X₂ and Y = X₃/s into the X₃ equation:

X₃(1 + 0.5/s) = 0.7R + 2(R − 0.2a·X₃)/(a + 1)

Collecting the X₃ terms and multiplying through by (a + 1):

X₃[(1 + 0.5/s)(a + 1) + 0.4a] = R[0.7(a + 1) + 2]

**Transfer function.** Since Y = X₃/s and (1 + 0.5/s) = (s + 0.5)/s = a/s:

T(s) = (0.7a + 2.7) / [a(a + 1) + 0.4a·s]

The numerator is 0.7a + 2.7 = 0.7s + 3.05, so the zero is at s = −3.05/0.7 ≈ −4.3571.

**Lowest terms.** At s = −4.3571, a = −3.857. The denominator is a(a + 1) + 0.4a·s ≈ 11.02 + 6.72 ≈ 17.7, which is nonzero. No pole cancels the zero, so it is a genuine zero of T(s) in lowest terms.

**s ≈ -4.357**

**Topic:**
Zeros from a signal flow graph

### Q2-336

**Question:**
A plant with transfer function $G(s)=\dfrac{12}{s(s+2)}$ is placed in a negative feedback loop. The controller acts on $r-y_m$, where the measured output $y_m$ comes from a sensor with transfer function $H(s)=\dfrac{1}{0.1s+1}$ driven by the true output $y$, so $Y(s)=G(s)\left(R(s)-H(s)Y(s)\right)$. Time is in seconds. For the unit ramp reference $r(t)=t$ (for $t\geq 0$) and zero initial conditions, find the steady-state value of the true tracking error $e(t)=r(t)-y(t)$. Give it as a single number to 4 significant figures.

**Model answer:**
Closed loop: Y = G/(1+GH) R, where GH = 12/(s(s+2)(0.1s+1)).

E = R − Y = R·(1 + GH − G)/(1 + GH).

Compute with G = 12/(s(s+2)), H = 1/(0.1s+1):

1 + GH − G = 1 + 12/(s(s+2)) · (1/(0.1s+1) − 1) = 1 + 12/(s(s+2)) · (−0.1s/(0.1s+1)) = 1 − 1.2/((s+2)(0.1s+1)).

1 + GH = [s(s+2)(0.1s+1) + 12] / [s(s+2)(0.1s+1)].

So E/R = [ (s+2)(0.1s+1) − 1.2 ] / [(s+2)(0.1s+1)] · [s(s+2)(0.1s+1)] / [s(s+2)(0.1s+1)+12]
= s[(s+2)(0.1s+1) − 1.2] / [s(s+2)(0.1s+1)+12].

For R = 1/s², E = [(s+2)(0.1s+1) − 1.2] / (s · D(s)), where D(s) = s(s+2)(0.1s+1)+12.

Final value: s·E → [(2)(1) − 1.2]/12 = 0.8/12 = 0.06667.

Stability check: D = 0.1s³ + 1.2s² + 2s + 12. Routh condition: 1.2·2 = 2.4 > 0.1·12 = 1.2, so it's stable. ✓.

**Steady-state error ≈ 0.06667**

**Topic:**
Ramp tracking error with sensor dynamics

### Q2-337

**Question:**
The plant $G(s)=\dfrac{1}{(s+0.5)(s+5)}$ (time in seconds) is driven through a zero-order hold, and its output is sampled by an ideal sampler synchronized with the hold, with sampling period $T=0.1$ s. The resulting pulse transfer function $G(z)$ from the hold input sequence to the sampled output has exactly one finite zero. Find that zero. Give it as a single real number to 4 significant figures.

**Model answer:**
The zero is at **z ≈ −0.8327**.

**Setup.** Let a = 0.5, b = 5, p = e^(−aT) = e^(−0.05), q = e^(−bT) = e^(−0.5). The ZOH-equivalent pulse transfer function is G(z) = (1 − z⁻¹) Z{G(s)/s}.

**Partial fractions.**

G(s)/s = 1/(ab·s) − 1/(a(b−a)) · 1/(s+a) + 1/(b(b−a)) · 1/(s+b)

**Pulse transfer function.** Taking the z-transform and multiplying by (z−1)/z gives:

G(z) = 1/(ab) − [1/(a(b−a))]·(z−1)/(z−p) + [1/(b(b−a))]·(z−1)/(z−q)

Over the common denominator (z−p)(z−q), the numerator times ab(b−a) is:

(b−a)(z−p)(z−q) − b(z−1)(z−q) + a(z−1)(z−p)

The z² terms cancel, leaving a first-order numerator. That is why there is exactly one finite zero.

**Numerator coefficients.**

- Coefficient of z: (b−a)(1−p−q) + bq − ap
- Constant term: (b−a)pq − bq + ap

**Zero location.**

z₀ = [bq − ap − (b−a)pq] / [(b−a)(1−p−q) + bq − ap]

**Numbers.**

- p = 0.9512294, q = 0.6065307, pq = 0.5769498
- Numerator: 2.5570386 − 2.5962741 = −0.0392356
- Denominator: −2.5099204 + 2.5570386 = 0.0471182
- z₀ = −0.0392356 / 0.0471182 ≈ −0.83270

**Zero at z ≈ −0.8327**

**Topic:**
Zero-order-hold discretization

### Q2-338

**Question:**
A first-order system with cubic damping has state $x$, input $u$ and output $y$:
$$
\dot x=-x^{3}-0.5x+1u,\qquad y=x^{2}
$$
It operates at the equilibrium produced by the constant input $u_0=4$. Linearize the system about this equilibrium and find the small-signal DC gain $\delta y/\delta u$ of the linearized model (the steady-state change in $y$ per unit small constant change in $u$). Give it as a single number to 4 significant figures.

**Model answer:**
The small-signal DC gain is **δy/δu ≈ 0.4180**.

**Equilibrium:** Setting ẋ = 0 with u₀ = 4 gives x₀³ + 0.5x₀ = 4. Solving numerically gives x₀ ≈ 1.48254.

**Linearization:**
- A = ∂f/∂x = −(3x₀² + 0.5) ≈ −7.0938
- B = ∂f/∂u = 1
- C = ∂y/∂x = 2x₀ ≈ 2.96509
- D = 0

**DC gain:** Setting the linearized state derivative to zero gives δx = −A⁻¹B δu, so

δy/δu = −C A⁻¹ B = 2x₀ / (3x₀² + 0.5) ≈ 2.96509 / 7.0938 ≈ **0.4180**

**Topic:**
Linearization about an operating point

### Q2-339

**Question:**
A discrete-time loop with unity negative feedback has the loop transfer function
$$
L(z)=\dfrac{0.3z}{(z-1.2)(z^{2}-1.2z+0.64)}
$$
The table lists $L(e^{j\omega})$ for selected $\omega$ in $[0,\pi]$, including $\omega=0$, $\omega=\pi$ and every $\omega$ in $(0,\pi)$ at which the locus crosses the negative real axis; entries are rounded to 4 decimal places, and $L(e^{-j\omega})$ is the complex conjugate of $L(e^{j\omega})$.

| $\omega$ (rad/sample) | Re $L(e^{j\omega})$ | Im $L(e^{j\omega})$ |
|---|---|---|
| 0.0000 | -3.4091 | 0.0000 |
| 0.0500 | -3.2333 | -0.6634 |
| 0.3100 | -1.6731 | -1.1304 |
| 0.5400 | -1.6951 | -0.4382 |
| 0.6163 | -1.7303 | 0.0000 |
| 0.8700 | -0.4594 | 0.9161 |
| 1.1300 | 0.0550 | 0.4188 |
| 1.3600 | 0.0911 | 0.2141 |
| 1.6100 | 0.0827 | 0.1171 |
| 1.8700 | 0.0706 | 0.0685 |
| 2.1000 | 0.0622 | 0.0445 |
| 2.3600 | 0.0555 | 0.0275 |
| 2.6100 | 0.0513 | 0.0165 |
| 2.8400 | 0.0491 | 0.0087 |
| 3.1000 | 0.0480 | 0.0012 |
| 3.1416 | 0.0480 | 0.0000 |

Use the discrete-time Nyquist criterion $Z=N+P$, where $P$ is the number of poles of $L(z)$ with $|z|>1$ and $N$ is the net number of clockwise encirclements of $-1$ by $L(e^{j\omega})$ as $\omega$ increases from $-\pi$ to $\pi$. Find $Z$, the number of closed-loop poles (roots of $1+L(z)=0$) with $|z|>1$. Give $Z$ as a single integer.

**Model answer:**
**Z = 2**

I checked this by locating the closed-loop poles directly from the characteristic polynomial rather than counting encirclements from the table.

**Open-loop poles (P).** The poles of L(z) are z = 1.2 and the roots of z² − 1.2z + 0.64. The quadratic's roots have product 0.64, so |z| = 0.8, which is inside the unit circle. Only z = 1.2 is outside, so P = 1.

**Closed-loop poles.** The characteristic equation 1 + L(z) = 0 becomes

(z − 1.2)(z² − 1.2z + 0.64) + 0.3z = z³ − 2.4z² + 2.38z − 0.768 = 0.

- The polynomial changes sign between z = 0.5 (value ≈ −0.053) and z = 0.6 (value ≈ +0.012), so there is a real root near z ≈ 0.58, inside the unit circle.
- Dividing out this root leaves z² − 1.82z + 1.324. Its discriminant is 1.82² − 4(1.324) ≈ −1.98, which is negative, so the roots are a complex pair.
- The product of this pair is 1.324, so each has |z| = √1.324 ≈ 1.15, outside the unit circle.

Two closed-loop poles lie outside the unit circle, so Z = 2.

**Consistency with Z = N + P.** This requires N = 1, meaning the locus encircles −1 once clockwise. The table is consistent with that. The locus crosses the negative real axis at about −1.73 (ω ≈ 0.6163), to the left of −1, and the starting point at ω = 0 is −3.41.

**2**

**Topic:**
Discrete-time Nyquist criterion

### Q2-340

**Question:**
A feedback system is built from the following blocks and summing junctions, with signs exactly as written. The outer error is $e=r-1\,y$. An inner loop forms $v=e+0.2\,y_{1}$ (positive feedback) and $Y_{1}(s)=\dfrac{5}{s+4}V(s)$. A disturbance is subtracted after the inner loop, $w=y_{1}-d$, and the plant gives $Y(s)=\dfrac{3}{s+1}W(s)$. Time is in seconds. With zero initial conditions, the inputs are steps applied at $t=0$: $r(t)=4$ and $d(t)=1.5$ for $t\geq 0$. The closed loop is stable. Find the steady-state value of $y(t)$ as $t\to\infty$. Give it as a single number to 4 significant figures.

**Model answer:**
Steady state (DC gains):

Inner loop: y1 = 5/(4)·v = 1.25 v, with v = e + 0.2 y1.
y1 = 1.25(e + 0.2 y1) → y1(1 − 0.25) = 1.25 e → y1 = (1.25/0.75) e = (5/3) e.

Plant: y = 3·(y1 − d) (DC gain 3/1 = 3).

Error: e = r − y.

So y = 3((5/3)(r − y) − d) = 5(r − y) − 3d
6y = 5r − 3d = 20 − 4.5 = 15.5
y = 15.5/6 = 2.5833

**y(∞) ≈ 2.583**

**Topic:**
Steady-state response of a multi-loop block diagram

### Q2-341

**Question:**
A discrete-time system obeys the difference equation
$$
y[k]=-0.5\,y[k-1]+0.4\,y[k-2]+2\,u[k-1]-2\,u[k-2],\qquad k\geq 0
$$
with initial values $y[-1]=2$ and $y[-2]=-2$. The input is $u[k]=(-1)^{k}$ for $k\geq 0$, and $u[k]=0$ for $k<0$. Find $y[5]$. Give it as a single number to 4 significant figures.

**Model answer:**
Compute step by step with u[k] = (-1)^k for k ≥ 0, u[-1] = 0.

k=0: y[0] = -0.5(2) + 0.4(-2) + 2u[-1] - 2u[-2] = -1 - 0.8 + 0 = -1.8

k=1: y[1] = -0.5(-1.8) + 0.4(2) + 2u[0] - 2u[-1] = 0.9 + 0.8 + 2 - 0 = 3.7

k=2: y[2] = -0.5(3.7) + 0.4(-1.8) + 2u[1] - 2u[0] = -1.85 - 0.72 - 2 - 2 = -6.57

k=3: y[3] = -0.5(-6.57) + 0.4(3.7) + 2u[2] - 2u[1] = 3.285 + 1.48 + 2 + 2 = 8.765

k=4: y[4] = -0.5(8.765) + 0.4(-6.57) + 2u[3] - 2u[2] = -4.3825 - 2.628 - 2 - 2 = -11.0105

k=5: y[5] = -0.5(-11.0105) + 0.4(8.765) + 2u[4] - 2u[3] = 5.50525 + 3.506 + 2 + 2 = 13.01125

**y[5] ≈ 13.01**

**Topic:**
Difference equations with initial conditions

### Q2-342

**Question:**
A two-state plant with state $x=(x_{1},x_{2})$ and input $u$ obeys
$$
\dot x_{1}=0.5x_{1}-3x_{2},\qquad \dot x_{2}=2x_{1}-3x_{2}+u
$$
so $\dot x=Ax+Bu$ with $B=(0,1)^{T}$. It is controlled by state feedback $u=-Kx$ with $K=(1,\alpha)$, that is $u=-x_{1}-\alpha x_{2}$, where $\alpha$ is real. The closed loop is stable when both eigenvalues of $A-BK$ have negative real part. The set of $\alpha$ giving a stable closed loop is an open interval $(\alpha_{1},\alpha_{2})$. Give the exact ordered pair $(\alpha_{1},\alpha_{2})$.

**Model answer:**
$(\alpha_1,\alpha_2)=\left(-\tfrac52,\;3\right)$

**Closed-loop matrix.** With $u=-x_1-\alpha x_2$, the second row of $A-BK$ becomes $(2-1,\;-3-\alpha)$:

$$
A-BK=\begin{pmatrix}0.5 & -3\\ 1 & -3-\alpha\end{pmatrix}
$$

**Stability conditions.** For a 2×2 matrix, both eigenvalues have negative real part exactly when the trace is negative and the determinant is positive.

- Trace: $0.5-3-\alpha=-2.5-\alpha<0$, so $\alpha>-\tfrac52$.
- Determinant: $0.5(-3-\alpha)+3=1.5-0.5\alpha>0$, so $\alpha<3$.

Both conditions together give the open interval $\left(-\tfrac52,\,3\right)$.

**Topic:**
Stabilizing state-feedback gain interval

### Q2-343

**Question:**
A servo has $\dot x=-x+26u$, $\dot w=w+u$, $y=x$, and $u=r-y$. At zero initial state a unit step reference gives finite DC tracking gain. For the same unit step and zero initial state, does the unmeasured state $w(t)$ remain bounded? Answer yes or no.

**Model answer:**
**No.** The state w(t) grows without bound.

With u = r − y = 1 − x, the x-loop becomes ẋ = −27x + 26, which is stable. So x(t) = (26/27)(1 − e^{−27t}), and the DC tracking gain is finite at 26/27.

The control signal is then u(t) = 1 − x(t) = 1/27 + (26/27)e^{−27t}. It is positive and tends to 1/27, not to zero.

The w-state is driven by this u through ẇ = w + u, which has an unstable pole at +1. At zero initial state,

w(t) = ∫₀ᵗ e^{t−s} u(s) ds,

and since u(s) > 0 and u(s) → 1/27, w(t) grows like e^t (roughly (1/27)(e^t − 1) plus a positive transient term).

The unstable mode w does not affect y, so it is hidden from the output. The output looks well behaved while w diverges.

**Topic:**
Hidden mode in a DC servo

### Q2-344

**Question:**
Between updates a scalar tracking error decays exponentially, halving every 5 s. At $t=5k$ let $e_k$ denote the error just before the update. The update instantaneously subtracts $g e_{k-1}$ from that error, after which exponential decay resumes. Choose $g>0$ for a repeated real discrete-time closed-loop pole. Give $g$ exactly.

**Model answer:**
**g = 1/8**

Between updates the error halves over 5 s, so the decay factor per step is 1/2. The update at t = 5k subtracts g·e_{k-1} from e_k, and the result then decays:

e_{k+1} = ½ (e_k − g e_{k-1})

The characteristic equation is

z² − ½ z + g/2 = 0.

A repeated real pole requires the discriminant to vanish:

(½)² − 4·(g/2) = ¼ − 2g = 0, so g = 1/8.

The double pole is then at z = 1/4.

**Topic:**
Sampled servo with a delayed update

### Q2-345

**Question:**
A mass obeys $5\ddot x+\dot x+125x=u$, with no force other than the spring, passive damper, and actuator represented here. The actuator obeys $\dot u+u=-k\dot x$. Give all real $k$ for which every internal pole has strictly negative real part.

**Model answer:**
Take Laplace transforms with zero initial conditions:

(5s² + s + 125)X = U, and (s+1)U = -k s X.

Substituting gives (s+1)(5s² + s + 125) + k s = 0.

Expanding:
(s+1)(5s² + s + 125) = 5s³ + s² + 125s + 5s² + s + 125 = 5s³ + 6s² + 126s + 125.

Adding ks gives the characteristic polynomial:

5s³ + 6s² + (126 + k)s + 125 = 0.

**Routh–Hurwitz conditions** for a₃s³ + a₂s² + a₁s + a₀ with a₃ = 5, a₂ = 6, a₁ = 126 + k, a₀ = 125:

- All coefficients must be positive: 126 + k > 0, so k > −126.
- a₂a₁ > a₃a₀: 6(126 + k) > 625, so 126 + k > 104.1667, which gives k > −21.8333.

The second condition is the binding one: k > −131/6.

Check: 625/6 = 104.1667, and 126 − 104.1667 = 21.8333 = 131/6. ✓.

At k = −131/6 the polynomial has a pair of roots on the imaginary axis, so the boundary is excluded.

**Answer: k > −131/6 ≈ −21.83**

**Topic:**
Active damping with actuator lag

### Q2-346

**Question:**
Two stable, strictly proper causal servo elements have unit DC gains and finite first impulse-response moments of 5 s and 7 s. Cascade them in the forward path of an internally stable unity negative feedback loop. Assuming the closed-loop impulse response $h$ has an absolutely integrable first moment, give the exact normalized mean lag $\int_0^\infty t h(t)\,dt / \int_0^\infty h(t)\,dt$.

**Model answer:**
**Mean lag = 6 s**

Let G₁ and G₂ be the two elements, with impulse responses g₁ and g₂. The unit DC gains give Gᵢ(0) = ∫gᵢ dt = 1. The first moments give Gᵢ′(0) = −∫t gᵢ dt, so G₁′(0) = −5 and G₂′(0) = −7.

**Loop transfer function.** Let L = G₁G₂. Then

- L(0) = 1
- L′(0) = G₁′(0)G₂(0) + G₁(0)G₂′(0) = −5 − 7 = −12

**Closed loop.** With unity negative feedback, T = L/(1+L), so

- T(0) = 1/(1+1) = 1/2
- T′(s) = L′/(1+L)², so T′(0) = −12/4 = −3

**Normalized mean lag.** Since H(s) = T(s), we have ∫h dt = T(0) and ∫t h dt = −T′(0). The ratio is

∫t h dt / ∫h dt = −T′(0)/T(0) = 3/(1/2) = **6 s**

The closed-loop DC gain is 1/2 rather than 1, which is why the lag is not simply 5 + 7 = 12.

**Topic:**
Closed-loop first moment

### Q2-347

**Question:**
For unity negative feedback with $L(s)=K(s+z)/[s(s+10)]$, find the ordered pair $(K,z)$ of positive real design parameters for which the closed-loop characteristic polynomial has a repeated root at $s=-8$. Give exact values.

**Model answer:**
Characteristic polynomial: s(s+10) + K(s+z) = s² + (10+K)s + Kz.

A repeated root at s = −8 means the polynomial equals (s+8)² = s² + 16s + 64.

Matching coefficients:
- 10 + K = 16, so K = 6
- Kz = 64, so z = 64/6 = 32/3

**(K, z) = (6, 32/3)**

**Topic:**
Repeated root with a movable zero

### Q2-348

**Question:**
For an internally stable unity negative feedback loop, $T=L/(1+L)$. At $\omega=4$ rad/s, $L(j\omega)=j$, $d\log |L(j\omega)|/d\omega=3$ s (natural logarithm), and the derivative of its continuously unwrapped phase is $-5$ s. Give the exact group delay $-d\arg T(j\omega)/d\omega$ at this frequency.

**Model answer:**
**Group delay = 4 s**

Write ln L = ln|L| + j·arg L. At ω = 4 the given derivatives give

d(ln L)/dω = 3 − 5j.

Since arg T = arg L − arg(1+L), we need the phase derivative of 1+L:

d ln(1+L)/dω = L′/(1+L) = [L/(1+L)]·(d ln L/dω).

With L = j, L/(1+L) = j/(1+j) = (1+j)/2. Then

(1+j)/2 · (3 − 5j) = (3 − 5j + 3j + 5)/2 = 4 − j.

The imaginary part is the phase derivative, so d arg(1+L)/dω = −1 rad/s.

Therefore

d arg T/dω = −5 − (−1) = −4 s,

and the group delay is −d arg T/dω = **4 s**.

**Topic:**
Group delay through a feedback loop

### Q2-349

**Question:**
Let $P(s)=p/(s+p)$ with $p>0$, $y=P u$, and $u=3(r-y-n)$ where $n$ is additive measurement noise. At $r=0$ require the squared magnitude of the noise-to-output transfer at 15 rad/s to be at most one tenth of its own squared DC magnitude. Give the full admissible range of $p$ in rad/s.

**Model answer:**
Setup: y = P u, u = 3(r − y − n). With r = 0: y = −3P(y + n), so y(1+3P) = −3P n.

T_n(s) = −3P/(1+3P). With P = p/(s+p):

3P/(1+3P) = 3p/(s+p+3p) = 3p/(s+4p).

So |T_n(jω)|² = 9p²/(ω²+16p²).

DC: 9p²/(16p²) = 9/16.

Condition at ω = 15:
9p²/(225+16p²) ≤ (1/10)(9/16)
p²/(225+16p²) ≤ 1/160
160p² ≤ 225 + 16p²
144p² ≤ 225
p ≤ 15/12 = 1.25

Since p > 0, the admissible range is:

**0 < p ≤ 1.25 rad/s**

**Topic:**
Sensor-noise attenuation with feedback

### Q2-350

**Question:**
A primary mass and an auxiliary mass obey $2\ddot x=-3x-k(x-z)-\dot x+f$ and $\ddot z=k(x-z)-2\dot x$. The velocity feedback terms use the primary velocity only. At initial rest choose $k>0$ to give the reduced transfer $X/F$ a zero at $s=5j$. Give all such $k$ exactly.

**Model answer:**
**k = 25** is the only value.

Take Laplace transforms with zero initial conditions:

- Auxiliary mass: (s² + k)Z = (k − 2s)X, so Z = (k − 2s)X/(s² + k).
- Primary mass: (2s² + s + 3 + k)X − kZ = F.

Substituting Z gives

X/F = (s² + k) / [(2s² + s + 3 + k)(s² + k) − k(k − 2s)].

The numerator is s² + k, so a zero at s = 5j requires k = 25.

To confirm the zero is not cancelled, evaluate the denominator at s = 5j with k = 25. The first product vanishes because s² + k = 0, leaving −25(25 − 10j) ≠ 0. The zero therefore survives in the reduced transfer function.

**k = 25**

**Topic:**
Active vibration absorber antiresonance

### Q2-351

**Question:**
A discrete-time observer error satisfies $e[k+1]=(A-LC)e[k]$ with $A=\operatorname{diag}(5,7)$, $C=(1,1)$ and $L=(\ell,-2\ell)^T$ for real $\ell$. Find all real $\ell$ for which the causal estimation error tends to zero for every initial error.

**Model answer:**
**Answer: −12 < ℓ < −34/3**

**Error matrix.** With L = (ℓ, −2ℓ)ᵀ and C = (1, 1),

A − LC = diag(5, 7) − [[ℓ, ℓ], [−2ℓ, −2ℓ]] = [[5−ℓ, −ℓ], [2ℓ, 7+2ℓ]].

Its trace is T = 12 + ℓ. Its determinant is D = (5−ℓ)(7+2ℓ) + 2ℓ² = 35 + 3ℓ.

**Stability condition.** The error tends to zero for every initial error exactly when both eigenvalues of A − LC lie strictly inside the unit circle. For the characteristic polynomial z² − Tz + D, the Jury conditions are:

- |D| < 1, so |35 + 3ℓ| < 1, which gives −12 < ℓ < −34/3.
- 1 − T + D > 0, so 24 + 2ℓ > 0, which gives ℓ > −12.
- 1 + T + D > 0, so 48 + 4ℓ > 0, which gives ℓ > −12.

The first condition already implies the other two, so the set of stabilizing gains is

**ℓ ∈ (−12, −34/3)**, i.e. about −12 < ℓ < −11.33.

**Topic:**
Causal observer error dynamics

### Q2-352

**Question:**
In normalized units $\dot h=u^2-h$. At $h=36$ the nominal actuator alternates between $+6$ for the first half of each 2 s period and $-6$ for the other half. During both halves the perturbation law is $\delta u=-2\delta h$, with continuous level and fixed switching times. Give the exact one-period multiplier $\delta h(2)/\delta h(0)$ of the linearization for a nonzero initial perturbation.

**Model answer:**
The one-period multiplier is **e⁻²** (about 0.135).

**Nominal trajectory.** With u = ±6, u² = 36, so ḣ = 36 − h = 0 at h = 36. The nominal state stays at h = 36 in both halves, and only the sign of u changes.

**Linearization.** The perturbation obeys

δḣ = 2u δu − δh.

Substituting δu = −2δh gives

δḣ = (−4u − 1) δh.

- First half (u = +6, 1 s): the rate is −24 − 1 = −25, so the factor is e⁻²⁵.
- Second half (u = −6, 1 s): the rate is +24 − 1 = +23, so the factor is e²³.

**Multiplier.** The level is continuous and the switching times are fixed, so there is no jump term. The two factors multiply:

δh(2)/δh(0) = e⁻²⁵ · e²³ = **e⁻²**

**Topic:**
Tank servo periodic linearization

### Q2-353

**Question:**
Two disks obey $\ddot\theta_1=-12(\theta_1-\theta_2)+u$ and $3\ddot\theta_2=12(\theta_1-\theta_2)-u$. An internal actuator applies $u=-3(\dot\theta_1-\dot\theta_2)$. With both angles measured relative to an inertial frame, is the origin of the full four-state autonomous system Lyapunov stable? Answer yes or no.

**Model answer:**
**No.**

Let δ = θ₁ − θ₂. Substituting u = −3δ̇ into the two equations gives:

- **Relative motion:** δ̈ = −16δ − 4δ̇. Its characteristic equation is s² + 4s + 16 = 0, so s = −2 ± j2√3. This mode is asymptotically stable.
- **Center-of-mass motion:** adding the two equations gives θ̈₁ + 3θ̈₂ = 0. So θ₁ + 3θ₂ has constant velocity, and the system has a double eigenvalue at s = 0 with a Jordan block.

The double zero eigenvalue means a small initial velocity, such as θ̇₁ = θ̇₂ = ε, produces a drift θ₁ = θ₂ = εt that grows without bound. The system has a whole line of equilibria (θ₁ = θ₂ = c with zero velocities), and the origin is not stable in the sense of Lyapunov.

**Topic:**
Internal versus relative torsional motion

### Q2-354

**Question:**
A spring of stiffness 6 joins a wall to a massless junction at displacement $z$. A spring of stiffness 3 joins the junction to a mass of 0.5 at displacement $x$. An actuator exerts force $k x$ on the junction relative to ground, positive in the same direction as $x$ and $z$. A ground damper exerts $-\dot x$ on the mass. Give all real $k$ for which the zero equilibrium is asymptotically stable.

**Model answer:**
**Answer: all real k < 6.**

**Junction (massless).** The net force on it must be zero:

−6z + 3(x − z) + kx = 0, so z = (3 + k)x / 9.

**Mass.** The spring force on the mass is −3(x − z), and the damper gives −ẋ:

0.5 ẍ + ẋ + 3(x − z) = 0.

Substituting the junction result gives x − z = (6 − k)x / 9, so

0.5 ẍ + ẋ + ((6 − k)/3) x = 0, or ẍ + 2ẋ + (2(6 − k)/3) x = 0.

**Stability.** For a second-order system, the zero equilibrium is asymptotically stable exactly when all coefficients are positive. The damping coefficient 2 is already positive. The stiffness term requires (6 − k)/3 > 0, so k < 6.

At k = 6 there is a zero eigenvalue, so the equilibrium is not asymptotically stable. For k > 6 the stiffness term is negative, giving a positive real root.

**k < 6**

**Topic:**
Massless junction under feedback

### Q2-355

**Question:**
For $P(s)=1/(s+2)$, define $y=P(d+u)$ and $u=-ky$. Let $d$ be a unit impulse from initial rest. Among real gains giving internal asymptotic stability, choose the unique $k$ minimizing $\int_0^\infty(y(t)^2+u(t)^2)\,dt$. Give the exact gain.

**Model answer:**
**k = √5 − 2 ≈ 0.236**

With u = −ky, the plant gives y′ = −2y + d + u = −(2+k)y + d.

A unit impulse from rest sets y(0⁺) = 1, so y(t) = e^{−(2+k)t} and u(t) = −k e^{−(2+k)t}.

Internal asymptotic stability requires 2 + k > 0, that is k > −2.

The cost is

∫₀^∞ (y² + u²) dt = (1 + k²) ∫₀^∞ e^{−2(2+k)t} dt = (1 + k²) / (2(k+2)).

Setting the derivative with respect to k to zero gives 2k(k+2) − (1 + k²) = 0, which simplifies to k² + 4k − 1 = 0. The roots are k = −2 ± √5.

The root −2 − √5 violates k > −2, so the only admissible root is k = √5 − 2. The cost tends to infinity as k → −2⁺ and as k → ∞, so this stationary point is the minimizer.

**Topic:**
Impulse energy with actuator feedback

### Q2-356

**Question:**
In causal discrete time let $H(z)=(z+1)/(z^2-z/2)$ and close unity negative feedback with forward transfer $H$. From initial rest, does the ordinary series $\sum_{k=0}^\infty t[k]$ converge, where $t[k]$ is the closed-loop reference-to-output impulse response? Answer yes or no; ordinary convergence is meant even if an Abel limit exists.

**Model answer:**
**No.** The series does not converge in the ordinary sense.

The closed-loop transfer function is

T(z) = H/(1+H) = (z+1)/(z² − z/2 + z + 1) = (z+1)/(z² + z/2 + 1).

The denominator's roots have product 1 and are complex conjugates, so they lie on the unit circle at z = e^{±jθ} with cos θ = −1/4. The numerator's zero at z = −1 does not cancel either pole, since the denominator there is 1.5.

The impulse response is therefore a sinusoid of constant amplitude, t[k] ≈ A·cos(θk + φ) with A ≠ 0. Since t[k] does not tend to 0, the series Σt[k] cannot converge. An Abel limit exists, T(1) = 2/2.5 = 0.8, but it does not give ordinary convergence.

**Topic:**
Feedback impulse summability at the unit circle

### Q2-357

**Question:**
The straight-line (asymptotic) Bode magnitude plot of a loop transfer function, in dB versus $\log_{10}\omega$ with $\omega$ in rad/s, is flat at $40$ dB for $\omega\leq 1$; then has slope $-20$ dB/decade from $1$ to $5$ rad/s; then slope $-40$ dB/decade from $5$ to $50$ rad/s; then slope $-60$ dB/decade above $50$ rad/s. At what frequency does this straight-line plot cross $0$ dB? Give $\omega$ in rad/s to 4 significant figures.

**Model answer:**
Starting at 40 dB for ω ≤ 1 rad/s:

- From ω = 1 to 5: slope −20 dB/dec, so the drop is 20·log₁₀(5) = 20(0.69897) = 13.979 dB. The level at ω = 5 is 26.021 dB.
- From ω = 5 to 50: slope −40 dB/dec over one decade, so the drop is 40 dB. The level at ω = 50 would be −13.979 dB, which is below 0 dB. The crossing therefore occurs within this segment.

Within the segment from 5 rad/s, the level reaches 0 dB after dropping 26.021 dB:

log₁₀(ω/5) = 26.021/40 = 0.650515

ω = 5 · 10^0.650515

10^0.650515 = 10^0.65 · 10^0.000515 ≈ 4.46684 · 1.001187 ≈ 4.47214

(Check: 10^0.65 = 4.466836; times 1.001187 gives 4.472138.)

So ω = 5 · 4.47214 = 22.3607

This equals 10√5 = 22.36. Check: 26.021/40 = 0.65052, and log₁₀(√5·... ) is consistent, since ω² = 25·10^(1.30103) = 25·20 = 500, so ω = √500 = 22.36.

**ω ≈ 22.36 rad/s**

**Topic:**
Asymptotic Bode magnitude

### Q2-358

**Question:**
A three-state system with scalar input $u$ obeys
$$
\dot x_{1}=2x_{1}-3x_{2}-3x_{3}-2u,\quad \dot x_{2}=2x_{1}-x_{2}-2x_{3}+2u,\quad \dot x_{3}=-2x_{1}-2x_{2}+2x_{3}-2u
$$
Writing it as $\dot x=Ax+Bu$ with $x=(x_{1},x_{2},x_{3})$, is the pair $(A,B)$ controllable? Answer true or false.

**Model answer:**
**True.** The pair (A, B) is controllable.

With A = [[2, −3, −3], [2, −1, −2], [−2, −2, 2]] and B = (−2, 2, −2)ᵀ:

- B = (−2, 2, −2)ᵀ
- AB = (−4, −2, −4)ᵀ
- A²B = (10, 2, 4)ᵀ

The controllability matrix [B AB A²B] is

| −2 | −4 | 10 |
|----|----|----|
| 2 | −2 | 2 |
| −2 | −4 | 4 |

Expanding along the first row:

det = −2(−8 + 8) + 4(8 + 4) + 10(−8 − 4) = 0 + 48 − 120 = −72 ≠ 0.

The matrix has full rank 3, so the system is controllable.

**Topic:**
Controllability test

### Q2-359

**Question:**
An autonomous two-state system obeys $\dot x_{1}=-3x_{1}-3x_{2}$ and $\dot x_{2}=-3x_{1}-4x_{2}$, and it is measured through the single output $y=x_{1}+c\,x_{2}$, where $c$ is a real constant. Find the positive value of $c$ for which the system is not observable from $y$. Give $c$ exactly.

**Model answer:**
**c = (1 + √37)/6 ≈ 1.18**

The system is unobservable when the observability matrix is singular. Here A = [[−3, −3], [−3, −4]] and C = [1, c].

CA = [−3 − 3c, −3 − 4c]

The observability matrix is

O = [[1, c], [−3 − 3c, −3 − 4c]]

and its determinant is

det O = (−3 − 4c) − c(−3 − 3c) = 3c² − c − 3.

Setting 3c² − c − 3 = 0 gives c = (1 ± √37)/6. The positive root is c = (1 + √37)/6.

**Topic:**
Observability condition on a parameter

### Q2-360

**Question:**
A closed loop with gain $K$ has characteristic polynomial
$$
s^{3}+2s^{2}+(5+K)s+(3K-4)
$$
It is called stable when every root has negative real part. The set of real $K$ giving a stable closed loop is an open interval $(K_{1},K_{2})$. Give the exact ordered pair $(K_{1},K_{2})$.

**Model answer:**
Apply the Routh–Hurwitz conditions to s³ + a₂s² + a₁s + a₀ with a₂ = 2, a₁ = 5+K, a₀ = 3K−4.

Conditions for stability:
1. a₀ > 0: 3K − 4 > 0, so K > 4/3.
2. a₁ > 0: K > −5, which is already implied by K > 4/3.
3. a₂a₁ > a₀: 2(5+K) > 3K − 4, so 10 + 2K > 3K − 4, so K < 14.

So the stable range is 4/3 < K < 14.

**(K₁, K₂) = (4/3, 14)**

**Topic:**
Routh-Hurwitz gain window

### Q2-361

**Question:**
For the loop transfer function
$$
L(s)=\dfrac{K(s+a)}{s^{2}(s+2a)(s+7a)}
$$
with $K>0$ and a positive constant $a$, find the real-axis point where the root-locus asymptotes intersect (the asymptote centroid). Give it as a simplified expression in $a$.

**Model answer:**
Poles: 0, 0, −2a, −7a (sum = −9a). Zero: −a. 

Number of poles n = 4, zeros m = 1, so n − m = 3 asymptotes.

Centroid = (Σpoles − Σzeros)/(n − m) = (−9a − (−a))/3 = −8a/3.

**Centroid: σ = −8a/3**

**Topic:**
Root-locus asymptotes

### Q2-362

**Question:**
A designer wants a closed loop that behaves as a standard second-order system (two complex poles, no zeros, unit DC gain) and whose unit step response overshoots its final value by exactly 3 percent. What damping ratio $\zeta$ must the closed-loop poles have? Give $\zeta$ to 4 significant figures.

**Model answer:**
**ζ ≈ 0.7448**

For a standard second-order system, the percent overshoot is

$$
M_p = \exp\!\left(-\frac{\pi\zeta}{\sqrt{1-\zeta^2}}\right)
$$

Setting $M_p = 0.03$ gives

$$
\frac{\pi\zeta}{\sqrt{1-\zeta^2}} = -\ln(0.03) = 3.5066
$$

Solving for ζ:

$$
\zeta = \frac{|\ln M_p|}{\sqrt{\pi^2 + \ln^2 M_p}} = \frac{3.5066}{\sqrt{9.8696 + 12.2959}} = \frac{3.5066}{4.7080} \approx 0.7448
$$

**Topic:**
Transient specifications

### Q2-363

**Question:**
Consider the loop transfer function $L(s)=\dfrac{K}{s(s+8)}$ used in unity negative feedback, with gain $K>0$. Claim: for every $K>0$ the phase margin of this loop is positive. Is the claim true or false? Answer true or false.

**Model answer:**
**True.**

L(jω) = K / (jω(jω+8)), so its phase is −90° − arctan(ω/8). This phase is always strictly greater than −180° for finite ω, approaching −180° only as ω → ∞.

At the gain crossover frequency ω_c, where |L(jω_c)| = 1, ω_c is finite for any K > 0, since |L| decreases monotonically from ∞ to 0. The phase margin is therefore

PM = 180° − 90° − arctan(ω_c/8) = 90° − arctan(ω_c/8) = arctan(8/ω_c),

which is strictly positive for every K > 0. The closed loop is stable for all K > 0.

**Topic:**
Phase margin of type-1 loops

### Q2-364

**Question:**
A sampled-data closed loop has characteristic polynomial $z^{2}-0.2z-0.5$. The discrete closed loop is stable when both roots lie strictly inside the unit circle. Is this closed loop stable? Answer true or false.

**Model answer:**
**True.**

The roots are z = (0.2 ± √(0.04 + 2))/2 = (0.2 ± 1.428)/2, so z ≈ 0.814 and z ≈ −0.614. Both have magnitude less than 1, so they lie strictly inside the unit circle.

The Jury test agrees:
- |a₀| = 0.5 < 1
- p(1) = 1 − 0.2 − 0.5 = 0.3 > 0
- p(−1) = 1 + 0.2 − 0.5 = 0.7 > 0

The closed loop is stable.

**Topic:**
Discrete-time stability test

### Q2-365

**Question:**
A unity-feedback servo has a type-1 loop with velocity error constant $K_{v}=2$ per second. A lag compensator $C(s)=\dfrac{s+z_{c}}{s+p_{c}}$ with its zero at $z_{c}=0.4$ rad/s is inserted in series, and nothing else changes. Choose the pole $p_{c}>0$ so that the new velocity error constant is exactly 3 times the old one. Give $p_{c}$ in rad/s as an exact number.

**Model answer:**
**p_c = 2/15 rad/s ≈ 0.133 rad/s**

Because the loop is type 1, the compensator changes K_v only through its DC gain:

K_v,new = K_v · C(0) = K_v · z_c / p_c

Setting this equal to 3K_v gives z_c / p_c = 3, so

p_c = z_c / 3 = 0.4 / 3 = 2/15 rad/s.

This gives K_v,new = 2 · 3 = 6 s⁻¹. The pole is below the zero (p_c < z_c), as expected for a lag compensator.

**Topic:**
Lag compensator design

### Q2-366

**Question:**
A voltage source $v_{s}(t)$ drives a single series loop containing a resistor $R$, an inductor $L$ and a capacitor $C$ (all positive constants). With zero initial conditions, find the transfer function $V_{o}(s)/V_{s}(s)$, where $v_{o}$ is the voltage across the capacitor. Give it as a single simplified rational expression in $s$, $R$, $L$ and $C$.

**Model answer:**
For a series RLC loop, the same current I(s) flows through all three elements, and the output is taken across the capacitor.

**Loop equation (zero initial conditions):**

V_s(s) = (R + sL + 1/(sC)) I(s)

**Output voltage:**

V_o(s) = I(s)/(sC)

**Transfer function:**

V_o(s)/V_s(s) = [1/(sC)] / [R + sL + 1/(sC)]

Multiplying numerator and denominator by sC gives:

**V_o(s)/V_s(s) = 1 / (LC s² + RC s + 1)**

Equivalently, this is (1/(LC)) / (s² + (R/L)s + 1/(LC)).

**Topic:**
Electrical system modeling

### Q2-367

**Question:**
A plant $G(s)=\dfrac{K}{s+6}$, with $K$ a positive constant, is placed in a negative feedback loop whose sensor has transfer function $H(s)=\dfrac{1}{s+1}$, so the controller input is $r-y_{m}$ with $Y_{m}(s)=H(s)Y(s)$ and $Y(s)=G(s)(R(s)-Y_{m}(s))$. Find the closed-loop transfer function $Y(s)/R(s)$ as a single rational expression in $s$ and $K$, with the denominator expanded as a polynomial in $s$.

**Model answer:**
The loop equations are:

Y = G(R − H·Y), so Y(1 + GH) = G·R

Therefore

Y/R = G / (1 + GH)

Substituting G = K/(s+6) and H = 1/(s+1):

GH = K / [(s+6)(s+1)]

Y/R = [K/(s+6)] / [1 + K/((s+6)(s+1))]

Multiplying numerator and denominator by (s+6)(s+1):

**Y(s)/R(s) = K(s+1) / [(s+6)(s+1) + K] = K(s+1) / (s² + 7s + 6 + K)**

**Topic:**
Closed-loop transfer function with sensor dynamics

### Q2-368

**Question:**
A scalar system with constant input obeys $\dot x=-7x+x^{2}+1$. It has two real equilibria. Consider the smaller of the two. Is it asymptotically stable or unstable? Answer with exactly one of: asymptotically stable, unstable.

**Model answer:**
Setting f(x) = x² − 7x + 1 = 0 gives the equilibria x = (7 ± √45)/2, so the smaller one is x = (7 − √45)/2 ≈ 0.146.

The derivative is f′(x) = 2x − 7. At the smaller equilibrium, f′ = 2(0.146) − 7 = −√45 ≈ −6.71, which is negative.

**asymptotically stable**

**Topic:**
Equilibrium stability of a nonlinear system

### Q2-369

**Question:**
A system has transfer function $G(s)=\dfrac{0.25s+1}{0.5s+1}$ with time in seconds. From zero initial conditions it receives a unit step input at $t=0$. Find its output $y(t)$ for $t>0$ as an exact expression in $t$.

**Model answer:**
Y(s) = G(s)/s = (0.25s+1)/(s(0.5s+1)).

Partial fractions: 1/s·(0.25s+1)/(0.5s+1) = A/s + B/(0.5s+1).

- A = G(0) = 1.
- Write (0.25s+1) = A(0.5s+1) + B·s. With A = 1: 0.25s + 1 = 0.5s + 1 + Bs, so B = −0.25.

Y(s) = 1/s − 0.25/(0.5s+1) = 1/s − 0.5/(s+2).

Inverse transform:

**y(t) = 1 − 0.5·e^(−2t), for t > 0**

Check: y(0⁺) = 0.5, which matches the direct feedthrough G(∞) = 0.25/0.5 = 0.5. The final value is 1, which matches G(0) = 1.

**Topic:**
First-order step response with a zero

### Q2-370

**Question:**
The loop transfer function $L(s)=\dfrac{K}{s(s+1)(s+5)}$, with $K>0$, is used in unity negative feedback. Two requirements must both hold: the closed loop must be stable (every closed-loop pole with negative real part), and the steady-state error to a unit ramp reference must be at most 0.5. The gains meeting both requirements are exactly those with $K_{1}\leq K<K_{2}$. Give the exact ordered pair $(K_{1},K_{2})$.

**Model answer:**
Characteristic equation: s(s+1)(s+5) + K = s³ + 6s² + 5s + K = 0.

**Stability (Routh):** Stability requires K > 0 and 6·5 > K, so 0 < K < 30.

**Ramp error:** The velocity constant is K_v = lim s→0 of sL(s) = K/5. The steady-state error is e_ss = 1/K_v = 5/K. Requiring 5/K ≤ 0.5 gives K ≥ 10.

Both conditions together give 10 ≤ K < 30.

**(K₁, K₂) = (10, 30)**

**Topic:**
Steady-state error and stability trade-off

### Q2-371

**Question:**
Does every root of $s^{4}+4s^{3}+9s^{2}+10s+1$ have negative real part? Answer true or false.

**Model answer:**
**True.**

Apply the Routh–Hurwitz test to s⁴ + 4s³ + 9s² + 10s + 1:

| Row | Entries |
|---|---|
| s⁴ | 1, 9, 1 |
| s³ | 4, 10 |
| s² | (4·9 − 1·10)/4 = 6.5, (4·1 − 0)/4 = 1 |
| s¹ | (6.5·10 − 4·1)/6.5 ≈ 9.38 |
| s⁰ | 1 |

The first column (1, 4, 6.5, 9.38, 1) is all positive, so there are no sign changes. That means every root has a negative real part.

**Topic:**
Routh-Hurwitz decision for a quartic

### Q2-372

**Question:**
For $L(s)=\dfrac{K(s+10)}{s(s+1)}$ with a real constant $K$, find $|L(j\omega)|^{2}$ for $\omega>0$ as a single rational expression in $\omega$ and $K$.

**Model answer:**
For $s=j\omega$:

$$
L(j\omega)=\frac{K(j\omega+10)}{j\omega(j\omega+1)}
$$

Numerator magnitude squared: $K^2(\omega^2+100)$

Denominator magnitude squared: $\omega^2(\omega^2+1)$

$$
|L(j\omega)|^{2}=\frac{K^{2}(\omega^{2}+100)}{\omega^{2}(\omega^{2}+1)}
$$

**Topic:**
Frequency response magnitude

### Q2-373

**Question:**
The plant $P(s)=\dfrac{3}{s}$ (time in seconds) is driven through a zero-order hold and its output is sampled every $T$ seconds by a sampler synchronized with the hold. A discrete proportional controller $u[k]=1.5\,e[k]$ with $e[k]=r[k]-y[k]$ closes the loop. Find the supremum of the sampling periods $T>0$ for which the sampled closed loop is stable. Give it in seconds as an exact number.

**Model answer:**
Discretizing the plant with a zero-order hold gives

P(z) = 3T/(z−1).

With proportional gain K = 1.5, the loop gain is 4.5T/(z−1), so the closed-loop characteristic equation is

z − 1 + 4.5T = 0, which gives z = 1 − 4.5T.

Stability requires |1 − 4.5T| < 1, so 0 < 4.5T < 2, which gives T < 2/4.5 = 4/9.

At T = 4/9 the pole sits at z = −1, which is on the stability boundary, so the loop is not strictly stable there. The supremum is therefore 4/9.

**T_sup = 4/9 s ≈ 0.444 s**

**Topic:**
Sampling period and stability

### Q2-374

**Question:**
A body with heat capacity $C$ receives heating power $P$ and loses heat by convection and radiation: $C\dot T=P-h(T-T_{a})-k(T^{4}-T_{a}^{4})$, where $T$ is its absolute temperature, $T_{a}$ the constant ambient temperature, and $C,h,k>0$. Linearize the model for small deviations about an equilibrium temperature $T_{0}$ and give the time constant of the linearized model, as an expression in $C$, $h$, $k$ and $T_{0}$.

**Model answer:**
Let T = T₀ + δ, where T₀ is an equilibrium with P₀ = h(T₀ − Tₐ) + k(T₀⁴ − Tₐ⁴).

Expanding the right-hand side to first order in δ (and allowing a small change in power, δP):

C δ̇ = δP − [h + 4kT₀³] δ

This is a first-order linear system with the form C δ̇ + (h + 4kT₀³) δ = δP.

**Time constant:**

τ = C / (h + 4kT₀³)

The linearized thermal conductance is h + 4kT₀³, where the 4kT₀³ term comes from linearizing the radiative loss. The equilibrium is always stable because C, h, k > 0 and T₀ > 0.

**Topic:**
Linearization of a thermal model

### Q2-375

**Question:**
For the system $\dot x_{1}=-x_{1}+3x_{2}$, $\dot x_{2}=-3x_{1}-x_{2}^{3}$, consider $V(x)=x_{1}^{2}+x_{2}^{2}$. Claim: the time derivative $\dot V$ along trajectories is negative definite on a neighborhood of the origin (negative at every nonzero point of that neighborhood). Is the claim true or false? Answer true or false.

**Model answer:**
Compute V̇ = 2x₁ẋ₁ + 2x₂ẋ₂ = 2x₁(−x₁ + 3x₂) + 2x₂(−3x₁ − x₂³) = −2x₁² + 6x₁x₂ − 6x₁x₂ − 2x₂⁴ = −2x₁² − 2x₂⁴.

This is zero only when x₁ = 0 and x₂ = 0, and negative at every other point. So V̇ is negative definite everywhere, including on any neighborhood of the origin.

**True**

**Topic:**
Lyapunov function check

### Q2-376

**Question:**
A system with transfer function $G(s)=\dfrac{1(s+1)}{(s+3)(s+6)}$ (time in seconds) starts from zero initial conditions and receives a unit impulse at $t=0$. Find its output $g(t)$ for $t>0$ as an exact expression in $t$.

**Model answer:**
Partial fractions of G(s) = (s+1)/((s+3)(s+6)):

- Residue at s = −3: (−3+1)/(−3+6) = −2/3
- Residue at s = −6: (−6+1)/(−6+3) = 5/3

So G(s) = (−2/3)/(s+3) + (5/3)/(s+6).

Check: (−2/3)(s+6) + (5/3)(s+3) = (3s + 3)/3 = s+1 ✓.

The impulse response is the inverse Laplace transform:

**g(t) = −(2/3)e^(−3t) + (5/3)e^(−6t),  t > 0**

**Topic:**
Inverse Laplace transform

### Q2-377

**Question:**
A closed loop is to behave as a standard second-order system $T(s)=\dfrac{\omega_{n}^{2}}{s^{2}+2\zeta\omega_{n}s+\omega_{n}^{2}}$ with damping ratio $\zeta=0.3$, and its $-3$ dB bandwidth (the frequency where $|T(j\omega)|$ first falls to $1/\sqrt{2}$) must be 20 rad/s. Find the required natural frequency $\omega_{n}$ in rad/s. Give it to 4 significant figures.

**Model answer:**
**ωₙ ≈ 13.76 rad/s**

Set |T(jω)|² = 1/2 and solve for the bandwidth in terms of ωₙ. With u = (ω/ωₙ)²:

(1 − u)² + 4ζ²u = 2

This gives the standard result:

ω_BW = ωₙ √(1 − 2ζ² + √(4ζ⁴ − 4ζ² + 2))

For ζ = 0.3:

- 1 − 2ζ² = 0.82
- 4ζ⁴ − 4ζ² + 2 = 1.6724, and its square root is 1.29321
- ω_BW/ωₙ = √(0.82 + 1.29321) = √2.11321 = 1.45369

Then ωₙ = 20 / 1.45369 ≈ 13.758, which rounds to **13.76 rad/s** at 4 significant figures.

**Topic:**
Closed-loop bandwidth specification

### Q2-378

**Question:**
A permanent-magnet DC motor has rotor inertia $J$, viscous friction $b$, armature resistance $R$, inductance $L$ and torque constant equal to back-emf constant $K$, all positive. Its equations are $J\dot\omega+b\omega=Ki$ and $L\dot i+Ri=v-K\omega$, with armature voltage $v$, current $i$ and speed $\omega$. With zero initial conditions, find $\Omega(s)/V(s)$ as a single simplified rational expression.

**Model answer:**
Taking the Laplace transform with zero initial conditions:

- (Js + b)Ω(s) = K I(s)
- (Ls + R)I(s) = V(s) − KΩ(s)

From the first equation, I(s) = (Js + b)Ω(s)/K. Substituting into the second:

(Ls + R)(Js + b)Ω(s)/K = V(s) − KΩ(s)

(Ls + R)(Js + b)Ω(s) + K²Ω(s) = K V(s)

**Ω(s)/V(s) = K / [(Ls + R)(Js + b) + K²] = K / (LJ s² + (Lb + RJ) s + Rb + K²)**

All coefficients are positive, so the second-order denominator has both roots in the left half-plane and the system is stable.

**Topic:**
DC motor modeling

### Q2-379

**Question:**
A motor with rotor inertia $0.002\,\mathrm{kg\,m^{2}}$ drives a pure inertia load of $0.08\,\mathrm{kg\,m^{2}}$ through an ideal, lossless gear with ratio $n$ (the motor turns $n$ times per load turn). Friction and gear inertia are negligible. For a fixed motor torque, which ratio $n>0$ gives the largest load angular acceleration? Give $n$ exactly.

**Model answer:**
Setup: the motor turns n times per load turn, so θ_m = nθ_L. Let J_m = 0.002 and J_L = 0.08.

Torque balance on the motor shaft: T = J_m·α_m + T_load,motor-side, where the load torque reflected to the motor is T_L/n.

Load side: T_L = J_L·α_L, and α_m = n·α_L.

So T = J_m·n·α_L + J_L·α_L/n, which gives

α_L = T / (n·J_m + J_L/n).

To maximize α_L, minimize the denominator n·J_m + J_L/n. Setting the derivative to zero:

J_m − J_L/n² = 0, so n² = J_L/J_m = 0.08/0.002 = 40.

**n = √40 = 2√10 ≈ 6.32**

This is the inertia-matching condition: the load inertia reflected to the motor shaft, J_L/n², equals the rotor inertia J_m.

**Topic:**
Actuator sizing and gearing

### Q2-380

**Question:**
A causal continuous-time LTI system has impulse response $h(t)=\dfrac{\sin(1t)}{t+1}$ for $t\geq 0$ and $h(t)=0$ for $t<0$. Is the system bounded-input bounded-output (BIBO) stable? Answer true or false.

**Model answer:**
BIBO stability requires ∫|h(t)|dt < ∞. Here, ∫₀^∞ |sin t|/(t+1) dt.

Since |sin t| has average value 2/π over each period, the integral behaves like (2/π)∫ dt/(t+1), which diverges logarithmically. More rigorously, over each interval [kπ, (k+1)π], ∫|sin t| dt = 2, and 1/(t+1) ≥ 1/((k+1)π+1), so the sum is at least Σ 2/((k+1)π+1), which diverges like the harmonic series.

So h is not absolutely integrable, and the system is not BIBO stable. (Note that the integral of sin t/(t+1) itself converges conditionally, but this is not sufficient for BIBO stability.)

**False**

**Topic:**
BIBO stability

### Q2-381

**Question:**
The loop $L(s)=\dfrac{K}{s(s+8)}$ is closed with unity negative feedback. The unit step response must overshoot its final value by at most 5 percent. The admissible gains form an interval $0<K\leq K_{\max}$. Find $K_{\max}$ to 4 significant figures.

**Model answer:**
**K_max ≈ 33.60**

The closed-loop characteristic equation is s² + 8s + K = 0, so ωₙ² = K and 2ζωₙ = 8, which gives ζ = 4/√K.

For a standard second-order system with no zeros, the percent overshoot is exp(−πζ/√(1−ζ²)). Requiring at most 5% overshoot gives

ζ ≥ −ln(0.05) / √(π² + ln²(0.05)) = 2.9957 / 4.3410 ≈ 0.6901.

Since ζ decreases as K increases, the limit is

K_max = 16/ζ² = 16/0.47626 ≈ 33.60.

**Topic:**
Transient specification as a gain bound

### Q2-382

**Question:**
Consider the linear system
$$
\dot x_{1}=-4x_{1}-4x_{2}-3x_{3},\quad \dot x_{2}=-x_{1}-x_{2}-4x_{3},\quad \dot x_{3}=-x_{1}+2x_{2}-x_{3}
$$
Is the equilibrium at the origin asymptotically stable? Answer true or false.

**Model answer:**
**True.**

Write the system as ẋ = Ax with

A = [[-4, -4, -3], [-1, -1, -4], [-1, 2, -1]].

- The trace is -6.
- The sum of the principal 2×2 minors is 0 + 1 + 9 = 10.
- The determinant is -39.

The characteristic polynomial is therefore s³ + 6s² + 10s + 39.

For a cubic s³ + a₂s² + a₁s + a₀, the Routh–Hurwitz conditions are that all coefficients are positive and a₂a₁ > a₀. Here all coefficients are positive, and 6·10 = 60 > 39. So all eigenvalues have negative real part, and the origin is asymptotically stable.

**Topic:**
Stability of a linear state equation

### Q2-383

**Question:**
The loop $L(s)=\dfrac{K(s+4)}{s(s+3)}$ with $K>0$ is closed with unity negative feedback. The closed-loop poles are a complex-conjugate (non-real) pair exactly when $K_{1}<K<K_{2}$. Give the exact ordered pair $(K_{1},K_{2})$.

**Model answer:**
Characteristic equation: s(s+3) + K(s+4) = 0, so s² + (3+K)s + 4K = 0.

Discriminant: (3+K)² − 16K = K² + 6K + 9 − 16K = K² − 10K + 9 = (K−1)(K−9).

The poles are complex (non-real) when the discriminant is negative: 1 < K < 9.

**(K₁, K₂) = (1, 9)**

**Topic:**
Root-locus breakaway and break-in gains

### Q2-384

**Question:**
The loop $L(s)=\dfrac{4}{s+3}$ (time in seconds) has a single gain crossover frequency. A pure time delay $e^{-\tau s}$ with $\tau=0.05$ s is inserted in series in the loop. Claim: compared with the loop without delay, $|L(j\omega)|$ decreases at every frequency $\omega>0$. Is the claim true or false? Answer true or false.

**Model answer:**
**False.** A pure time delay has |e^{-jωτ}| = 1 at every frequency, so the magnitude of the loop is unchanged: |L(jω)e^{-jωτ}| = |L(jω)|. The delay only adds phase lag (−ωτ), so |L(jω)| does not decrease at any frequency.

**Topic:**
Effect of time delay on margins

### Q2-385

**Question:**
The plant $P(s)=\dfrac{1}{(s+1)(s+5)}$ is controlled by $C(s)=10+\dfrac{k_{i}}{s}$ in unity negative feedback. The closed loop is stable exactly for $k_{i}$ in an open interval $(k_{1},k_{2})$. Give the exact ordered pair $(k_{1},k_{2})$.

**Model answer:**
Characteristic equation: 1 + C·P = 0 → s(s+1)(s+5) + (10s + k_i) = 0

Expanding: s³ + 6s² + 5s + 10s + k_i = s³ + 6s² + 15s + k_i = 0

Routh-Hurwitz conditions for a cubic s³ + a₂s² + a₁s + a₀:
- All coefficients positive: k_i > 0
- a₂·a₁ > a₀: 6·15 = 90 > k_i

So the closed loop is stable exactly for 0 < k_i < 90.

**(k₁, k₂) = (0, 90)**

**Topic:**
PI tuning limits

### Q2-386

**Question:**
Two tanks are connected in series without interaction: inflow $q_{in}$ enters tank 1, tank 1 drains through a linear outlet into tank 2, and tank 2 drains through its own linear outlet. Tank $i$ has cross-sectional area $A_{i}$ and outlet flow $q_{i}=h_{i}/R_{i}$, with level $h_{i}$, so $A_{1}\dot h_{1}=q_{in}-q_{1}$ and $A_{2}\dot h_{2}=q_{1}-q_{2}$. With zero initial conditions, find the transfer function from $q_{in}$ to the level $h_{2}$ as a simplified expression in $s$, $A_{1}$, $A_{2}$, $R_{1}$, $R_{2}$.

**Model answer:**
Taking Laplace transforms with zero initial conditions:

**Tank 1:** A₁s H₁(s) = Q_in(s) − H₁(s)/R₁, so

H₁(s) = R₁ Q_in(s) / (A₁R₁s + 1), and Q₁(s) = H₁(s)/R₁ = Q_in(s) / (A₁R₁s + 1).

**Tank 2:** A₂s H₂(s) = Q₁(s) − H₂(s)/R₂, so

H₂(s) = R₂ Q₁(s) / (A₂R₂s + 1).

**Combined (non-interacting, since q₁ depends only on h₁):**

$$
\frac{H_2(s)}{Q_{in}(s)}=\frac{R_2}{(A_1R_1 s+1)(A_2R_2 s+1)}
$$

Expanded form: R₂ / (A₁A₂R₁R₂ s² + (A₁R₁ + A₂R₂) s + 1).

**Topic:**
Fluid system modeling

### Q2-387

**Question:**
A mass of 0.2 kg rests on a frictionless surface and is attached to a wall by a linear spring. Choose the spring stiffness $k$ (in N/m) so that the free, undamped oscillation has frequency 0.5 hertz (cycles per second). Give $k$ exactly, in terms of $\pi$ if needed.

**Model answer:**
Frequency f = 0.5 Hz, so angular frequency ω = 2πf = π rad/s.

Since ω = √(k/m), k = mω² = 0.2·π².

**k = 0.2π² = π²/5 N/m ≈ 1.97 N/m**

**Topic:**
Natural frequency specification

### Q2-388

**Question:**
Classify $G(s)=\dfrac{s + 6}{s^{2} + 12 s + 36}$ as strictly proper, proper but not strictly proper, or improper (after cancelling any common factors). Answer with exactly one of: strictly proper, proper but not strictly proper, improper.

**Model answer:**
Cancelling the common factor: s² + 12s + 36 = (s + 6)², so G(s) = (s + 6)/(s + 6)² = 1/(s + 6).

The numerator has degree 0 and the denominator has degree 1, so the relative degree is positive.

**strictly proper**

**Topic:**
Properness of transfer functions

### Q2-389

**Question:**
The plant $G(s)=\dfrac{10(s+3)}{(s+4)(s+7)}$ is placed in negative feedback with a unity sensor $H(s)=1$, so $Y(s)/R(s)=G/(1+GH)$. Claim: the zeros of $Y(s)/R(s)$ are exactly the zeros of $G(s)$. Is the claim true or false? Answer true or false.

**Model answer:**
**True.**

Write G = N/D with N = 10(s+3) and D = (s+4)(s+7). With H = 1:

Y/R = G/(1+G) = N/(D+N)

The numerator of the closed-loop transfer function is N(s) = 10(s+3), so its only zero is s = −3, the same as the zero of G(s). Feedback moves the poles (the roots of D+N = s² + 21s + 58), but with unity H it leaves the zeros unchanged.

Check for cancellation: D+N at s = −3 is (1)(4) + 0 = 4 ≠ 0, so the zero at −3 is not cancelled by a pole.

**Topic:**
Closed-loop zeros

### Q2-390

**Question:**
The system $G(s)=\dfrac{6(s+0.5)}{0.5(s+1)(s+6)}$ has unit DC gain. Starting from zero initial conditions it receives a unit step. Does its output ever exceed the final value 1? Answer true or false.

**Model answer:**
**True.**

The step response is Y(s) = 12(s+0.5) / [s(s+1)(s+6)]. Partial fractions give

y(t) = 1 + 1.2e^(−t) − 2.2e^(−6t).

The output exceeds 1 whenever 1.2e^(−t) > 2.2e^(−6t). This is equivalent to e^(5t) > 1.833, or t > ≈0.12 s. For all later times y(t) > 1, so there is overshoot. The zero at −0.5 is slower than the pole at −6, so it causes this overshoot.

The peak is at t ≈ 0.6 s, where y ≈ 1.65 (the maximum is where 1.2e^(−t) = 13.2e^(−6t), i.e. e^(5t) = 11, so t ≈ 0.48 s and y ≈ 1.74 − 0.0 ... roughly 1.7). The exact peak value does not matter for the answer, because the output clearly goes above 1.

**Topic:**
Effect of a zero on the step response

### Q2-391

**Question:**
Claim: every real polynomial of degree 4 whose coefficients are all strictly positive has all of its roots with negative real part. Is the claim true or false? Answer true or false.

**Model answer:**
**False.** Positive coefficients are necessary for stability but not sufficient once the degree is 4 or higher (for degree ≤ 2 they suffice, and for degree 3 you also need a₂a₁ > a₃a₀).

Counterexample: take (x² − εx + 1)(x² + 3x + 1)... let's check it concretely with ε = 0.1:

(x² − 0.1x + 1)(x² + 3x + 1) = x⁴ + 3x³ + x² − 0.1x³ − 0.3x² − 0.1x + x² + 3x + 1
= x⁴ + 2.9x³ + 1.7x² + 2.9x + 1.

All coefficients are strictly positive, but the factor x² − 0.1x + 1 has roots 0.05 ± i·√(0.9975), with real part +0.05 > 0.

So the claim is false.

**Topic:**
Coefficient tests for stability

### Q2-392

**Question:**
For $L(s)=\dfrac{13}{s+1}$, the set of frequencies $\omega>0$ with $|L(j\omega)|>1$ is an interval $(0,\omega_{c})$. Find $\omega_{c}$ in rad/s exactly.

**Model answer:**
|L(jω)| = 13/√(ω²+1) > 1 ⇔ ω²+1 < 169 ⇔ ω² < 168.

**ω_c = √168 = 2√42 ≈ 12.96 rad/s**

**Topic:**
Gain crossover from the magnitude

### Q2-393

**Question:**
The signal $x(t)=e^{-1t}$ for $t\geq 0$ is sampled every $T$ seconds, giving $x[k]=x(kT)$. Using the one-sided transform $X(z)=\sum_{k=0}^{\infty}x[k]z^{-k}$, find $X(z)$ as a closed-form expression in $z$ and $T$.

**Model answer:**
Sampling gives x[k] = e^{-kT} = (e^{-T})^k for k ≥ 0.

The one-sided transform is a geometric series:

X(z) = Σ_{k=0}^{∞} (e^{-T} z^{-1})^k

This converges when |e^{-T} z^{-1}| < 1, i.e. |z| > e^{-T}, and then

**X(z) = 1 / (1 − e^{-T} z^{-1}) = z / (z − e^{-T}),  for |z| > e^{-T}**

**Topic:**
Z-transform of sampled signals

### Q2-394

**Question:**
A sensor signal contains a pure sinusoid of 15 Hz. It is sampled ideally at 2000 samples per second. Will the sampled sequence show the sinusoid at its true frequency, rather than at a different (aliased) apparent frequency? Answer true or false.

**Model answer:**
**True.**

The sampling rate is 2000 Hz, so the Nyquist frequency is 1000 Hz. The 15 Hz sinusoid is far below that, which satisfies the sampling theorem (fs > 2·f = 30 Hz). The sampled sequence therefore shows the sinusoid at its true frequency (digital frequency 15/2000 = 0.0075 cycles/sample), with no aliasing.

**Topic:**
Sampling and aliasing

### Q2-395

**Question:**
For the loop $L(s)=\dfrac{K(s+4)}{s(s+5)(s+8)}$ with $K>0$, claim: exactly 2 branches go to infinity along straight-line asymptotes as $K\to\infty$. Is the claim true or false? Answer true or false.

**Model answer:**
**True.**

The loop has 3 poles (0, −5, −8) and 1 zero (−4), so n − m = 2 branches go to infinity. Two branches end at infinity along asymptotes, and one branch ends at the finite zero at s = −4.

The asymptotes are straight lines at angles ±90°, centered at σ = (0 − 5 − 8 − (−4))/2 = −4.5.

**Topic:**
Root-locus construction rules

### Q2-396

**Question:**
Classify $C(s)=\dfrac{1(s+0.1)}{s+10}$ as a lead compensator or a lag compensator, meaning whether its phase $\angle C(j\omega)$ is positive or negative for every $\omega>0$. Answer with exactly one of: lead, lag.

**Model answer:**
Phase = arctan(ω/0.1) − arctan(ω/10). The zero is at 0.1 and the pole at 10, so the zero comes first and the phase is positive for every ω > 0.

**lead**

**Topic:**
Lead and lag compensators

### Q2-397

**Question:**
The continuous controller $C(s)=\dfrac{2}{s+1}$ is discretized with the backward-Euler substitution $s=\dfrac{z-1}{Tz}$, where $T>0$ is the sampling period. Give the resulting $C(z)$ as a single simplified rational expression in $z$ and $T$.

**Model answer:**
Substitute s = (z−1)/(Tz) into C(s) = 2/(s+1):

C(z) = 2 / ((z−1)/(Tz) + 1)

Put the denominator over the common factor Tz:

(z−1)/(Tz) + 1 = (z − 1 + Tz)/(Tz)

So

C(z) = 2Tz / (z − 1 + Tz) = 2Tz / ((1+T)z − 1)

**C(z) = 2Tz / ((1+T)z − 1)**

**Topic:**
Discretizing a continuous controller

### Q2-398

**Question:**
Claim: discretizing any stable continuous-time rational transfer function (all poles with negative real part) with the forward-Euler substitution $s=\dfrac{z-1}{T}$ gives a stable discrete-time transfer function (all poles strictly inside the unit circle) for every sampling period $T>0$. Is the claim true or false? Answer true or false.

**Model answer:**
**False.**

Forward Euler maps s = (z−1)/T, so z = 1 + sT. A continuous pole p maps to the discrete pole z = 1 + pT. Stability requires |1 + pT| < 1, meaning p must lie inside the disk of radius 1/T centered at −1/T. A stable pole with Re(p) < 0 can still fall outside this disk, especially when T is large.

Counterexample: H(s) = 1/(s+10), with pole p = −10. For T = 0.3, z = 1 − 3 = −2, and |−2| > 1, so the discrete system is unstable. (Even for the simple pole p = −1, T = 3 gives z = −2.)

So stability is preserved only if T is small enough, specifically for real poles T < 2/|p|, and in general T < −2Re(p)/|p|².

**Topic:**
Stability of discretization rules

### Q2-399

**Question:**
Is the equilibrium $x=0$ of the scalar system $\dot x=-x^{3}$ asymptotically stable? Answer true or false.

**Model answer:**
**True.** Take V(x) = x²/2, which is positive definite. Then V̇ = x·ẋ = −x⁴, which is negative definite for x ≠ 0. By Lyapunov's theorem, x = 0 is asymptotically stable (indeed globally). The linearization is degenerate, since the derivative of −x³ at 0 is zero, but the cubic term still drives the state to the origin. The convergence is only algebraic, not exponential: x(t) = x₀/√(1 + 2x₀²t).

**Topic:**
Stability when linearization fails

### Q2-400

**Question:**
Claim: if $G_{1}(s)$ and $G_{2}(s)$ are proper rational transfer functions that are both BIBO stable, then the series connection $G_{1}(s)G_{2}(s)$ is also BIBO stable. Is the claim true or false? Answer true or false.

**Model answer:**
**True**

For a proper rational transfer function, BIBO stability is equivalent to all poles lying in the open left half-plane, which is equivalent to the impulse response being absolutely integrable. The product G₁(s)G₂(s) corresponds to the convolution of the impulse responses, and ‖g₁ * g₂‖₁ ≤ ‖g₁‖₁‖g₂‖₁ < ∞. In the pole picture, the poles of the product are a subset of the union of the poles of G₁ and G₂ (cancellations can only remove poles), so all remain in the open left half-plane. The product is also proper, so it is BIBO stable.

**Topic:**
Stability of interconnections

### Q2-401

**Question:**
The plant $P(s)=\dfrac{2}{(s+1)(s+3)}$ is controlled by a proportional gain $K$ in unity negative feedback. Find the gain $K>0$ for which the steady-state error $r-y$ to a unit step reference is exactly 0.04. Give $K$ exactly.

**Model answer:**
DC gain of the plant: P(0) = 2/(1·3) = 2/3.

Loop gain at DC: K·P(0) = 2K/3.

Steady-state error to a unit step: e_ss = 1/(1 + 2K/3) = 3/(3 + 2K).

Setting this equal to 0.04 = 1/25:

3/(3 + 2K) = 1/25 → 3 + 2K = 75 → 2K = 72 → K = 36.

Stability check: the closed-loop characteristic polynomial is s² + 4s + 3 + 2K = s² + 4s + 75, which has all positive coefficients, so it is stable and the steady-state error is valid.

**K = 36**

**Topic:**
Proportional control and steady-state error

### Q2-402

**Question:**
A rotor with moment of inertia $J$ is connected to ground by a torsional spring of stiffness $k$ and a rotary viscous damper $b$, and is driven by an applied torque $\tau$. With zero initial conditions, find $\Theta(s)/T(s)$, where $\theta$ is the rotor angle and $T(s)$ the transform of $\tau$, as a simplified expression in $s$, $J$, $b$, $k$.

**Model answer:**
Applying Newton's second law for rotation to the rotor:

$$
J\ddot\theta + b\dot\theta + k\theta = \tau
$$

Taking the Laplace transform with zero initial conditions:

$$
(Js^2 + bs + k)\,\Theta(s) = T(s)
$$

$$
\boxed{\frac{\Theta(s)}{T(s)} = \frac{1}{Js^2 + bs + k}}
$$

Equivalently, $\dfrac{1/J}{s^2 + (b/J)s + k/J}$, with natural frequency $\omega_n=\sqrt{k/J}$ and damping ratio $\zeta = \dfrac{b}{2\sqrt{kJ}}$.

**Topic:**
Rotational system modeling

### Q2-403

**Question:**
Consider $\dot x=f(x)$ with $f$ continuously differentiable and an equilibrium $x^{*}$ with $f(x^{*})=0$. Claim: if every eigenvalue of the Jacobian at the equilibrium has negative real part, the equilibrium is locally asymptotically stable. Is the claim true or false? Answer true or false.

**Model answer:**
**True.** This is Lyapunov's indirect (linearization) method. If f is continuously differentiable and every eigenvalue of the Jacobian at x* has negative real part, then the linearization is exponentially stable. A quadratic Lyapunov function V = xᵀPx, with P solving the Lyapunov equation AᵀP + PA = −Q, then shows that x* is locally (indeed exponentially) asymptotically stable for the nonlinear system.

**Topic:**
Linearization and local stability

### Q2-404

**Question:**
For $G(s)=\dfrac{100(s+1)(s+20)}{s(s+8)(s^{2}+0.2s+1)}$, how many corner (break) frequencies appear in its asymptotic Bode magnitude plot, counting each distinct break frequency once? Give a single integer.

**Model answer:**
Break frequencies: the zero at s = -1 gives ω = 1 rad/s, the zero at s = -20 gives ω = 20 rad/s, the pole at s = -8 gives ω = 8 rad/s, and the complex pole pair (ωn² = 1) gives ω = 1 rad/s. The pole at the origin is not a break frequency.

The zero at ω = 1 and the complex pole pair at ω = 1 coincide, so they count once. The distinct break frequencies are 1, 8, and 20 rad/s.

**3**

**Topic:**
Asymptotic Bode plots

### Q2-405

**Question:**
Classify the system $\ddot y+4\dot y+1y=1u$ (input $u$, output $y$) as linear time-invariant, linear time-varying, or nonlinear. Answer with exactly one of: linear time-invariant, linear time-varying, nonlinear.

**Model answer:**
linear time-invariant

**Topic:**
System classification

### Q2-406

**Question:**
Classify the system $G(s)=\dfrac{2}{s(s^{2}+4)}$ as asymptotically stable, marginally stable, or unstable, judged by its poles and their multiplicities. Answer with exactly one of: asymptotically stable, marginally stable, unstable.

**Model answer:**
**marginally stable**

The poles are at s = 0 and s = ±2j. All three lie on the imaginary axis and each is simple (multiplicity 1), and there are no poles in the right half-plane. The system is therefore marginally stable.

**Topic:**
Stability classification from poles

### Q2-407

**Question:**
Is the unit step response of $G(s)=\dfrac{4}{s^{2}+2s+4}$ underdamped, critically damped, or overdamped? Answer with exactly one of: underdamped, critically damped, overdamped.

**Model answer:**
**underdamped**

For G(s) = 4/(s² + 2s + 4), ωₙ² = 4, so ωₙ = 2, and 2ζωₙ = 2, so ζ = 0.5. Since 0 < ζ < 1, the poles are complex conjugates (s = −1 ± j√3), and the step response is underdamped.

**Topic:**
Damping classification

### Q2-408

**Question:**
Claim: for every real $2\times2$ matrix $A$ with $\operatorname{tr}A<0$ and $\det A>0$, both eigenvalues of $A$ have negative real part. Is the claim true or false? Answer true or false.

**Model answer:**
**True.**

The eigenvalues λ₁, λ₂ are roots of λ² − (tr A)λ + det A = 0, so λ₁ + λ₂ = tr A < 0 and λ₁λ₂ = det A > 0.

- **Complex eigenvalues:** they are a conjugate pair a ± bi with b ≠ 0, so the sum is 2a < 0, which gives a < 0. Both have negative real part.
- **Real eigenvalues:** the product is positive, so they have the same sign and are nonzero. Their sum is negative, so both are negative.

In either case, both eigenvalues have negative real part.

**True**

**Topic:**
Trace and determinant tests

### Q2-409

**Question:**
Is the state matrix of the system $\dot x_{1}=-3x_{1}+x_{2}$, $\dot x_{2}=-3x_{2}$ diagonalizable by a similarity transformation (that is, does it have two linearly independent eigenvectors)? Answer true or false.

**Model answer:**
**False**

The state matrix is A = [[-3, 1], [0, -3]]. It has a repeated eigenvalue λ = -3 (algebraic multiplicity 2). Then A − λI = [[0, 1], [0, 0]], which has rank 1, so its null space is one-dimensional. That gives only one linearly independent eigenvector, (1, 0)ᵀ. A is a single Jordan block and is not diagonalizable.

**Topic:**
Eigenvectors and diagonalization

### Q2-410

**Question:**
A PID controller is $C(s)=k_{p}+k_{i}/s+k_{d}s$ with nonnegative gains. Claim: with $k_{i}>0$, the integral term makes $|C(j\omega)|$ grow without bound as $\omega\to\infty$. Is the claim true or false? Answer true or false.

**Model answer:**
**False.**

At high frequency, C(jω) = k_p + j(k_d ω − k_i/ω). The integral term contributes −j·k_i/ω, whose magnitude goes to 0 as ω → ∞. It dominates at low frequency, not high frequency.

|C(jω)| grows without bound as ω → ∞ only if k_d > 0, because of the derivative term. With k_d = 0, |C(jω)| tends to k_p. So the integral term is not the cause of the growth, and the claim is false.

**Topic:**
Effects of PID terms

### Q2-411

**Question:**
The plant $P(s)=\dfrac{K}{s}$ is driven through a zero-order hold, and its output is sampled every $T$ seconds by a sampler synchronized with the hold. Give the pulse transfer function $P(z)$ from the hold input sequence to the sampled output as a simplified expression in $z$, $K$ and $T$.

**Model answer:**
$$
P(z)=(1-z^{-1})\,\mathcal{Z}\left\{\frac{K}{s^2}\right\}=\frac{z-1}{z}\cdot\frac{KTz}{(z-1)^2}
$$

$$
\boxed{P(z)=\frac{KT}{z-1}}
$$

The ZOH followed by the integrator gives a discrete integrator (a delay-and-accumulate): the output satisfies $y[k+1]=y[k]+KT\,u[k]$.

**Topic:**
Zero-order-hold equivalents

### Q2-412

**Question:**
Classify the equilibrium at the origin of $\dot x_{1}=x_{1}+2x_{2}$, $\dot x_{2}=3x_{1}+2x_{2}$ as a stable node, unstable node, saddle, stable focus, unstable focus, or center. Answer with exactly one of: stable node, unstable node, saddle, stable focus, unstable focus, center.

**Model answer:**
Matrix A = [[1,2],[3,2]]. Its determinant is 1·2 − 2·3 = −4, which is negative, so the eigenvalues are real with opposite signs. (Trace 3: λ² − 3λ − 4 = 0 → λ = 4, −1.)

**saddle**

**Topic:**
Phase-plane classification

### Q2-413

**Question:**
The plant $P(s)=\dfrac{2}{(s-3)(s+2)}$ is controlled by $C(s)=\dfrac{2(s-3)}{s+3}$ in unity negative feedback; the controller zero exactly cancels the plant pole at $s=3$, and $PC/(1+PC)$ has all its poles in the open left half-plane. Claim: this feedback loop is internally stable. Is the claim true or false? Answer true or false.

**Model answer:**
**False.**

The unstable pole at s = 3 is cancelled by the controller zero, so the complementary sensitivity PC/(1+PC) looks stable, but internal stability requires all four closed-loop transfer functions to be stable.

PC = 4/((s+2)(s+3)) after cancellation, so the characteristic polynomial from the reduced loop is (s+2)(s+3)+4 = s²+5s+10, which is stable. However, the cancelled mode at s = 3 remains in the loop.

Check the transfer function from a disturbance at the plant input to the output: P/(1+PC). With P = 2/((s−3)(s+2)) and C = 2(s−3)/(s+3):

1+PC = 1 + 4/((s+2)(s+3)) = (s²+5s+10)/((s+2)(s+3))

P/(1+PC) = 2(s+3) / ((s−3)(s²+5s+10))

This has a pole at s = 3 in the right half-plane, so the loop is not internally stable.

**False**

**Topic:**
Internal stability and cancellations

### Q2-414

**Question:**
A state-space model $\dot x=Ax+Bu$, $y=Cx+Du$ is rewritten in new coordinates $z=Tx$ with an invertible matrix $T$. Claim: under this change of coordinates, the eigenvalues of the state matrix change. Is the claim true or false? Answer true or false.

**Model answer:**
**False.**

Under z = Tx, the new state matrix is Ã = TAT⁻¹, which is similar to A. Similar matrices have the same characteristic polynomial, det(λI − TAT⁻¹) = det(T(λI − A)T⁻¹) = det(λI − A), so the eigenvalues are unchanged. Only the eigenvectors change, transforming as v → Tv.

**Topic:**
Similarity transformations

### Q2-415

**Question:**
For $\dot x=-3x+u$ with initial condition $x(0)=1$, let $x_{1}(t)$ be the response to an input $u_{1}(t)$ and $x_{2}(t)$ the response to $u_{2}(t)$, both from this same initial condition. Claim: for every pair of inputs, the response to $u_{1}+u_{2}$ (again from the same initial condition) is $x_{1}(t)+x_{2}(t)$. Is the claim true or false? Answer true or false.

**Model answer:**
**False.**

The solution is x(t) = e^{-3t}·x(0) + ∫₀ᵗ e^{-3(t-s)} u(s) ds. With x(0) = 1, the free response e^{-3t} is nonzero.

- x₁(t) = e^{-3t} + ∫₀ᵗ e^{-3(t-s)} u₁(s) ds
- x₂(t) = e^{-3t} + ∫₀ᵗ e^{-3(t-s)} u₂(s) ds
- Response to u₁+u₂: e^{-3t} + ∫₀ᵗ e^{-3(t-s)} (u₁+u₂)(s) ds

The sum x₁ + x₂ contains the free response twice (2e^{-3t}), while the response to u₁+u₂ contains it once. They differ by e^{-3t}, which is never zero. Superposition fails because the initial condition is nonzero. The claim would hold only for x(0) = 0.

**Topic:**
Linearity and initial conditions

### Q2-416

**Question:**
Does the Nyquist plot of $L(j\omega)$ for $L(s)=\dfrac{10}{s(s+1)}$ cross the negative real axis at some finite frequency $\omega>0$? Answer true or false.

**Model answer:**
**False.**

L(jω) = 10 / (jω(1 + jω)) = 10 / (−ω² + jω).

Multiplying by the conjugate of the denominator:

L(jω) = 10(−ω² − jω) / (ω⁴ + ω²) = −10/(ω²+1) − j·10/(ω(ω²+1)).

The imaginary part is −10/(ω(ω²+1)), which is nonzero for every finite ω > 0. So the plot never meets the real axis at a finite frequency.

This matches the phase: it is −90° − arctan(ω), which approaches −180° only as ω → ∞ and never reaches it. The magnitude goes to 0 at that point, so the curve approaches the origin tangent to the negative imaginary axis direction at low frequency (with real part → −10 asymptotically) and approaches the origin from the direction of the negative real axis at high frequency, without crossing it.

**Topic:**
Nyquist plot geometry

### Q2-417

**Question:**
Two stable systems have dominant closed-loop poles at (A) $s=-4$ and (B) $s=-0.5\pm 5j$. Using the standard 2% settling-time estimate $4/\sigma$, where $\sigma$ is the distance of the dominant poles from the imaginary axis, which system settles faster? Answer with exactly one of: A, B.

**Model answer:**
**A**

System A has σ = 4, so Ts ≈ 4/4 = 1 s. System B has σ = 0.5, so Ts ≈ 4/0.5 = 8 s. A settles faster.

**Topic:**
Settling time from pole locations

### Q2-418

**Question:**
An ideal relay outputs $+h$ when its input is positive and $-h$ when its input is negative. Give its describing function $N(E)$ for the sinusoidal input $E\sin\omega t$ as an expression in $h$ and $E$.

**Model answer:**
**Describing function of an ideal relay**

For input e(t) = E sin ωt, the output is a square wave of amplitude h:

- y(t) = +h for 0 < ωt < π
- y(t) = −h for π < ωt < 2π

The output is odd and has half-wave symmetry, so there is no DC term and no a₁ component. Only b₁ matters:

b₁ = (1/π) ∫₀^{2π} y(t) sin ωt d(ωt) = (2/π) ∫₀^π h sin θ dθ = (2/π)(h)(2) = 4h/π

The fundamental component is therefore (4h/π) sin ωt, and a₁ = 0, so the phase shift is zero.

The describing function is the ratio of the fundamental output amplitude to the input amplitude:

**N(E) = 4h / (πE)**

It is real, with no phase shift, and decreases as 1/E as the input amplitude grows.

**Topic:**
Describing functions

### Q2-419

**Question:**
The discrete-time system $y[k]=-y[k-1]+u[k]-u[k-2]$ is at rest before $k=0$ (all past inputs and outputs are zero). Is the map from the input sequence $u$ to the output sequence $y$ BIBO stable? Answer true or false.

**Model answer:**
Transfer function: H(z) = (1 − z⁻²)/(1 + z⁻¹) = (1 − z⁻¹)(1 + z⁻¹)/(1 + z⁻¹) = 1 − z⁻¹.

The pole at z = −1 cancels with the zero at z = −1, so the system is equivalent to y[k] = u[k] − u[k−1], an FIR filter.

Since the system starts at rest, the output is given by the convolution of u with the impulse response h = {1, −1}. To verify, take the recursion with the zero initial conditions: y[k] + y[k−1] = u[k] − u[k−2]. Define w[k] = u[k] − u[k−1]. Then w[k] + w[k−1] = u[k] − u[k−2], so w satisfies the same recursion with the same zero initial conditions, and by uniqueness y = w.

The impulse response is absolutely summable (sum = 2), so the map is BIBO stable.

**True**

**Topic:**
BIBO stability of difference equations

### Q2-420

**Question:**
The two-state model $\dot x_{1}=-3x_{1}+u$, $\dot x_{2}=-x_{2}-u$, $y=x_{1}+x_{2}$ has scalar input $u$ and scalar output $y$. Is this realization minimal (both controllable and observable)? Answer true or false.

**Model answer:**
A = diag(-3, -1), B = [1, -1]^T, C = [1, 1].

**Controllability:** [B, AB] = [[1, -3], [-1, 1]]. Its determinant is 1·1 − (−3)(−1) = 1 − 3 = −2 ≠ 0, so the pair is controllable.

**Observability:** [C; CA] = [[1, 1], [−3, −1]]. Its determinant is 1·(−1) − 1·(−3) = −1 + 3 = 2 ≠ 0, so the pair is observable.

Both tests pass, so the realization is minimal.

**True**

**Topic:**
Minimal realizations

### Q2-421

**Question:**
Is the origin of the discrete-time system $x_{1}[k+1]=-x_{2}[k]$, $x_{2}[k+1]=1.5x_{1}[k]-0.25x_{2}[k]$ asymptotically stable? Answer true or false.

**Model answer:**
Matrix A = [[0, -1], [1.5, -0.25]].

Characteristic polynomial: λ² − trace·λ + det = λ² + 0.25λ + 1.5.

Det = 0·(−0.25) − (−1)(1.5) = 1.5, so the product of the eigenvalues has magnitude 1.5 > 1. Since |λ₁λ₂| = 1.5, at least one eigenvalue has magnitude > 1 (in fact the eigenvalues are complex with |λ|² = 1.5, so |λ| ≈ 1.22).

The system is not asymptotically stable.

**False**

**Topic:**
Discrete-time state-space stability

### Q2-422

**Question:**
Does the unit step response of the stable system $G(s)=\dfrac{1-s}{(s+1)(s+2)(s+3)}$ initially move in the direction opposite to its final value? Answer true or false.

**Model answer:**
**True.**

G(s) has relative degree 2, so the step response satisfies y(0) = 0 and y′(0) = 0. For large s, G(s) ≈ −s/s³ = −1/s². The step response transform is then Y(s) = G(s)/s ≈ −1/s³, which gives y(t) ≈ −t²/2 for small t. The response therefore starts out negative.

The final value is G(0) = 1/6 > 0. The right-half-plane zero at s = 1 produces this undershoot, so the response initially moves opposite to its final value.

**Topic:**
Nonminimum-phase step response

### Q2-423

**Question:**
What is the system type of the unity-feedback loop with $L(s)=\dfrac{2s(s+1)}{s^{3}(s+3)}$? Answer with exactly one of: 0, 1, 2, 3.

**Model answer:**
L(s) = 2s(s+1) / (s³(s+3)). Cancel the common factor s: 2(s+1) / (s²(s+3)), which leaves 2 poles at the origin.

The system type is the number of free integrators (poles at s=0) in the loop transfer function, so the type is 2.

**2**

**Topic:**
System type

### Q2-424

**Question:**
Claim: every continuous-time LTI system whose impulse response satisfies $h(t)\to0$ as $t\to\infty$ is BIBO stable. Is the claim true or false? Answer true or false.

**Model answer:**
**False.**

BIBO stability of an LTI system requires that the impulse response be absolutely integrable: ∫|h(t)| dt < ∞. Having h(t) → 0 as t → ∞ is necessary for this but not sufficient, because h(t) can decay too slowly.

**Counterexample:** h(t) = 1/(1+t) for t ≥ 0.

- h(t) → 0 as t → ∞.
- ∫₀^∞ 1/(1+t) dt = lim ln(1+T) = ∞, so h is not absolutely integrable.

The bounded input x(t) = 1 (for t ≥ 0) gives output y(t) = ∫₀^t 1/(1+τ) dτ = ln(1+t), which grows without bound. So the system is not BIBO stable.

**Topic:**
BIBO stability and impulse responses

### Q2-425

**Question:**
For the root locus of $L(s)=\dfrac{K}{(s+a)(s+b)}$ with $b>a>0$ and $K>0$, give the gain $K$ at the breakaway point on the real axis as an expression in $a$ and $b$.

**Model answer:**
The closed-loop characteristic equation is 1 + L(s) = 0, so

K = −(s+a)(s+b).

The breakaway point is where dK/ds = 0:

dK/ds = −(2s + a + b) = 0, so s = −(a+b)/2.

This point lies between the poles at −b and −a, so it is on the root locus.

Substituting back:

K = −(s+a)(s+b) evaluated at s = −(a+b)/2

(s+a) = (a−b)/2 and (s+b) = (b−a)/2, so

K = −[(a−b)/2]·[(b−a)/2] = (b−a)²/4.

**K = (b − a)²/4**, at the breakaway point s = −(a+b)/2.

**Topic:**
Root-locus breakaway gain

### Q2-426

**Question:**
Claim: a linear system $\dot x=Ax$ can have at most one isolated equilibrium point, whereas a nonlinear system $\dot x=f(x)$ can have several (an isolated equilibrium is one with a neighborhood containing no other equilibrium). Is the claim true or false? Answer true or false.

**Model answer:**
**True**

For a linear system, the equilibria are the solutions of Ax = 0, which is the null space of A. This is a subspace, so there are two cases:

- If A is nonsingular, the only equilibrium is x = 0, and it is isolated.
- If A is singular, the null space has dimension at least 1, so the equilibria form a continuum (a line, plane, etc.). Every equilibrium then has other equilibria arbitrarily close to it, so none is isolated.

So a linear system can never have more than one isolated equilibrium. A nonlinear system can have several. For example, ẋ = −x + x² has isolated equilibria at x = 0 and x = 1.

**Topic:**
Equilibria of linear and nonlinear systems

### Q2-427

**Question:**
The system $G(s)=\dfrac{b}{(s+a)^{2}}$, with $a>0$ and $b>0$, has impulse response $g(t)$. Give the area $\int_{0}^{\infty}g(t)\,dt$ as an expression in $a$ and $b$.

**Model answer:**
The impulse response is g(t) = b·t·e^(−at) for t ≥ 0, since G(s) = b/(s+a)².

The area under it is

∫₀^∞ b·t·e^(−at) dt = b/a².

This is also G(0), by the final value / DC gain property. Since a > 0 the system is stable, so the integral converges and G(0) = b/a² gives the same result.

**Area = b/a²**

**Topic:**
Impulse-response integrals

### Q2-428

**Question:**
For the unity-feedback loop $L(s)=\dfrac{K(s+c)}{s^{2}(s+8)}$, find the set of real zero locations $c$ for which the closed loop is stable for every gain $K>0$. This set is an open interval; give it as the exact ordered pair (lower end, upper end).

**Model answer:**
Characteristic polynomial: s²(s+8) + K(s+c) = s³ + 8s² + Ks + Kc.

Routh conditions for s³ + a2 s² + a1 s + a0 with a2 = 8, a1 = K, a0 = Kc:
- All coefficients positive: K > 0, so c > 0.
- a2·a1 > a0: 8K > Kc, so c < 8.

So for every K > 0, stability requires 0 < c < 8.

Check the boundaries: c = 0 gives a0 = 0, so there is a root at s = 0 (marginal, not stable). c = 8 gives a2·a1 = a0, so the roots are on the imaginary axis at s = ±j√K (marginal). Both are excluded, so the interval is open.

**(0, 8)**

**Topic:**
Zero placement for a double-integrator loop

### Q2-429

**Question:**
A system obeys $\dddot y+a\ddot y+b\dot y=c\dot u+du$, with all initial conditions zero. Give its transfer function $Y(s)/U(s)$ as a simplified rational expression in $s$, $a$, $b$, $c$ and $d$.

**Model answer:**
Taking the Laplace transform with all initial conditions zero:

$$
s^3Y + a s^2 Y + b sY = c sU + dU
$$

$$
(s^3 + a s^2 + b s)\,Y(s) = (c s + d)\,U(s)
$$

$$
\boxed{\frac{Y(s)}{U(s)} = \frac{c s + d}{s^3 + a s^2 + b s} = \frac{cs+d}{s\,(s^2 + a s + b)}}
$$

**Topic:**
Transfer functions from differential equations

### Q2-430

**Question:**
For the plant $\dot x_{1}=x_{2}$, $\dot x_{2}=-ax_{1}+u$ (with constant $a$) and measurement $y=x_{1}$, a full-order observer $\dot{\hat x}=A\hat x+Bu+L(y-C\hat x)$ uses the gain $L=(\ell_{1},\ell_{2})^{T}$. Give the characteristic polynomial $\det(sI-A+LC)$ of the estimation-error dynamics, expanded as a polynomial in $s$ with coefficients in $a$, $\ell_{1}$ and $\ell_{2}$.

**Model answer:**
A = [[0, 1], [-a, 0]], C = [1, 0].

LC = [[ℓ₁, 0], [ℓ₂, 0]]

A − LC = [[−ℓ₁, 1], [−a − ℓ₂, 0]]

sI − A + LC = [[s + ℓ₁, −1], [a + ℓ₂, s]]

Determinant = (s + ℓ₁)s + (a + ℓ₂)

**det(sI − A + LC) = s² + ℓ₁ s + (a + ℓ₂)**

**Topic:**
Observer error dynamics

### Q2-431

**Question:**
Consider the lead compensator $C(s)=\dfrac{s+z}{s+p}$ with $0<z<p$. Claim: inserting it in a loop raises the loop's high-frequency gain relative to its low-frequency gain, which tends to amplify sensor noise. Is the claim true or false? Answer true or false.

**Model answer:**
**True**

For C(s) = (s+z)/(s+p) with 0 < z < p, the DC gain is z/p < 1 and the high-frequency gain approaches 1. The ratio of high-frequency to low-frequency gain is p/z > 1, and the compensator adds positive phase between z and p. Since the loop gain is boosted at high frequencies relative to low frequencies, sensor noise, which sits at high frequencies, is amplified more than it would be without the lead. This is the usual tradeoff of lead compensation.

**Topic:**
Lead compensator frequency response

### Q2-432

**Question:**
Claim: the zero-order-hold discretization $G(z)$ of every minimum-phase continuous-time plant $G(s)$ is minimum phase (all zeros of $G(z)$ strictly inside the unit circle) for every sampling period $T>0$. Is the claim true or false? Answer true or false.

**Model answer:**
**False.**

Sampling can introduce zeros that have no counterpart in the continuous-time plant, and these can lie outside the unit circle even when G(s) is minimum phase.

A standard counterexample is G(s) = 1/s³, which has no finite zeros and so is trivially minimum phase. Its ZOH discretization is

G(z) = T³ (z² + 4z + 1) / (6 (z−1)³).

The numerator z² + 4z + 1 has roots z = −2 ± √3, which are about −0.268 and −3.73. The root at −3.73 lies outside the unit circle, so G(z) is non-minimum phase for every T > 0.

More generally, when the relative degree of G(s) is 3 or more, sufficiently fast sampling produces unstable sampling zeros. Relative degree 2 and 1 give zeros that tend to −1 and to the unit-circle interior respectively for small T. Zeros can also leave the unit circle for particular values of T in other plants, for example for lightly damped plants at certain sampling periods.

**Topic:**
Sampling zeros and poles

### Q2-433

**Question:**
For the root locus of $L(s)=\dfrac{K(s+5)}{s(s+4)}$ with $K>0$, how many distinct breakaway or break-in points lie on the real axis? Answer with exactly one of: 0, 1, 2.

**Model answer:**
Poles at 0 and −4, zero at −5. The real-axis locus (K>0) lies where an odd number of poles and zeros are to the right: between −4 and 0, and to the left of −5.

Breakaway condition: d/ds [s(s+4)/(s+5)] = 0, which gives
(2s+4)(s+5) − (s²+4s) = 0
s² + 10s + 20 = 0
s = −5 ± √5, so s ≈ −2.76 and s ≈ −7.24.

Both lie on the locus: −2.76 is between −4 and 0 (breakaway), and −7.24 is left of −5 (break-in).

**2**

**Topic:**
Root-locus breakaway points

### Q2-434

**Question:**
Claim: the transfer function $G(s)=Y(s)/U(s)$ of a linear time-invariant system determines its output for any input and any nonzero initial state. Is the claim true or false? Answer true or false.

**Model answer:**
**False.** The transfer function describes only the zero-state response (the response with all initial conditions equal to zero). With a nonzero initial state, the output also includes a zero-input response that depends on the initial state. The transfer function does not capture this, and it can also hide unobservable or uncontrollable modes (pole-zero cancellations). So G(s) alone does not determine the output for an arbitrary nonzero initial state.

**Topic:**
Scope of transfer-function models

### Q2-435

**Question:**
Does $G(s)=\dfrac{(s-1)(s-5)}{(s+1)(s+5)}$ satisfy $|G(j\omega)|=1$ for every real $\omega$ (that is, is it an all-pass transfer function)? Answer true or false.

**Model answer:**
**True.**

At s = jω, the numerator is (jω − 1)(jω − 5) and the denominator is (jω + 1)(jω + 5).

Each factor pair has equal magnitude: |jω − a| = √(ω² + a²) = |jω + a| for a = 1 and a = 5.

So |G(jω)| = [√(ω²+1)·√(ω²+25)] / [√(ω²+1)·√(ω²+25)] = 1 for every real ω.

This is an all-pass function because its zeros (1 and 5) are the mirror images, across the imaginary axis, of its poles (−1 and −5). The phase varies with frequency, but the magnitude stays constant at 1.

**Topic:**
All-pass transfer functions

### Q2-436

**Question:**
For $Y(s)=\dfrac{2}{s(s^{2}-s+6)}$, does the final value theorem give the correct value of $\lim_{t\to\infty}y(t)$ (that is, does that limit exist and equal $\lim_{s\to0}sY(s)$)? Answer true or false.

**Model answer:**
**False.**

The poles of Y(s) are at s = 0 and at the roots of s² − s + 6 = 0, which are s = (1 ± j√23)/2. These have positive real part (+1/2), so they lie in the right half-plane. The term they contribute to y(t) is an exponentially growing oscillation, e^{t/2}·cos(…), so y(t) does not converge and the limit does not exist.

The final value theorem requires that all poles of sY(s) lie in the open left half-plane (a single pole at the origin is permitted for Y(s)). That condition fails here. Evaluating the formula anyway gives lim_{s→0} sY(s) = 2/6 = 1/3, but this value is meaningless because y(t) diverges.

**Topic:**
Final value theorem

### Q2-437

**Question:**
Classify the equilibrium $x=0$ of $\dot x_{1}=0$, $\dot x_{2}=0$ in the Lyapunov sense. Answer with exactly one of: asymptotically stable, stable but not asymptotically stable, unstable.

**Model answer:**
stable but not asymptotically stable

**Topic:**
Lyapunov stability of linear systems

### Q2-438

**Question:**
The plant $P(s)=\dfrac{5}{s(s+1)}$ is in a unity negative-feedback loop. Which of the following is the simplest controller that gives zero steady-state error to a unit step reference, assuming its gains are chosen so that the loop is stable? Answer with exactly one of: P, PD, PI.

**Model answer:**
**P**

The plant already has an integrator (type 1), so a unit step reference gives zero steady-state error with just proportional control, as long as the gain keeps the loop stable.

**Topic:**
Controller structure for steady-state error

### Q2-439

**Question:**
Find the sequence $x[k]$, $k\geq0$, whose z-transform is $X(z)=\dfrac{z}{(z-1)(z-0.5)}$. Give $x[k]$ as a closed-form expression in $k$.

**Model answer:**
Partial fractions on X(z)/z:

X(z)/z = 1/((z−1)(z−0.5)) = A/(z−1) + B/(z−0.5)

- A = 1/(1−0.5) = 2
- B = 1/(0.5−1) = −2

So X(z) = 2z/(z−1) − 2z/(z−0.5).

Inverting each term (causal sequences):

**x[k] = 2 − 2(0.5)^k = 2[1 − (0.5)^k], k ≥ 0**

Check: x[0] = 0, x[1] = 1, x[2] = 1.5. Expanding X(z) = z⁻¹/((1−z⁻¹)(1−0.5z⁻¹)) = z⁻¹(1 + 1.5z⁻¹ + …) gives coefficients 0, 1, 1.5, which match.

**Topic:**
Inverse z-transform

### Q2-440

**Question:**
Two identical RC sections (each a series resistor $R$ followed by a capacitor $C$ to ground) are cascaded with no buffer between them, so each section loads the one before it. The output is the voltage across the second capacitor, with no external load. Give $V_{o}(s)/V_{i}(s)$ as a simplified rational expression in $s$, $R$ and $C$.

**Model answer:**
Let the node between the sections have voltage V₁, and let Z = 1/(sC).

**Second section (no load):**
V_o = V₁ · 1/(1 + sRC)

**Node equation at V₁:**
(V_i − V₁)/R = V₁·sC + (V₁ − V_o)/R

Since V₁ = V_o(1 + sRC), the node equation becomes

V_i/R = V₁(2/R + sC) − V_o/R

Multiplying by R:

V_i = V₁(2 + sRC) − V_o

Substituting V₁ = V_o(1 + sRC):

V_i = V_o[(1 + sRC)(2 + sRC) − 1]
  = V_o[2 + 3sRC + (sRC)² − 1]
  = V_o[1 + 3sRC + s²R²C²]

**Result:**

$$
\frac{V_o(s)}{V_i(s)}=\frac{1}{s^{2}R^{2}C^{2}+3sRC+1}
$$

This differs from the product of two separate first-order sections, 1/(1 + sRC)², because the second section loads the first. The loading adds the extra −sRC term in the middle coefficient (3 instead of 2).

**Topic:**
Loaded RC ladder networks

### Q2-441

**Question:**
The stable system $G(s)=\dfrac{s^{2}+1}{(s+1)(s+2)(s+3)}$ is driven by $u(t)=\sin 1t$. Is its steady-state output identically zero? Answer true or false.

**Model answer:**
**True.**

G(s) has zeros at s = ±j, so G(j1) = ((j)² + 1)/((j+1)(j+2)(j+3)) = (−1 + 1)/(…) = 0. The denominator is nonzero at s = j, so the gain at ω = 1 rad/s is exactly zero.

Because the system is stable, the transient dies out, and the steady-state response to sin(t) is |G(j1)| sin(t + ∠G(j1)) = 0. The steady-state output is identically zero.

**Topic:**
Transmission zeros and sinusoidal blocking

### Q2-442

**Question:**
A PI controller is written in parallel form $C(s)=k_{p}+\dfrac{k_{i}}{s}$ and, equivalently, in ideal form $C(s)=K\left(1+\dfrac{1}{T_{i}s}\right)$, with all gains positive. Give $T_{i}$ as an expression in $k_{p}$ and $k_{i}$.

**Model answer:**
Matching the two forms:

$$
k_p + \frac{k_i}{s} = K + \frac{K}{T_i s}
$$

So $K = k_p$ and $k_i = \dfrac{K}{T_i}$, which gives

$$
T_i = \frac{k_p}{k_i}
$$

**Topic:**
Controller parameterizations

### Q2-443

**Question:**
Can the discrete-time transfer function $H(z)=\dfrac{z^{2}-z}{z-0.3}$ be implemented by a causal system, one whose output at step $k$ depends only on inputs up to step $k$? Answer true or false.

**Model answer:**
**False.**

H(z) = (z² − z)/(z − 0.3) has a numerator of degree 2 and a denominator of degree 1, so it is improper: the numerator degree exceeds the denominator degree by one.

Dividing out gives H(z) = z + 0.7 + 0.21/(z − 0.3). The term z is a unit advance, which means y[k] = x[k+1] + …, so the output at step k depends on the input at step k+1. That is non-causal.

For a causal system, the ROC must extend outward from the outermost pole, and H(z) must stay finite as z → ∞. Here H(z) grows like z as z → ∞, so no causal implementation exists.

**Topic:**
Causality of discrete transfer functions

### Q2-444

**Question:**
A unity negative-feedback loop with $L(s)=\dfrac{10(s+2)}{s^{2}(s+5)}$ is driven by the unit step $r(t)=1$, for $t\geq0$. Is the steady-state tracking error zero, finite and nonzero, or unbounded? Answer with exactly one of: zero, finite nonzero, unbounded.

**Model answer:**
**zero**

The loop is type 2 because $L(s)$ has a double pole at the origin, so the position error constant is infinite and the step error would be zero if the closed loop is stable.

The characteristic equation is $s^2(s+5)+10(s+2)=s^3+5s^2+10s+20=0$. The Routh array is:

| Row | Entries |
|---|---|
| $s^3$ | 1, 10 |
| $s^2$ | 5, 20 |
| $s^1$ | $(5\cdot10-20)/5=6$ |
| $s^0$ | 20 |

The first column (1, 5, 6, 20) has no sign changes, so the closed loop is stable. The final value theorem therefore applies, and $e_{ss}=\lim_{s\to0}\dfrac{1}{1+L(s)}=0$.

**zero**

**Topic:**
Steady-state error classes

### Q2-445

**Question:**
A transfer function $G(s)$ has poles at $s=-p_{1}$ and $s=-p_{2}$ and no finite zeros (with $p_{1}$, $p_{2}$ positive), and its DC gain is $G(0)=1$. Give $G(s)$ as an expression in $s$, $p_{1}$ and $p_{2}$.

**Model answer:**
With no finite zeros and two poles, the transfer function has the form

$$
G(s)=\frac{K}{(s+p_1)(s+p_2)}.
$$

The DC gain condition is $G(0)=\dfrac{K}{p_1p_2}=1$, so $K=p_1p_2$.

$$
\boxed{G(s)=\frac{p_1p_2}{(s+p_1)(s+p_2)}}
$$

**Topic:**
Transfer functions from pole-zero data

### Q2-446

**Question:**
Give the unit-ramp response $y(t)$, $t\geq0$, of $G(s)=\dfrac{a}{s+a}$ (initially at rest, input $u(t)=t$ for $t\geq0$) as an expression in $t$ and $a$.

**Model answer:**
**Setup:** U(s) = 1/s², so

Y(s) = a / [s²(s+a)]

**Partial fractions:**

a / [s²(s+a)] = 1/s² − 1/(a·s) + 1/(a(s+a))

Check: combining over s²(s+a) gives [a(s+a) − s(s+a)... ] — verified by the residues: the coefficient of 1/s² is a/a = 1, the coefficient of 1/(s+a) is a/(−a)² = 1/a, and the coefficient of 1/s is −1/a (so the 1/s and 1/(s+a) terms cancel as s→∞ at order 1/s).

**Inverse Laplace transform:**

$$
y(t) = t - \frac{1}{a} + \frac{1}{a}e^{-at}, \qquad t\ge 0
$$

Equivalently, y(t) = t − (1 − e^{−at})/a.

**Checks:** y(0) = 0 and y′(0) = 1 − e^{0} = 0, consistent with a system initially at rest. For large t, y ≈ t − 1/a, so the output tracks the ramp with a steady-state lag of 1/a (the time constant).

**Topic:**
Ramp response of first-order systems

### Q2-447

**Question:**
Claim: for every real-coefficient rational open-loop transfer function $L(s)$, the root locus of $1+KL(s)=0$ for $K>0$ is symmetric about the real axis. Is the claim true or false? Answer true or false.

**Model answer:**
**True.** If L(s) has real coefficients, the characteristic equation 1 + K·L(s) = 0 becomes the polynomial equation D(s) + K·N(s) = 0, where N and D are the numerator and denominator of L. For real K, this polynomial has real coefficients, so its roots come in complex-conjugate pairs. Each point on the locus therefore has its conjugate on the locus too, which makes the locus symmetric about the real axis.

**Topic:**
Root-locus symmetry

### Q2-448

**Question:**
Claim: for a stable minimum-phase transfer function whose Bode magnitude falls at a constant $-40$ dB/decade over several decades on both sides of a frequency $\omega_{0}$, the phase at $\omega_{0}$ is close to $-180^{\circ}$. Is the claim true or false? Answer true or false.

**Model answer:**
**True.** By Bode's gain-phase relationship, the phase of a stable minimum-phase system at a frequency is determined mainly by the slope of the magnitude curve near that frequency, weighted most heavily over the nearby decades. A constant slope of −40 dB/decade (−2 on a log-log scale) corresponds to a phase of about −2 × 90° = −180°. Because the slope stays constant over several decades on both sides of ω₀, the contribution from the distant regions is small, so the phase at ω₀ is close to −180°.

**Topic:**
Bode gain-phase relation

### Q2-449

**Question:**
Claim: every single-input single-output state-space model written in controllable canonical form (companion-form $A$, input matrix $B=(0,\dots,0,1)^{T}$) is observable. Is the claim true or false? Answer true or false.

**Model answer:**
**False.**

Controllable canonical form guarantees controllability, not observability. Observability depends on the output matrix C.

Counterexample: take A = [[0,1],[-2,-3]], B = (0,1)ᵀ, and C = [2, 1].

- The transfer function is C(sI−A)⁻¹B = (s+2)/(s²+3s+2) = (s+2)/((s+1)(s+2)). The pole at −2 cancels with the zero, so the system is not minimal.
- The observability matrix is [C; CA] = [[2, 1], [−2, −1]], which has determinant −2 + 2 = 0, so it has rank 1 and the system is unobservable.

Controllable canonical form is therefore observable only when the numerator and denominator of the transfer function have no common factors.

**Topic:**
Canonical realizations

### Q2-450

**Question:**
Claim: under the mapping $z=e^{sT}$ with sampling period $T>0$, a ray of constant damping ratio $\zeta$ (with $0<\zeta<1$) in the s-plane maps to a circle centered at the origin of the z-plane. Is the claim true or false? Answer true or false.

**Model answer:**
**False.**

A ray of constant damping ratio in the s-plane is s = −ζω_n t + jω_n√(1−ζ²) t, which under z = e^{sT} maps to a logarithmic spiral, not a circle. The magnitude is |z| = e^{−ζω_n T}, which decreases as ω_n increases, while the angle ∠z = ω_n T√(1−ζ²) increases. Since the radius changes with the angle, the curve is a spiral that winds into the origin.

A circle centered at the origin would correspond to constant |z|, which means constant real part σ (constant decay rate), not constant damping ratio.

**Topic:**
s-plane to z-plane mapping

### Q2-451

**Question:**
A mass $m$ is supported by a spring $k$ and a damper $c$ in parallel, whose lower ends are attached to a base that moves vertically with displacement $y(t)$. Let $x(t)$ be the displacement of the mass, both measured from the static equilibrium (gravity balanced). Taking $x(t)$ as the output, give $X(s)/Y(s)$ as a simplified expression in $s$, $m$, $c$ and $k$.

**Model answer:**
Setting up the equation of motion for the mass, with the spring and damper acting on the relative motion between the mass and the base:

m·x'' = −k(x − y) − c(x' − y')

so

m·x'' + c·x' + k·x = c·y' + k·y

Taking the Laplace transform with zero initial conditions:

(ms² + cs + k) X(s) = (cs + k) Y(s)

**X(s)/Y(s) = (cs + k) / (ms² + cs + k)**

**Topic:**
Base excitation

### Q2-452

**Question:**
In the force-voltage analogy between mechanical and electrical systems (force corresponds to voltage and velocity corresponds to current), which electrical element corresponds to a spring $k$? Answer with exactly one of: inductor, capacitor, resistor.

**Model answer:**
**Capacitor**

A spring obeys F = k∫v dt, and a capacitor obeys V = (1/C)∫i dt. With force as voltage and velocity as current, the two match, with k corresponding to 1/C.

**Topic:**
Electromechanical analogies

### Q2-453

**Question:**
Claim: adding a left-half-plane zero at $s=-z$ ($z>0$) to the underdamped system $G(s)=\dfrac{\omega_{n}^{2}}{s^{2}+2\zeta\omega_{n}s+\omega_{n}^{2}}$ ($0<\zeta<1$), and rescaling so the DC gain stays 1, always reduces the percent overshoot of the unit step response. Is the claim true or false? Answer true or false.

**Model answer:**
**False.**

Adding an LHP zero makes the transfer function G_z(s) = (s/z + 1)·ω_n²/(s² + 2ζω_n s + ω_n²). The step response is y(t) = y₀(t) + (1/z)·y₀'(t), where y₀ is the original step response. The derivative term y₀'(t) is the impulse response of G, which is positive for the first half-cycle, so the response is boosted, and the overshoot increases (the peak rises and occurs earlier).

For instance, with ζ = 0.5, ω_n = 1, and a zero at z = 1, the overshoot rises from about 16.3% to well over 20%. As z → ∞ the overshoot approaches the original value from above, and as z → 0 it grows without bound. It never decreases below the original value.

So adding an LHP zero increases overshoot, and the claim is false.

**Topic:**
Effect of added zeros on overshoot

### Q2-454

**Question:**
The plant $G(s)=\dfrac{K}{s+a}$ is placed in a positive-feedback loop with constant feedback gain $h$: the plant input is the reference $r$ plus $h\,y$. Give $Y(s)/R(s)$ as a simplified rational expression in $s$, $K$, $a$ and $h$.

**Model answer:**
Plant input is u = r + h·y, and y = G·u = K/(s+a) · (r + h·y).

So y(s+a) = K r + K h y, which gives y(s + a − Kh) = K r.

**Y(s)/R(s) = K / (s + a − hK)**

This has its pole at s = hK − a, so the positive feedback moves the pole to the right and the loop is stable only if hK < a.

**Topic:**
Positive feedback loops

### Q2-455

**Question:**
For the underdamped system $G(s)=\dfrac{\omega_{n}^{2}}{s^{2}+2\zeta\omega_{n}s+\omega_{n}^{2}}$ with $0<\zeta<1$ and $\omega_{n}>0$, give the time $t_{p}$ of the first peak of the unit step response, as an expression in $\zeta$ and $\omega_{n}$.

**Model answer:**
The unit step response of the underdamped system is

$$
y(t) = 1 - \frac{e^{-\zeta\omega_n t}}{\sqrt{1-\zeta^2}}\sin(\omega_d t + \phi), \quad \omega_d = \omega_n\sqrt{1-\zeta^2},\ \phi = \cos^{-1}\zeta.
$$

Setting the derivative to zero gives

$$
\dot y(t) = \frac{\omega_n}{\sqrt{1-\zeta^2}}\,e^{-\zeta\omega_n t}\sin(\omega_d t) = 0,
$$

so $\sin(\omega_d t) = 0$, which means $\omega_d t = 0, \pi, 2\pi, \dots$. The first peak after $t=0$ occurs at $\omega_d t = \pi$:

$$
\boxed{t_p = \frac{\pi}{\omega_n\sqrt{1-\zeta^2}}}
$$

**Topic:**
Step-response extrema

### Q2-456

**Question:**
Claim: in a unity-feedback loop around the type-0 plant $P(s)=\dfrac{5}{(s+1)(s+4)}$, a sufficiently large finite proportional gain $k_{p}$ (keeping the loop stable) makes the steady-state error to a unit step exactly zero. Is the claim true or false? Answer true or false.

**Model answer:**
**False.**

The plant is type 0 with DC gain P(0) = 5/4. With proportional gain k_p, the steady-state error to a unit step is

e_ss = 1 / (1 + k_p·P(0)) = 1 / (1 + 5k_p/4).

This is nonzero for every finite k_p. It shrinks toward zero as k_p grows, but it only reaches zero in the limit k_p → ∞. Exactly zero error would need integral action, which makes the loop type 1.

**Topic:**
Proportional control and step error

### Q2-457

**Question:**
Classify, in the Lyapunov sense, the equilibrium $\theta=\pi$ (pendulum pointing up) with $\dot\theta=0$ of the pendulum $\ddot\theta+4\sin\theta=0$. Answer with exactly one of: asymptotically stable, stable but not asymptotically stable, unstable.

**Model answer:**
**Unstable**

Let x = θ − π. Since sin(π + x) = −sin x, the dynamics become ẍ − 4 sin x = 0, which linearizes to ẍ − 4x = 0. The linearization has eigenvalues λ = ±2, so one is positive. The linearization has a positive real eigenvalue, so the equilibrium is unstable by Lyapunov's indirect method.

**Topic:**
Nonlinear pendulum equilibria

### Q2-458

**Question:**
A body with thermal capacitance $C$ is heated with power $q(t)$ and loses heat to ambient through a thermal resistance $R$; let $\theta(t)$ be its temperature above ambient, initially zero. Taking $\theta(t)$ as output, give $\Theta(s)/Q(s)$ as an expression in $s$, $R$ and $C$.

**Model answer:**
Energy balance:

C dθ/dt = q(t) − θ(t)/R

With θ(0) = 0, taking the Laplace transform gives:

C s Θ(s) = Q(s) − Θ(s)/R

Θ(s)(Cs + 1/R) = Q(s)

**Θ(s)/Q(s) = R / (RCs + 1)**

This is a first-order lag with DC gain R and time constant τ = RC.

**Topic:**
Thermal system models

### Q2-459

**Question:**
Does any branch of the root locus of $L(s)=\dfrac{K}{s^{2}+2s+5}$ enter the open right half-plane for some gain $K>0$? Answer true or false.

**Model answer:**
**False.**

The closed-loop characteristic equation is s² + 2s + 5 + K = 0. Its roots are s = −1 ± j√(4+K−... ), more precisely s = −1 ± √(1 − 5 − K) = −1 ± √(−4 − K).

For K > 0, the term under the root is negative, so the roots are s = −1 ± j√(4+K). The real part is always −1, so both branches stay on the vertical line Re(s) = −1 in the left half-plane and never enter the open right half-plane.

(Check via Routh–Hurwitz: s² + 2s + (5+K) has all positive coefficients for K > 0, so it is stable for every K > 0.)

**Topic:**
Root locus from complex poles

### Q2-460

**Question:**
Claim: for the loop $L(s)=\dfrac{K}{s(s+1)}$, increasing $K>0$ strictly increases the phase margin. Is the claim true or false? Answer true or false.

**Model answer:**
**False.**

For L(s) = K/(s(s+1)), the gain crossover frequency ω_c satisfies K = ω_c·√(1+ω_c²). The phase margin is PM = 180° − 90° − arctan(ω_c) = 90° − arctan(ω_c) = arctan(1/ω_c).

As K increases, ω_c increases, so arctan(1/ω_c) decreases. Therefore the phase margin strictly *decreases* as K increases, the opposite of the claim.

For example, K = 1 gives PM ≈ 51.8°, while K = 10 gives PM ≈ 17.8°.

**Topic:**
Phase margin versus loop gain

### Q2-461

**Question:**
For the double integrator $\dot x_{1}=x_{2}$, $\dot x_{2}=u$ with the single measured output $y=x_{2}$ (velocity), is the system observable? Answer true or false.

**Model answer:**
**False.**

With A = [[0, 1], [0, 0]] and C = [0, 1], the observability matrix is

O = [C; CA] = [[0, 1], [0, 0]],

which has rank 1 < 2. The system is not observable.

Intuitively, the velocity x₂ is measured, and its derivative gives u, which is already known. So x₁ never influences the output, and the position can't be reconstructed from velocity measurements alone.

**Topic:**
Observability and sensor choice

### Q2-462

**Question:**
Claim: a causal discrete-time LTI system whose rational transfer function $H(z)$ has all of its poles at $z=0$ has an impulse response that is exactly zero after finitely many samples. Is the claim true or false? Answer true or false.

**Model answer:**
**True.**

A causal rational H(z) with all poles at z = 0 has the form H(z) = N(z)/z^k. For causality, deg N ≤ k. So H(z) is a polynomial in z^{-1}, i.e. H(z) = Σ_{n=0}^{k} b_n z^{-n}. The impulse response is h[n] = b_n for 0 ≤ n ≤ k and zero afterward, which makes it a finite impulse response (FIR).

**Topic:**
Finite impulse response and pole locations

### Q2-463

**Question:**
The scalar system $\dot x=-x^{2}+u$ is held at the equilibrium produced by the constant input $u_{0}>0$, with $x_{0}>0$. Give the coefficient $a$ of the linearized model $\delta\dot x=a\,\delta x+\delta u$ as an expression in $u_{0}$.

**Model answer:**
At equilibrium, 0 = −x₀² + u₀, so x₀ = √u₀ (taking x₀ > 0).

Linearizing, a = ∂f/∂x evaluated at x₀ = −2x₀, so

**a = −2√u₀**

The input coefficient is ∂f/∂u = 1, which matches the given model δẋ = a δx + δu. Since a < 0, the equilibrium is stable.

**Topic:**
Linearization about an input-dependent equilibrium

### Q2-464

**Question:**
For which real values of $a$ does $G(s)=\dfrac{s+a}{s(s+6)}$ have a pole-zero cancellation? Give all such values as an ordered tuple in increasing order.

**Model answer:**
Zero at s = −a. Poles at s = 0 and s = −6.

Cancellation occurs when the zero coincides with a pole:
- −a = 0 → a = 0
- −a = −6 → a = 6

**(0, 6)**

**Topic:**
Pole-zero cancellation

### Q2-465

**Question:**
Does the magnitude $|G(j\omega)|$ of $G(s)=\dfrac{1}{s^{2}+2s+1}$ exceed its DC value $|G(0)|$ at some frequency $\omega>0$ (a resonant peak)? Answer true or false.

**Model answer:**
**False.**

G(s) = 1/(s+1)², so the damping ratio is ζ = 1 (critically damped, ωₙ = 1).

|G(jω)| = 1/(1+ω²), which equals 1 at ω = 0 and decreases monotonically for ω > 0. A resonant peak requires ζ < 1/√2 ≈ 0.707, which isn't met here, so |G(jω)| never exceeds |G(0)| = 1.

**Topic:**
Resonant peaks

### Q2-466

**Question:**
Claim: any two state-space realizations of the same proper rational transfer function have the same number of state variables. Is the claim true or false? Answer true or false.

**Model answer:**
**False.**

Realizations of the same transfer function can have different numbers of states. Only *minimal* (controllable and observable) realizations are guaranteed to have the same dimension, which equals the McMillan degree of the transfer function. A non-minimal realization can add uncontrollable or unobservable states without changing the transfer function.

For example, G(s) = 1/s is realized by (A, B, C, D) = (0, 1, 1, 0) with one state. It is also realized by A = diag(0, −1), B = [1; 0], C = [1, 0], D = 0 with two states, since the second state is uncontrollable and unobservable.

**Topic:**
Realization dimension

### Q2-467

**Question:**
Claim: for the standard second-order system $\dfrac{\omega_{n}^{2}}{s^{2}+2\zeta\omega_{n}s+\omega_{n}^{2}}$ with fixed $0<\zeta<1$, doubling $\omega_{n}$ halves the percent overshoot of the unit step response. Is the claim true or false? Answer true or false.

**Model answer:**
**False.** For fixed ζ, the percent overshoot is %OS = 100·exp(−πζ/√(1−ζ²)), which depends only on ζ and not on ωₙ. Doubling ωₙ therefore leaves the overshoot unchanged. It only makes the response faster, shortening the peak time and settling time by a factor of 2.

**Topic:**
Time scaling of second-order responses

### Q2-468

**Question:**
Claim: for a full-order Luenberger observer $\dot{\hat x}=A\hat x+Bu+L(y-C\hat x)$ of the exactly known plant $\dot x=Ax+Bu$, $y=Cx$, the estimation error $e=x-\hat x$ obeys $\dot e=(A-LC)e$ whatever the input $u(t)$ is. Is the claim true or false? Answer true or false.

**Model answer:**
**True.**

Subtracting the observer from the plant gives:

ė = ẋ − x̂̇ = Ax + Bu − [Ax̂ + Bu + L(y − Cx̂)] = A(x − x̂) − LC(x − x̂) = (A − LC)e

The Bu terms cancel exactly because the observer uses the same input as the plant and the model is exact. The error dynamics are therefore independent of u(t).

**Topic:**
Observer error dynamics

### Q2-469

**Question:**
Claim: in a PID loop around a strictly proper plant, applying the derivative term to the measured output $y$ instead of to the error $e=r-y$ (with the same gains) removes the impulse-like spike (derivative kick) in the control signal at the moment of the step. Is the claim true or false? Answer true or false.

**Model answer:**
**True.**

With a step in the reference r, the error e = r − y jumps instantly, so the derivative term Kd·de/dt produces an impulse (derivative kick) in u at the moment of the step. The plant is strictly proper, so y is continuous and cannot jump when r steps. If the derivative acts on y instead (u_D = −Kd·dy/dt), no impulse appears in u at that instant. The proportional term (if applied to e) still produces a finite step in u, but that is not an impulse-like spike.

**Topic:**
Derivative kick

### Q2-470

**Question:**
Is the Nyquist plot of $G(j\omega)$, $-\infty<\omega<\infty$, for $G(s)=\dfrac{5}{(s+1)(s+4)}$ a circle in the complex plane (apart from possibly one missing point)? Answer true or false.

**Model answer:**
**False.**

For $\omega$ real, $G(j\omega)=\dfrac{5}{(4-\omega^2)+5j\omega}$. A circle would require $1/G$ to trace a straight line, as it does for a first-order system. Here $1/G=\dfrac{(4-\omega^2)+5j\omega}{5}$ traces a parabola, so $G$ is not a circle.

A direct check agrees. The plot passes through $G(0)=1.25$ and approaches $0$ as $\omega\to\infty$. If it were a circle through these two real-axis points, they would be the ends of a diameter, and the circle would lie entirely in the right half-plane. But for $\omega>2$ the real part $\dfrac{5(4-\omega^2)}{(4-\omega^2)^2+25\omega^2}$ is negative, so the plot dips into the left half-plane. For example, $G(j2)=-0.5j$ and $G(j\omega)\to 0$ from the negative real side.

**Topic:**
Nyquist plot shapes

### Q2-471

**Question:**
For the double integrator $\dot x_{1}=x_{2}$, $\dot x_{2}=u$ with measurement $y=x_{1}$, the control $u=-k_{1}\hat x_{1}-k_{2}\hat x_{2}$ uses the estimate produced by the full-order observer $\dot{\hat x}=A\hat x+Bu+L(y-\hat x_{1})$ with gain $L=(\ell_{1},\ell_{2})^{T}$. Give the characteristic polynomial of the complete four-state closed-loop system (plant plus observer), expanded in $s$, as an expression in $s$, $k_{1}$, $k_{2}$, $\ell_{1}$ and $\ell_{2}$.

**Model answer:**
By the separation principle, the closed-loop characteristic polynomial is the product of the controller and observer polynomials.

**Controller polynomial:** with A − BK, where K = (k₁, k₂),

det(sI − A + BK) = s² + k₂s + k₁

**Observer polynomial:** with A − LC, where C = (1, 0),

det(sI − A + LC) = s² + ℓ₁s + ℓ₂

(The error dynamics are ė = (A − LC)e, with A − LC = [[−ℓ₁, 1], [−ℓ₂, 0]], so det(sI − (A − LC)) = s² + ℓ₁s + ℓ₂.)

**Why they separate:** in the coordinates (x, e) with e = x − x̂, we have u = −Kx̂ = −Kx + Ke. The system is then

ẋ = (A − BK)x + BKe
ė = (A − LC)e

This is block triangular, so the characteristic polynomial is the product of the two blocks.

**Complete closed-loop characteristic polynomial:**

(s² + k₂s + k₁)(s² + ℓ₁s + ℓ₂)

Expanded:

**s⁴ + (k₂ + ℓ₁)s³ + (k₁ + ℓ₂ + k₂ℓ₁)s² + (k₂ℓ₂ + k₁ℓ₁)s + k₁ℓ₂**

**Topic:**
Observer-based state feedback

### Q2-472

**Question:**
The plant $\dot x=-ax+u$, $y=x$ is augmented with an integrator state $z$ obeying $\dot z=r-y$, and the control is $u=-kx+k_{i}z$. Give the closed-loop transfer function $Y(s)/R(s)$ as a simplified rational expression in $s$, $a$, $k$ and $k_{i}$.

**Model answer:**
Closed loop: 
ẋ = -ax + u = -(a+k)x + k_i z
ż = r - x

Laplace transform (zero initial conditions):
(s + a + k)X = k_i Z
sZ = R - X → Z = (R - X)/s

So (s + a + k)X = k_i (R - X)/s
→ s(s + a + k)X + k_i X = k_i R

**Y(s)/R(s) = k_i / (s² + (a + k)s + k_i)**

This has unity DC gain (at s = 0 the value is 1), so the integrator gives zero steady-state error for constant references, provided the closed loop is stable, which requires a + k > 0 and k_i > 0.

**Topic:**
Integral action in state feedback

### Q2-473

**Question:**
The plant $P(s)=\dfrac{1}{s+1}$ is driven by a proportional controller with gain $4$ whose output passes through an actuator that saturates at $\pm1$, so the plant input is the controller output clipped to $[-1,1]$. The loop has unity negative feedback and starts at rest. For the constant reference $r=2$, what is the steady-state output $y$? Give the exact value.

**Model answer:**
Plant: y' = -y + u, with u = sat(4(r - y)), r = 2.

Look for equilibrium: y = u. If unsaturated, u = 4(2 - y) = 8 - 4y, so y = 8 - 4y → y = 8/5 = 1.6. But then u = 1.6 > 1, which violates the saturation limit, so this isn't a valid equilibrium.

If saturated at u = 1: y = 1, and the controller output is 4(2 - 1) = 4 > 1, consistent with positive saturation. 

Stability: y' = -y + sat(4(2 - y)). Starting at y = 0, the controller output is 8, so u = 1 and y rises toward 1. For y < 1.75, 4(2 - y) > 1, so u = 1 and y' = 1 - y, which converges to 1 without ever leaving the saturated region (y stays below 1.75).

**Steady-state output: y = 1**

**Topic:**
Actuator saturation in feedback

### Q2-474

**Question:**
The system $G(s)=\dfrac{1}{s+1}$ is driven by $u(t)=1+\sin t$ for $t\geq0$. Give its steady-state output $y_{ss}(t)$ (what remains after the transient decays) as an expression in $t$.

**Model answer:**
By linearity, treat each input component separately.

**Constant term:** The DC gain is G(0) = 1, so the input 1 produces a steady output of 1.

**Sinusoidal term:** At ω = 1, G(j1) = 1/(1+j), so

- |G(j1)| = 1/√2
- ∠G(j1) = −arctan(1) = −π/4

The input sin t therefore produces (1/√2) sin(t − π/4).

**Result:**

$$
y_{ss}(t) = 1 + \frac{1}{\sqrt{2}}\sin\!\left(t - \frac{\pi}{4}\right)
$$

Equivalently, y_ss(t) = 1 + ½(sin t − cos t).

**Topic:**
Superposition of steady-state responses

### Q2-475

**Question:**
A sampled system with sampling period $T=0.05$ s has a complex pole pair at $z=0.4\pm0.8j$. Mapping these poles back through $z=e^{sT}$ (principal branch, $|\operatorname{Im}s|<\pi/T$), what is the damping ratio $\zeta$ of the equivalent continuous-time pole pair? Give 4 significant figures.

**Model answer:**
**ζ ≈ 0.1003**

Map the pole through s = ln(z)/T. The factor 1/T scales Re s and Im s equally, so it cancels in ζ.

- ln|z| = ½ ln(0.4² + 0.8²) = ½ ln 0.8 = −0.11157
- arg z = atan2(0.8, 0.4) = 1.10715 rad, which is within the principal branch since 1.10715/0.05 ≈ 22.1 rad/s < π/T ≈ 62.8 rad/s

Then ζ = −ln|z| / √((ln|z|)² + (arg z)²) = 0.11157 / √(0.012448 + 1.225778) = 0.11157 / 1.11276 ≈ **0.1003**

(For reference, s = (−2.231 ± j22.14) s⁻¹.)

**Topic:**
z-plane pole interpretation

### Q2-476

**Question:**
At what time $t>0$ does the unit step response of $G(s)=\dfrac{1-s}{(s+3)^{2}}$ reach its minimum (the bottom of its initial undershoot)? Give the exact value.

**Model answer:**
Step response: Y(s) = (1−s)/(s(s+3)²).

The impulse response g(t) is the derivative of the step response, so the minimum occurs where g(t)=0 (first such t>0).

Compute g(t) = inverse Laplace of (1−s)/(s+3)².
Write 1−s = −(s+3) + 4, so
G(s) = −1/(s+3) + 4/(s+3)².
g(t) = −e^{−3t} + 4t e^{−3t} = e^{−3t}(4t − 1).

g(t)=0 gives t = 1/4.

Check that it's a minimum: g<0 for t<1/4 (the step response decreases from 0, and G(s) has relative degree 1 so y'(0)=g(0)=−1), then g>0 afterward, so y has a minimum at t=1/4.

**t = 1/4**

(The minimum value is y(1/4) = 1/9 − e^{−3/4}(1/9 + 1/4·... ) — more precisely, y(t) = 1/9 − e^{−3t}(1/9 + 2t/3·... ); not needed here.)

Let me give the value cleanly: y(t) = 1/9 + e^{−3t}(−1/9 − 4t/3), which at t=1/4 gives 1/9 − (4/9)e^{−3/4} ≈ −0.0 … ≈ 1/9 − 0.2099 ≈ −0.099.

**Answer: t = 1/4**

**Topic:**
Nonminimum-phase undershoot timing

### Q2-477

**Question:**
For the unity-feedback loop $L(s)=\dfrac{K}{s(s+1)(s+10)}$, what is the infimum of the steady-state error to a unit ramp reference over all gains $K>0$ that keep the closed loop stable? Give the exact value.

**Model answer:**
Characteristic equation: s(s+1)(s+10) + K = s³ + 11s² + 10s + K = 0.

Routh stability requires 0 < K < 11·10 = 110.

The system is type 1, so the velocity error constant is
K_v = lim s→0 of s·L(s) = K/10.

The steady-state error to a unit ramp is
e_ss = 1/K_v = 10/K.

This decreases as K increases, so the infimum over the stable range is approached as K → 110:

e_ss → 10/110 = 1/11.

Since K = 110 itself gives marginal stability (not stable), the infimum is not attained, but it is the greatest lower bound.

**Infimum = 1/11 ≈ 0.0909**

**Topic:**
Steady-state accuracy versus stability

### Q2-478

**Question:**
The stable discrete-time system $H(z)=\dfrac{0.5}{z-0.5}$ is driven by $u[k]=\cos(\pi k/4)$ for $k\geq0$. What is the amplitude of the steady-state output sinusoid? Give 4 significant figures.

**Model answer:**
The steady-state amplitude is **≈ 0.6786**.

For a stable system driven by cos(ωk), the steady-state output is a sinusoid scaled by |H(e^{jω})|, so the amplitude is the gain at ω = π/4.

|H(e^{jω})| = 0.5 / |e^{jω} − 0.5|

|e^{jω} − 0.5|² = (cos ω − 0.5)² + sin² ω = 1.25 − cos ω

At ω = π/4, cos ω = 0.70711, so |e^{jω} − 0.5|² = 0.54289 and |e^{jω} − 0.5| = 0.73681.

Amplitude = 0.5 / 0.73681 ≈ **0.6786**

**Topic:**
Discrete-time frequency response

### Q2-479

**Question:**
For the unity-feedback loop $L(s)=\dfrac{K}{(s+1)^{3}}$, the gain $K>0$ is chosen so that the gain margin is exactly $2$ (as a ratio, not in dB). What is the resulting steady-state error to a unit step reference? Give the exact value.

**Model answer:**
Phase crossover occurs where the phase of 1/(jω+1)³ equals −180°, i.e. 3·arctan(ω) = 180°, so arctan(ω) = 60° and ω = √3.

At that frequency, |L(jω)| = K/(1+ω²)^{3/2} = K/(4)^{3/2} = K/8.

Gain margin = 1/|L(jω_pc)| = 8/K = 2, so K = 4.

For a unit step reference, the position error constant is K_p = L(0) = K = 4, so

e_ss = 1/(1+K_p) = 1/(1+4) = **1/5**

**Topic:**
Gain margin and steady-state error

### Q2-480

**Question:**
For $L(s)=\dfrac{K}{s(s+8)}$ in unity negative feedback, $K$ is set so that the two closed-loop poles are critically damped. Using the 2% settling-time estimate $4/\sigma$, with $\sigma$ the distance of the closed-loop poles from the imaginary axis, what settling time does this give, in seconds? Give the exact value.

**Model answer:**
Closed-loop characteristic equation: s² + 8s + K = 0.

Critical damping requires a double root: discriminant 64 − 4K = 0, so K = 16, and the poles are both at s = −4.

Then σ = 4, so the 2% settling time estimate is

**T_s = 4/σ = 4/4 = 1 second**

**Topic:**
Critical damping on the root locus

### Q2-481

**Question:**
The plant $P(s)=\dfrac{1}{s+3}$ is controlled by $C(s)=1+\dfrac{4}{s}$ in unity negative feedback with reference $r=0$. A ramp disturbance $d(t)=t$ for $t\geq0$ is added at the plant input (the plant input is $u+d$). What is the steady-state value of the output $y$? Give the exact value.

**Model answer:**
The steady-state output is **y_ss = 1/4**.

**Transfer function from disturbance to output.** With r = 0 and the disturbance entering at the plant input:

Y/D = P/(1+PC)

Here PC = (s+4)/(s(s+3)), so

1 + PC = (s² + 4s + 4)/(s(s+3)) = (s+2)²/(s(s+3)).

Therefore

Y/D = [1/(s+3)] · [s(s+3)/(s+2)²] = s/(s+2)².

**Stability.** The closed-loop poles are a double pole at s = −2, so the loop is stable and the final value theorem applies.

**Final value.** For d(t) = t, D(s) = 1/s², so

Y(s) = 1/(s(s+2)²).

Applying the theorem:

y_ss = lim_{s→0} s·Y(s) = 1/(2)² = **1/4**.

The integrator in C rejects constant disturbances, but a ramp disturbance leaves a constant offset of 1/4.

**Topic:**
Disturbance rejection with integral action

### Q2-482

**Question:**
Is the unity-feedback loop $L(s)=\dfrac{K(s+3)}{s^{2}(s+1)}$ stable for every gain $K>0$? Answer true or false.

**Model answer:**
**False.** The loop is unstable for every K > 0.

The closed-loop characteristic equation is s²(s+1) + K(s+3) = s³ + s² + Ks + 3K = 0.

Routh array:

| Row | Entries |
|-----|---------|
| s³ | 1, K |
| s² | 1, 3K |
| s¹ | (1·K − 1·3K)/1 = −2K |
| s⁰ | 3K |

For K > 0, the s¹ entry (−2K) is negative while the first-column entries above and below it are positive. That gives two sign changes, so two right-half-plane poles exist for all K > 0.

The root locus agrees. The two poles at the origin head into the right half-plane, and the single zero at −3 cannot pull them back.

**Topic:**
Compensating a double integrator

### Q2-483

**Question:**
For $\dot x=-4x+u$, $y=x$, with initial condition $x(0)=3$ and a unit step input $u(t)=1$ for $t\geq0$, give $y(t)$ for $t\geq0$ as an expression in $t$.

**Model answer:**
Solve the linear ODE ẋ = −4x + u with u = 1 for t ≥ 0.

The steady-state value is x = 1/4. The homogeneous part decays as e^(−4t), so

x(t) = 1/4 + (x(0) − 1/4) e^(−4t) = 1/4 + (11/4) e^(−4t).

Since y = x:

**y(t) = 1/4 + (11/4) e^(−4t),  t ≥ 0**

Check: y(0) = 1/4 + 11/4 = 3 ✓, and ẏ + 4y = −11e^(−4t) + 1 + 11e^(−4t) = 1 ✓.

**Topic:**
Zero-input plus zero-state response

### Q2-484

**Question:**
The closed loop $T(s)=\dfrac{5}{s+5}$ is to be implemented digitally with sampling frequency $\omega_{s}=2\pi/T_{s}$ equal to 10 times its $-3$ dB bandwidth (both in rad/s). What sampling period $T_{s}$ in seconds does this give? Give 4 significant figures.

**Model answer:**
The closed loop T(s) = 5/(s+5) is a first-order system with a −3 dB bandwidth of ω_b = 5 rad/s.

The sampling frequency is 10 times that:

ω_s = 10 × 5 = 50 rad/s

Since ω_s = 2π/T_s:

T_s = 2π/50 = π/25 ≈ **0.1257 s**

**Topic:**
Choosing a sampling rate

### Q2-485

**Question:**
A PD controller with a filtered derivative, $C(s)=k_{p}+\dfrac{k_{d}s}{\tau s+1}$ (all parameters positive), is used to limit noise amplification. Give its high-frequency gain $\lim_{\omega\to\infty}|C(j\omega)|$ as an expression in $k_{p}$, $k_{d}$ and $\tau$.

**Model answer:**
As ω→∞, the derivative term k_d s/(τs+1) tends to k_d/τ, since the s in the numerator and the τs in the denominator dominate.

So

$$
\lim_{\omega\to\infty} C(j\omega) = k_p + \frac{k_d}{\tau}
$$

Because all parameters are positive, this limit is real and positive, so its magnitude is the same value:

$$
\lim_{\omega\to\infty}|C(j\omega)| = k_p + \frac{k_d}{\tau}
$$

This is finite, unlike the ideal PD controller, whose gain grows without bound as ω→∞. Choosing a larger τ lowers the high-frequency gain and so reduces noise amplification.

**Topic:**
Derivative filtering

### Q2-486

**Question:**
For the system $\ddot y+y=u$, is $x=(y,\;2y)$ a valid choice of state vector, meaning that its value at any time, together with the input from then on, determines all future behavior? Answer true or false.

**Model answer:**
**False.**

The system $\ddot y + y = u$ is second order, so a state vector needs two independent pieces of information: $y$ and $\dot y$. Together with the future input $u$, these determine all future behavior.

The proposed $x = (y,\, 2y)$ contains only $y$ (the second component is just a scaled copy of the first). It carries no information about $\dot y$. Two trajectories with the same $y(t_0)$ but different $\dot y(t_0)$ would have the same $x(t_0)$, yet they diverge even under the same input. For example, with $u = 0$, $y(0)=0$ and $\dot y(0)=0$ gives $y\equiv 0$, while $y(0)=0$ and $\dot y(0)=1$ gives $y=\sin t$. So $x$ does not determine the future, and it is not a valid state vector.

**Topic:**
Choosing state variables

### Q2-487

**Question:**
A proportional controller $k_{p}$ is placed in unity negative feedback around $P(s)=\dfrac{1}{s+4}$ and chosen so that the closed-loop time constant is $0.1$ s. What is the resulting steady-state error to a unit step reference? Give the exact value.

**Model answer:**
Closed loop: T(s) = kp/(s + 4 + kp). Time constant τ = 1/(4 + kp) = 0.1 s, so 4 + kp = 10 and kp = 6.

DC gain of the closed loop: T(0) = kp/(4 + kp) = 6/10 = 0.6.

Steady-state error to a unit step: e_ss = 1 − 0.6 = 0.4.

Equivalently, e_ss = 1/(1 + kp·P(0)) = 1/(1 + 6/4) = 1/2.5 = 0.4.

**e_ss = 2/5 = 0.4**

**Topic:**
Proportional design for speed and accuracy

### Q2-488

**Question:**
Classify the equilibrium $x=0$, $\dot x=0$ of $\ddot x+0.5\dot x+x^{3}-x=0$ by linearization. Answer with exactly one of: asymptotically stable, stable but not asymptotically stable, unstable.

**Model answer:**
Linearizing at the origin: the term x³ vanishes to first order, leaving ẍ + 0.5ẋ − x = 0.

The characteristic equation is λ² + 0.5λ − 1 = 0, so λ = (−0.5 ± √(0.25 + 4))/2 = (−0.5 ± 2.06)/2. This gives λ ≈ 0.78 and λ ≈ −1.28.

One eigenvalue has a positive real part (a saddle), so the equilibrium is unstable.

**unstable**

**Topic:**
Equilibria of a double-well oscillator

### Q2-489

**Question:**
Classify the equilibrium $x=0$ of the time-varying system $\dot x=-\dfrac{x}{1+t}$ for $t\geq0$, with initial time $t_{0}=0$. Answer with exactly one of: exponentially stable, asymptotically stable but not exponentially stable, stable but not asymptotically stable, unstable.

**Model answer:**
Solving the equation: dx/x = -dt/(1+t), so x(t) = x0/(1+t) (with t0 = 0).

Since |x(t)| ≤ |x0|, the equilibrium is stable (uniformly, as well, since for any t0 the solution is x(t) = x0(1+t0)/(1+t) and the factor (1+t0)/(1+t) ≤ 1 for t ≥ t0). Also x(t) → 0 as t → ∞, so it is asymptotically stable. However, the decay is algebraic (1/(1+t)), not exponential, so no bound of the form k|x0|e^{-λt} can hold.

**asymptotically stable but not exponentially stable**

**Topic:**
Stability of time-varying systems

### Q2-490

**Question:**
The system $\ddot y+3\dot y+2y=0$ starts from $y(0)=1$, $\dot y(0)=-2$. Give its Laplace transform $Y(s)$ as a simplified rational expression in $s$.

**Model answer:**
Take the Laplace transform of each term, using the initial conditions y(0) = 1 and ẏ(0) = −2:

- L{ÿ} = s²Y − s·y(0) − ẏ(0) = s²Y − s + 2
- L{3ẏ} = 3(sY − y(0)) = 3sY − 3
- L{2y} = 2Y

Sum them and set equal to zero:

s²Y − s + 2 + 3sY − 3 + 2Y = 0

(s² + 3s + 2)Y = s + 1

Since s² + 3s + 2 = (s + 1)(s + 2), the factor (s + 1) cancels:

**Y(s) = (s + 1) / (s² + 3s + 2) = 1 / (s + 2)**

This corresponds to y(t) = e^(−2t), which satisfies y(0) = 1 and ẏ(0) = −2.

**Topic:**
Initial conditions in the Laplace domain

### Q2-491

**Question:**
The plant $P(s)=\dfrac{3}{(s+4)(s+1)}$ has no zeros. What is the smallest number of integrators (poles at $s=0$) that a controller $C(s)$ must contain so that the unity-feedback loop, if stable, tracks a unit step with zero steady-state error? Answer with exactly one of: 0, 1, 2, 3.

**Model answer:**
The plant P(s) = 3/((s+4)(s+1)) has no poles at s = 0, so the loop L(s) = C(s)P(s) is Type 0 unless C(s) supplies an integrator. For a Type 0 loop the step error is 1/(1+K_p), where K_p = L(0). With no integrator in C, L(0) = C(0)·3/4 is finite, so the error is nonzero. With one integrator, L(s) has a pole at s = 0, so K_p is infinite and the step error is zero.

**1**

**Topic:**
Integral action with plant zeros at the origin

### Q2-492

**Question:**
Claim: inserting a pure time delay $e^{-sT}$ ($T>0$) in the sensor path of a stable negative-feedback loop whose forward path contains one free integrator (and the reference is compared with the sensor output) changes the steady-state error $r-y$ for a unit step reference, provided the loop stays stable. Is the claim true or false? Answer true or false.

**Model answer:**
**False.**

With one free integrator in the forward path (a type-1 loop), the steady-state error to a unit step is zero, provided the loop is stable. The sensor delay e^{-sT} multiplies the loop gain, so L(s) = G(s)e^{-sT}H(s), where G contains the integrator 1/s. At DC the delay equals 1, since e^{-sT} → 1 as s → 0. The pole at s = 0 is therefore unchanged, and the DC gain of the loop remains infinite.

By the final value theorem, the error is E(s) = R(s)/(1+L(s)) with R(s) = 1/s. This gives e_ss = lim_{s→0} 1/(1+L(s)) = 0. This holds with or without the delay, as long as the closed loop is stable.

The delay changes the transient behavior and the stability margins, but not the steady-state error.

One caveat on the definition: if the sensor had a DC gain other than 1, the error r−y would be nonzero in the steady state. A pure delay has unity DC gain, so that case doesn't arise here.

**Topic:**
Sensor dynamics and steady-state error

### Q2-493

**Question:**
A sampled closed loop with sampling period $T=0.1$ s has a dominant real pole at $z=0.8$. Mapping it to the s-plane with $z=e^{sT}$ and using the 2% settling-time estimate $4/\sigma$, what settling time in seconds does this give? Give 4 significant figures.

**Model answer:**
s = ln(0.8)/T = -0.223144/0.1 = -2.23144 s⁻¹, so σ = 2.23144.

Settling time = 4/σ = 4/2.23144 ≈ 1.793 s

(Equivalently, Ts = 4T/|ln 0.8| = 0.4/0.223144 = 1.7926 s.)

**Settling time ≈ 1.793 s**

**Topic:**
Settling time of sampled systems

### Q2-494

**Question:**
A mass $m$ moves on a line with viscous damping $b$ (friction force $-b\dot x$) and no spring. Initially at rest at $x=0$, it receives a force impulse of strength $I$ (units N$\cdot$s) at $t=0$. Give its final position $\lim_{t\to\infty}x(t)$ as an expression in $m$, $b$ and $I$.

**Model answer:**
The equation of motion is m·ẍ + b·ẋ = I·δ(t).

The impulse gives the mass an instantaneous velocity jump, so v(0⁺) = I/m. After that, the force is zero and the motion obeys m·v̇ = −b·v, so

v(t) = (I/m)·e^(−bt/m).

Integrating the velocity from 0 to ∞:

x(∞) = ∫₀^∞ (I/m)·e^(−bt/m) dt = (I/m)·(m/b) = I/b.

**Final position: x(∞) = I/b**

The result does not depend on m. A larger mass gets a smaller initial velocity but coasts longer, and the two effects cancel.

**Topic:**
Impulse response of a damped mass

### Q2-495

**Question:**
A stable first-order plant, initially at rest, has unit step response $y(t)=3(1-e^{-t})$ for $t\geq0$. The plant is then placed in a unity negative-feedback loop with no controller (controller gain 1). What is the time constant of the closed loop, in seconds? Give the exact value.

**Model answer:**
Step response of 3(1−e^{-t}) means the plant is G(s) = 3/(s+1), with DC gain 3 and time constant 1 s.

With unity negative feedback and controller gain 1, the closed loop is

T(s) = G/(1+G) = 3/(s+1+3) = 3/(s+4).

The pole sits at s = −4, so the closed-loop time constant is

**τ = 1/4 s (0.25 seconds)**

**Topic:**
Identification then feedback

### Q2-496

**Question:**
A plant is known to have the form $G(s)=\dfrac{K}{\tau s+1}$ with $K>0$ and $\tau>0$. Measurements give a DC gain of $5$ and a phase of $-45^{\circ}$ at $\omega=1$ rad/s. Give $G(s)$ as an expression in $s$.

**Model answer:**
The DC gain gives K = G(0) = 5.

The phase of G(jω) is −arctan(ωτ). Setting this equal to −45° at ω = 1 gives arctan(τ) = 45°, so τ = 1.

**G(s) = 5/(s + 1)**

**Topic:**
Identification from frequency response

### Q2-497

**Question:**
The controller $C(s)=k_{p}+k_{d}s$ (with $k_{p},k_{d}>0$) is placed in unity negative feedback around $P(s)=\dfrac{3}{s+1}$. Give the value $y(0^{+})$ of the closed-loop output just after a unit step is applied to the reference, as an expression in $k_{p}$ and $k_{d}$.

**Model answer:**
Closed-loop transfer function from reference to output:

T(s) = C·P / (1 + C·P) = 3(k_p + k_d s) / (s + 1 + 3k_p + 3k_d s) = 3(k_p + k_d s) / ((1 + 3k_d)s + 1 + 3k_p)

The step response is Y(s) = T(s)/s. By the initial value theorem:

y(0⁺) = lim_{s→∞} s·Y(s) = lim_{s→∞} T(s) = 3k_d / (1 + 3k_d)

The transfer function is biproper (the derivative term gives a direct feedthrough), so the output jumps instantly at t = 0.

**y(0⁺) = 3k_d / (1 + 3k_d)**

**Topic:**
Initial value with derivative action

### Q2-498

**Question:**
The plant $G(s)=\dfrac{K}{s+a}$ (with $K,a>0$) is in a negative-feedback loop whose sensor has constant gain $h>0$, and the reference passes through a constant prefilter $N$ before the summing junction (plant input $=Nr-hy$). Assuming the loop is stable, give the value of $N$ that makes the closed-loop DC gain from $r$ to $y$ equal to 1, as an expression in $K$, $a$ and $h$.

**Model answer:**
Plant input is u = Nr − hy, and y = G·u = K/(s+a) · u.

So y(s+a) = K(Nr − hy), which gives

y(s + a + Kh) = KN·r

The closed-loop transfer function is

T(s) = KN / (s + a + Kh)

The DC gain is T(0) = KN / (a + Kh). Setting this equal to 1:

**N = (a + Kh) / K = a/K + h**

The loop is stable since the pole is at s = −(a + Kh) < 0 for K, a, h > 0.

**Topic:**
Reference prefilter design

### Q2-499

**Question:**
Two first-order blocks are connected in series: the input $u$ drives $G_{1}(s)=\dfrac{1}{s+1}$, whose output drives $G_{2}(s)=\dfrac{s+1}{s+5}$, whose output is $y$. The series system is realized with two states, one state from a minimal realization of each block. Is this two-state realization controllable from $u$ and observable from $y$? Answer with exactly one of: controllable and observable, controllable but not observable, observable but not controllable, neither.

**Model answer:**
Set up the states: x1' = -x1 + u (G1). G2 = (s+1)/(s+5) = 1 - 4/(s+5), so x2' = -5x2 + x1·(-4)... let me write it with input x1: x2' = -5x2 + w, y = -4x2 + w, where w = x1 (G1's output).

Check: x2 = w/(s+5), y = w(1 - 4/(s+5)) = w(s+1)/(s+5). ✓.

State equations:
- x1' = -x1 + u
- x2' = -5x2 + x1
- y = -4x2 + x1

A = [[-1, 0],[1, -5]], B = [1, 0]^T, C = [1, -4].

Controllability: AB = [-1, 1]^T. [B AB] = [[1, -1],[0, 1]], det = 1 ≠ 0, so controllable.

Observability: CA = [1, -4]·A = [1·(-1) + (-4)·1, 0 + (-4)(-5)] = [-5, 20]. Matrix [[1, -4],[-5, 20]], det = 20 - 20 = 0, so not observable.

(The mode at -1 is cancelled in the transfer function: the series gives 1/(s+5), so the pole at -1 is unobservable.)

**controllable but not observable**

**Topic:**
Pole-zero cancellation in series connections

### Q2-500

**Question:**
A stable plant $P(s)=\dfrac{3}{s+2}$ is in unity negative feedback with the PI controller $C(s)=k_{p}+\dfrac{k_{i}}{s}$, and the gains $k_{p},k_{i}>0$ make the loop stable. With the reference held at zero, a unit step load disturbance is added at the plant input. Give $\int_{0}^{\infty}e(t)\,dt$, where $e=r-y$, as an expression in $k_{p}$ and $k_{i}$.

**Model answer:**
Setup: r = 0, disturbance d (unit step) added at the plant input, so y = P(d − C y)... let's be careful: the plant input is u + d, where u = C e = −C y. Then

y = P(u + d) = P d − P C y, so Y = P/(1+PC) · D.

e = r − y = −y, so E(s) = −P/(1+PC) · D(s), with D(s) = 1/s.

Compute P/(1+PC):

P = 3/(s+2), C = (k_p s + k_i)/s

P/(1+PC) = [3/(s+2)] / [1 + 3(k_p s + k_i)/(s(s+2))] = 3s / [s(s+2) + 3(k_p s + k_i)] = 3s / [s² + (2+3k_p)s + 3k_i]

So E(s) = −(1/s) · 3s / [s² + (2+3k_p)s + 3k_i] = −3 / [s² + (2+3k_p)s + 3k_i].

Since the loop is stable, the integral of e equals E(0) (final value theorem applies to the integral):

∫₀^∞ e dt = E(0) = −3/(3k_i) = −1/k_i.

**∫₀^∞ e(t) dt = −1/k_i** (independent of k_p).

**Topic:**
Integral action and load disturbances

### Q2-501

**Question:**
A closed loop has the standard second-order transfer function $\dfrac{\omega_{n}^{2}}{s^{2}+2\zeta\omega_{n}s+\omega_{n}^{2}}$ with $0<\zeta<1/\sqrt{2}$. The peak of its frequency-response magnitude is $M_{r}=\dfrac{8}{\sqrt{15}}$. What is the percent overshoot of its unit step response? Give the exact value.

**Model answer:**
Mr = 1/(2ζ√(1-ζ²)) = 8/√15

So 2ζ√(1-ζ²) = √15/8, so 4ζ²(1-ζ²) = 15/64.

Let x = ζ²: x - x² = 15/256, so x² - x + 15/256 = 0.

x = [1 ± √(1 - 60/256)]/2 = [1 ± √(196/256)]/2 = [1 ± 14/16]/2

x = 15/32 or 1/32.

Constraint ζ < 1/√2 means x < 1/2, and both satisfy it. Hmm, so two candidates: ζ² = 15/32 or 1/32.

Check: ζ² = 1/32 gives ζ = 1/(4√2) ≈ 0.177; ζ² = 15/32 gives ζ ≈ 0.685 < 0.707. Both valid, so the answer is ambiguous. Compute both.

Mr = 1/(2ζ√(1-ζ²)): for x=1/32: 2·√(1/32)·√(31/32) = 2√31/32 = √31/16, Mr = 16/√31 ≈ 2.87. That's not 8/√15 ≈ 2.066. Let me recheck: the product ζ²(1-ζ²) should be 15/256: with x=1/32, x(1-x)=31/1024 ≠ 15/256. So my roots are wrong.

Redo: the discriminant is 1 - 4·(15/256) = 1 - 60/256 = 196/256, sqrt = 14/16. x = (1 ± 14/16)/2 = 30/32 or 2/32 → x = 15/16 or 1/16.

So ζ² = 1/16 (ζ = 1/4), since ζ² < 1/2.

Check: 2·(1/4)·√(15/16) = (1/2)(√15/4) = √15/8 ✓.

Percent overshoot = 100·exp(−πζ/√(1−ζ²)) = 100·exp(−π(1/4)/(√15/4)) = 100·exp(−π/√15).

**Percent overshoot = 100·e^(−π/√15) % ≈ 44.5%**

**Topic:**
Frequency-time correspondence

### Q2-502

**Question:**
Two masses $m_{1}$ and $m_{2}$ slide without friction and are joined by a spring of stiffness $k$. A force $f$ acts on $m_{1}$, and the output is the position of $m_{1}$. The transfer function from $f$ to that position has a pair of zeros on the imaginary axis at $s=\pm i\omega_{z}$. Give $\omega_{z}$ in rad/s as an expression in $m_{1}$, $m_{2}$ and $k$.

**Model answer:**
Setup: m₁x₁'' = −k(x₁ − x₂) + f, m₂x₂'' = k(x₁ − x₂), with the spring connecting the two masses and no other attachments.

Laplace transform:
(m₁s² + k)X₁ − kX₂ = F
−kX₁ + (m₂s² + k)X₂ = 0 → X₂ = kX₁/(m₂s² + k)

Substituting:
X₁[(m₁s² + k) − k²/(m₂s² + k)] = F

X₁/F = (m₂s² + k) / [(m₁s² + k)(m₂s² + k) − k²]

The denominator simplifies to m₁m₂s⁴ + k(m₁ + m₂)s² = s²(m₁m₂s² + k(m₁ + m₂)).

The zeros come from m₂s² + k = 0, so s = ±i√(k/m₂).

This assumes the masses are free to slide with only the spring connecting them (no wall attachment), which is what "slide without friction and are joined by a spring" indicates.

**ω_z = √(k/m₂)** rad/s

**Topic:**
Two-mass flexible system

### Q2-503

**Question:**
A DC motor speed loop obeys $J\dot{\omega}+b\omega=K_{m}u+T_{L}$, where $J,b,K_{m}>0$ and the constant load torque $T_{L}>0$ aids the motion. The proportional controller is $u=k_{p}(r-\omega)$ with $k_{p}>0$ and a constant reference $r$. Give the steady-state speed error $r-\omega$ as an expression in $J$, $b$, $K_{m}$, $k_{p}$, $r$ and $T_{L}$.

**Model answer:**
At steady state, $\dot\omega=0$, so

$$
b\omega = K_m k_p (r-\omega) + T_L
$$

Solving for $\omega$:

$$
\omega_{ss} = \frac{K_m k_p r + T_L}{b + K_m k_p}
$$

The error is then

$$
e_{ss} = r - \omega_{ss} = \frac{(b + K_m k_p) r - K_m k_p r - T_L}{b + K_m k_p}
$$

$$
\boxed{e_{ss} = \frac{b\,r - T_L}{b + K_m k_p}}
$$

The result does not depend on $J$, since $J$ only affects the transient. Because the load torque aids the motion, it reduces the error (and if $T_L > b r$, the speed overshoots the reference, giving a negative error). Stability holds for all $k_p>0$, since the closed-loop pole is at $-(b+K_m k_p)/J$.

**Topic:**
Load disturbance under proportional control

### Q2-504

**Question:**
The system $\dot{x}=Ax+Bu$, $y=Cx$ has $A$ with rows $(0,1)$ and $(-2,-3)$, $B=(0,1)^{T}$ and $C=(1,0)$. The control is $u=-Kx+Nr$ with the row vector $K=(4,2)$ and a constant scalar $N$. What value of $N$ makes the closed-loop DC gain from $r$ to $y$ equal to 1? Give the exact value.

**Model answer:**
A_cl = A − BK = [[0,1],[−2−4, −3−2]] = [[0,1],[−6,−5]].

The closed-loop system is ẋ = A_cl x + BN r, so the DC gain is G(0) = −C A_cl⁻¹ B N.

det(A_cl) = 0·(−5) − (1)(−6) = 6.

A_cl⁻¹ = (1/6)·[[−5, −1],[6, 0]].

A_cl⁻¹ B = (1/6)·(−1, 0)ᵀ = (−1/6, 0)ᵀ.

C A_cl⁻¹ B = −1/6, so −C A_cl⁻¹ B = 1/6.

DC gain = N/6 = 1, so N = 6.

**N = 6**

**Topic:**
State feedback with reference scaling

### Q2-505

**Question:**
A two-state system $\dot{x}=Ax+Bu$, $y=x_{1}$, with $B=(0,1)^{T}$, has state transition matrix $e^{At}$ with first row $(2 e^{- t} - e^{- 2 t},\ e^{- t} - e^{- 2 t})$ and second row $(- 2 e^{- t} + 2 e^{- 2 t},\ - e^{- t} + 2 e^{- 2 t})$ for $t\geq0$. Give the transfer function from $u$ to $y$ as an expression in $s$.

**Model answer:**
Transfer function G(s) = C (sI − A)^{-1} B, with C = (1, 0) and B = (0, 1)^T. This is the (1,2) entry of the resolvent, which is the Laplace transform of the (1,2) entry of e^{At}.

(1,2) entry: e^{-t} − e^{-2t}

Laplace transform: 1/(s+1) − 1/(s+2) = 1/((s+1)(s+2))

**G(s) = 1/((s+1)(s+2)) = 1/(s² + 3s + 2)**

Check: A = d/dt e^{At} at t=0. Derivative of the first row: (−2+2, −1+2) = (0, 1); second row: (2−4, 1−4) = (−2, −3). So A = [[0,1],[−2,−3]], which is a companion form with characteristic polynomial s²+3s+2, and the transfer function from u to x₁ is 1/(s²+3s+2). ✓

**Topic:**
State transition matrix

### Q2-506

**Question:**
For the unity negative-feedback loop with $L(s)=\dfrac{K}{(s+a)^{2}}$, where $K>0$ and $a>0$, consider the sensitivity function $S=1/(1+L)$. Claim: for every $K>0$ and $a>0$, $|S(i\omega)|\leq1$ at every frequency $\omega$. Is the claim true or false?

**Model answer:**
**False.**

|S(iω)| ≤ 1 holds exactly when |1 + L(iω)| ≥ 1, meaning the Nyquist curve stays out of the unit disk centered at −1. For this loop it does not, at high frequency.

Write ω = a·tanθ, so that L(iω) = m·e^{−2iθ} with m = K cos²θ / a². Then

|1+L|² = 1 + 2m·cos2θ + m².

The condition |1+L| < 1 is equivalent to m < −2cos2θ = 2(1 − 2cos²θ).

As ω → ∞, θ → 90°. Then m → 0⁺, while −2cos2θ → 2. So for every K > 0 and a > 0, there is a high enough frequency where |1+L| < 1, and therefore |S| > 1.

**Numerical check:** take K = 1, a = 1, ω = 10.
- L = 1/(1+10i)² = 1/(−99+20i) ≈ −0.0097 − 0.0020i
- |1+L| ≈ 0.990 < 1
- So |S| ≈ 1.01 > 1.

This is expected. L has relative degree 2, so its phase approaches −180° at high frequency. L then approaches the origin along the negative real axis, from the side that lies inside the disk. That makes |S| slightly greater than 1 there, regardless of K and a.

**Topic:**
Sensitivity function magnitude

### Q2-507

**Question:**
For the unity negative-feedback loop with $L(s)=\dfrac{K}{s(s+1)}$, $K>0$, choose $K$ so that the phase margin is exactly $45^{\circ}$. With that $K$, what is the steady-state error $e=r-y$ to the unit ramp reference $r(t)=t$? Give the exact value.

**Model answer:**
Phase margin of 45° requires the phase of L at the gain crossover frequency ω_c to be −135°.

Phase of L: −90° − arctan(ω) = −135°, so arctan(ω_c) = 45° and ω_c = 1.

Gain condition: |L(jω_c)| = K / (ω_c·√(ω_c²+1)) = K/√2 = 1, so K = √2.

L(s) is type 1 with velocity error constant K_v = lim s·L(s) = K = √2.

The steady-state error to the unit ramp is e_ss = 1/K_v = 1/√2.

**e_ss = 1/√2 = √2/2 ≈ 0.707**

**Topic:**
Phase-margin design and ramp error

### Q2-508

**Question:**
A stable LTI system has impulse response $g(t)=e^{-t}-e^{-3t}$ for $t\geq0$ (and zero for $t<0$). What is the gain $|G(i\omega)|$ of its frequency response at $\omega=\sqrt{3}$ rad/s? Give the exact value.

**Model answer:**
G(s) = 1/(s+1) − 1/(s+3) = 2/((s+1)(s+3)).

At s = iω with ω = √3:

|G| = 2 / (|1+i√3| · |3+i√3|) = 2 / (√4 · √12) = 2 / (2 · 2√3) = 1/(2√3) = √3/6.

**|G(i√3)| = 1/(2√3) = √3/6 ≈ 0.289**

**Topic:**
Impulse response and frequency response

### Q2-509

**Question:**
The system $\dot{x}_{1}=x_{2}$, $\dot{x}_{2}=-x_{2}+u\cos x_{1}$ is linearized about the equilibrium $x_{1}=0$, $x_{2}=0$, $u=0$. Is the linearized model controllable? Answer true or false.

**Model answer:**
Linearize about (0,0,0):

A = [[0, 1], [−u·sin x₁, −1]] at the equilibrium = [[0, 1], [0, −1]]
B = [[0], [cos x₁]] = [[0], [1]]

Controllability matrix:
[B, AB] = [[0, 1], [1, −1]]

Its determinant is 0·(−1) − 1·1 = −1 ≠ 0, so it has full rank 2.

**True**

**Topic:**
Linearization and controllability

### Q2-510

**Question:**
The closed-loop characteristic polynomial of a system is $s^{3}+(5+a)s^{2}+(6+a)s+2a$, where $a\geq0$ is a design parameter. Rewrite the characteristic equation in the form $1+aL(s)=0$, with $L$ independent of $a$, so that root-locus rules apply to $a$. Give $L(s)$ in lowest terms as an expression in $s$.

**Model answer:**
Collect terms in a:

s³ + 5s² + 6s + a(s² + s + 2) = 0

Dividing by s³ + 5s² + 6s gives

1 + a (s² + s + 2)/(s³ + 5s² + 6s) = 0

So

**L(s) = (s² + s + 2) / (s(s+2)(s+3))**

Check for lowest terms: the numerator s² + s + 2 has discriminant 1 − 8 < 0, so its roots are complex (−1/2 ± j√7/2) and do not cancel any of the denominator's roots at 0, −2, −3. The denominator factors as s³ + 5s² + 6s = s(s+2)(s+3).

The open-loop poles are 0, −2, −3 and the zeros are −1/2 ± j√7/2.

**Topic:**
Root locus in a non-gain parameter

### Q2-511

**Question:**
For the characteristic equation $1+KL(s)=0$ with $L(s)=\dfrac{1}{(s+1)(s+2)}$, consider only negative gains $K<0$. Claim: the whole real-axis segment $s<-2$ belongs to the root locus for $K<0$. Is the claim true or false?

**Model answer:**
**True.**

For K < 0 (the complementary/negative root locus), a point s on the real axis is on the locus when L(s) is positive real, i.e. 1 + KL(s) = 0 requires L(s) = −1/K > 0.

L(s) = 1/((s+1)(s+2)) is positive when (s+1)(s+2) > 0, which holds for s < −2 and for s > −1. It's negative for −2 < s < −1.

So for K < 0, the real-axis locus is s < −2 and s > −1. The segment s < −2 is included.

Check with the rule: for K < 0, a real-axis point lies on the locus if the number of real poles and zeros to its right is even. For s < −2, there are two poles to the right (−1 and −2), an even number, so it's on the locus.

Direct check: the characteristic equation is s² + 3s + 2 + K = 0, with roots s = (−3 ± √(1 − 4K))/2. For K < 0, √(1−4K) > 1, so both roots are real. The root (−3 − √(1−4K))/2 is less than −2 and sweeps all of (−∞, −2) as K goes from 0 to −∞. The other root, (−3 + √(1−4K))/2, is greater than −1 and sweeps (−1, ∞).

The claim is **true**.

**Topic:**
Negative-gain root locus

### Q2-512

**Question:**
A discrete-time unity negative-feedback loop has open-loop transfer function $L(z)=\dfrac{K(z+1)}{(z-1)(z-0.5)}$ with sample period $T=0.1$ s, and $K>0$ is small enough that the loop is stable. Give the steady-state error $e[k]=r[k]-y[k]$ to the unit ramp $r[k]=kT$ as an expression in $K$.

**Model answer:**
Velocity error constant: Kv = (1/T) · lim_{z→1} (z−1)L(z) = (1/T) · K·2/(0.5) = 4K/T.

Evaluating: (z−1)L(z) at z=1 gives K(2)/(0.5) = 4K. So Kv = 4K/T = 40K.

Steady-state error for the unit ramp r[k]=kT: e_ss = 1/Kv = T/(4K) = 0.1/(4K) = 0.025/K.

Check via the final value theorem: R(z) = Tz/(z−1)², E(z) = R/(1+L), and e_ss = lim (z−1)E(z) = lim Tz/((z−1)(1+L)) = T/lim[(z−1)L] = T/(4K). ✓.

**e_ss = T/(4K) = 0.025/K**

(Valid for K small enough that the closed loop is stable, as stated.)

**Topic:**
Discrete-time steady-state error

### Q2-513

**Question:**
The system $\dot{x}=Ax+Bu$, $y=Cx+Du$ has $A$ with rows $(0,1)$ and $(-2,-3)$, $B=(0,1)^{T}$, $C=(10,4)$ and $D=1$. Give the zeros of its transfer function from $u$ to $y$ as an ordered pair $(z_{1},z_{2})$ with $z_{1}<z_{2}$.

**Model answer:**
Transfer function: G(s) = C(sI−A)^{-1}B + D.

sI−A = [[s, −1],[2, s+3]], det = s² + 3s + 2.
(sI−A)^{-1}B = (1/det)·[1, s]^T (the second column of the adjugate: adj = [[s+3, 1],[−2, s]], times B = (1, s)).

C(sI−A)^{-1}B = (10 + 4s)/(s²+3s+2).

G(s) = (s² + 3s + 2 + 4s + 10)/(s²+3s+2) = (s² + 7s + 12)/(s²+3s+2).

Numerator roots: s² + 7s + 12 = (s+3)(s+4), so s = −3 and s = −4.

Poles are at −1 and −2, so there is no cancellation.

**(z₁, z₂) = (−4, −3)**

**Topic:**
Zeros of a state-space model

### Q2-514

**Question:**
A stable unity negative-feedback loop has peak sensitivity $M_{s}=\max_{\omega}|1/(1+L(i\omega))|=2$. Using only this value, give the guaranteed lower bounds on the gain margin (as a ratio, not in dB) and on the phase margin (in degrees) as an ordered pair (gain margin bound, phase margin bound). Give exact values.

**Model answer:**
Standard bounds from the peak sensitivity Ms:

- Gain margin: g_m ≥ Ms/(Ms − 1) = 2/(2 − 1) = 2
- Phase margin: φ_m ≥ 2·arcsin(1/(2Ms)) = 2·arcsin(1/4) ≈ 29°

**Derivation:**

Since |1+L(iω)| ≥ 1/Ms for all ω, the Nyquist curve stays outside a circle of radius 1/Ms centered at −1.

- **Gain margin:** The curve crosses the negative real axis at −1/g_m, and its distance from −1 must be at least 1/Ms. So 1 − 1/g_m ≥ 1/Ms, giving g_m ≥ Ms/(Ms−1) = 2.
- **Phase margin:** At the gain crossover, |L| = 1 and L = −e^{−iφ_m}, hence |1+L| = 2 sin(φ_m/2) ≥ 1/Ms. This gives φ_m ≥ 2 arcsin(1/(2Ms)) = 2 arcsin(1/4).

**Answer:** (2, 2·arcsin(1/4)°) ≈ (2, 28.96°)

**Topic:**
Robustness margins from peak sensitivity

### Q2-515

**Question:**
A motor with rotor inertia $J_{m}=0.005$ kg m$^{2}$ and viscous friction $b_{m}=0.0005$ N m s drives a load with inertia $J_{L}=0.2$ kg m$^{2}$ and viscous friction $b_{L}=0.05$ N m s through an ideal rigid gearbox; the motor turns 5 times for each turn of the load. What is the time constant, in seconds, of the motor speed response to a step in motor torque? Give the exact value.

**Model answer:**
Reflect the load to the motor shaft with gear ratio n = 5 (motor turns per load turn).

**Equivalent inertia at the motor:**
J_eq = J_m + J_L/n² = 0.005 + 0.2/25 = 0.005 + 0.008 = 0.013 kg m²

**Equivalent friction at the motor:**
b_eq = b_m + b_L/n² = 0.0005 + 0.05/25 = 0.0005 + 0.002 = 0.0025 N m s

**Time constant:**
τ = J_eq / b_eq = 0.013 / 0.0025 = 5.2 s

**τ = 5.2 s** (26/5 s)

**Topic:**
Gear trains and reflected inertia

### Q2-516

**Question:**
For $\dot{x}=Ax$ with $A$ having rows $(0,1)$ and $(-2,-3)$, and initial state $x(0)=(1,-2)^{T}$, give $x_{1}(t)$ for $t\geq0$ as an expression in $t$.

**Model answer:**
A = [[0,1],[-2,-3]], so x1' = x2 and x2' = -2x1 - 3x2. Eigenvalues satisfy λ² + 3λ + 2 = 0, so λ = -1, -2.

Then x1 = c1 e^{-t} + c2 e^{-2t}.

Initial conditions: x1(0) = 1 = c1 + c2, and x1'(0) = x2(0) = -2 = -c1 - 2c2.

From the first, c1 = 1 - c2. Substituting: -(1 - c2) - 2c2 = -2, so -1 - c2 = -2, giving c2 = 1 and c1 = 0.

**x₁(t) = e^{-2t}** for t ≥ 0.

Check: x2 = x1' = -2e^{-2t}, so x2(0) = -2 ✓, and x2' = 4e^{-2t} = -2e^{-2t} - 3(-2e^{-2t}) = 4e^{-2t} ✓.

**Topic:**
Modes and eigenvectors

### Q2-517

**Question:**
A unity negative-feedback loop has a stable plant with DC gain 99 and a controller with constant gain 1. The plant's DC gain then drops by 10%, and the loop remains stable. By what percentage does the closed-loop DC gain change? Give the exact value, negative for a decrease.

**Model answer:**
Closed-loop DC gain is T = KG/(1+KG), with K = 1.

**Before:** G = 99, so T = 99/100 = 0.99.

**After:** G drops 10%, so G = 89.1, giving T = 89.1/90.1 ≈ 0.988901.

**Percentage change:**

ΔT/T = (89.1/90.1 − 99/100) / (99/100)

Compute 89.1/90.1 = 891/901, and 99/100 as is:

(891/901) / (99/100) = (891·100)/(901·99) = 89100/89199 = 900/901

So the change is 900/901 − 1 = −1/901.

**Change = −1/901 ≈ −0.111%** (exactly −(100/901)%).

**Topic:**
Sensitivity to plant variation

### Q2-518

**Question:**
For the unity negative-feedback loop with $L(s)=\dfrac{K}{s(s+3)^{2}}$, one value $K>0$ places two of the closed-loop poles at $s=-\frac{1}{2}\pm i\frac{\sqrt{15}}{2}$. Give the third closed-loop pole and that value of $K$ as an ordered pair (pole, $K$). Give exact values.

**Model answer:**
Characteristic equation: s(s+3)^2 + K = s^3 + 6s^2 + 9s + K = 0.

The complex pair at s = -1/2 ± i√15/2 satisfies s^2 + s + 4 = 0 (sum of roots = -1, product = 1/4 + 15/4 = 4).

Factor: s^3 + 6s^2 + 9s + K = (s^2 + s + 4)(s + a).
Expanding: s^3 + (a+1)s^2 + (a+4)s + 4a.

Matching coefficients:
- a + 1 = 6 → a = 5
- a + 4 = 9 ✓ (consistent)
- K = 4a = 20

The third pole is s = -5.

**(−5, 20)**

**Topic:**
Root-locus pole-sum property

### Q2-519

**Question:**
For the unity negative-feedback loop with $L(s)=\dfrac{K}{s(s+2)}$, $K>0$, the 2% settling time of the closed-loop step response is estimated by $4/\sigma$, where $-\sigma$ is the real part of the slowest closed-loop pole. Let $a=2$. Claim: for $0<K<a^{2}/4$, increasing $K$ lengthens the estimate. Is the claim true or false?

**Model answer:**
Closed-loop characteristic equation: s² + 2s + K = 0, so the poles are s = −1 ± √(1 − K).

For 0 < K < 1 (which is K < a²/4 with a = 2), both poles are real:
- s₁ = −1 + √(1 − K) (slower, closer to the origin)
- s₂ = −1 − √(1 − K)

The slowest pole has σ = 1 − √(1 − K). As K increases from 0 to 1, √(1 − K) decreases, so σ increases from 0 to 1. The estimate 4/σ therefore decreases.

Check: K = 0.75 gives σ = 0.5 and an estimate of 8. K = 0.96 gives σ = 0.8 and an estimate of 5. A larger K gives a shorter estimate.

**The claim is false.** For 0 < K < 1, increasing K shortens the estimated settling time, from unbounded as K → 0 down to 4 at K = 1 (critical damping). The estimate only stops improving at K = 1, and for K > 1 the real part stays at −1, so the estimate stays at 4.

**Topic:**
Gain and settling time

### Q2-520

**Question:**
The impulse response of $G(s)=\dfrac{3s+1}{(s+2)(s+4)}$ is $g(t)$. Give $g(0^{+})$ and $\dot{g}(0^{+})$ as an ordered pair. Give exact values.

**Model answer:**
Partial fractions: G(s) = A/(s+2) + B/(s+4).

A = (3(−2)+1)/(−2+4) = −5/2
B = (3(−4)+1)/(−4+2) = (−11)/(−2) = 11/2

So g(t) = −(5/2)e^{−2t} + (11/2)e^{−4t}.

g(0⁺) = −5/2 + 11/2 = 3
ġ(t) = 5e^{−2t} − 22e^{−4t}, so ġ(0⁺) = 5 − 22 = −17

Check: G(s) is strictly proper with relative degree 1, so g(0⁺) = 3 (the leading coefficient ratio), which matches.

**(3, −17)**

**Topic:**
Initial value theorem

### Q2-521

**Question:**
Two state-space realizations of the same single-input, single-output system are related by the similarity transformation $x=Tz$ with $T$ invertible. Claim: the two realizations have the same characteristic polynomial and the same input matrix $B$. Is the claim true or false?

**Model answer:**
**False.**

With x = Tz, the original system ẋ = Ax + Bu, y = Cx + Du becomes

ż = T⁻¹AT z + T⁻¹B u, y = CT z + Du.

So the new matrices are Ā = T⁻¹AT, B̄ = T⁻¹B, C̄ = CT, D̄ = D.

- **Characteristic polynomial: the same.** det(sI − T⁻¹AT) = det(T⁻¹(sI − A)T) = det(sI − A), since similar matrices have equal characteristic polynomials.
- **Input matrix B: not the same in general.** It becomes B̄ = T⁻¹B, which equals B only for special T (for example T = I, or when T fixes B). The input matrix is therefore not invariant under a similarity transformation.

The claim is half right: the characteristic polynomial (and hence the eigenvalues and transfer function) is preserved, but B changes to T⁻¹B, so the claim as stated is false.

**Topic:**
Controllability under coordinate change

### Q2-522

**Question:**
For the unity negative-feedback loop with $L(s)=\dfrac{4}{s(s+2)}$ and a unit step reference, give the integral of the squared error $\int_{0}^{\infty}e(t)^{2}\,dt$, where $e=r-y$. Give the exact value.

**Model answer:**
Closed loop: T = 4/(s²+2s+4). Error E(s) = R·S = (1/s)·s(s+2)/(s²+2s+4) = (s+2)/(s²+2s+4).

We need ∫e² dt = (1/2π)∫|E(jω)|² dω for E(s) = (s+2)/(s²+2s+4).

Use the standard formula for I = ∫e² dt with E(s) = (b1 s + b0)/(a2 s² + a1 s + a0):

I = (b1² a0 + b0² a2) / (2 a0 a1 a2)

Here b1 = 1, b0 = 2, a2 = 1, a1 = 2, a0 = 4:

I = (1·4 + 4·1) / (2·4·2·1) = 8/16 = 1/2

Check by time domain: s²+2s+4 = (s+1)²+3, so E = (s+1)/((s+1)²+3) + 1/((s+1)²+3), giving e(t) = e^{-t}(cos√3 t + (1/√3) sin√3 t).

e² integral: e^{-2t}(cos² + (2/√3) sin cos + (1/3) sin²).
- ∫e^{-2t}cos²(√3 t) = ½(1/2 + Re 1/(2−2√3 j)) = ½(1/2 + 2/(4+12)) = ½(1/2+1/8) = 5/16
- ∫e^{-2t} sin cos = ½∫e^{-2t} sin(2√3 t) = ½·(2√3/(4+12)) = √3/16; times 2/√3 gives 1/8
- ∫e^{-2t}sin² = ½(1/2 − 1/8) = 3/16; times 1/3 gives 1/16

Sum: 5/16 + 2/16 + 1/16 = 8/16 = 1/2 ✓.

**∫₀^∞ e(t)² dt = 1/2**

**Topic:**
Integral performance indices

### Q2-523

**Question:**
The system $\dot{x}_{1}=x_{2}$, $\dot{x}_{2}=-x_{1}+u$ is sampled with a zero-order hold and sample period $T=1$ s. Is the resulting discrete-time system controllable? Answer true or false.

**Model answer:**
**True.**

The system is a harmonic oscillator with ω = 1, so

- A = [[0, 1], [−1, 0]], B = [0, 1]ᵀ
- e^{Aτ} = [[cos τ, sin τ], [−sin τ, cos τ]]

Sampling with a zero-order hold at T = 1 gives

- A_d = e^{A}, which is [[cos 1, sin 1], [−sin 1, cos 1]]
- B_d = ∫₀¹ e^{Aτ}B dτ = [1 − cos 1, sin 1]ᵀ

The continuous-time pair (A, B) is controllable. Sampling can destroy controllability only at pathological sample periods, where the imaginary parts of the eigenvalues ±j differ by an integer multiple of 2π/T. Equivalently, this happens when T = kπ for a nonzero integer k.

Here T = 1 is not a multiple of π, so controllability is preserved.

As a check, B_d is a nonzero vector and not an eigenvector of A_d, because A_d is a rotation by 1 rad, which is not a multiple of π. So [B_d, A_d B_d] has full rank 2, and the discrete-time system is controllable.

**Topic:**
Sampling and controllability

### Q2-524

**Question:**
An actuator with a dead zone (zero output for inputs between $-0.5$ and $0.5$, and output equal to input minus $0.5$ in magnitude outside that band) drives the stable plant $P(s)=\dfrac{1}{s+1}$ in a unity negative-feedback loop with a PI controller. The reference is the constant $r=2$. Claim: if the closed loop settles to a constant equilibrium, the steady-state error at that equilibrium is nonzero, because the controller output must exceed the dead zone. Is the claim true or false?

**Model answer:**
**The claim is false.**

At a constant equilibrium, every signal is constant. The PI controller is u = Kp·e + Ki∫e dt. For u to be constant, the integrator state must stop changing, which requires e = 0. So the steady-state error is zero, provided an equilibrium exists.

Checking that the equilibrium exists:

- With e = 0, the output is y = r = 2.
- The plant has DC gain P(0) = 1, so the actuator output must be v = 2.
- Outside the dead zone, v = u − 0.5, so the actuator input must be u = 2.5. This is above 0.5, so it is outside the dead zone and consistent.
- The integrator holds u = 2.5 on its own, since Kp·e = 0 and Ki∫e dt = 2.5.

The controller output does have to exceed the dead-zone threshold, but the integral term supplies that value without needing any residual error. A dead zone cannot force a steady-state error in a loop with integral action. It can only cause a delay, because the integrator has to wind up to 2.5, and possibly limit cycles. If the loop settles, it settles at e = 0.

**Topic:**
Dead zone and integral action

### Q2-525

**Question:**
A standard second-order system $\dfrac{\omega_{n}^{2}}{s^{2}+2\zeta\omega_{n}s+\omega_{n}^{2}}$ with $0<\zeta<1$ has an impulse response proportional to $e^{-t}\sin(2t)$ for $t\geq0$. Give $(\zeta,\omega_{n})$ as exact values.

**Model answer:**
The impulse response of the standard second-order system is

$$
h(t) = \frac{\omega_n}{\sqrt{1-\zeta^2}}\, e^{-\zeta\omega_n t}\sin\!\left(\omega_n\sqrt{1-\zeta^2}\,t\right), \quad t \ge 0.
$$

Matching this to $e^{-t}\sin(2t)$ requires:

- Decay rate: $\zeta\omega_n = 1$
- Damped frequency: $\omega_n\sqrt{1-\zeta^2} = 2$

Then $\omega_n^2 = (\zeta\omega_n)^2 + (\omega_n\sqrt{1-\zeta^2})^2 = 1 + 4 = 5$, so $\omega_n = \sqrt{5}$.

From $\zeta\omega_n = 1$, we get $\zeta = 1/\sqrt{5}$. This lies in $(0,1)$, as required.

**Answer:** $(\zeta,\omega_n) = \left(\dfrac{1}{\sqrt5},\ \sqrt5\right) = \left(\dfrac{\sqrt5}{5},\ \sqrt5\right)$

**Topic:**
Second-order parameters from a response

### Q2-526

**Question:**
A mass-spring-damper system released from a displaced position at rest oscillates freely, and the ratio of each displacement peak to the next peak one period later is $e^{2\pi/\sqrt{3}}$. Assuming a linear second-order model with $0<\zeta<1$, what is its damping ratio $\zeta$? Give the exact value.

**Model answer:**
Successive peaks of a free damped oscillation are separated by one damped period, so the peak ratio is

x₁/x₂ = exp(2πζ/√(1−ζ²)).

This is the logarithmic decrement δ = 2πζ/√(1−ζ²).

Setting it equal to the given ratio:

2πζ/√(1−ζ²) = 2π/√3

ζ/√(1−ζ²) = 1/√3

Squaring both sides:

3ζ² = 1 − ζ²

4ζ² = 1

ζ = 1/2

This satisfies 0 < ζ < 1.

**ζ = 1/2**

**Topic:**
Damping from measured decay

### Q2-527

**Question:**
A sampled drive alternates two update laws indefinitely. At even ticks it uses $x_{k+1}=x_k/2+r$; at odd ticks it uses $x_{k+1}=-x_k/4+2r$, for fixed real command $r$. Find the unique initial state at tick zero that puts the drive immediately on its period-two steady response. Give $x_0$ as a function of $r$.

**Model answer:**
Let's denote the sequence by $x_0, x_1, x_2, x_3, \ldots$, with the **update law alternates every step**. 

Given:
- At **even** ticks (i.e., for $k = 0, 2, 4,\ldots$):  
  $x_{k+1} = \frac{x_k}{2} + r$
- At **odd** ticks (i.e., for $k = 1, 3, 5, \ldots$):  
  $x_{k+1} = -\frac{x_k}{4} + 2r$

We want to **find the value of $x_0$ that produces a period-two steady-state response starting right away**.

That is, $x_0, x_1, x_2, x_3, \ldots$ stay perpetually on a pattern  
$x_0, x_1, x_0, x_1, x_0, x_1, \ldots$:

So,
- $x_0$ is followed by $x_1$
- $x_2 = x_0$
- $x_3 = x_1$
- etc.

**Step 1: Write the equations for the period-two solution**

Let $a = x_0$, $b = x_1$.

**The laws are**

- $x_1 = \frac{x_0}{2} + r  \implies  b = \frac{a}{2} + r$
- $x_2 = - \frac{x_1}{4} + 2r \implies x_2 = - \frac{b}{4} + 2r$
  
But $x_2 = x_0 = a$

So,

$$
a = -\frac{b}{4} + 2r
$$

This gives us a **system of two linear equations**:

$$
\begin{cases}
b = \frac{a}{2} + r\\
a = -\frac{b}{4} + 2r
\end{cases}
$$

**Step 2: Solve the system**

**Substitute** the first equation into the second:

$$
a = -\frac{1}{4}\left(\frac{a}{2} + r\right) + 2r \\
a = -\frac{a}{8} -\frac{r}{4} + 2r
$$

Bring all terms involving $a$ to one side:

$$
a + \frac{a}{8} = 2r - \frac{r}{4} \\
\frac{8a}{8} + \frac{a}{8} = \frac{8r}{4} - \frac{r}{4} \\
\frac{9a}{8} = \frac{7r}{4}
$$

Solve for $a$:

$$
9a = 2 \times 7 r \\
9a = 14 r \\
a = \frac{14}{9}r
$$

**Step 3: Verify and collect answer**

Therefore, the unique initial value is:

$$
\boxed{x_0 = \frac{14}{9}r}
$$

This will put the drive immediately onto the period-two response.

**(If needed, you can also find $x_1$ )**

From earlier:

$$
b = \frac{a}{2} + r = \frac{1}{2} \left(\frac{14}{9} r \right) + r = \frac{7}{9} r + r = \frac{16}{9} r
$$

**Final Answer**

$$
\boxed{
x_0 = \frac{14}{9}\,r
}
$$

is the **unique initial state** that immediately puts the sequence on its period-two steady response.

**Topic:**
Periodic initialization of an alternating hold

### Q2-528

**Question:**
Two stable experiments use the same unknown positive plant DC gain $p$ and sensor DC gain $h$. The measured physical output is $y$, and at equilibrium the actuator drives the plant with $g(r-hy)$. The measured ratios $y/r$ are $m$ at $g=1$ and $n$ at $g=2$. Both measurements are exact and compatible with finite positive gains. Eliminate $p$ and give $h$ as a function of $m,n$.

**Model answer:**
Let's organize and solve the problem step by step.

**Restating the Problem**

Given:

- Plant DC gain: $p > 0$
- Sensor DC gain: $h > 0$
- **System at equilibrium:** The actuator generates plant input $u = g(r - h y)$ (i.e., error-based actuation)
- The plant's output: $y = p u$ (since DC, steady state: no dynamics, just gains)
- Measured ratios: $\frac{y}{r} = m$ when $g = 1$, and $\frac{y}{r} = n$ when $g = 2$.
- **Goal:** Eliminate $p$ and express $h$ solely in terms of $m$ and $n$.

**1. Write the output equation**

At equilibrium,

$$
u = g(r - h y)\\
y = p u = p g(r - h y)
$$

So,

$$
y = p g(r - h y)
$$

$$
y = p g r - p g h y
$$

$$
y + p g h y = p g r
$$

$$
y (1 + p g h) = p g r
$$

$$
y = \frac{p g r}{1 + p g h}
$$

$$
\frac{y}{r} = \frac{p g}{1 + p g h}
$$

Now, define $M(g) = \frac{y}{r} = \frac{p g}{1 + p g h}$.

We have two measurements:

- For $g=1$: $m = \frac{p}{1 + p h}$
- For $g=2$: $n = \frac{2 p}{1 + 2 p h}$

**2. Write the system of equations**

$$
m = \frac{p}{1 + p h}
$$

$$
n = \frac{2p}{1 + 2 p h}
$$

We need to **eliminate $p$** and solve for $h$ in terms of $m$ and $n$.

**3. Express $p$ from the first equation**

From the first:

$$
m = \frac{p}{1 + p h}
$$

$$
m (1 + p h) = p
$$

$$
m + m p h = p
$$

$$
m p h - p + m = 0
$$

$$
p (m h - 1) = -m
$$

$$
p = \frac{-m}{m h - 1}
$$

Alternatively, make sign explicit by rearranging:

$$
m p h - p = -m
$$

$$
p (m h - 1) = -m
$$

$$
p = \frac{-m}{m h - 1}
$$

(We'll see if the sign is consistent; recall all gains must be positive.)

But let's try another approach: Express $p h$:

$$
m = \frac{p}{1 + p h}
\implies m (1 + p h) = p
\implies m + m p h = p
\implies m p h = p - m
\implies p h = \frac{p - m}{m}
\implies p h = \frac{p}{m} - 1
$$

Alternatively, let's directly solve for $h$:

**4. Express $h$ in Terms of $m$ and $n$**

Now, use the two equations:

$$
m = \frac{p}{1 + p h}
\tag{1}
$$

$$
n = \frac{2 p}{1 + 2 p h}
\tag{2}
$$

From (1):

$$
1 + p h = \frac{p}{m}
$$

$$
p h = \frac{p}{m} - 1
$$

From (2):

$$
1 + 2 p h = \frac{2 p}{n}
$$

$$
2 p h = \frac{2 p}{n} - 1
$$

$$
p h = \frac{p}{n} - \frac{1}{2}
$$

Set the two expressions for $p h$ equal since both describe $p h$:

$$
\frac{p}{m} - 1 = \frac{p}{n} - \frac{1}{2}
$$

Now rearrange:

$$
\frac{p}{m} - \frac{p}{n} = 1 - \frac{1}{2}
$$

$$
p \left( \frac{1}{m} - \frac{1}{n} \right) = \frac{1}{2}
$$

$$
p \left( \frac{n - m}{mn} \right) = \frac{1}{2}
$$

$$
p = \frac{mn}{2 (n-m)}
$$

Now plug **this expression for $p$** into one of the previous equations and solve for $h$. Let's use (1):

$$
m = \frac{p}{1 + p h}
$$

$$
1 + p h = \frac{p}{m}
$$

$$
p h = \frac{p}{m} - 1
$$

$$
h = \frac{1}{m} - \frac{1}{p}
$$

Now substitute the $p$ we just calculated:

$$
h = \frac{1}{m} - \frac{2(n - m)}{mn}
$$

$$
h = \frac{1}{m} - \frac{2(n-m)}{mn}
= \frac{n}{m n} - \frac{2(n-m)}{m n}
= \frac{n - 2(n-m)}{m n}
= \frac{n - 2 n + 2m}{m n}
= \frac{-n + 2 m}{m n}
= \frac{2 m - n}{m n}
$$

**Final Answer**

$$
\boxed{
h = \frac{2m - n}{mn}
}
$$

**Summary of Method**

- Equilibrium output: $\frac{y}{r} = \frac{p g}{1 + p g h}$
- Measured at $g=1$: $m$, at $g=2$: $n$
- Set up two equations, eliminate $p$
- Obtain $h = \frac{2m - n}{mn}$

**Assumptions**:

- $m,n > 0$
- The result $h > 0$ requires $2m > n$ (since $m,n > 0$), which simply says the two measured values are compatible with positive gains.

**Topic:**
Identifying a sensor by switching an actuator gain

### Q2-529

**Question:**
Two signed motor commands produce total force $f=u+v$. A shared power converter permits precisely the commands satisfying $(u-v)^2+(u+2v)^2\leq b^2$, with $b>0$. The reachable forces form the closed interval $[-F,F]$. Derive its positive endpoint $F$ in terms of $b$.

**Model answer:**
Let's solve the problem step by step.

**Given:**

- Two signed motor commands: $u$ and $v$
- Total force: $f = u + v$
- Feasibility region: $(u-v)^2 + (u+2v)^2 \leq b^2$, where $b > 0$
- Reachable forces: closed interval $[ -F, F ]$
- Task: Express the positive endpoint $F$ in terms of $b$.

**1. Express the Constraint in Terms of $u$ and $v$**

$$
(u-v)^2 + (u+2v)^2 \leq b^2
$$

Expand both terms:

- $(u-v)^2 = u^2 - 2uv + v^2$
- $(u+2v)^2 = u^2 + 4uv + 4v^2$

Sum:

$$
(u-v)^2 + (u+2v)^2 = (u^2 - 2uv + v^2) + (u^2 + 4uv + 4v^2)
= (u^2 + u^2) + (-2uv + 4uv) + (v^2 + 4v^2)
= 2u^2 + 2uv + 5v^2
$$

So the constraint is:

$$
2u^2 + 2uv + 5v^2 \leq b^2
$$

**2. Optimize $f = u+v$ under the Constraint**

Let's define:

$$
f = u + v
\implies u = f - v
$$

Substitute into the constraint:

$$
2u^2 + 2uv + 5v^2 = 2(f-v)^2 + 2(f-v)v + 5v^2
$$

Expand:

- $2(f-v)^2 = 2(f^2 - 2fv + v^2) = 2f^2 - 4fv + 2v^2$
- $2(f-v)v = 2f v - 2v^2$
- So, sum all:

$$
2u^2 + 2uv + 5v^2 = (2f^2 - 4fv + 2v^2) + (2f v - 2v^2) + 5v^2
= 2f^2 - 4fv + 2v^2 + 2fv - 2v^2 + 5v^2
$$

Combine like terms:
- $-4fv + 2fv = -2fv$
- $2v^2 - 2v^2 + 5v^2 = 5v^2$

So:

$$
2f^2 - 2fv + 5v^2 \leq b^2
$$

**3. For a Given $f$, What is Feasible? Maximize/Minimize $f$.**

We want the maximum $F$ such that _there is at least one pair $(u, v)$ or equivalently $v$_ where the constraint is met. For the endpoints, for each $f$ (fixed), the minimal value of the constraint as $v$ varies must be $\leq b^2$. The maximum possible $f$ corresponds to the **largest real $f$ such that for some $v$, $2f^2 - 2fv + 5v^2 \leq b^2$**.

Put another way: **For each $f$, the minimum value of $2f^2 - 2fv + 5v^2$ over $v$ must be less than or equal to $b^2$. The maximal such $f$ is the endpoint $F$.**

Let’s find the minimum of $h(v) = 2f^2 - 2f v + 5v^2$ with respect to $v$:

- $h(v) = 5v^2 - 2fv + 2f^2$
- This is a quadratic in $v$

Minimum at:

$$
v_* = \frac{-(-2f)}{2 \cdot 5} = \frac{2f}{10} = \frac{f}{5}
$$

Plug back in to get the minimum value:

$$
h(v_*) = 2f^2 - 2f v_* + 5v_*^2
= 2f^2 - 2f \left(\frac{f}{5}\right) + 5\left(\frac{f}{5}\right)^2
$$

Calculate:

- $-2f \cdot \frac{f}{5} = -\frac{2}{5} f^2$
- $5 \cdot \left(\frac{f^2}{25}\right) = \frac{f^2}{5}$

Sum:

$$
h(v_*) = 2f^2 - \frac{2}{5}f^2 + \frac{1}{5}f^2
= 2f^2 - \frac{2}{5}f^2 + \frac{1}{5}f^2
= 2f^2 - \frac{1}{5}f^2
= \frac{10}{5}f^2 - \frac{1}{5}f^2 = \frac{9}{5}f^2
$$

So, the minimal value is $\displaystyle \frac{9}{5} f^2$. Set this less than or equal to $b^2$:

$$
\frac{9}{5} f^2 \leq b^2
$$

So

$$
f^2 \leq \frac{5}{9}b^2
\implies f \leq \frac{b}{3/\sqrt{5}} = \frac{b\sqrt{5}}{3}
$$

So, the positive endpoint is

$$
\boxed{
F = \frac{\sqrt{5}}{3} b
}
$$

**Summary:**  
The maximum attainable force is:

$$
\boxed{F = \frac{\sqrt{5}}{3} b}
$$

**Topic:**
Force authority with coupled motor current limits

### Q2-530

**Question:**
At a manual-to-automatic handoff the PI controller uses $u=2(r-q)+I$, $\dot I=3(r-q)$ and $\dot q=4(y-q)$. At the switching instant $r=2$, $\dot r=-1$ and $y=1$. The manual actuator command is $-1$ and its slope is zero. Both internal states can be initialized independently. Choose the ordered pair $(q(0),I(0))$ giving continuity of both command and first derivative. Give exact values.

**Model answer:**
Let's analyze the problem step by step:

**Given at the switching instant (let's call it $t=0$):**

- $r = 2$ (reference input)
- $\dot{r} = -1$
- $y = 1$
- Manual actuator command: $u_{\text{man}} = -1$
- Slope of manual command: $\frac{du_{\text{man}}}{dt} = 0$
- The PI controller equations are:

$$
u = 2(r-q) + I
$$

$$
\dot I = 3(r-q)
$$

$$
\dot q = 4(y-q)
$$

We are to **choose $(q(0), I(0))$ so that both the actuator command and its derivative are continuous at $t=0$**, i.e.,

1. $u(0) = u_{\text{man}} = -1$
2. $\frac{du}{dt}\bigg|_{t=0} = \frac{du_{\text{man}}}{dt} = 0$

Let's compute each:

**1. **Command continuity:** $u(0) = u_{\text{man}}$**

At $t=0$ (immediately after handoff),

$$
u(0) = 2(r(0)-q(0)) + I(0) = -1
$$

Given $r(0) = 2$:

$$
2(2 - q(0)) + I(0) = -1
\implies 4 - 2q(0) + I(0) = -1
\implies I(0) = 2q(0) - 5
$$

**2. **Derivative continuity:** $\frac{du}{dt} = 0$ at $t=0$**

Compute $\frac{du}{dt}$:

$$
u = 2(r-q) + I
$$

$$
\frac{du}{dt} = 2(\dot r - \dot q) + \dot I
$$

Now, substitute the given formulas:

- $\dot I = 3(r-q)$
- $\dot q = 4(y-q)$
- $\dot r = -1$
- $r = 2$
- $y = 1$
- $q(0)$ is unknown

So,

$$
\frac{du}{dt}\bigg|_{t=0} = 2(\dot r - \dot q) + \dot I = 2(-1 - \dot q) + \dot I
$$

Now, compute $\dot q$ and $\dot I$:

- $\dot q = 4(1 - q(0))$
- $\dot I = 3(2 - q(0))$

Plug these in:

$$
\frac{du}{dt} = 2(-1 - 4(1-q(0))) + 3(2-q(0))
$$

Let's expand:

- $-1 - 4(1-q(0)) = -1 - 4 + 4q(0) = -5 + 4q(0)$
- $2(-5 + 4q(0)) = -10 + 8q(0)$
- Add $3(2-q(0)) = 6 - 3q(0)$:

So,

$$
\frac{du}{dt} = (-10 + 8q(0)) + (6 - 3q(0)) = (-10+6) + (8q(0) - 3q(0)) = -4 + 5q(0)
$$

Set derivative to zero for continuity:

$$
-4 + 5q(0) = 0 \implies q(0) = \frac{4}{5}
$$

Now use the previous result for $I(0)$:

$$
I(0) = 2q(0) - 5 = 2 \cdot \frac{4}{5} - 5 = \frac{8}{5} - 5 = \frac{8}{5} - \frac{25}{5} = -\frac{17}{5}
$$

**Final answer:**

$$
\boxed{
\left(q(0), I(0)\right) = \left(\frac{4}{5},\ -\frac{17}{5}\right)
}
$$

**Topic:**
Matching the command and slope during PI transfer

### Q2-531

**Question:**
Three free modes have mutually distinct decay rates. Sensors report $y_1=x_1+2x_2$, $y_2=x_2+3x_3$ and $y_3=2x_1+x_3$. Design a static readout $w_1y_1+w_2y_2+w_3y_3$ that reproduces $x_2$ for every initial state and every time. Give the unique ordered triple of weights.

**Model answer:**
Given:

- **State vector:** $(x_1, x_2, x_3)$ are the three modal amplitudes (states), free modes.
- **Sensor readings (outputs):**
  
$$
\begin{aligned}
  y_1 &= x_1 + 2x_2 \\
  y_2 &= x_2 + 3x_3 \\
  y_3 &= 2x_1 + x_3 \\
  \end{aligned}
$$

- **Goal:** Find weights $(w_1, w_2, w_3)$ so that for all $(x_1, x_2, x_3)$:
  
$$
w_1y_1 + w_2y_2 + w_3y_3 = x_2
$$

Let's find those weights.

**Set up the system**

Let’s write the outputs as a vector equation:

$$
\begin{bmatrix}
y_1 \\ y_2 \\ y_3
\end{bmatrix}
=
\begin{bmatrix}
1 & 2 & 0 \\
0 & 1 & 3 \\
2 & 0 & 1
\end{bmatrix}
\begin{bmatrix}
x_1 \\ x_2 \\ x_3
\end{bmatrix}
$$

Call the measurement matrix $C$:

$$
C = \begin{bmatrix}
1 & 2 & 0 \\
0 & 1 & 3 \\
2 & 0 & 1
\end{bmatrix}
$$

We want:

$$
w_1 y_1 + w_2 y_2 + w_3 y_3 = x_2 \qquad \forall (x_1, x_2, x_3)
$$

Or, in vector forms:

$$
\begin{aligned}
w^\top y &= x_2 \\
w^\top C x &= x_2 \\
\end{aligned}
$$

for all $x$, which means:

$$
w^\top C = \begin{bmatrix} 0 & 1 & 0 \end{bmatrix}
$$

That is, the vector $w^\top C$ is the row vector that selects $x_2$.

So $w$ is the row vector solving:

$$
w^\top C = [0\ \ 1\ \ 0]
$$

Write $w = \begin{bmatrix} w_1 \\ w_2 \\ w_3 \end{bmatrix}$.

**Solve the system**

Let’s write the matrix equation in terms of unknowns:

$$
w_1
\begin{bmatrix}
1 & 2 & 0
\end{bmatrix}
+ w_2
\begin{bmatrix}
0 & 1 & 3
\end{bmatrix}
+ w_3
\begin{bmatrix}
2 & 0 & 1
\end{bmatrix}
= [0\ \ 1\ \ 0]
$$

So, sum the coefficients to get three equations:

- For $x_1$: $w_1\cdot 1 + w_2\cdot 0 + w_3\cdot 2 = 0$
- For $x_2$: $w_1\cdot 2 + w_2\cdot 1 + w_3\cdot 0 = 1$
- For $x_3$: $w_1\cdot 0 + w_2\cdot 3 + w_3\cdot 1 = 0$

So:

$$
\begin{cases}
w_1 + 2w_3 = 0        & (1) \\
2w_1 + w_2 = 1        & (2) \\
3w_2 + w_3 = 0        & (3) \\
\end{cases}
$$

**From (1):**
$w_1 + 2w_3 = 0 \implies w_1 = -2w_3$

**From (3):**
$3w_2 + w_3 = 0 \implies w_2 = -\frac{1}{3}w_3$

Plug both into (2):

$$
2w_1 + w_2 = 1 \\
2(-2w_3) + \left(-\frac{1}{3}w_3\right) = 1 \\
-4w_3 - \frac{1}{3}w_3 = 1 \\
$$

$$
-\left(4 + \frac{1}{3}\right) w_3 = 1 \\
-\frac{13}{3} w_3 = 1 \\
w_3 = -\frac{3}{13}
$$

Thus:

- $w_1 = -2w_3 = -2 \left(-\frac{3}{13}\right) = \frac{6}{13}$
- $w_2= -\frac{1}{3}w_3 = -\frac{1}{3}\left(-\frac{3}{13}\right) = \frac{1}{13}$
- $w_3 = -\frac{3}{13}$

**Final Answer**

> The unique ordered triple of weights is:
> 
$$
> \boxed{
> \left(
> \frac{6}{13},\ \frac{1}{13},\ -\frac{3}{13}
> \right)
> }
>
$$

**Check**

Let's check:

$$
w_1 y_1 + w_2 y_2 + w_3 y_3 = w^\top y
$$

Substitute:

$$
\frac{6}{13} y_1 + \frac{1}{13} y_2 - \frac{3}{13} y_3
$$

Plug in expressions for $y_i$:

$$
\frac{6}{13} (x_1 + 2x_2) + \frac{1}{13} (x_2 + 3x_3) - \frac{3}{13}(2x_1 + x_3)
$$

Multiply out:

- $x_1:$ $\frac{6}{13} x_1 - \frac{6}{13} x_1 = 0$
- $x_2:$ $\frac{6}{13}\cdot 2 x_2 + \frac{1}{13}x_2 = \frac{12}{13} x_2 + \frac{1}{13}x_2 = \frac{13}{13}x_2 = x_2$
- $x_3:$ $\frac{1}{13} \cdot 3 x_3 - \frac{3}{13} x_3 = \frac{3}{13} x_3 - \frac{3}{13} x_3 = 0$

So, the static readout produces precisely $x_2$.

**Summary**

$$
\boxed{
(w_1,\, w_2,\, w_3) = \left(\frac{6}{13},\ \frac{1}{13},\ -\frac{3}{13}\right)
}
$$

**Topic:**
Sensor weights for isolating a physical mode

### Q2-532

**Question:**
A cart moving toward a target has $\dot x=v$ and, under full braking while $v>0$, $\dot v=-a-bv$ with $a,b>0$. The brake is released at the first instant of zero speed. At speed $v_0>0$, how much distance must remain to the target to stop exactly there under full braking? Give the exact distance in terms of $a,b,v_0$.

**Model answer:**
Given:

- The cart's position is $x$, velocity is $v$.
- Equation of motion when braking (for $v > 0$):
  
$$
\dot{v} = -a - b v \qquad (a, b > 0)
$$

- Initial speed when starting braking: $v_0 > 0$.
- At the first instant when $v = 0$, brakes are released.
- **Goal:** Find the distance $d$ (between the cart and the target at the moment when $v = v_0$) such that the cart stops exactly at the target under this braking law.

Let:

- $x_0$: position where braking begins ($v = v_0$).
- $x_1$: where $v = 0$ (the stop point; this must be the target).
- Want: $d = x_1 - x_0$ (distance over which braking occurs from $v_0$ to rest).

Let's calculate.

**1. **Solve the velocity equation**

$$
\dot{v} = -a - b v
$$

with initial condition $v(0) = v_0$.

Separation:

$$
\frac{dv}{dt} = -a - b v
$$

$$
\frac{dv}{-a - b v} = dt
$$

Integrate both sides:

The left side:

$$
\int_{v_0}^{0} \frac{dv}{-a-bv} = \int_0^{T} dt
$$

where $T$ is the stopping time.

Left side (let's factor -1):

$$
\int_{v_0}^{0} \frac{dv}{-a-bv}
= -\int_{v_0}^{0} \frac{dv}{a + b v}
= -\left[\frac{1}{b} \ln|a + bv|\right]_{v_0}^0
$$

$$
= -\frac{1}{b} \left( \ln(a) - \ln(a + b v_0) \right)
= -\frac{1}{b} \ln\left( \frac{a}{a + b v_0} \right)
= \frac{1}{b} \ln\left( \frac{a + b v_0}{a} \right)
$$

So the stopping time:

$$
T = \frac{1}{b} \ln \left( \frac{a + b v_0}{a} \right)
$$

**2. **Compute the stopping distance**

Recall $\dot{x} = v$:

$$
d = \int_{0}^T v(t) \, dt
$$

But let's express $v$ as a function of $t$ first:

From the ODE:

$$
\dot{v} + b v = -a
$$

The integrating factor is $e^{b t}$:

$$
\frac{d}{dt}(v e^{b t}) = -a e^{b t}
\implies v e^{b t} = -\frac{a}{b} e^{b t} + C
$$

$$
v = -\frac{a}{b} + C e^{-b t}
$$

At $t = 0$, $v(0) = v_0$:

$$
v_0 = -\frac{a}{b} + C \implies C = v_0 + \frac{a}{b}
$$

So,

$$
v(t) = -\frac{a}{b} + \left( v_0 + \frac{a}{b} \right) e^{-b t}
$$

Calculate $d$:

$$
d = \int_0^T v(t) dt = \int_0^T \left[ -\frac{a}{b} + \left( v_0 + \frac{a}{b} \right) e^{-b t} \right] dt
$$

$$
= \int_0^T \left( -\frac{a}{b} \right) dt + \int_0^T \left( v_0 + \frac{a}{b} \right) e^{-b t} dt
$$

$$
= -\frac{a}{b} T + \left( v_0 + \frac{a}{b} \right) \left[ -\frac{1}{b} e^{-b t} \right]_0^T
$$

$$
= -\frac{a}{b} T + \left( v_0 + \frac{a}{b} \right) \left( - \frac{1}{b} e^{-b T} + \frac{1}{b} \right )
$$

$$
= -\frac{a}{b} T + \frac{v_0 + \frac{a}{b}}{b} (1 - e^{-b T})
$$

Substitute $T$:

Recall from above:

$$
T = \frac{1}{b} \ln \left( 1 + \frac{b v_0}{a} \right )
$$

and

$$
e^{-b T} = \frac{a}{a + b v_0}
$$

So,

- $v_0 + \frac{a}{b} = \frac{b v_0 + a}{b}$

Therefore:

$$
d = -\frac{a}{b} T + \frac{b v_0 + a}{b^2} (1 - e^{-b T})
$$

Now, plug in $T$ and $e^{-b T}$:

- $T = \frac{1}{b} \ln(1 + \frac{b v_0}{a})$

$$
1 - e^{-b T} = 1 - \frac{a}{a + b v_0} = \frac{b v_0}{a + b v_0}
$$

- $b v_0 + a$ is as is.

So:

$$
d = -\frac{a}{b^2} \ln\left(1 + \frac{b v_0}{a}\right) + \frac{b v_0 + a}{b^2} \left( \frac{b v_0}{a + b v_0} \right)
$$

$$
= -\frac{a}{b^2} \ln\left( 1 + \frac{b v_0}{a} \right ) + \frac{b v_0 (b v_0 + a)}{b^2 (a + b v_0)}
$$

$$
= -\frac{a}{b^2} \ln\left( 1 + \frac{b v_0}{a} \right ) + \frac{v_0 (b v_0 + a)}{b (a + b v_0)}
$$

And that's the exact answer.

**Final formula**

$$
\boxed{
d = -\frac{a}{b^2} \ln\!\left( 1 + \frac{b v_0}{a} \right) + \frac{v_0 (b v_0 + a)}{b (a + b v_0)}
}
$$

where

- $a, b > 0$: braking parameters,
- $v_0 > 0$: initial speed.

This is the distance you should remain from the target (at speed $v_0$) to stop exactly at the target under full braking.

**Topic:**
Stopping surface with viscous drag

### Q2-533

**Question:**
At one frequency the loop value is $L=2\exp(j(\pi/2+\theta))$ with unknown phase error $-\delta\leq\theta\leq\delta$ and $0\leq\delta\leq\pi/2$. The sensitivity is $S=1/(1+L)$. Find the largest half-width $\delta$ for which $|S|\leq1/2$ for every permitted error. Give an exact value in radians.

**Model answer:**
Given:

- The loop transfer function $L = 2 \exp(j(\pi/2 + \theta))$, with $-\delta \leq \theta \leq \delta$, $0 \leq \delta \leq \pi/2$
- The sensitivity function: 
$$
S = \frac{1}{1 + L}
$$

- We require $|S| \leq \frac{1}{2}$ **for all** permitted $\theta$.

We are to find the **largest possible $\delta$** (in radians) such that this holds.

**Step 1: Write $L$ explicitly**

$$
L = 2 e^{j(\pi/2+\theta)} = 2j e^{j\theta} = 2j (\cos\theta + j\sin\theta) = -2\sin\theta + j\,2\cos\theta
$$

So,

$$
L = -2 \sin\theta + j\,2 \cos\theta
$$

**Step 2: $1 + L$**

$$
1 + L = 1 + 2j e^{j\theta}
$$

Or,

$$
1 + L = 1 + 2j e^{j\theta}
$$

But perhaps writing out in rectangular components is better:

$$
1 + L = 1 + 2j (\cos\theta + j\sin\theta)
= 1 + 2j\cos\theta + 2j^2\sin\theta
= 1 + 2j\cos\theta - 2\sin\theta
$$

$$
= (1 - 2\sin\theta) + j\,2\cos\theta
$$

**Step 3: Compute $S = \frac{1}{1+L}$ in magnitude**

$$
|1 + L| = \sqrt{(1 - 2\sin\theta)^2 + (2\cos\theta)^2}
$$

$$
= \sqrt{(1 - 2\sin\theta)^2 + 4\cos^2\theta}
= \sqrt{1 - 4\sin\theta + 4\sin^2\theta + 4\cos^2\theta}
= \sqrt{1 - 4\sin\theta + 4(\sin^2\theta + \cos^2\theta)}
= \sqrt{1 - 4\sin\theta + 4 \cdot 1}
= \sqrt{1 - 4\sin\theta + 4}
= \sqrt{5 - 4\sin\theta}
$$

So,

$$
|S| = \frac{1}{|1+L|} = \frac{1}{\sqrt{5 - 4\sin\theta}}
$$

**Step 4: Require $|S| \leq \frac{1}{2}$ for all allowed $\theta$**

So for **all** $-\delta \leq \theta \leq \delta$,

$$
\frac{1}{\sqrt{5 - 4\sin\theta}} \leq \frac{1}{2}
$$

$$
\sqrt{5 - 4\sin\theta} \geq 2
$$

$$
5 - 4\sin\theta \geq 4
$$

$$
-4\sin\theta \geq -1
$$

$$
4\sin\theta \leq 1
$$

$$
\sin\theta \leq \frac{1}{4}
$$

Thus, **the greatest value** of $\sin\theta$ over the interval $-\delta \leq \theta \leq \delta$ must be less than or equal to $1/4$.

That is,

$$
\sin\delta \leq \frac{1}{4}
$$

because for $\delta > 0$, $\sin\theta$ achieves its maximum at $\theta = \delta$.

Therefore, we solve:

$$
\delta = \arcsin\left(\frac{1}{4}\right)
$$

**Final Answer**

$$
\boxed{\,\delta = \arcsin\left(\frac{1}{4}\right)\,}
$$

That is, the **largest half-width** for which $|S| \leq 1/2$ for every allowed error is:

**$\arcsin\left(\frac{1}{4}\right)$ radians.**

**Additional Note**

Numerically, this is approximately:

$$
\delta \approx 0.2527~\text{radians}\quad (\approx 14.477^\circ)
$$

But the **exact value** is $\boxed{\delta = \arcsin\left(\frac{1}{4}\right)}$.

**Topic:**
Phase jitter permitted by a sensitivity cap

### Q2-534

**Question:**
At even ticks a two-state sampled mechanism updates its state with a matrix whose rows are $(1,h)/2$ and $(0,1)/2$. At odd ticks the rows are $(1,0)/2$ and $(h,1)/2$, with the same real $h$. The products act on column states. Determine the open interval of $h$ for which every initial state approaches zero. Give its two endpoints as an ordered pair.

**Model answer:**
Let's clarify the mechanism:

- **State space:** two-dimensional (column vectors of length 2)
- At even ticks ($n$ even), update by matrix:
  
$$
M_0 = \frac{1}{2}\begin{pmatrix}
    1 & h \\
    0 & 1
  \end{pmatrix}
$$

- At odd ticks ($n$ odd), update by matrix:
  
$$
M_1 = \frac{1}{2}\begin{pmatrix}
    1 & 0 \\
    h & 1
  \end{pmatrix}
$$

- **Update rule:** If $x_n$ is the state at time $n$, then
  
$$
x_{n+1} = M_n x_n,
$$

  where $M_n = M_0$ at even $n$, $M_1$ at odd $n$.

We are to find for which real $h$ all initial states converge to zero under iteration.

**Step 1: Analyze the dynamics**

Each full pair of steps is:

$$
x_{n+2} = M_{n+1} M_n x_n.
$$

If we start at even $n$, the **two-step matrix** is:

$$
A = M_1 M_0
$$

Calculate:

$$
M_1 M_0 = \frac{1}{2}\begin{pmatrix} 1 & 0 \\ h & 1 \end{pmatrix} \cdot \frac{1}{2}\begin{pmatrix} 1 & h \\ 0 & 1 \end{pmatrix}
$$

First, multiply inside:

$$
\begin{pmatrix}
1 & 0 \\
h & 1
\end{pmatrix}
\begin{pmatrix}
1 & h \\
0 & 1
\end{pmatrix}
=
\begin{pmatrix}
(1)(1)+(0)(0) & (1)(h)+(0)(1) \\
(h)(1)+(1)(0) & (h)(h)+(1)(1)
\end{pmatrix} 
=
\begin{pmatrix}
1 & h \\
h & h^2+1
\end{pmatrix}
$$

Each matrix is scaled by $\frac{1}{2}$; so the product is scaled by $\frac{1}{4}$:

$$
A = \frac{1}{4}\begin{pmatrix}
1 & h \\
h & h^2+1
\end{pmatrix}
$$

This is the two-step recurrence.

**Step 2: Asymptotic behavior**

All initial conditions approach zero **if and only if** all eigenvalues of $A$ have modulus less than 1:

$$
\rho(A) < 1
$$

where $\rho(A)$ is the spectral radius.

**Eigenvalues of $A$**

Set up the characteristic polynomial:

$$
\det(A - \lambda I) = 0
$$

Thus,

$$
A - \lambda I = \frac{1}{4} \begin{pmatrix}
1 - 4\lambda & h \\
h & h^2 + 1 - 4\lambda
\end{pmatrix}
$$

Compute the determinant:

$$
\frac{1}{16} \left[ (1 - 4\lambda)(h^2 + 1 - 4\lambda) - h^2 \right] = 0
$$

So set:

$$
(1 - 4\lambda)(h^2 + 1 - 4\lambda) - h^2 = 0
$$

Let’s expand:

$$
(1 - 4\lambda)(h^2 + 1 - 4\lambda) - h^2 = 
(1 - 4\lambda)(h^2 + 1 - 4\lambda) - h^2 = 0
$$

Let $X = h^2 + 1 - 4\lambda$:

$$
(1 - 4\lambda)X - h^2 = 0
$$

So

$$
(1 - 4\lambda)(h^2 + 1 - 4\lambda) - h^2 = 0
$$

Expand:

$$
(1 - 4\lambda)(h^2 + 1 - 4\lambda) - h^2 = 0 \\
(1 - 4\lambda)(h^2 + 1 - 4\lambda) = h^2 \\
$$

Expand the left:

$$
(1 - 4\lambda)(h^2 + 1) - (1 - 4\lambda)(4\lambda) = h^2 \\
(h^2 + 1) - 4\lambda(h^2 + 1) - 4\lambda(h^2 + 1) + 16\lambda^2 = h^2 \\
$$

Wait, let's do step by step:

$$
(1 - 4\lambda)(h^2 + 1 - 4\lambda) = \\
(1 - 4\lambda)(h^2 + 1) - (1 - 4\lambda)4\lambda
$$

So

$$
(1 - 4\lambda)(h^2 + 1) - 4\lambda(1 - 4\lambda)
$$

$$
= (h^2 + 1) - 4\lambda(h^2 + 1) - 4\lambda + 16\lambda^2
$$

$$
= (h^2 + 1) - 4\lambda(h^2 + 1) - 4\lambda + 16\lambda^2
$$

Subtract $h^2$:

$$
(h^2 + 1) - 4\lambda(h^2 + 1) - 4\lambda + 16\lambda^2 - h^2 = 0
$$

$$
(1) - 4\lambda(h^2 + 1) - 4\lambda + 16\lambda^2 = 0
$$

So,

$$
1 - 4\lambda(h^2 + 1) - 4\lambda + 16\lambda^2 = 0
$$

But this seems off. Let's step back.

Go back to our earlier step:

The matrix is

$$
A = \frac{1}{4}\begin{pmatrix}
1 & h \\
h & h^2 + 1
\end{pmatrix}
$$

Characteristic equation:

$$
\det\left(\frac{1}{4} \begin{pmatrix}
1 & h \\
h & h^2 + 1
\end{pmatrix} - \lambda I\right) = 0
$$

$$
\frac{1}{16} \left[ (1 - 4\lambda)(h^2 + 1 - 4\lambda) - h^2 \right ] = 0
$$

Multiply by 16:

$$
(1 - 4\lambda)(h^2 + 1 - 4\lambda) - h^2 = 0
$$

Let's expand:

$$
(1-4\lambda)(h^2+1-4\lambda) - h^2 = 0
$$

$$
= (1-4\lambda)(h^2 + 1 - 4\lambda) - h^2 = 0
$$

$$
= (1-4\lambda)(h^2+1) - (1-4\lambda)4\lambda - h^2 = 0
$$

$$
= (h^2+1) - 4\lambda(h^2+1) - 4\lambda + 16\lambda^2 - h^2 = 0
$$

Wait, let's carefully expand $(1-4\lambda)(h^2 + 1 - 4\lambda)$:

$$
= (1 - 4\lambda)(h^2 + 1) - (1 - 4\lambda)4\lambda
$$

$$
= (h^2 + 1) - 4\lambda(h^2 + 1) - 4\lambda + 16\lambda^2
$$

$$
= (h^2 + 1) - 4\lambda(h^2 + 2) + 16\lambda^2
$$

Wait, distributing correctly:
Actually, $(h^2 + 1) - 4\lambda(h^2 + 1)$ is $(h^2 + 1)(1 - 4\lambda)$.
Then, $-4\lambda + 16\lambda^2$ is from the $-4\lambda(1 - 4\lambda)$ term.

So,

$$
(h^2 + 1)(1 - 4\lambda) - 4\lambda(1 - 4\lambda) - h^2 = 0
$$

Expand:

$$
(h^2 + 1) - 4\lambda(h^2 + 1) - 4\lambda + 16\lambda^2 - h^2 = 0
$$

$$
[(h^2 + 1) - h^2] - 4\lambda(h^2 + 1) - 4\lambda + 16\lambda^2 = 0
$$

$$
1 - 4\lambda(h^2 + 1) - 4\lambda + 16\lambda^2 = 0
$$

$$
1 - 4\lambda(h^2 + 2) + 16\lambda^2 = 0
$$

So finally:

$$
1 - 4(h^2 + 2)\lambda + 16\lambda^2 = 0
$$

This is a quadratic in $\lambda$:

$$
16\lambda^2 - 4(h^2 + 2)\lambda + 1 = 0
$$

**Step 3: Solve for eigenvalues**

The quadratic formula gives

$$
\lambda = \frac{4(h^2 + 2) \pm \sqrt{(4(h^2 + 2))^2 - 64}}{32}
$$

$$
= \frac{4(h^2 + 2) \pm \sqrt{16(h^2 + 2)^2 - 64}}{32}
$$

$$
= \frac{4(h^2 + 2) \pm 4\sqrt{(h^2 + 2)^2 - 4}}{32}
$$

$$
= \frac{h^2 + 2 \pm \sqrt{(h^2 + 2)^2 - 4}}{8}
$$

This matches the expression for the eigenvalues.

**Step 4: Condition for both eigenvalues to be < 1 in magnitude**

We want $|\lambda| < 1$ for both.

Set $S = h^2 + 2$, so:

$$
\lambda_{\pm} = \frac{S \pm \sqrt{S^2 - 4}}{8}
$$

The sum is $\frac{2S}{8} = \frac{S}{4}$.

The product is:

$$
\frac{(S + \sqrt{S^2 - 4})(S - \sqrt{S^2 - 4})}{64} = \frac{S^2 - (S^2 - 4)}{64} = \frac{4}{64} = \frac{1}{16}
$$

So the product is always positive ($1/16$), so both eigenvalues are either real and have the same sign, or complex conjugates with modulus $1/4$.

Let’s see when the magnitude of both is less than 1.

**Case 1: Real eigenvalues**

For real eigenvalues, $S^2 - 4 \geq 0 \implies S \geq 2 \implies h^2 + 2 \geq 2 \implies h^2 \geq 0$, always true.

So the eigenvalues are always real for all $h$.

Note: For the quadratic to have both roots in $(-1, 1)$, the quadratic

$$
16\lambda^2 - 4S\lambda + 1 = 0
$$

should have both roots in $(-1, 1)$.

We can use **Jury's criterion** for 2D maps or simply test the inequalities.

The conditions for a real 2x2 matrix to have both eigenvalues less than 1 in modulus are:

1. $|\lambda_{\pm}| < 1$
2. Given the product of eigenvalues is $1/16$, both positive, both less than 1 in magnitude if and only if both are in $(-1, 1)$.

But let's use standard quadratic root bounds:

For quadratic $x^2 - px + q = 0$, both roots in $(-1, 1)$ if and only if:

- $|q| < 1$
- $-1 < \frac{p}{2} < 1$
- $p < 1 + q$
- $p > - (1 + q)$

But generally the main two are $|q| < 1$ and $|p| < 2(q+1)$, but let's just directly check the endpoints.

Alternatively, it's usually easiest to check the characteristic polynomial at $+1$ and at $-1$:

Given the characteristic polynomial:

$$
P(\lambda) = 16\lambda^2 - 4S \lambda + 1
$$

The eigenvalues are both less than 1 in magnitude if and only if:

$$
P(1) > 0, \quad P(-1) > 0
$$

AND the leading coefficient positive (which it is: $16 > 0$), and the constant term positive ($+1 > 0$).

Compute:

$$
P(1) = 16 \cdot 1^2 - 4S \cdot 1 + 1 = 16 - 4S + 1 = 17 - 4S
$$

So need $17 - 4S > 0$: 
$$
S < 17/4 = 4.25
$$

Recall $S = h^2 + 2$:

$$
h^2 + 2 < 4.25 \implies h^2 < 2.25 \implies -\sqrt{2.25} < h < \sqrt{2.25} \implies -1.5 < h < 1.5
$$

Now check $P(-1) > 0$:

$$
P(-1) = 16 \cdot 1 - 4S(-1) + 1 = 16 + 4S + 1 = 17 + 4S
$$

So $17 + 4S > 0$ is always true for all real $h$. That is, no further restriction.

Therefore, the solution is

$$
\boxed{h \in (-1.5, 1.5)}
$$

**Endpoints as an ordered pair**:

$$
\boxed{(-1.5, \ 1.5)}
$$

**Summary**

The open interval of $h$ for which every initial state approaches zero is:

$$
\boxed{(-1.5,\ 1.5)}
$$

That is, the ordered pair is:

$$
\boxed{(-1.5, 1.5)}
$$

**Topic:**
Stability under alternating shear maps

### Q2-535

**Question:**
A unity negative feedback loop has $L(s)=K(s+b)/(s+a)^2$, with $b>a>0$. At small $K>0$, let $s_+(K)$ be the closed-loop pole with positive imaginary part. Derive the limit of $(\operatorname{Im}s_+(K))^2/K$ as $K$ decreases to zero. Express it in terms of $a,b$.

**Model answer:**
Let's work through the problem.

**Given:**

- Open-loop transfer function: $L(s) = \frac{K(s+b)}{(s+a)^2}$ where $b > a > 0$, $K > 0$.
- Closed-loop characteristic equation: $1 + L(s) = 0$.

Let $s_+(K)$ be the closed-loop pole with a positive imaginary part. We're to find

$$
\lim_{K \to 0^+} \frac{(\operatorname{Im}s_+(K))^2}{K}
$$

in terms of $a$ and $b$.

**1. **Closed-loop characteristic equation**

Write the characteristic equation:

$$
1 + L(s) = 0 \implies 1 + \frac{K(s+b)}{(s+a)^2} = 0
$$

$$
\implies (s+a)^2 + K(s+b) = 0
$$

$$
\implies s^2 + 2a s + a^2 + K(s+b) = 0
$$

$$
\implies s^2 + (2a + K)s + (a^2 + Kb) = 0
$$

**2. **Quadratic solution for the poles**

Solve for $s$:

$$
s = \frac{-(2a+K) \pm \sqrt{(2a+K)^2 - 4(a^2+Kb)}}{2}
$$

We're looking for the root with positive imaginary part ("+" sign).

Let's look at the discriminant:

$$
D = (2a+K)^2 - 4(a^2 + Kb)
$$

Expand:

$$
D = 4a^2 + 4aK + K^2 - 4a^2 - 4Kb
$$

$$
D = 4aK + K^2 - 4Kb = K^2 + 4aK - 4Kb = K^2 + 4K(a-b)
$$

So

$$
s_+(K) = \frac{-(2a+K)}{2} + \frac{1}{2} \sqrt{K^2 + 4K(a-b)}
$$

But for small $K$, $D$ will be negative (since $b>a$, so $a-b < 0$), so the root is complex.

Therefore,

$$
s_+(K) = \frac{-(2a+K)}{2} + \frac{i}{2} \sqrt{4K(b-a) - K^2}
$$

since when $K \ll 1$, $K^2$ is negligible compared to $4K(b-a)$.

**3. **Imaginary part squared**

The imaginary part is

$$
\operatorname{Im}s_+(K) = \frac{1}{2} \sqrt{4K(b-a) - K^2}
$$

So

$$
(\operatorname{Im}s_+(K))^2 = \frac{1}{4}[4K(b-a)-K^2] = K(b-a) - \frac{K^2}{4}
$$

**4. **Divide by $K$ and take the limit as $K \to 0$**

$$
\frac{(\operatorname{Im}s_+(K))^2}{K} = (b-a) - \frac{K}{4}
$$

$$
\lim_{K \to 0} \frac{(\operatorname{Im}s_+(K))^2}{K} = b - a
$$

**Final Answer**

$$
\boxed{
\lim_{K \to 0^+} \frac{(\operatorname{Im}s_+(K))^2}{K} = b - a
}
$$

**Topic:**
Local splitting rate at a repeated open-loop pole

### Q2-536

**Question:**
For a unit mass $\ddot x=u$ on $0\leq t\leq T$, choose a real square-integrable acceleration minimizing $\int_0^T u(t)^2\,dt$. The initial position and velocity are zero; the final position is $d>0$ and the final velocity is zero. Give the unique minimizing waveform $u(t)$ up to equality almost everywhere, in terms of $d,T,t$.

**Model answer:**
Given:

- A unit mass particle: $\ddot x = u$
- Time interval: $0 \leq t \leq T$
- Control $u(t)$ (square integrable), minimize $\int_0^T u(t)^2\,dt$
- Initial conditions: $x(0) = 0$, $\dot x(0) = 0$
- Final conditions: $x(T) = d > 0$, $\dot x(T) = 0$

We are to find **the unique minimizing control $u^*(t)$** explicitly.

**Step 1: State the Optimization Problem**

Minimize:

$$
J[u] = \int_0^T u(t)^2\,dt
$$

subject to:

$$
\begin{aligned}
\dot x &= v, \\
\dot v &= u, \\
x(0) = 0, \quad v(0) = 0, \\
x(T) = d, \quad v(T) = 0.
\end{aligned}
$$

**Step 2: The Euler-Lagrange/Karush-Kuhn-Tucker (KKK) Solution**

This is a classic **linear-quadratic optimal control** problem.

The equation for minimum energy transfer of a double integrator is well known.

Let us write the general solution for $x(t)$:

$$
\ddot x = u(t)
$$

So, integrating:

$$
x(t) = a_0 + a_1 t + a_2 t^2 + a_3 t^3
$$

But more generally, for this problem, it's simpler to use the calculus of variations (Euler-Lagrange equations with boundary conditions).

**Introduce Multipliers**

Let $u$ be our control, and we enforce terminal constraints via multipliers.

But it is easier to proceed by noting:

Any admissible trajectory must satisfy the constraints. The minimizing control should be of class $L^2$, but actually, the solution is smooth.

We look for a solution $u^*(t)$ of the form:

$$
u^*(t) = at + b
$$

(Because the minimal $L^2$-norm control for double integrator transfer is a linear function in time, i.e., bang-off-bang, but not discontinuous due to smoothness and boundary conditions.)

Let's prove this by writing the general solution:

$$
u(t) = A t + B
$$

Integrate once:

$$
\dot x(t) = \int_0^t u(s) ds = \int_0^t (A s + B) ds = A\frac{t^2}{2} + Bt
$$

Integrate again:

$$
x(t) = \int_0^t \dot x(s) ds = \int_0^t \left( A\frac{s^2}{2} + Bs \right) ds = A \frac{t^3}{6} + B\frac{t^2}{2}
$$

Now, apply boundary conditions:

- $x(0) = 0: 0 = 0 + 0$ (good)
- $v(0) = \dot x(0) = 0: 0 = 0 + 0$ (good)
- $x(T) = d: d = A \frac{T^3}{6} + B \frac{T^2}{2}$
- $\dot x(T) = 0: 0 = A \frac{T^2}{2} + B T$

Solve for $A,B$:

From $\dot x(T) = 0$:

$$
A \frac{T^2}{2} + B T = 0 \implies B = -A \frac{T}{2}
$$

Put into $x(T) = d$:

$$
d = A \frac{T^3}{6} + \frac{1}{2} \left(-A \frac{T}{2}\right) T^2 \\
d = A \frac{T^3}{6} - A \frac{T^3}{4}
$$

$$
d = A T^3 \left( \frac{1}{6} - \frac{1}{4} \right) = A T^3 \left( -\frac{1}{12} \right)
$$

$$
A = -12 \frac{d}{T^3}
$$

Then

$$
B = -A \frac{T}{2} = 12 \frac{d}{T^3} \cdot \frac{T}{2} = 6 \frac{d}{T^2}
$$

So, the optimal control is:

$$
u^*(t) = A t + B = -12 \frac{d}{T^3} t + 6 \frac{d}{T^2}
$$

Or rearranged:

$$
\boxed{
u^*(t) = \frac{6d}{T^3} (T - 2t)
}
$$

**Step 3: Final Answer**

The unique minimizing $u(t)$ (up to a.e. equality):

$$
\boxed{
u^*(t) = \frac{6d}{T^3} (T - 2t)
}
$$

for $0 \leq t \leq T$.

**SANITY CHECK**

At $t=0$:

$$
u^*(0) = \frac{6d}{T^3} T = \frac{6d}{T^2}
$$

At $t=T$:

$$
u^*(T) = \frac{6d}{T^3} (T - 2T) = \frac{6d}{T^3}(-T) = -\frac{6d}{T^2}
$$

So it is a ramp from positive to negative value; that's correct for minimum-energy maneuver with endpoint conditions on both position and velocity.

**Summary**

$$
\boxed{
u^*(t) = \frac{6d}{T^3} (T - 2t)
}
$$

for $0 \leq t \leq T$. This is the unique square-integrable function minimizing $\int_0^T u(t)^2 dt$ subject to the given boundary conditions.

**Topic:**
Minimum-energy rest-to-rest acceleration waveform

### Q2-537

**Question:**
A PI actuator has raw command $v=P+I$, applied command $u=\min(v,U)$, and integrator law $\dot I=-a+b(u-v)$ with constants $a,b>0$. The proportional term $P$ and upper limit $U$ are constant throughout the experiment. Initially $v(0)=U+e$ with $e>0$. Derive the first time at which the raw command reaches $U$, in terms of $a,b,e$.

**Model answer:**
Given:

- **Raw PI command:** $v = P + I$
- **Applied (saturated) command:** $u = \min(v, U)$
- **PI integrator law:** $\dot{I} = -a + b(u - v)$, with $a, b > 0$
- $P$ and $U$ **constant**
- **Initial condition:** $v(0) = U + e$, $e > 0$
- **Objective:** Find the first time $t^*$ at which $v(t^*) = U$, that is, when the raw PI command descends to the saturation limit.

Let's proceed step by step.

**1. For $v > U$ (i.e., while initially saturated):**

- $u = U$
- $v = P + I$, but with $P$ and $U$ constant, only $I$ is varying.

So

$$
\dot{I} = -a + b (U - v)
$$

But $v = P + I$, so $U - v = U - (P + I) = (U - P) - I$.

But let's continue with $v$ as our variable, since we're interested in when $v$ reaches $U$.

But $v = P + I \implies \dot{v} = \dot{I}$, since $P$ is constant.

So,

$$
\dot{v} = \dot{I} = -a + b (U - v)
$$

**2. Solve this ODE**

Given the ODE:

$$
\dot{v} + b v = -a + b U
$$

This is a linear first-order ODE.

**Homogeneous solution:**
The homogeneous version is $\dot{v}_h + b v_h = 0$, solution $v_h = C e^{-b t}$.

**Particular solution:**
The steady-state (particular) solution for the nonhomogeneous part is when $\dot v_p = 0$:

$$
0 + b v_{ss} = -a + b U \implies b v_{ss} = bU - a \implies v_{ss} = U - \frac{a}{b}
$$

**General solution:**
Combine:

$$
v(t) = C e^{-b t} + \left(U - \frac{a}{b}\right)
$$

**3. Apply initial condition**

Given $v(0) = U + e$:

$$
U + e = C + \left(U - \frac{a}{b}\right)
\implies
C = e + \frac{a}{b}
$$

So,

$$
v(t) = \left(e + \frac{a}{b}\right) e^{-b t} + U - \frac{a}{b}
$$

**4. Find the time $t^*$ when $v(t^*) = U$:**

Set $v(t^*) = U$:

$$
\left(e + \frac{a}{b}\right) e^{-b t^*} + U - \frac{a}{b} = U
$$

$$
\left(e + \frac{a}{b}\right) e^{-b t^*} = \frac{a}{b}
$$

$$
e^{-b t^*} = \frac{a / b}{e + (a / b)} = \frac{a}{a + b e}
$$

$$
-b t^* = \ln\left(\frac{a}{a + b e}\right)
$$

$$
t^* = -\frac{1}{b} \ln\left(\frac{a}{a + b e}\right)
$$

Alternatively,

$$
\boxed{
t^* = \frac{1}{b} \ln\left(1 + \frac{b}{a} e\right)
}
$$

This form is a bit more interpretable and is usually preferable.

**Final Answer**

$$
\boxed{
t^* = \frac{1}{b} \ln\left(1 + \frac{b}{a} e\right)
}
$$

where

- $a, b > 0$ are the integrator law constants,
- $e = v(0) - U > 0$ is the initial excess above the saturation limit $U$.

**Topic:**
Time to leave saturation with integrator back-calculation

### Q2-538

**Question:**
A digital sensor samples real zero-mean noise $w_k$ with $\mathbb{E}[w_iw_j]=0$ for $i\ne j$ and $\mathbb{E}[w_k^2]=v>0$ for all integer indices. It reports $m_k=(w_k+w_{k-1})/2$. The controller differentiates those reports using $d_k=(m_k-m_{k-1})/T$ with $T>0$. Derive $\mathbb{E}[d_k d_{k-2}]$ as a function of $v,T$.

**Model answer:**
Let's proceed step by step:

**1. **Given**

- $w_k$ is zero-mean white noise:
  - $\mathbb{E}[w_i w_j] = 0$ for $i \ne j$
  - $\mathbb{E}[w_k^2] = v$
- The sensor reports:
  
$$
m_k = \frac{w_k + w_{k-1}}{2}
$$

- The controller computes:
  
$$
d_k = \frac{m_k - m_{k-1}}{T}
$$

- **Goal:** Compute $\mathbb{E}[d_k d_{k-2}]$ in terms of $v, T$.

**2. **Compute $d_k$ and $d_{k-2}$ in terms of $w$:**

First,

$$
m_k = \frac{w_k + w_{k-1}}{2}
$$

$$
m_{k-1} = \frac{w_{k-1} + w_{k-2}}{2}
$$

So,

$$
d_k = \frac{m_k - m_{k-1}}{T}
= \frac{1}{T} \left[ \frac{w_k + w_{k-1}}{2} - \frac{w_{k-1} + w_{k-2}}{2} \right]
= \frac{1}{T} \cdot \frac{w_k + w_{k-1} - w_{k-1} - w_{k-2}}{2}
= \frac{1}{2T} (w_k - w_{k-2})
$$

Similarly,

$$
d_{k-2} = \frac{1}{2T}(w_{k-2} - w_{k-4})
$$

**3. **Compute the expectation:**

$$
\mathbb{E}[d_k d_{k-2}] = \mathbb{E} \left[ \frac{1}{2T}(w_k - w_{k-2}) \cdot \frac{1}{2T}(w_{k-2} - w_{k-4}) \right]
= \frac{1}{4T^2} \mathbb{E} \left[ (w_k - w_{k-2})(w_{k-2} - w_{k-4}) \right]
$$

Now expand:

$$
(w_k - w_{k-2})(w_{k-2} - w_{k-4}) = w_k w_{k-2} - w_k w_{k-4} - w_{k-2}^2 + w_{k-2} w_{k-4}
$$

Take expectations term by term:
- $\mathbb{E}[w_k w_{k-2}] = 0$ (because $k \neq k-2$, uncorrelated)
- $\mathbb{E}[w_k w_{k-4}] = 0$
- $\mathbb{E}[w_{k-2}^2] = v$
- $\mathbb{E}[w_{k-2} w_{k-4}] = 0$

So,

$$
\mathbb{E}[d_k d_{k-2}] = \frac{1}{4T^2} \left( 0 - 0 - v + 0 \right ) = -\frac{v}{4T^2}
$$

**Final Answer**

$$
\boxed{
    \mathbb{E}[d_k d_{k-2}] = -\frac{v}{4T^2}
}
$$

**Topic:**
Noise covariance after an overlapping sensor average

### Q2-539

**Question:**
A linear actuator obeys $\dot x_1=-2x_1+f$, $\dot x_2=-3x_2+f$ and $y=x_1+x_2$. The fault $f$ is an unknown real constant and the initial state is unknown. At one instant the exact output, slope and curvature are $p=y$, $q=\dot y$, and $r=\ddot y$. Eliminate the state and express $f$ solely in terms of $p,q,r$.

**Model answer:**
Given:

$$
\dot{x}_1 = -2x_1 + f
$$

$$
\dot{x}_2 = -3x_2 + f
$$

$$
y = x_1 + x_2
$$

At some instant, the values are:

- $y = p$
- $\dot{y} = q$
- $\ddot{y} = r$

Find $f$ solely in terms of $p, q, r$.

Let's proceed step by step.

**1. Output and derivatives**

$$
y = x_1 + x_2
$$

$$
\dot{y} = \dot{x}_1 + \dot{x}_2 = (-2x_1 + f) + (-3x_2 + f) = -2x_1 - 3x_2 + 2f
$$

So,

$$
\dot{y} = -2x_1 - 3x_2 + 2f
$$

But $x_1 + x_2 = y$, so let’s try to eliminate one state variable.

Let $x_2 = y - x_1$:

$$
\dot{y} = -2x_1 - 3x_2 + 2f = -2x_1 - 3(y - x_1) + 2f = -2x_1 - 3y + 3x_1 + 2f = (x_1) - 3y + 2f
$$

$$
\dot{y} = x_1 - 3y + 2f
$$

Therefore,

$$
x_1 = \dot{y} + 3y - 2f
$$

**2. Compute $\ddot{y}$ in terms of $y, \dot{y}, f$:**

$$
\ddot{y} = \frac{d}{dt} \dot{y} = \dot{x}_1 - 3\dot{y} + 2\dot{f}
$$

But $f$ is **a constant**, so $\dot{f} = 0$:

$$
\ddot{y} = \dot{x}_1 - 3\dot{y}
$$

Use:

$$
\dot{x}_1 = -2x_1 + f
$$

So,

$$
\ddot{y} = -2x_1 + f - 3\dot{y}
$$

Now, from earlier: $x_1 = \dot{y} + 3y - 2f$

$$
\ddot{y} = -2(\dot{y} + 3y - 2f) + f - 3\dot{y}
$$

$$
= -2\dot{y} - 6y + 4f + f - 3\dot{y}
$$

$$
= (-2\dot{y} - 3\dot{y}) + 4f + f - 6y
$$

$$
= -5\dot{y} - 6y + 5f
$$

$$
\ddot{y} = -5\dot{y} - 6y + 5f
$$

**3. Solve for $f$:**

$$
\ddot{y} = -5\dot{y} - 6y + 5f
$$

$$
5f = \ddot{y} + 5\dot{y} + 6y
$$

$$
f = \frac{1}{5}\left(\ddot{y} + 5\dot{y} + 6y\right)
$$

Now, at the instant given, $y = p$, $\dot{y} = q$, $\ddot{y} = r$:

$$
\boxed{
f = \frac{1}{5} \left(r + 5q + 6p\right)
}
$$

**Final Answer:**

$$
\boxed{
f = \frac{1}{5} (r + 5q + 6p)
}
$$

**Topic:**
Separating a constant input fault from state offsets

## Question 3

One entry per question you are submitting against the baseline evaluator.

The baseline receives only the text under `**Question:**`, with no surrounding
context from this file. Anything the question depends on must appear inside the
question itself.

Please add the correct expected answer to the `**Correct Answer**` section.
We will use this to evlauate if the model produced an incorrect response
or not.

Only questions the baseline answers incorrectly count toward your total.
Malformed questions carry a deduction whether or not they challenge the
baseline, so do not pad this section.

Run the diversity-check prompt on this section and iterate until it passes.

### Q3-001

**Question:**
A loop with unity negative feedback has the loop transfer function
$$
L(s)=\dfrac{5(s+3)(s+6)(s+8)}{(s-3)(s^{2}+0.3s+9)(s+0.5)}
$$
The table lists $L(j\omega)$ at selected frequencies, including every frequency $\omega>0$ at which the locus crosses the negative real axis; entries are rounded to 4 decimal places, and $L(-j\omega)$ is the complex conjugate of $L(j\omega)$.

| $\omega$ (rad/s) | Re $L(j\omega)$ | Im $L(j\omega)$ |
|---|---|---|
| 0.0000 | -53.3333 | 0.0000 |
| 0.6700 | -32.1804 | 10.6276 |
| 0.9000 | -28.0266 | 7.2406 |
| 1.4217 | -23.7741 | 0.0000 |
| 1.5000 | -23.5103 | -0.9882 |
| 2.1000 | -24.7686 | -8.8000 |
| 2.8000 | -66.6669 | -17.3307 |
| 2.8901 | -89.2543 | 0.0000 |
| 4.0000 | -0.6617 | 11.2448 |
| 5.6000 | -1.6399 | 2.7230 |
| 7.6000 | -1.2265 | 0.7487 |
| 10.0000 | -0.8106 | 0.1178 |
| 11.1255 | -0.6773 | 0.0000 |
| 17.0000 | -0.3137 | -0.1673 |
| 25.0000 | -0.1496 | -0.1600 |
| 33.0000 | -0.0868 | -0.1341 |

Use the Nyquist criterion $Z=N+P$, where $P$ is the number of poles of $L(s)$ in the open right half-plane and $N$ is the net number of clockwise encirclements of $-1$ by $L(j\omega)$ as $\omega$ increases from $-\infty$ to $+\infty$. Find $Z$, the number of closed-loop poles (roots of $1+L(s)=0$) in the open right half-plane. Give $Z$ as a single integer.

**Correct Answer:**
$2$

**Topic:**
Nyquist criterion with an unstable open-loop pole

### Q3-002

**Question:**
A loop with unity negative feedback has the loop transfer function
$$
L(s)=\dfrac{100(s+1)}{(s^{2}+4)(s-1)(s^{2}+0.3s+2.25)(s^{2}+0.6s+9)(s+0.5)}
$$
The table lists $L(j\omega)$ at selected frequencies $\omega>0$, including every frequency $\omega>0$ at which the locus crosses the negative real axis; entries are rounded to 4 decimal places, and $L(-j\omega)$ is the complex conjugate of $L(j\omega)$.

| $\omega$ (rad/s) | Re $L(j\omega)$ | Im $L(j\omega)$ |
|---|---|---|
| 0.0980 | -2.4412 | 0.0435 |
| 0.1500 | -2.4071 | 0.0575 |
| 0.2200 | -2.3485 | 0.0614 |
| 0.3100 | -2.2674 | 0.0404 |
| 0.3933 | -2.2014 | 0.0000 |
| 0.4500 | -2.1672 | -0.0355 |
| 0.6400 | -2.1480 | -0.1774 |
| 0.9000 | -2.5033 | -0.3802 |
| 1.2513 | -5.2283 | 0.0000 |
| 1.4000 | -8.3501 | 3.6483 |
| 2.1000 | -6.2937 | -8.4671 |
| 2.8913 | -0.6851 | 0.0000 |
| 3.1000 | -0.3099 | 0.2382 |
| 4.4000 | 0.0001 | 0.0080 |
| 6.2000 | 0.0000 | 0.0004 |
| 8.7000 | 0.0000 | 0.0000 |

Use the Nyquist criterion $Z=N+P$ on the standard Nyquist contour: up the imaginary axis, closed by a large semicircle in the right half-plane, and indented by small semicircles of vanishing radius that pass to the right of each pole on the imaginary axis. Here $P$ is the number of poles of $L(s)$ in the open right half-plane and $N$ is the net number of clockwise encirclements of $-1$ by the image of that contour under $L$. Find $Z$, the number of closed-loop poles (roots of $1+L(s)=0$) in the open right half-plane. Give $Z$ as a single integer.

**Correct Answer:**
$2$

**Topic:**
Nyquist criterion with imaginary-axis open-loop poles

### Q3-003

**Question:**
A unity negative-feedback loop has $L(s)=(210-2s)/[(s-9)(s+21)]$. Set $S(s)=1/(1+L(s))$. Using the natural logarithm and angular frequency, evaluate $(2/\pi)\int_0^\infty \ln|S(j\omega)|\,d\omega$. Give one integer.

**Correct Answer:**
$20$

**Topic:**
One-sided logarithmic sensitivity integral

### Q3-004

**Question:**
A sampled disturbance is $y[k]=w[k]+16w[k-1]+55w[k-2]$, where the $w[k]$ are independent, zero-mean, unit-variance random variables for all integer $k$. Before seeing $y[k-1]$ or $y[k]$, predict $y[k]$ using the telemetry available through index $k-2$. Only the output is observed. What is the infimum of the mean squared prediction error over finite linear combinations of available outputs? Give one integer.

**Correct Answer:**
$3281$

**Topic:**
Prediction with a delayed copy of measurement noise

### Q3-005

**Question:**
The plant $G(s)=\dfrac{1}{(s+1)(s+3)}$ (time in seconds) is driven through a zero-order hold, and its output is sampled by an ideal sampler synchronized with the hold, with sampling period $T=0.2$ s. The resulting pulse transfer function $G(z)$ from the hold input sequence to the sampled output has exactly one finite zero. Find that zero. Give it as a single real number to 4 significant figures.

**Correct Answer:**
$-0.7661$

**Topic:**
Zero-order-hold discretization

### Q3-006

**Question:**
A two-degree-of-freedom control loop has plant, feedback controller and reference prefilter
$$
P(s)=\dfrac{5}{(s-0.2)(s+2)},\quad C(s)=\dfrac{1.5(s-0.2)}{s(s+6)},\quad F(s)=\dfrac{2}{s+2}
$$
The prefiltered reference is $R_f(s)=F(s)R(s)$, the error is $e=r_f-y$, the controller output is $U(s)=C(s)E(s)$, and an input disturbance $d$ adds to the controller output, so the plant input is $u+d$ and $Y(s)=P(s)(U(s)+D(s))$. Time is in seconds. With $r(t)=0$ for all $t$, zero initial conditions in every block, and $d(t)$ a unit step applied at $t=0$, find the plant output $y(t)$ at $t=3$ s. Give $y(3)$ as a single number to 4 significant figures.

**Correct Answer:**
$5.302$

**Topic:**
Internal stability of a two-degree-of-freedom loop

### Q3-007

**Question:**
A loop with unity negative feedback has the loop transfer function
$$
L(s)=\dfrac{1(s+2)(s+3)(s+4)}{s(s-0.5)(s^{2}+0.3s+2.25)(s+10)}
$$
The table lists $L(j\omega)$ at selected frequencies $\omega>0$, including every frequency $\omega>0$ at which the locus crosses the negative real axis; entries are rounded to 4 decimal places, and $L(-j\omega)$ is the complex conjugate of $L(j\omega)$.

| $\omega$ (rad/s) | Re $L(j\omega)$ | Im $L(j\omega)$ |
|---|---|---|
| 0.1900 | -5.3738 | 9.3025 |
| 0.2900 | -4.6742 | 4.8283 |
| 0.4800 | -3.4216 | 1.4925 |
| 0.7300 | -2.3831 | 0.0741 |
| 0.7552 | -2.3156 | 0.0000 |
| 1.2000 | -2.1718 | -0.6244 |
| 1.3822 | -3.0920 | 0.0000 |
| 2.0000 | -0.0900 | 0.5793 |
| 3.0000 | -0.0583 | 0.1025 |
| 5.0000 | -0.0272 | 0.0157 |
| 7.7000 | -0.0130 | 0.0028 |
| 13.0000 | -0.0052 | 0.0002 |
| 17.5994 | -0.0030 | 0.0000 |
| 21.0000 | -0.0021 | 0.0000 |
| 34.0000 | -0.0008 | 0.0000 |
| 53.0000 | -0.0004 | 0.0000 |

Use the Nyquist criterion $Z=N+P$ on the standard Nyquist contour: up the imaginary axis, closed by a large semicircle in the right half-plane, and indented by a small semicircle of vanishing radius that passes to the right of $s=0$. Here $P$ is the number of poles of $L(s)$ in the open right half-plane and $N$ is the net number of clockwise encirclements of $-1$ by the image of that contour under $L$. Find $Z$, the number of closed-loop poles (roots of $1+L(s)=0$) in the open right half-plane. Give $Z$ as a single integer.

**Correct Answer:**
$2$

**Topic:**
Nyquist criterion for a type-1 loop

### Q3-008

**Question:**
A discrete-time loop with unity negative feedback has the loop transfer function
$$
L(z)=\dfrac{0.5z}{(z-1.5)(z^{2}+0.9025)}
$$
The table lists $L(e^{j\omega})$ for selected $\omega$ in $[0,\pi]$, including $\omega=0$, $\omega=\pi$ and every $\omega$ in $(0,\pi)$ at which the locus crosses the negative real axis; entries are rounded to 4 decimal places, and $L(e^{-j\omega})$ is the complex conjugate of $L(e^{j\omega})$.

| $\omega$ (rad/sample) | Re $L(e^{j\omega})$ | Im $L(e^{j\omega})$ |
|---|---|---|
| 0.0000 | -0.5256 | 0.0000 |
| 0.0500 | -0.5199 | -0.0505 |
| 0.3100 | -0.3880 | -0.2078 |
| 0.5400 | -0.2976 | -0.2236 |
| 0.7900 | -0.2724 | -0.2189 |
| 1.0500 | -0.3220 | -0.2320 |
| 1.2800 | -0.5132 | -0.2796 |
| 1.4976 | -1.6921 | 0.0000 |
| 1.6100 | 0.1718 | 2.2142 |
| 1.8700 | 0.3433 | 0.2631 |
| 2.1000 | 0.2092 | 0.1126 |
| 2.3600 | 0.1492 | 0.0561 |
| 2.6100 | 0.1225 | 0.0302 |
| 2.8400 | 0.1103 | 0.0151 |
| 3.1000 | 0.1052 | 0.0020 |
| 3.1416 | 0.1051 | 0.0000 |

Use the discrete-time Nyquist criterion $Z=N+P$, where $P$ is the number of poles of $L(z)$ with $|z|>1$ and $N$ is the net number of clockwise encirclements of $-1$ by $L(e^{j\omega})$ as $\omega$ increases from $-\pi$ to $\pi$. Find $Z$, the number of closed-loop poles (roots of $1+L(z)=0$) with $|z|>1$. Give $Z$ as a single integer.

**Correct Answer:**
$3$

**Topic:**
Discrete-time Nyquist criterion

### Q3-009

**Question:**
A plant
$$
P(s)=\dfrac{1(s+0.5)(s+3)(s+6)}{(s-1)(s^{2}+s+100)(s+0.5)(s+0.5)}
$$
is controlled by a constant gain $K>0$ in a loop with unity negative feedback, so the loop transfer function is $K\,P(s)$. The table lists $P(j\omega)$ at selected frequencies, including every frequency $\omega>0$ at which $P(j\omega)$ crosses the negative real axis; entries are rounded to 4 decimal places, and $P(-j\omega)$ is the complex conjugate of $P(j\omega)$.

| $\omega$ (rad/s) | Re $P(j\omega)$ | Im $P(j\omega)$ |
|---|---|---|
| 0.0000 | -0.3600 | 0.0000 |
| 0.6300 | -0.1952 | 0.0063 |
| 0.7032 | -0.1773 | 0.0000 |
| 0.8900 | -0.1394 | -0.0133 |
| 1.3000 | -0.0848 | -0.0282 |
| 1.9000 | -0.0446 | -0.0321 |
| 2.5000 | -0.0251 | -0.0304 |
| 3.4000 | -0.0109 | -0.0269 |
| 4.5000 | -0.0026 | -0.0242 |
| 5.8000 | 0.0028 | -0.0237 |
| 7.8000 | 0.0095 | -0.0321 |
| 10.4504 | -0.0856 | 0.0000 |
| 11.0000 | -0.0469 | 0.0160 |
| 17.0000 | -0.0051 | 0.0025 |
| 23.0000 | -0.0023 | 0.0008 |
| 31.0000 | -0.0011 | 0.0003 |

For how many integers $K$ with $1\leq K\leq 20$ are all closed-loop poles (roots of $1+K\,P(s)=0$) in the open left half-plane? Give one integer.

**Correct Answer:**
$6$

**Topic:**
Stabilizing gains from a Nyquist table

### Q3-010

**Question:**
A real discrete system is $x_{k+1}=Ax_k+Bu_k$ with full state observations. Collect simultaneous columns into $X,U,X_+$ where each column is a current state, applied input and successor. Write $Z=\begin{bmatrix}X\\ U\end{bmatrix}$. Measurements are exact unless the task specifies an error.

Suppose $Z$ is square invertible and only the measured successor matrix is perturbed from $X_+$ to $X_++E$. Derive a sharp bound for the induced matrix 2-norm of the identification error when $\|E\|_2\le\epsilon$.

**Correct Answer:**
The error is $EZ^{-1}$, so its norm is at most $\epsilon\|Z^{-1}\|_2$. A rank-one $E$ aligned with a top left singular vector of $Z^{-1}$ attains this bound, proving sharpness.

**Topic:**
Identifying state dynamics from experiments

### Q3-011

**Question:**
Let $A=\lambda I+N$ where $N$ is the $n\times n$ upper shift ($N_{i,i+1}=1$ only), $n\ge2$ and $\lambda$ real. Use continuous time and real states.

With one input column $b$, find the exact condition on its entries for controllability. Identify a triangular matrix certifying it.

**Correct Answer:**
The spans of powers of $A$ and $N$ acting on $b$ agree by binomial expansion. The reversed Krylov columns form an upper triangular matrix with diagonal $b_n$. Full rank is equivalent to $b_n\ne0$.

**Topic:**
A repeated mode with an actuator chain

### Q3-012

**Question:**
Let $G(s)=(s+2)/(s+3)^2$. For each real $a>0$ form $H_a(s)=G(s)(a-s)/(a+s)$. All transfers are causal, and frequency is real.

Classify the values of $a$ at which the minimal order of $H_a$ changes and give the order in each case. Distinguish pole coincidence from actual cancellation.

**Correct Answer:**
Its denominator is $(s+3)^2(s+a)$. The only stable numerator zero is $-2$, cancelling exactly when $a=2$. Thus the order is two there and three elsewhere; at $a=3$ poles coincide without cancellation.

**Topic:**
Rational all-pass ambiguity

### Q3-013

**Question:**
Let $P=N/D$ where $N,D$ are nonzero coprime real polynomials with $\deg N<\deg D$. The sensor is $M=A/B$ with coprime nonzero real polynomials and $\deg A\le\deg B$. Close the negative feedback loop $y=P(r-My)$.

Derive the reduced denominator of the command map using a polynomial greatest common divisor. Prove that cross-cancellation can occur even when each component is individually coprime.

**Correct Answer:**
The denominator before reduction is $DB+NA$ and numerator $NB$. Divide both by their monic gcd. Taking $P=(s+2)/(s+1)^2,M=1/(s+2)$ yields common factor $s+2$ in numerator and denominator, establishing possibility.

**Topic:**
Coprime factors and hidden dynamics

### Q3-014

**Question:**
A sampled observer has error dynamics $e_{k+1}=(A-LC)e_k$, where $A=\begin{pmatrix}1&1\\0&1\end{pmatrix}$, $C=(1,0)$ and $L=(p,q)^T$. A hardware constraint limits $|q|\le1/4$. Find the smallest possible spectral radius and all gains attaining it. Prove global optimality over real $p,q$, including repeated and complex error poles.

**Correct Answer:**
If the poles are $\lambda_1,\lambda_2$, evaluation of their monic polynomial at $1$ gives $q=(1-\lambda_1)(1-\lambda_2)$. For radius $\rho<1$ each factor has modulus at least $1-\rho$, hence $1/4\ge |q|\ge(1-\rho)^2$ and $\rho\ge1/2$. Radii at least one cannot improve this. Equality requires each pole to be the positive real number $1/2$ by equality in the reverse triangle inequality. Trace then gives $p=1$ and $q=1/4$. These gains realize $(z-1/2)^2$, proving uniqueness and attainability.

**Topic:**
Fastest observer under a capped velocity injection gain

### Q3-015

**Question:**
A normalized unity-DC stable transfer has impulse response $g(t)=A e^{-t}-B e^{-2t}+C e^{-3t}$ for $t\ge0$, with $A,C>0$, $B\ge0$. For a given $A,C$ first disregard DC normalization and derive the exact largest $B$ allowing a nondecreasing step response. Then specify the necessary and sufficient condition on $A,C$ for the unity-DC choice of $B$ to be admissible.

**Correct Answer:**
Set $r=e^{-t}$. Nonnegativity of the derivative of the step requires $B\le A/r+Cr$ for all $0<r\le1$. The derivative $C-A/r^2$ gives the sharp bound $M=2\sqrt{AC}$ if $A\le C$ and $M=A+C$ otherwise. The minimum occurs at $\sqrt{A/C}$ or $1$, so equality is allowed. DC integration fixes $B=2(A+C/3-1)$. Consequently admissibility is exactly $0\le2(A+C/3-1)\le M$; any violation either contradicts the residue condition or yields a negative derivative somewhere.

**Topic:**
Monotone closed-loop step despite a negative residue

### Q3-016

**Question:**
A scalar digital servo iterates $x_{k+1}=x_k-\Delta\lfloor x_k/\Delta+1/2\rfloor$ for $\Delta>0$. A second identical stage is then clocked repeatedly with the same law but an offset reference $r$; its update is $x\mapsto x-\Delta\lfloor(x-r)/\Delta+1/2\rfloor$. Starting from arbitrary $x_0$, alternate the first and second stages forever. Determine exactly which $r$ guarantee a constant trajectory after finitely many updates for every initial state and prove what happens to the other residue classes.

**Correct Answer:**
Each update preserves $x$ modulo $\Delta$ and picks its unique representative in $I_0=[-\Delta/2,\Delta/2)$ or $I_r=r+I_0$, respectively. After two updates the pattern repeats. A residue settles iff its two representatives coincide, namely iff its $I_0$ representative belongs to $I_r$. Every residue settles exactly when $I_0\subset I_r$, equivalent to $r=0$ as the half-open intervals have equal length. Other residues alternate between distinct representatives, including the exact ties as prescribed by the half-open intervals.

**Topic:**
Quantizer deadband and boundary tie breaking

### Q3-017

**Question:**
The normalized continuous-time SISO plant is $P(s)=\frac{4}{s^{2} + 2 s + 4}$. Use causal real-rational transfers, zero initial state and unity negative feedback $u=C(r-y-n)$, $y=P(u+d)$. Signals $r,n,d$ are the command, measurement noise and plant-input disturbance. Set unspecified external inputs to zero. Tracking error means $r-y$. Controller uniqueness is up to equality of transfer functions.

(a) Restrict $C/(1+PC)=1/(1+\tau s)$ to $\tau>0$. Determine exactly the possible values of $M=\int_0^\infty t\,g(t)dt$ for the command impulse response $g$. Prove every claimed value is attained by an internally stabilizing controller.

(b) In a separate nominal experiment set $C/(1+PC)=1/(1+s)$. Compare two unit steps from rest: one applied directly to the plant input with the loop open, the other to the command with the nominal loop closed. Compute the open-loop final output minus the closed-loop final output.

**Correct Answer:**
(a) Set $Q=C/(1+PC)$. Then $T=PQ$, $S=1-PQ$, and $C=Q/(1-PQ)$. Stability gives $M=-T'(0)=\tau-P'(0)=\tau-(- \frac{1}{2})$ by differentiating the Laplace integral. Thus the exact open interval is $(\frac{1}{2},\infty)$. For each such $M$ choose $\tau=M+P'(0)>0$ and $C=Q/(1-PQ)$. All four internal maps are products or sums of the stable proper $P,Q$. The endpoint would require zero time constant outside the class.

(b) Both plant and closed-loop command map are stable with DC gains $P(0)=T(0)=1$. The final-value theorem therefore gives difference zero, without asserting identical transients.

**Topic:**
Achievable first command moment

### Q3-018

**Question:**
The normalized continuous-time SISO plant is $P(s)=- \frac{s - 1}{\left(s + 1\right)^{2}}$. Use causal real-rational transfers, zero initial state and unity negative feedback $u=C(r-y-n)$, $y=P(u+d)$. Signals $r,n,d$ are the command, measurement noise and plant-input disturbance. Set unspecified external inputs to zero. Tracking error means $r-y$. Controller uniqueness is up to equality of transfer functions.

(a) Fix $C/(1+PC)=1/(1+s)$. Apply a command prefilter $F=(1+a s)/(1+s)$ only to $r$. Find the unique real $a$ making the signed unit-step tracking-error area zero for the original command. Prove the prefilter preserves internal stability.

(b) In a separate nominal experiment set $C/(1+PC)=1/(1+s)$. Add a unit sensor bias at time zero with zero command. Derive the final true output and final measured output separately.

**Correct Answer:**
(a) The filtered command map is $H=FP/(1+s)$ with unit DC gain. The error transform $(1-H)/s$ is stable and its value at zero is $-H'(0)$. Logarithmic differentiation at zero gives $H'(0)=a+P'(0)-2$, hence $a=5$ uniquely. The proper prefilter has only the stable pole $-1$; cascading it on the exogenous command multiplies stable internal maps by another stable map.

(b) The true output tends to $-T(0)=-1$. Adding the unit measurement bias gives measured output zero. Stability of $T$ justifies taking the step limit.

**Topic:**
Reference prefilter for moment matching

### Q3-019

**Question:**
A tank of constant cross-sectional area $A>0$ obeys $A\dot h=q-b\sqrt h$ for $h>0$, $b>0$. A sensor reports $y=\alpha h$ with $\alpha>0$.

Starting from $h_0>0$ and shutting off the inflow, find the first time the tank reaches zero. Explain why extrapolating the positive-level solution beyond this time is invalid.

**Correct Answer:**
For positive level, $d\sqrt h/dt=-b/(2A)$. The first zero is $2A\sqrt{h_0}/b$. Continuing the squared affine formula past that time reverses the sign of its derivative, contradicting the original draining law.

**Topic:**
Tank with an outlet and a level transducer

### Q3-020

**Question:**
A motor satisfies $L\dot i+Ri+k_e\omega=v$ and $J\dot\omega+b\omega=k_t i-\tau$. All six coefficients are positive; voltage and load torque are independent inputs.

From rest derive the load-torque-to-current transfer at fixed zero voltage and justify the sign of its DC gain.

**Correct Answer:**
Elimination gives $I/\tau=k_e/[(Ls+R)(Js+b)+k_ek_t]$. A resisting load reduces speed and back EMF, increasing current, so the DC gain is positive.

**Topic:**
Motor with back electromotive force

### Q3-021

**Question:**
A real discrete autonomous system has $x_{k+1}=Ax_k,y_k=Cx_k$ with state dimension $n$. Let $O_m$ stack $C,CA,\ldots,CA^{m-1}$. Exact outputs start at sample zero.

Suppose $O_m$ has full column rank and additive measurement noise has known positive definite covariance $R$. Derive the matrix mapping each stacked measurement $Y$ to the minimizer of $(Y-O_m x)^T R^{-1}(Y-O_m x)$.

**Correct Answer:**
The strictly convex objective $(Y-O_mx)^TR^{-1}(Y-O_mx)$ has normal equation $O_m^TR^{-1}O_mx=O_m^TR^{-1}Y$. Its coefficient is positive definite; inversion gives the unique weighted least-squares map. The map is

$$
M=(O_m^TR^{-1}O_m)^{-1}O_m^TR^{-1},\qquad \hat x=MY.
$$

**Topic:**
Observable image and finite data

### Q3-022

**Question:**
A stable strictly proper plant has $G(s)=(s+z)/[(s+a)(s+b)]$ with $0<a<b$ and real $z$. Analyze causal zero-state responses.

Find exactly the zero locations for which the resting unit-step response is monotone nondecreasing. Explain why nonnegative residues are sufficient but unnecessary.

**Correct Answer:**
Its derivative is $e^{-at}[A+B e^{-(b-a)t}]$. The bracket interpolates between one and $A$, so it is nonnegative for all time iff $z\ge a$. For $z>b$ the fast residue is negative yet monotonicity holds.

**Topic:**
Competing real modes in a step response

### Q3-023

**Question:**
A stable strictly proper plant has $G(s)=(s+z)/[(s+a)(s+b)]$ with $0<a<b$ and real $z$. Analyze causal zero-state responses.

For $z<a$ derive the time of the sole step extremum and identify whether it is a maximum or minimum.

**Correct Answer:**
The derivative begins at one and ends negative. Its sole zero solves $e^{-(b-a)t}=(a-z)/(b-z)$, hence $t_*=\log[(b-z)/(a-z)]/(b-a)$, a maximum.

**Topic:**
Competing real modes in a step response

### Q3-024

**Question:**
A continuous scalar plant satisfies $\dot x=-ax+bu$ with $a,b>0$. A command is held constant on each interval of duration $T>0$. Set $p=e^{-aT},g=b(1-p)/a$.

For sampled feedback $u_k=-Kx_k$ find gains giving monotone decay to zero in magnitude with no sign reversals, allowing deadbeat convergence.

**Correct Answer:**
The multiplier is $p-gK$. Require $0\le p-gK<1$, hence $(p-1)/g<K\le p/g$. The right endpoint annihilates the sampled state after one step.

**Topic:**
Two-rate hold and a scalar plant

### Q3-025

**Question:**
A stable continuous-time two-state real plant has propagator $F(t)=e^{At}$. In a calibration with $x(0)=(1,0)^T$, an exact state-plane trace (both axes dimensionless, time in seconds) is at $(0,2)$ at $t=1$ and $(-1/4,0)$ at $t=2$. Find every real matrix $A$ consistent with these observations. Does knowing that the initial vertical velocity is positive select a unique generator? Justify completeness without assuming normality.

**Correct Answer:**
The semigroup law fixes both columns of $F(1)$ as $(0,2)^T$ and $(-1/8,0)^T$. Thus $F(1)=J/2$ with $J^2=-I$. Any generator commutes with $J$. Since $e_1,Je_1$ form a basis, specifying $Ae_1=a e_1+bJe_1$ forces $AJe_1=aJe_1-be_1$, so $A=aI+bJ$. Exponentiating gives $e^a(\cos b\,I+\sin b\,J)=J/2$, whence $a=-\log2$ and $b=\pi/2+2\pi n$ for any integer $n$ (in inverse seconds with the given time unit). All are stable and reproduce the observations. The initial vertical velocity is $4b$, selecting all $n\ge0$, still infinitely many.

**Topic:**
Continuous generator ambiguity in sampled state-plane calibration

### Q3-026

**Question:**
A nonloading thermal probe measures $y(t)=x(t)+b$ with unknown constant bias. A calibrated heater makes $\dot x=-a x+u$ in normalized units with $a>0$ and time in seconds. On $0<t<1$ the input is zero and on $1<t<2$ it is a known constant $U>0$. A candidate calibration record claims exact values $y(0)=5,y(1)=3,y(2)=4$ and the right-minus-left slope jump at $1$ is $U=3\log2$ units per second. Decide whether the record uniquely determines $a$, and recover every compatible bias and initial state. Prove that the transcendental sample equation has no missed roots.

**Correct Answer:**
Put $r=e^{-a}$. Eliminating the bias by differencing gives $1=-2r+U(1-r)/a$, or $U=a(1+2r)/(1-r)$. To count roots write this as $f(a)=a+3a/(e^a-1)$. At $a=\log2$ this gives $4\log2$, not $3\log2$. In fact $f(a)>3\log2$ throughout: $f(a)=\frac32 a\coth(a/2)-a/2>3-a/2$ since $\tanh x<x$ for $x>0$. For $a\le 3/2$ this exceeds or equals $9/4>3\log2$. For $3/2<a\le 9/4$, use $a/(e^a-1)$ decreasing and $e^{9/4}<10$, giving $f(a)>3/2+3/4=9/4$. For $a>9/4$, $f(a)>a>3\log2$. The monotonicity used follows by differentiating, since $e^a(1-a)<1$ for $a>0$. Thus the reported trace is inconsistent and the compatible set of parameters is empty.

**Topic:**
Bias-independent feasibility of switched thermal calibration

### Q3-027

**Question:**
The exact closed-loop step trace of a unity negative-feedback servo is $y(t)=1-(1+2t)e^{-2t}$ for $t\ge0$ in seconds, from rest. Its series controller and plant have forms $C(s)=K(s+z)/s$, $P(s)=1/((s+a)(s+b))$ with positive parameters and $a\le b$. Identify all parameter quadruples, allowing exact cancellation. For each compatible quadruple determine the transfer from an additive disturbance at the plant input to the output. Is the step trace alone enough to predict the disturbance response?

**Correct Answer:**
The complementary sensitivity is $T=4/(s+2)^2$, hence the return transfer is $T/(1-T)=4/[s(s+4)]$. Coefficient comparison gives $K=4$ and $(s+a)(s+b)=(s+z)(s+4)$. Thus $z>0$ is arbitrary and $(a,b)$ is the sorted pair $(4,z)$, including $z=4$. A plant-input disturbance sees $P(1-T)=s/[(s+z)(s+2)^2]$. This differs for distinct $z$, and every member has the specified reference response. The disturbance dynamics are therefore unidentifiable from this test.

**Topic:**
Disturbance-channel ambiguity after closed-loop step identification

### Q3-028

**Question:**
A continuous-time servo has error signal $e(t)=Ae^{-t}+Be^{-2t}+Ce^{-3t}$ in volts, with $t$ in seconds. A signed-error chart gives exact total area zero and exact time-weighted area zero: $\int_0^\infty e(t)\,dt=\int_0^\infty t e(t)\,dt=0$. Its initial ordinate is $1$ volt. Determine the number, direction and exact times of all zero crossings on $t>0$, proving that the two zero-area statements alone would force at least two sign changes for any nonzero continuous exponentially decaying error with finitely many zeros.

**Correct Answer:**
The linear equations are $A+B+C=1$, $A+B/2+C/3=0$, $A+B/4+C/9=0$. Solving gives $A=1/2,B=-4,C=9/2$. In $r=e^{-t}$, $e=r(1-8r+9r^2)/2$, with simple roots $r_\pm=(4\pm\sqrt7)/9$ strictly between zero and one. Since $r$ decreases, the crossings are downward at $-\log r_+$ then upward at $-\log r_-$. For the general claim zero signed area precludes constant sign. If exactly one sign change occurred at $t_0$, $(t-t_0)e(t)$ would have one sign and would be strictly nonzero on an interval. Its integral cannot vanish, contradicting the two moment conditions.

**Topic:**
Oscillation constraints from signed tracking-error moments

### Q3-029

**Question:**
A cascade of three stable first-order lags has positive time constants and unit DC gain. On a normalized Bode magnitude plot the exact inverse squared magnitudes are $100$ at $1$ rad/s and $8500$ at $2$ rad/s. Independent measurement gives the product of time constants as $6$ seconds cubed. Recover the unordered time constants, or prove the measurements incompatible. Explain whether arbitrary ordering of a feasible triple could change either measurement.

**Correct Answer:**
Let $u=\omega^2$. The inverse squared magnitude is $\prod_i(1+u\tau_i^2)=1+e_1u+e_2u^2+36u^3$. The first ordinate gives $e_1+e_2=63$. At $u=4$, elimination gives $4e_1+16e_2=6195$, impossible with positive $e_1,e_2$ and their sum $63$ since the left side is at most $1008$. Thus no triple exists. Commutativity of the product makes ordering immaterial in any feasible cascade.

**Topic:**
Consistency of magnitude samples with a positive lag cascade

### Q3-030

**Question:**
A unity negative-feedback servo has strictly proper plant $P(s)=1/[s(s+1)]$ and proportional gain $K>0$. Its reference is a step with unknown positive amplitude $R$. An exact plot of command torque $u(t)=K(R-y(t))$ from rest shows initial ordinate $12$ and first zero crossing with downward slope at time $t_0>0$. At the first negative minimum the ordinate is $-12e^{-\pi/(2\sqrt{15})}$. Recover $K,R$ and give the predicted $t_0$, proving uniqueness even if an overdamped response was initially possible. Time is in seconds.

**Correct Answer:**
The torque is $12$ times the zero-input displacement of $\ddot v+\dot v+Kv=0$ with $v(0)=1,\dot v(0)=0$. For real negative distinct roots the derivative is a negative multiple of the difference of their exponentials for positive time, so the response decreases to zero and has no negative minimum; the repeated-root limit $(1+t/2)e^{-t/2}$ is positive. For $\beta=\sqrt{K-1/4}>0$ the trace is $12e^{-t/2}[\cos\beta t+\sin(\beta t)/(2\beta)]$. Its derivative is proportional to $-e^{-t/2}\sin\beta t$, giving first minimum at $\pi/\beta$. The observed depth forces $\beta=\sqrt{15}$ and $K=61/4$, $R=48/61$. The first crossing lies in quadrant two, so $t_0=(\pi-\arctan(2\sqrt{15}))/\sqrt{15}$.

**Topic:**
Recovering gain and reference amplitude from control-effort undershoot

### Q3-031

**Question:**
For $\dot x=v,\dot v=u$ starting at $(0,0)$ and ending at $(1,0)$ at time one, an actuator must be silent throughout one interval $[a,a+1/3]$, $0\le a\le2/3$. The scheduler chooses its position and a real square-integrable command. Find all optimal blackout positions minimizing $\int_0^1u^2dt$ and the attained minimum. Prove why moving the blackout either way from an optimum cannot improve the cost.

**Correct Answer:**
On the available times $E$, the velocity and position moments are $\int u=0$ and $-\int tu=1$. Subtracting the available-time mean $\mu$ from $t$ leaves the latter moment unchanged. Cauchy-Schwarz gives minimal energy $1/J$ with $J=\int_E(t-\mu)^2dt$, attained by $u=(\mu-t)/J$ on $E$, zero elsewhere. Write $d=a+1/6-1/2$ for the missing interval's center relative to $1/2$. Then $\int_E(t-1/2)^2dt=1/12-1/324-d^2/3$, and $\mu-1/2=-d/2$. Recentring subtracts $(2/3)d^2/4$, so $J=13/162-d^2/2$. It is strictly largest at $d=0$, forcing $a=1/3$ and energy $162/13$.

**Topic:**
Optimal location of an actuator blackout

### Q3-032

**Question:**
Two stable SISO plants $P_1=(s+1)/(s+3)$ and $P_2=(s+2)/(s+3)$ may each receive a separate stable proper feedforward controller $F_i$ such that $P_iF_i=M$. Demand real rational strictly proper common $M$ of DC gain one and additionally require that $F_i$ have no poles except at $-4$. Find the least possible McMillan degree of $M$ and characterize all models at that degree. Count poles of $M$ after cancellation.

**Correct Answer:**
Because $F_i=M(s+3)/(s+i)$, each plant zero $-1,-2$ must be a zero of $M$. A strictly proper $M$ therefore needs at least three poles counted with multiplicity. Any pole away from $-4$ can survive in $M$ only at $-3$, with multiplicity at most one, since $s+3$ removes just one factor. Thus at degree three $M=c(s+1)(s+2)/[(s+3)^j(s+4)^{3-j}]$, $j=0,1$. DC gain fixes $c=3^j4^{3-j}/2$. Both choices give stable proper $F_i$ with only allowed poles, so both are attainable.

**Topic:**
Common reference prefilter for two shifting plant zeros

### Q3-033

**Question:**
A unit mass is acted on by force $u=-k v_n$ held constant over each sampling interval of length $h>0$; $v_n$ is its exact initial velocity on the interval. Find all $k>0$ making the kinetic energy nonincreasing at every instant for every initial velocity. Contrast this with the full range giving strictly decreasing energy between ticks for nonzero tick velocity, proving the boundary behavior.

**Correct Answer:**
At elapsed time $\tau$, $v=(1-k\tau)v_n$ and $\dot E=-k(1-k\tau)v_n^2$. Monotonicity throughout needs $kh\le1$, including equality when zero velocity occurs just at the end. Tick energy is multiplied by $(1-kh)^2$, hence decreases strictly for $0<kh<2$. For $1<kh<2$ reversal inside a tick makes energy regrow before ending below the starting value. At $kh=2$ the tick energy repeats and above two it grows.

**Topic:**
Energy dissipated by a sampled velocity damper

### Q3-034

**Question:**
In normalized time a real linear oscillator has unknown decay $\sigma>0$ and angular frequency $\omega>0$. A unit sample interval gives exact eigenvalues $e^{-1}e^{\pm i\pi/3}$. An independent sampler at interval $3/2$ gives an exact unordered eigenvalue pair $\{+ie^{-3/2},-ie^{-3/2}\}$. Find all compatible frequencies and decide whether this additional experiment separates any alias left by the first.

**Correct Answer:**
Magnitudes force $\sigma=1$. The first pair requires $\omega=2\pi n\pm\pi/3>0$ for integer $n$. Multiplication by $3/2$ yields $3\pi n\pm\pi/2$, with exponential always $\pm i$; taking conjugates gives the same unordered pair. Thus every positive first-experiment alias remains. Conversely no frequency outside that first list can fit both. The lost ordering of conjugate modes is decisive.

**Topic:**
Dual-rate pole ambiguity from a real modal pair

### Q3-035

**Question:**
A normalized closed-loop error after a command change is $e(t)=4e^{-2t}-3e^{-t}$ for $t\ge0$. For each $0<\delta<1$, determine the least $T$ for which $|e(t)|\le\delta$ for every $t\ge T$. Resolve the tolerance at which a later boundary contact ceases to determine settling.

**Correct Answer:**
With $r=e^{-t}$ the parabola $4r^2-3r$ descends from $1$ to $-9/16$ at $r=3/8$ then approaches zero. For $\delta<9/16$ the last exit from the forbidden band ends at $r=(3-\sqrt{9-16\delta})/8$, so $T=-\log r$. For $\delta\ge9/16$ the negative excursion is allowed even at tangency; permanent entry occurs instead at $r=(3+\sqrt{9+16\delta})/8$. Strict monotonicity on either side of the minimum proves earliest entry in both cases.

**Topic:**
Absolute settling after a sign reversal

### Q3-036

**Question:**
A unity negative-feedback loop has loop transfer function

$L(s) = \dfrac{6s^2 + 6s + 9}{s^3(s+1)(s+2)}$,

so the closed-loop characteristic equation is $1 + L(s) = 0$.

(a) Write the closed-loop characteristic polynomial $p(s)$ as a monic quintic.

(b) Build the Routh table for $p(s)$. A zero appears in the first column of one row while the other entries of that row are not all zero. Replace that zero with a small number $\epsilon$, complete the table, and examine the first-column signs as $\epsilon \to 0^+$. Also check the limit $\epsilon \to 0^-$.

(c) Give the complete root distribution of $p(s)$ as an ordered triple $(n_{RHP}, n_{LHP}, n_{j\omega})$. Here $n_{RHP}$ is the number of roots with $\mathrm{Re}(s) > 0$, $n_{LHP}$ the number with $\mathrm{Re}(s) < 0$, and $n_{j\omega}$ the number with $\mathrm{Re}(s) = 0$, counted with multiplicity. The three numbers must add up to 5. Prove that $n_{j\omega}$ is correct without computing the roots.

Give the final answer as an exact integer triple.

**Correct Answer:**
**(a) Characteristic polynomial.**
The open-loop denominator is $s^3(s+1)(s+2) = s^5 + 3s^4 + 2s^3$. Therefore

$p(s) = s^5 + 3s^4 + 2s^3 + 6s^2 + 6s + 9$.

**(b) Routh table.**

```
s^5 :  1                 2      6
s^4 :  3                 6      9
s^3 :  (3*2-1*6)/3 = 0   (3*6-1*9)/3 = 3
```

The $s^3$ row is $[0,\ 3]$. Only its first entry is zero, so this is not a zero row. Replace the 0 with $\epsilon$:

```
s^3 :  eps                         3
s^2 :  (6*eps - 3*3)/eps = 6 - 9/eps     9
s^1 :  3 - 9*eps/(6 - 9/eps) = 3 - 9*eps^2/(6*eps - 9)
s^0 :  9
```

Take the limit $\epsilon \to 0^+$:
- The $s^2$ entry $6 - 9/\epsilon \to -\infty$, so it is negative.
- The $s^1$ entry $3 - \dfrac{9\epsilon^2}{6\epsilon - 9} \to 3$, so it is positive.

First-column signs: $+,\ +,\ +,\ -,\ +,\ +$. That gives 2 sign changes, at $+\to-$ and $-\to+$.

Take the limit $\epsilon \to 0^-$:
- The $s^3$ entry is negative.
- The $s^2$ entry $6 - 9/\epsilon \to +\infty$, so it is positive.
- The $s^1$ entry still tends to 3, so it is positive.

First-column signs: $+,\ +,\ -,\ +,\ +,\ +$. That is again 2 sign changes. Both limits agree, so $n_{RHP} = 2$.

**(c) Imaginary-axis roots.**
Suppose $p(j\omega) = 0$ for some real $\omega$. The real part of $p(j\omega)$ is

$3\omega^4 - 6\omega^2 + 9 = 3\left[(\omega^2 - 1)^2 + 2\right] \geq 6 > 0$.

The real part can never be zero, so $p$ has no roots on the imaginary axis and $n_{j\omega} = 0$. This also agrees with the Routh table: no row was entirely zero.

Hence $n_{LHP} = 5 - 2 - 0 = 3$.

A common mistake is to stop at "the table has a zero, so the system is unstable" or to report only $n_{RHP} = 2$. The question asks for the full distribution.

**Final answer:** $(n_{RHP}, n_{LHP}, n_{j\omega}) = (2, 3, 0)$.

**Topic:**
Routh epsilon method, quintic root distribution

### Q3-037

**Question:**
A unity negative-feedback loop has loop transfer function

$$L(s) = \frac{K}{s(s+2)(s+6)}, \qquad K > 0.$$

The closed-loop transfer function is $T(s) = L(s)/(1+L(s))$. The closed-loop characteristic polynomial is therefore cubic. For a complex-conjugate pole pair $s = -\sigma \pm j\omega_d$ with $\sigma > 0$, the damping ratio is $\zeta = \sigma/\sqrt{\sigma^2+\omega_d^2}$.

Find the gain $K > 0$ for which the closed loop has a complex-conjugate pole pair with damping ratio exactly $\zeta = 1/\sqrt{2}$. Also find the location of the remaining (third) closed-loop pole.

Give both results as exact closed-form expressions involving square roots. Also give each one as a decimal to 4 significant figures.

**Correct Answer:**
**Setting up the characteristic polynomial**

The closed-loop characteristic polynomial is

$$s(s+2)(s+6) + K = s^3 + 8s^2 + 12s + K.$$

$\zeta = 1/\sqrt{2}$ means $\omega_d = \sigma$, so the complex pair is $s = -\sigma \pm j\sigma$ with $\sigma > 0$. Its quadratic factor is $s^2 + 2\sigma s + 2\sigma^2$. Let the third pole be $s = -p$. Then

$$(s^2 + 2\sigma s + 2\sigma^2)(s+p) = s^3 + (p+2\sigma)s^2 + (2\sigma^2 + 2\sigma p)s + 2\sigma^2 p.$$

**Matching coefficients**

- $s^2$: $p + 2\sigma = 8$, so $p = 8 - 2\sigma$.
- $s^1$: $2\sigma^2 + 2\sigma p = 12$. Substituting $p$ gives $2\sigma^2 + 16\sigma - 4\sigma^2 = 12$. This simplifies to $\sigma^2 - 8\sigma + 6 = 0$, so $\sigma = 4 \pm \sqrt{10}$.
- $s^0$: $K = 2\sigma^2 p$.

**Selecting the valid root**

- Take $\sigma = 4 + \sqrt{10}$. Then $p = -2\sqrt{10} < 0$, which gives $K = 2\sigma^2 p < 0$. This is rejected because $K > 0$ is required.
- Take $\sigma = 4 - \sqrt{10} \approx 0.8377$. Then $p = 8 - 2\sigma = 2\sqrt{10}$.

**Computing the gain**

First, $\sigma^2 = (4-\sqrt{10})^2 = 26 - 8\sqrt{10}$. Then

$$K = 2\sigma^2 p = 2(26 - 8\sqrt{10})(2\sqrt{10}) = 4\sqrt{10}(26 - 8\sqrt{10}) = 104\sqrt{10} - 320.$$

**Final result**

- $K = 104\sqrt{10} - 320 \approx 8.877$
- The dominant poles are at $s = -(4-\sqrt{10})(1 \pm j) \approx -0.8377 \pm 0.8377j$.
- The third closed-loop pole is at $s = -2\sqrt{10} \approx -6.325$.

**Topic:**
Root-locus gain for 45-degree dominant poles

### Q3-038

**Question:**
A unity negative-feedback loop has loop transfer function $L(s) = K\,L_0(s)$, where

$$L_0(s) = \frac{s+1}{s(s-1)(s+4)}$$

and $K$ is a real gain that may be positive or negative. The closed-loop poles are the roots of $1 + K L_0(s) = 0$.

Use the Nyquist criterion with a standard clockwise Nyquist contour: up the imaginary axis, closed by a large semicircle in the right half-plane, and indented around $s=0$ by a small semicircle $s=\varepsilon e^{j\theta}$ that passes into the right half-plane. Let $Z$ be the number of closed-loop poles with $\operatorname{Re}(s)>0$.

(a) Find the frequency $\omega>0$ at which $L_0(j\omega)$ crosses the real axis, and the value of $L_0$ there. Also describe how the image of the small indentation maps.

(b) Give $Z$ for every real $K$ with $K\neq 0$ and $K\neq 6$. Present the answer as a complete set of open intervals of $K$, each with its value of $Z$ as an integer. The intervals together must cover all of $\mathbb{R}\setminus\{0,6\}$. State the set of $K$ for which the closed loop is asymptotically stable.

**Correct Answer:**
**Open-loop data.** $L_0$ has one pole at the origin, which the indentation excludes from the contour. It has one open-loop pole in the right half-plane, at $s=1$, so $P=1$. The criterion is $Z = N + P$, where $N$ is the number of clockwise encirclements of $-1/K$ by $L_0$ along the contour (valid for $K\neq0$).

**Frequency response.** Write the denominator as $j\omega(j\omega-1)(j\omega+4) = -3\omega^2 - j\omega(\omega^2+4)$. Multiplying numerator and denominator by the conjugate of the denominator gives

$$L_0(j\omega)=\frac{-(\omega^4+7\omega^2)+j\,\omega(4-2\omega^2)}{9\omega^4+\omega^2(\omega^2+4)^2}.$$

- The real part is negative for all $\omega\neq0$.
- As $\omega\to0^+$, $L_0 \to -7/16 + j\infty$.
- As $\omega\to\infty$, $L_0\approx -1/\omega^2$, so it approaches the origin from the lower half-plane.
- The imaginary part is zero at $\omega^2=2$, i.e. $\omega=\sqrt2$. There $L_0(j\sqrt2) = -18/108 = -1/6$.
- The branch $\omega<0$ is the mirror image of the branch $\omega>0$.

**Indentation.** Near the origin, $L_0(s)\approx \frac{1}{s(-1)(4)}=-\frac{1}{4s}$. With $s=\varepsilon e^{j\theta}$ and $\theta$ running from $-\pi/2$ to $\pi/2$, the image is $-\frac{1}{4\varepsilon}e^{-j\theta}$. This is a semicircle of infinite radius that goes from $-j\infty$ through $-\infty$ to $+j\infty$, entirely through the left half-plane.

**Shape of the plot.** Trace the curve in order of the contour:

1. $\omega$ from $-\infty$ to $-\sqrt2$: the curve leaves the origin in the upper half-plane and moves left to $-1/6$.
2. $\omega$ from $-\sqrt2$ to $0^-$: it goes down to $-j\infty$.
3. Indentation: it sweeps through $-\infty$ up to $+j\infty$.
4. $\omega$ from $0^+$ to $\sqrt2$: it comes down to $-1/6$.
5. $\omega$ from $\sqrt2$ to $\infty$: it returns through the lower half-plane to the origin.

The small lobe between $-1/6$ and $0$ is therefore traversed counterclockwise. The large region left of $-1/6$ is enclosed clockwise.

**Counting encirclements** of $-1/K$:

- **$K<0$:** $-1/K>0$, a point on the positive real axis. The curve never reaches the right half-plane, so $N=0$ and $Z=1$.
- **$0<K<6$:** $-1/K<-1/6$. The point is encircled once clockwise, so $N=1$ and $Z=2$.
- **$K>6$:** $-1/6<-1/K<0$. The point lies inside the counterclockwise lobe, so $N=-1$ and $Z=0$.

**Check by the characteristic polynomial.** The closed-loop polynomial is $s^3+3s^2+(K-4)s+K$. Its Routh first column is $1,\;3,\;(2K-12)/3,\;K$, which gives the same counts:

- $K<0$: one sign change.
- $0<K<6$: two sign changes.
- $K>6$: no sign changes.

At $K=6$ the polynomial factors as $(s+3)(s^2+2)$, giving poles at $\pm j\sqrt2$. At $K=0$ there is a pole at the origin.

**Final result:**
- $K\in(-\infty,0)$: $Z=1$
- $K\in(0,6)$: $Z=2$
- $K\in(6,\infty)$: $Z=0$

The closed loop is asymptotically stable if and only if $K>6$.

**Topic:**
Nyquist with integrator, negative gain

### Q3-039

**Question:**
A unity negative-feedback loop has loop transfer function $L(s) = k\,P(s)$ with a real gain $k > 0$ and

$$P(s) = \frac{s^2 + 3s + 12}{s^3 - 9}.$$

The closed-loop poles are the roots of $1 + kP(s) = 0$, which is the same as $s^3 + k s^2 + 3k s + (12k - 9) = 0$.

The following table gives exact values of $P(j\omega)$ for several $\omega \geq 0$. Use $P(-j\omega) = \overline{P(j\omega)}$ for negative frequencies.

```
 omega      P(j omega)
 0          -4/3
 1          -51/41 - (8/41) j
 sqrt(3)    -1
 2          -24/29 + (2/29) j
 3          -1/3
 4          -732/4177 - (364/4177) j
 -> inf     -> 0  (approaches 0 from below, P(j omega) ~ -j/omega)
```

Use these conventions:
- The Nyquist contour is the imaginary axis traversed from $\omega = -\infty$ to $+\infty$, closed by a large semicircle in the right half-plane. $P$ has no poles on the imaginary axis, so no indentation is needed.
- $N$ is the number of clockwise encirclements of $-1$ by the Nyquist curve of $L$. This equals the number of clockwise encirclements of $-1/k$ by the curve of $P$.
- $P_{\text{ol}}$ is the number of open-loop poles of $L$ in the open right half-plane.
- $Z = N + P_{\text{ol}}$ is the number of closed-loop poles in the open right half-plane.

First, verify from $P(j\omega)$ that the only frequencies $\omega \geq 0$ where $P(j\omega)$ is real are $\omega = 0, \sqrt{3}, 3$ (and $\omega \to \infty$).

Then use the Nyquist criterion to find, for every open interval of $k > 0$ between consecutive critical gains, the values of $N$ and $Z$.

Final answer: give the complete set of $k > 0$ for which the closed loop is asymptotically stable. Write it as a union of open intervals with exact endpoints.

**Correct Answer:**
**Open-loop RHP poles.** The poles of $P$ are the roots of $s^3 = 9$. These are $9^{1/3}$, which is in the RHP, and $9^{1/3}e^{\pm j2\pi/3}$, which are in the LHP. So $P_{\text{ol}} = 1$.

**Real-axis crossings.** Multiply the numerator and denominator by $\overline{D(j\omega)} = -9 + j\omega^3$:

$$P(j\omega) = \frac{(-108 + 9\omega^2 - 3\omega^4) + j\,(-\omega)(\omega^4 - 12\omega^2 + 27)}{81 + \omega^6}.$$

The imaginary part is $\operatorname{Im} P = -\omega(\omega^2 - 3)(\omega^2 - 9)/(81 + \omega^6)$. For $\omega \geq 0$ it vanishes only at $\omega = 0, \sqrt{3}, 3$ (and as $\omega \to \infty$). The real parts there are:
- $\omega = 0$: $-108/81 = -4/3$.
- $\omega = \sqrt{3}$: $-108/108 = -1$.
- $\omega = 3$: $-270/810 = -1/3$.
- $\omega \to \infty$: $0$.

These match the table.

The sign of $\operatorname{Im} P$ for $\omega > 0$ is:
- negative on $(0, \sqrt{3})$,
- positive on $(\sqrt{3}, 3)$,
- negative on $(3, \infty)$.

This agrees with the table entries at $\omega = 1, 2, 4$. $\operatorname{Im} P$ is odd in $\omega$, so the signs flip for negative frequencies.

**Crossings of the full closed curve ($\omega$ from $-\infty$ to $\infty$), with direction:**
- At $-1/3$: crossed at $\omega = -3$ and $\omega = +3$. Both crossings go downward (Im changes from $+$ to $-$).
- At $-1$: crossed at $\omega = -\sqrt{3}$ and $\omega = +\sqrt{3}$. Both crossings go upward.
- At $-4/3$: crossed once, at $\omega = 0$, going downward.
- At $0$: the curve passes through the origin at $\omega = \pm\infty$.

**Winding about $x = -1/k$.** Count the crossings of the real axis to the left of $x$. A downward crossing on the left side of the point is counterclockwise (CCW) and counts $+1$; an upward crossing counts $-1$. The clockwise count is $N = -(\text{CCW count})$.

| $k$ range | $x = -1/k$ in | CCW count | $N$ | $Z = N + 1$ |
|---|---|---|---|---|
| $0 < k < 3/4$ | $x < -4/3$ | $0$ | $0$ | $1$ |
| $3/4 < k < 1$ | $(-4/3, -1)$ | $+1$ | $-1$ | $0$ |
| $1 < k < 3$ | $(-1, -1/3)$ | $+1 - 2 = -1$ | $+1$ | $2$ |
| $k > 3$ | $(-1/3, 0)$ | $-1 + 2 = +1$ | $-1$ | $0$ |

At the boundary gains the closed loop has poles on the imaginary axis, so it is not asymptotically stable:
- $k = 3/4$: a pole at $s = 0$.
- $k = 1$: poles at $\pm j\sqrt{3}$.
- $k = 3$: poles at $\pm j3$.

As a consistency check, the Routh–Hurwitz conditions for $s^3 + ks^2 + 3ks + 12k - 9$ are $k > 0$, $12k > 9$, and $3k^2 - 12k + 9 = 3(k-1)(k-3) > 0$. These give the same stable set.

The system is conditionally stable: there are two disjoint stable gain ranges. Answering only $k > 3$, or only $3/4 < k < 1$, is incomplete.

**Final answer:**
$$\{k > 0 : \text{closed loop asymptotically stable}\} = \left(\tfrac{3}{4},\, 1\right) \cup \left(3,\, \infty\right).$$

**Topic:**
Conditional stability from Nyquist samples

### Q3-040

**Question:**
A plant has transfer function $P(s) = \dfrac{2}{s(s+3)}$. It is controlled by a proportional controller $C(s) = K$, with $K > 0$, in a standard unity negative-feedback loop. The loop transfer function is $L(s) = C(s)P(s) = K P(s)$.

Definitions:
- The velocity error constant is $K_v = \lim_{s \to 0} s\,L(s)$.
- The gain crossover frequency $\omega_c > 0$ is the frequency where $|L(j\omega_c)| = 1$.
- The phase margin is $\varphi_m = 180^\circ + \arg L(j\omega_c)$, with $\arg L(j\omega)$ taken as the continuous phase starting from $-90^\circ$ as $\omega \to 0^+$.

(a) Find the gain $K$ for which $K_v = 10\ \text{s}^{-1}$.

(b) With this $K$, find the phase margin $\varphi_m$ in degrees, to 4 significant figures.

**Correct Answer:**
**(a)** $s\,L(s) = \dfrac{2K}{s+3}$, so $K_v = \dfrac{2K}{3}$. Setting $K_v = 10$ gives $K = 15$.

**(b)** With $K = 15$ the loop transfer function is $L(s) = \dfrac{30}{s(s+3)}$.

*Gain crossover.* The magnitude is $|L(j\omega)| = \dfrac{30}{\omega\sqrt{\omega^2+9}}$. Setting it equal to 1 gives $\omega^2(\omega^2+9) = 900$. Let $x = \omega^2$. Then $x^2 + 9x - 900 = 0$, and the positive root is
$$x = \frac{-9 + \sqrt{81 + 3600}}{2} = \frac{-9+\sqrt{3681}}{2} \approx \frac{-9 + 60.671245}{2} = 25.835623.$$
So $\omega_c = \sqrt{x} \approx 5.082876$ rad/s. The magnitude is strictly decreasing in $\omega$, so this crossover is unique.

*Phase.* $\arg L(j\omega) = -90^\circ - \arctan(\omega/3)$, so
$$\varphi_m = 180^\circ - 90^\circ - \arctan(\omega_c/3) = \arctan\!\left(\frac{3}{\omega_c}\right).$$
Here $3/\omega_c \approx 0.590217$, and $\arctan(0.590217) \approx 30.5498^\circ$.

**Final result:** $K = 15$, and the phase margin is $\varphi_m \approx 30.55^\circ$, with $\omega_c \approx 5.083$ rad/s.

**Topic:**
Velocity-constant gain and phase margin

### Q3-041

**Question:**
Two carts move without friction along a horizontal line. From left to right the arrangement is:

- a fixed wall,
- a spring $k_1$ in parallel with a viscous damper $c_1$, connecting the wall to cart 1 (mass $m_1$),
- a spring $k_2$ in parallel with a viscous damper $c_2$, connecting cart 1 to cart 2 (mass $m_2$),
- an external force $u(t)$ acting on cart 2, positive to the right.

Parameters: $m_1 = 2$ kg, $m_2 = 1$ kg, $k_1 = 6$ N/m, $c_1 = 2$ N·s/m, $k_2 = 4$ N/m, $c_2 = 1$ N·s/m.

Let $x_1$ and $x_2$ be the displacements of carts 1 and 2 from the equilibrium at $u = 0$. Both are measured positive to the right. Both springs are linear and are unstretched at equilibrium.

The model uses a relative coordinate with this sign convention:
$$z = x_1 - x_2.$$
So $z > 0$ when cart 1 is to the right of its equilibrium position relative to cart 2, which means spring 2 is compressed.

The state vector is $\xi = \begin{bmatrix} x_1 & z & \dot x_1 & \dot z \end{bmatrix}^T$, in exactly this order. The input is $u$. The model is $\dot\xi = A\xi + Bu$.

Give the exact $4\times 4$ matrix $A$ and the exact $4\times 1$ matrix $B$, with every entry written as an exact number (integer or exact decimal/fraction).

**Correct Answer:**
**Forces.** The elongation of spring 2 is $x_2 - x_1 = -z$, and its rate is $\dot x_2 - \dot x_1 = -\dot z$.

Newton's law for each cart:
$$m_1\ddot x_1 = -k_1x_1 - c_1\dot x_1 + k_2(x_2-x_1) + c_2(\dot x_2-\dot x_1) = -k_1x_1 - c_1\dot x_1 - k_2 z - c_2\dot z,$$
$$m_2\ddot x_2 = -k_2(x_2-x_1) - c_2(\dot x_2-\dot x_1) + u = k_2 z + c_2\dot z + u.$$

**Relative acceleration.** Subtract the second acceleration from the first:
$$\ddot z = \ddot x_1 - \ddot x_2 = \frac{1}{m_1}\left(-k_1x_1 - c_1\dot x_1 - k_2z - c_2\dot z\right) - \frac{1}{m_2}\left(k_2z + c_2\dot z + u\right).$$

**Substitute the numbers.**
$$\ddot x_1 = -3x_1 - 2z - \dot x_1 - 0.5\,\dot z,$$
$$\ddot z = -3x_1 - (2+4)z - \dot x_1 - (0.5+1)\dot z - u = -3x_1 - 6z - \dot x_1 - 1.5\,\dot z - u.$$

**Result.** With $\xi = [x_1,\ z,\ \dot x_1,\ \dot z]^T$:
$$A = \begin{bmatrix} 0 & 0 & 1 & 0\\ 0 & 0 & 0 & 1\\ -3 & -2 & -1 & -0.5\\ -3 & -6 & -1 & -1.5 \end{bmatrix},\qquad B = \begin{bmatrix} 0\\ 0\\ 0\\ -1\end{bmatrix}.$$

If the opposite convention $z = x_2 - x_1$ were used, the signs of the coupling entries and of $B$ would change. The stated convention fixes the answer above.

**Topic:**
Two-mass system in relative coordinates

### Q3-042

**Question:**
A continuous-time controller $C(s)$ is discretized with sampling period $T = 0.1$ s using the bilinear (Tustin) transformation with frequency prewarping at $\omega_0 = 10$ rad/s:
$$s = c\,\frac{z-1}{z+1}, \qquad c = \frac{\omega_0}{\tan(\omega_0 T/2)}.$$
The discrete controller is $C_d(z) = C\!\left(c\,\frac{z-1}{z+1}\right)$, and its frequency response at the real frequency $\omega$ (rad/s) is $C_d(e^{j\omega T})$.

Say that a frequency $\omega$ is *exactly matched* if the substitution sends the unit-circle point $z = e^{j\omega T}$ to the imaginary-axis point $s = j\omega$, with the same $\omega$. When this holds, $C_d(e^{j\omega T}) = C(j\omega)$ for every rational $C$. Here $s = \infty$ does not count as $j\omega$ for any finite $\omega$.

(a) Determine the exact set $S$ of all exactly matched frequencies in the closed interval $0 \leq \omega \leq \pi/T$. Explicitly decide whether each endpoint $\omega = 0$ and $\omega = \pi/T$ belongs to $S$.

(b) $C(s)$ contains an ideal notch with numerator $s^2 + 400$, which places a transmission zero at $\omega = 20$ rad/s in continuous time. Find the discrete frequency $\omega_d \in (0, \pi/T)$ at which $|C_d(e^{j\omega_d T})| = 0$. Give $\omega_d$ in rad/s to 4 significant figures.

Give your final answer as the set $S$ (exact) together with $\omega_d$ (4 significant figures).

**Correct Answer:**
**Frequency map.** Put $z = e^{j\omega T}$:
$$\frac{z-1}{z+1} = \frac{e^{j\omega T/2}-e^{-j\omega T/2}}{e^{j\omega T/2}+e^{-j\omega T/2}} = j\tan(\omega T/2).$$
So the point maps to $s = j\,\Omega(\omega)$, where $\Omega(\omega) = c\tan(\omega T/2)$. This holds for $0 \leq \omega < \pi/T$.

The constants are $\omega_0 T/2 = 0.5$, $\tan 0.5 = 0.546302$, and $c = 10/0.546302 = 18.3049$ s$^{-1}$.

**(a)** We need $c\tan(\omega T/2) = \omega$. Let $x = \omega T/2 \in [0, \pi/2)$. The condition becomes
$$\frac{\tan x}{x} = \frac{2}{cT} = \frac{\tan 0.5}{0.5},$$
for $x > 0$.

- **Interior points.** The function $\tan x / x$ is strictly increasing on $(0, \pi/2)$, since $\frac{d}{dx}\frac{\tan x}{x} = \frac{x - \sin x\cos x}{x^2\cos^2 x} > 0$. So the only positive solution is $x = 0.5$, which gives $\omega = 10$ rad/s. This is the prewarping frequency, as intended.
- **Endpoint $\omega = 0$.** Here $z = 1$ maps to $s = 0 = j\cdot 0$, so it is matched and included.
- **Endpoint $\omega = \pi/T$.** Here $z = -1$, the denominator $z + 1 = 0$, and the map sends it to $s = \infty$. That is not $j\pi/T$ (or any finite $j\omega$), so it is excluded. As a concrete check, for $C(s) = 1/(s+1)$ we get $C_d(-1) = 0 \neq C(j10\pi)$.

So $S = \{0,\ 10\}$ rad/s.

**(b)** The discrete zero lies where $\Omega(\omega_d) = 20$:
$$\omega_d = \frac{2}{T}\arctan\frac{20}{c} = 20\arctan\frac{20\tan 0.5}{10} = 20\arctan(1.092605).$$
Evaluating, $\arctan(1.092605) = 0.829623$, so $\omega_d = 16.5925$ rad/s.

The notch is warped downward, from 20 to about 16.59 rad/s. It still lies inside $(0, \pi/T) = (0, 31.42)$.

**Final result:** $S = \{0,\ 10\}$ rad/s ($\omega = 0$ included, $\omega = \pi/T$ excluded), and $\omega_d \approx 16.59$ rad/s.

**Topic:**
Tustin prewarping: matched and warped frequencies

### Q3-043

**Question:**
A block of mass $m_1 = 2$ kg rests on a fixed, frictionless plane inclined at $\theta = 30^\circ$ to the horizontal. A massless, frictionless pulley is mounted at the top of the incline. A linear spring of stiffness $k = 50$ N/m is attached to the block and lies parallel to the incline. Its other end connects to a massless, inextensible rope. The rope runs up the incline, passes over the pulley, and hangs vertically. A mass $m_2 = 1$ kg is attached to the free end of the rope. The hanging mass moves through a fluid that exerts a viscous force of magnitude $c\,|\dot{x}_2|$ opposing its velocity, with $c = 3$ N·s/m. There is no other friction or damping. Gravity is $g = 9.81$ m/s$^2$. Assume the rope stays taut and the masses never reach the pulley.

A control force $u(t)$ (in N) acts on the block, parallel to the incline. Positive $u$ pushes the block **up** the incline, toward the pulley.

With $u = 0$, the system can rest in a static equilibrium. Measure all coordinates from that configuration:
- $x_1$ (m) is the displacement of the block along the incline, positive **down** the incline (away from the pulley).
- $x_2$ (m) is the displacement of the hanging mass, positive **upward**.

Use the state vector $x = \begin{bmatrix} x_1 & \dot{x}_1 & x_2 & \dot{x}_2 \end{bmatrix}^T$ and write the model as $\dot{x} = A x + B u$.

Give the exact matrices $A$ (4×4) and $B$ (4×1), with every entry as an exact number.

**Correct Answer:**
**Spring elongation.** Let $\delta_0$ be the spring elongation at equilibrium.

- When the block moves down the incline by $x_1$, the spring stretches by $x_1$.
- When the hanging mass rises by $x_2$, the rope on the incline side lengthens by $x_2$. The spring's rope end therefore moves down the incline by $x_2$, which shortens the spring by $x_2$.

The elongation is therefore $\delta_0 + x_1 - x_2$, and the rope tension is $T = k(\delta_0 + x_1 - x_2)$. The pulley is massless and frictionless and the rope is massless, so this tension is the same at both ends. It pulls the block up the incline and pulls the hanging mass upward.

**Newton's law, block** (positive down the incline):
$m_1\ddot{x}_1 = m_1 g\sin\theta - T - u$

**Newton's law, hanging mass** (positive up):
$m_2\ddot{x}_2 = T - m_2 g - c\dot{x}_2$

**Equilibrium.** With $u = 0$ and both masses at rest, the two equations require $k\delta_0 = m_1 g\sin\theta$ and $k\delta_0 = m_2 g$. These are consistent because $m_1\sin 30^\circ = 2 \cdot \tfrac12 = 1 = m_2$. So $\delta_0 = m_2 g/k$.

**Deviation equations.** Substituting $k\delta_0$ cancels the gravity terms exactly. No linearization is needed:
$\ddot{x}_1 = -\frac{k}{m_1}(x_1 - x_2) - \frac{1}{m_1}u = -25x_1 + 25x_2 - \tfrac12 u$
$\ddot{x}_2 = \frac{k}{m_2}(x_1 - x_2) - \frac{c}{m_2}\dot{x}_2 = 50x_1 - 50x_2 - 3\dot{x}_2$

**Final result:**
$A = \begin{bmatrix} 0 & 1 & 0 & 0 \\ -25 & 0 & 25 & 0 \\ 0 & 0 & 0 & 1 \\ 50 & 0 & -50 & -3 \end{bmatrix}, \quad B = \begin{bmatrix} 0 \\ -\tfrac12 \\ 0 \\ 0 \end{bmatrix}$

**Topic:**
Incline-spring-pulley state-space derivation

### Q3-044

**Question:**
Two identical planar pendulums hang from fixed pivots $O_1$ (left) and $O_2$ (right). The pivots are at the same height and a horizontal distance $d = 0.6$ m apart. Each pendulum is a point mass $m = 0.5$ kg on a massless rigid rod of length $L = 1$ m.

A linear spring with stiffness $k = 20$ N/m connects the two rods. On each rod it is attached at a distance $a = 0.4$ m below the pivot. Its natural length equals $d$, so the spring is unstretched when both pendulums hang straight down.

Each pivot has viscous friction that produces a torque $-c\,\dot\theta_i$, with $c = 0.1$ N·m·s/rad. Use $g = 9.8$ m/s².

Conventions:
- $\theta_1$ and $\theta_2$ are the angles of the left and right rods from the downward vertical.
- Both angles are positive counterclockwise as seen by the viewer, so a positive angle moves that bob to the right.
- A control torque $u$ (N·m) acts on the left pendulum about $O_1$ only, positive counterclockwise.

Linearize the equations of motion about $\theta_1=\theta_2=0$, $\dot\theta_1=\dot\theta_2=0$, $u=0$ for small angles. Write the result as $\dot x = A x + B u$ with state $x = [\theta_1,\ \dot\theta_1,\ \theta_2,\ \dot\theta_2]^T$.

Give the matrices $A$ ($4\times 4$) and $B$ ($4\times 1$) with every entry as an exact number (terminating decimals are acceptable).

**Correct Answer:**
**Geometry.** Rotating a downward rod counterclockwise by $\theta$ moves a point at distance $r$ below the pivot to $(r\sin\theta,\,-r\cos\theta)$ relative to the pivot.

The spring attachment points are therefore:
- left: $(a\sin\theta_1,\,-a\cos\theta_1)$
- right: $(d + a\sin\theta_2,\,-a\cos\theta_2)$

To first order, the spring stays horizontal and its extension is $a(\theta_2-\theta_1)$.

**Spring forces.** When $\theta_2>\theta_1$ the spring is stretched.
- It pulls the left rod to the right with $F_x = k a(\theta_2-\theta_1)$.
- It pulls the right rod with the opposite force.

A horizontal force $F_x$ applied at $(a\sin\theta,\,-a\cos\theta)$ gives a torque about the pivot of $a\cos\theta\,F_x \approx aF_x$.

The spring torques are therefore:
- on pendulum 1: $k a^2(\theta_2-\theta_1)$
- on pendulum 2: $-k a^2(\theta_2-\theta_1)$

**Equations of motion.** The moment of inertia is $J = mL^2 = 0.5$ kg·m², and gravity gives a torque $-mgL\theta_i$. So:

$$mL^2\ddot\theta_1 = -mgL\,\theta_1 - c\dot\theta_1 - ka^2(\theta_1-\theta_2) + u$$

$$mL^2\ddot\theta_2 = -mgL\,\theta_2 - c\dot\theta_2 - ka^2(\theta_2-\theta_1)$$

**Coefficients.**
- $g/L = 9.8$
- $ka^2/(mL^2) = 20\cdot 0.16/0.5 = 6.4$
- $c/(mL^2) = 0.2$
- $1/(mL^2) = 2$

Thus:

$$\ddot\theta_1 = -16.2\,\theta_1 - 0.2\,\dot\theta_1 + 6.4\,\theta_2 + 2u$$

$$\ddot\theta_2 = 6.4\,\theta_1 - 16.2\,\theta_2 - 0.2\,\dot\theta_2$$

**Final result:**

$$A=\begin{bmatrix}0&1&0&0\\-16.2&-0.2&6.4&0\\0&0&0&1\\6.4&0&-16.2&-0.2\end{bmatrix},\qquad B=\begin{bmatrix}0\\2\\0\\0\end{bmatrix}$$

**Topic:**
Coupled pendulums linearized state-space model

### Q3-045

**Question:**
A stable linear time-invariant system has the transfer function

$$G(s)=\frac{Y(s)}{U(s)}=\frac{6.375}{(s+1.5)\,(s^2+s+4.25)},$$

with time $t$ in seconds. It is open loop, with no feedback. The system starts from rest (all initial conditions zero), and at $t=0$ a unit step $u(t)=1$ for $t\geq 0$ is applied. Let $y(t)$ be the resulting step response.

Define the peak time $t_p$ as the time $t_p>0$ at which $y(t)$ reaches its maximum over all $t\geq 0$. This maximum is attained at exactly one instant. Define the peak value as $y_{\max}=y(t_p)$.

Find $t_p$ (in seconds) and $y_{\max}$, each to 4 significant figures.

**Correct Answer:**
**Poles and DC gain.** The poles are $-p=-1.5$ and $-\sigma\pm j\omega=-0.5\pm 2j$, since $s^2+s+4.25=(s+0.5)^2+4$. The DC gain is $G(0)=6.375/(1.5\cdot 4.25)=1$, so $y(\infty)=1$.

**Impulse response.** The relative degree is 3, so $h(0)=h'(0)=0$ and $y(0)=y'(0)=y''(0)=0$. Let $r$ be the residue of $G$ at $s=-1.5$. Then

$$h(t)=r e^{-pt}+e^{-\sigma t}(D\cos\omega t+E\sin\omega t).$$

- The condition $h(0)=0$ gives $D=-r$.
- The condition $h'(0)=0$ gives $-pr-\sigma D+\omega E=0$, so $E=r(p-\sigma)/\omega$.

Therefore

$$h(t)=r\left[e^{-pt}-e^{-\sigma t}\big(\cos\omega t-k\sin\omega t\big)\right],\qquad k=\frac{p-\sigma}{\omega}=0.5 .$$

**Peak-time equation.** The peak occurs where $y'(t)=h(t)=0$. This gives

$$\cos 2t-0.5\sin 2t=e^{-t}\;\Longleftrightarrow\;\sqrt{1.25}\,\cos(2t+\varphi)=e^{-t},\qquad \varphi=\arctan 0.5=0.4636476 .$$

For small $t$, $\cos 2t-0.5\sin 2t-e^{-t}\approx-2.5t^2<0$, so $h>0$ and $y$ rises. The left side stays below $e^{-t}$ until $\cos(2t+\varphi)$ becomes positive again with $2t+\varphi\in(3\pi/2,2\pi)$. So the first stationary point satisfies

$$t=\tfrac12\left[2\pi-\varphi-\arccos\!\left(\frac{e^{-t}}{\sqrt{1.25}}\right)\right].$$

**Solving by fixed-point iteration.** This map contracts with factor $\approx 0.05$. Starting from $t=2.2$, the iterates are $2.17400,\ 2.17532,\dots$, and they converge to

$$t_p=2.175253\ \text{s}.$$

At this point $e^{-t_p}/\sqrt{1.25}=0.1015886$, $\arccos(\cdot)=1.4690322$, and the right side of the iteration returns $t_p$ again.

**Peak value.** Write the step response as

$$y=1-\frac{r}{p}e^{-pt}+e^{-\sigma t}(B\cos\omega t+C\sin\omega t).$$

- The condition $y(0)=0$ gives $B=r/p-1$.
- The condition $y'(0)=0$ gives $C=(\sigma B-r)/\omega$.

At $t_p$, substitute $e^{-\sigma t}\cos\omega t=e^{-pt}+k\,e^{-\sigma t}\sin\omega t$. This gives

$$y(t_p)=1-e^{-p t_p}-\frac{p}{\omega}e^{-\sigma t_p}\sin\omega t_p=1-e^{-1.5t_p}-0.75\,e^{-0.5t_p}\sin 2t_p .$$

With $2t_p=4.350506$, the values are:

- $\sin 2t_p=-0.9352316$
- $e^{-0.5t_p}=0.3370154$
- $e^{-1.5t_p}=0.0382780$

So

$$y_{\max}=1-0.0382780+0.75(0.3370154)(0.9352316)=1.198113 .$$

**This is the global maximum.** Later local maxima are about one damped period ($\pi$ s) later. Their overshoot is scaled down by roughly $e^{-0.5\pi}\approx0.21$, so they are smaller.

**Final result:** $t_p\approx 2.175$ s and $y_{\max}\approx 1.198$ (about 19.8 % overshoot).

**Topic:**
Third-order step response peak time/value

### Q3-046

**Question:**
A unit-feedback control loop has plant $P(s) = \dfrac{K}{s(s+a)}$ with unknown constants $K > 0$ and $a > 0$, and controller $C(s) = 1$. The loop uses negative feedback: $u = r - y$, and $Y(s) = P(s)U(s)$. The system starts at rest. A unit step $r(t) = 1$ for $t \geq 0$ is applied.

The measured closed-loop step response has these properties:
- Its largest value is $1.10$. The percent overshoot is defined as $(y_{\max} - y_\infty)/y_\infty$, so it is $10\%$, since $y_\infty = 1$.
- The peak time is $t_p = 1.000$ s. This is the time at which $y_{\max}$ occurs.

Work in three stages:

1. Find the closed-loop damping ratio $\zeta$ and natural frequency $\omega_n$.
2. From these, find the plant constants $K$ and $a$.
3. The loop gain is now multiplied by 4. The plant becomes $4K/(s(s+a))$ with the same $a$, and everything else is unchanged. For the new closed loop's unit-step response, call the local maxima of $y(t)$ for $t > 0$ that exceed $1$ the overshoot peaks, numbered in time order. Find the time $t_2$ of the **second** overshoot peak and its height $y(t_2)$.

Give $t_2$ (in seconds) and $y(t_2)$, each as a decimal to 4 significant figures.

**Correct Answer:**
**Stage 1.** The closed loop is $T(s) = \dfrac{K}{s^2 + a s + K}$. This is the standard form $\omega_n^2/(s^2 + 2\zeta\omega_n s + \omega_n^2)$ with unit DC gain.

The overshoot satisfies $M_p = e^{-\pi\zeta/\sqrt{1-\zeta^2}} = 0.1$. Let $L = \ln 10$. Then
$$\zeta = \frac{L}{\sqrt{\pi^2 + L^2}} \approx 0.5912.$$

The peak time is $t_p = \pi/\omega_d$, so $\omega_d = \pi$ rad/s. This gives
$$\omega_n = \frac{\omega_d}{\sqrt{1-\zeta^2}} = \sqrt{\pi^2 + L^2} \approx 3.895 \text{ rad/s}.$$

**Stage 2.** Matching coefficients gives:
- $K = \omega_n^2 = \pi^2 + L^2 \approx 15.17$
- $a = 2\zeta\omega_n = 2L \approx 4.605$

**Stage 3.** The new characteristic polynomial is $s^2 + a s + 4K$. Its poles are $-\sigma \pm j\omega_d'$ with:
- $\sigma = a/2 = L$
- $\omega_d'^2 = 4K - a^2/4 = 4\pi^2 + 3L^2$, so $\omega_d' = \sqrt{4\pi^2 + 3L^2} \approx 7.44205$ rad/s

The new damping ratio is $\zeta' = \zeta/2 \approx 0.2956$, which is underdamped.

The step response is
$$y(t) = 1 - e^{-\sigma t}\left(\cos\omega_d' t + \frac{\sigma}{\omega_d'}\sin\omega_d' t\right).$$
Its derivative is $\dot y = \dfrac{\omega_n'^2}{\omega_d'} e^{-\sigma t}\sin\omega_d' t$. So the extrema are at $t = k\pi/\omega_d'$, and $y(k\pi/\omega_d') = 1 - (-1)^k e^{-\sigma k\pi/\omega_d'}$.

The maxima above 1 occur at odd $k$. The second overshoot peak is therefore at $k = 3$:
$$t_2 = \frac{3\pi}{\sqrt{4\pi^2 + 3(\ln 10)^2}} \approx 1.26642 \text{ s}$$
$$y(t_2) = 1 + e^{-\ln(10)\,t_2} \approx 1 + 0.054143 = 1.054143$$

**Final result:** $t_2 = 1.266$ s and $y(t_2) = 1.054$, each to 4 significant figures.

**Topic:**
Second-order overshoot identification and prediction

### Q3-047

**Question:**
Consider the stable, linear time-invariant system with transfer function

$$G(s) = \frac{(s-1)(s-2)}{(s+1)(s+2)(s+3)}.$$

It has two real right-half-plane zeros, at $s=1$ and $s=2$. Let $y(t)$ be its unit-step response: the input is $u(t)=1$ for $t \geq 0$ and all initial conditions are zero. There is no feedback; $G$ is the open-loop system.

A *sign change* of $y$ is a time $t^\ast > 0$ such that $y(t^\ast)=0$ and, for all sufficiently small $\varepsilon>0$, $y(t^\ast-\varepsilon)$ and $y(t^\ast+\varepsilon)$ are nonzero with opposite signs. The instant $t=0$ is not counted.

(a) How many sign changes does $y(t)$ have on $t>0$? Give an integer.

(b) Give the time $t_1$ of the first sign change. State it as an exact closed-form expression and also as a decimal to 4 significant figures.

**Correct Answer:**
**Partial fractions.** Write $Y(s)=G(s)/s = \frac{A}{s}+\frac{B}{s+1}+\frac{C}{s+2}+\frac{D}{s+3}$. Computing each residue separately:

- $A = G(0) = \frac{(-1)(-2)}{1\cdot 2\cdot 3} = \frac{1}{3}$
- $B = \left.\frac{(s-1)(s-2)}{s(s+2)(s+3)}\right|_{s=-1} = \frac{(-2)(-3)}{(-1)(1)(2)} = -3$
- $C = \left.\frac{(s-1)(s-2)}{s(s+1)(s+3)}\right|_{s=-2} = \frac{(-3)(-4)}{(-2)(-1)(1)} = 6$
- $D = \left.\frac{(s-1)(s-2)}{s(s+1)(s+2)}\right|_{s=-3} = \frac{(-4)(-5)}{(-3)(-2)(-1)} = -\frac{10}{3}$

As a check, $A+B+C+D=0=y(0)$, which is correct because the relative degree is 1. So

$$y(t)=\tfrac13 - 3e^{-t} + 6e^{-2t} - \tfrac{10}{3}e^{-3t}.$$

**Reduce to a polynomial.** Substitute $x=e^{-t}$. The map is strictly decreasing, and $t\in(0,\infty)$ corresponds to $x\in(0,1)$. Then

$$3y = 1 - 9x + 18x^2 - 10x^3 = (x-1)(-10x^2+8x-1) = (1-x)(10x^2-8x+1).$$

The factor $(1-x)$ is positive on $(0,1)$. It accounts only for $y(0)=0$, which is not counted.

**Count the roots in (0,1).** Solving $10x^2-8x+1=0$ gives $x=\frac{4\pm\sqrt6}{10}$, that is, $x\approx 0.6449$ and $x\approx 0.1551$. Both are simple roots lying in $(0,1)$, so the quadratic changes sign at each of them.

- Near $x=1$ (small $t$) the quadratic equals $3>0$, so $y>0$. This matches $y'(0)=1>0$.
- Between the two roots, $y<0$. For example, at $x=0.4$ the quadratic equals $-0.6$.
- As $x\to 0$, $y\to 1/3>0$.

So the response rises, dips below zero, and then settles to $1/3$. There are exactly 2 sign changes.

This agrees with the general argument. Each real right-half-plane zero $z$ gives $\int_0^\infty e^{-zt}y(t)\,dt=G(z)/z=0$, and two such orthogonality conditions force at least 2 sign changes. A cubic in $x$ with one root already at $x=1$ allows at most 2.

**First crossing.** The first crossing in time corresponds to the larger root $x=\frac{4+\sqrt6}{10}$. Since $(4+\sqrt6)(4-\sqrt6)=10$,

$$t_1=\ln\frac{10}{4+\sqrt6}=\ln\!\left(4-\sqrt6\right)\approx 0.438584.$$

The second crossing is at $t_2=\ln(4+\sqrt6)\approx 1.8639$.

**Final result:** (a) 2 sign changes. (b) $t_1=\ln(4-\sqrt6)\approx 0.4386$.

**Topic:**
Step-response sign changes with RHP zeros

### Q3-048

**Question:**
A plant $P(s) = \dfrac{1}{s(s+1)}$ is controlled by a lead-type controller $C(s) = k\,(s+a)$ with $k = 5$ and $a = 2$. The loop is closed with **unity negative feedback**: $u = C(s)\,(r - y)$, where $r$ is the reference and $y$ the plant output. So the closed-loop transfer function from $r$ to $y$ is $T(s) = \dfrac{L(s)}{1 + L(s)}$ with $L(s) = C(s)P(s)$.

Define percent overshoot for a unit step in $r$ (zero initial conditions) as $PO = 100\,\dfrac{\max_{t \geq 0} y(t) - y_\infty}{y_\infty}$, where $y_\infty = \lim_{t\to\infty} y(t)$.

(a) Compute the percent overshoot of $T(s)$ to 4 significant figures. Note that $T(s)$ has a left-half-plane zero at $s = -a$.

(b) Consider the "no-zero" reference system $T_0(s) = \dfrac{\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}$. It has the same denominator as $T(s)$ and unit DC gain. Does the percent overshoot of $T(s)$ exceed that of $T_0(s)$? Answer yes or no, and give the percent overshoot of $T_0(s)$ to 4 significant figures.

**Correct Answer:**
**Closed loop.** With negative feedback, $L(s) = \dfrac{5(s+2)}{s(s+1)}$, so
$$T(s) = \frac{5(s+2)}{s^2 + s + 5s + 10} = \frac{5(s+2)}{s^2 + 6s + 10} = \frac{5(s+2)}{(s+3)^2 + 1}.$$
This gives $\omega_n^2 = 10$, $\zeta = 3/\sqrt{10} \approx 0.9487$, $\sigma = 3$ and $\omega_d = 1$. The closed loop is stable, and $T(0) = 1$, so $y_\infty = 1$.

The feedback sign matters here. With positive feedback the denominator would be $s^2 - 4s - 10$, which is unstable and has no overshoot.

**Step response of $T$.** We have $Y(s) = \dfrac{5(s+2)}{s\,[(s+3)^2+1]} = \dfrac{1}{s} + \dfrac{As + B}{(s+3)^2+1}$.

Matching coefficients in $5(s+2) = (s^2 + 6s + 10) + s(As + B)$ gives $A = -1$ and $B = -1$. Therefore
$$Y(s) = \frac{1}{s} - \frac{(s+3) - 2}{(s+3)^2 + 1}
\quad\Rightarrow\quad y(t) = 1 - e^{-3t}(\cos t - 2\sin t).$$

**Peak.** Differentiating:
$$\dot y = e^{-3t}\big[3(\cos t - 2\sin t) + (\sin t + 2\cos t)\big] = 5e^{-3t}(\cos t - \sin t).$$
The first zero for $t > 0$ is at $t_p = \pi/4$. This is a maximum, since $\dot y$ changes sign from $+$ to $-$. Later maxima at $\pi/4 + 2\pi n$ are scaled down by $e^{-6\pi n}$, so the global maximum is at $t_p = \pi/4$:
$$y(\pi/4) = 1 - e^{-3\pi/4}\left(\tfrac{\sqrt2}{2} - \sqrt2\right) = 1 + \tfrac{\sqrt2}{2}e^{-3\pi/4}.$$
$$PO = 50\sqrt2\, e^{-3\pi/4}\ \% \approx 6.70196\ \% \approx 6.702\ \%.$$

**No-zero system.** $T_0(s) = \dfrac{10}{s^2 + 6s + 10}$ has the standard overshoot
$$PO_0 = 100\,e^{-\zeta\pi/\sqrt{1-\zeta^2}} = 100\,e^{-\sigma\pi/\omega_d} = 100\,e^{-3\pi} \approx 0.008070\ \%.$$

The left-half-plane zero at $-2$ lies close to the poles ($\sigma = 3$). It adds a term $\tfrac{1}{a}\dot y_0$ to the step response, which greatly increases the overshoot.

**Final result:** (a) $PO = 50\sqrt2\,e^{-3\pi/4}\,\% \approx \mathbf{6.702\%}$. (b) **Yes**, it exceeds the no-zero value $PO_0 = 100e^{-3\pi}\% \approx \mathbf{0.008070\%}$.

**Topic:**
Zero effect on second-order overshoot

### Q3-049

**Question:**
A unity negative-feedback loop has loop transfer function $L(s) = K\,G(s)$, where

$$G(s) = \frac{s^2 + 10s + 34}{(s+1)(s+9)(s^2 + 10s + 30)},$$

and the gain $K$ is a real parameter with $K > 0$. The closed-loop poles are the roots of $1 + K\,G(s) = 0$. As $K$ increases from $0$ to $+\infty$, these roots trace the root locus.

Use these definitions:
- A **breakaway point** is a point $s_0$ on the real axis where two closed-loop poles that were travelling along the real axis meet. For a slightly larger $K$, they leave the real axis as a complex-conjugate pair.
- A **break-in point** is a point $s_0$ on the real axis where a complex-conjugate pair of closed-loop poles arrives on the real axis. For a slightly larger $K$, it splits into two real poles.

Find **all** breakaway points and **all** break-in points of this root locus on the real axis, for $K > 0$ only. For each point, give:
1. its location $s_0$,
2. its type (breakaway or break-in), and
3. the gain $K > 0$ at which the closed-loop poles meet there.

Give all locations and gains as exact numbers (integers or fractions). Include every point.

**Correct Answer:**
**Setting up the condition.** On the locus, $K = -D(s)/N(s)$, where $N(s) = s^2+10s+34$ and $D(s) = (s+1)(s+9)(s^2+10s+30)$. Real-axis meeting points are real solutions of $dK/ds = 0$ that also give $K > 0$.

**Exploiting the symmetry.** All poles and zeros are symmetric about $s=-5$. Let $x = s+5$ and $u = x^2$. Then:
- $N = x^2 + 9 = u + 9$
- $(s+1)(s+9) = x^2 - 16 = u - 16$
- $s^2 + 10s + 30 = x^2 + 5 = u + 5$

So
$$K = -\frac{(u-16)(u+5)}{u+9}, \qquad \frac{dK}{ds} = \frac{dK}{du}\cdot 2x .$$

The condition $dK/ds = 0$ therefore splits into two cases.

- **Case $x = 0$**, i.e. $s = -5$.
- **Case $dK/du = 0$.** This requires $(2u - 11)(u+9) - (u-16)(u+5) = 0$. Expanding gives $u^2 + 18u - 19 = 0$, which factors as $(u-1)(u+19) = 0$.
  - $u = 1$ gives $x = \pm 1$, i.e. $s = -4$ and $s = -6$.
  - $u = -19$ gives $s = -5 \pm j\sqrt{19}$. These are not on the real axis, so they are discarded.

**Real-axis locus.** The only real poles are $-1$ and $-9$, and there are no real zeros. So the real-axis locus is the segment $[-9, -1]$. All three candidates lie in this segment.

**Gains at the candidates.**
- At $s=-5$ ($u=0$): $K = 16\cdot 5/9 = 80/9 > 0$.
- At $s=-4$ and $s=-6$ ($u=1$): $K = 15\cdot 6/10 = 9 > 0$.

**Classifying the points.** The closed-loop equation in $u$ is
$$(u-16)(u+5) + K(u+9) = 0 \quad\Longleftrightarrow\quad u^2 + (K-11)u + (9K - 80) = 0 .$$
Its discriminant is $(K-9)(K-49)$.

- **$0 < K < 80/9$.** The product of the $u$-roots is negative. One root $u>0$ gives two real poles moving inward from $-1$ and $-9$. The other root $u<0$ gives a complex pair on the line $\mathrm{Re}\,s=-5$, coming from $-5 \pm j\sqrt5$.
- **$K = 80/9$.** One root is $u = 0$, so the complex pair arrives on the real axis at $s=-5$. This is a **break-in** point.
- **$80/9 < K < 9$.** Both $u$-roots are positive, giving four real poles.
- **$K = 9$.** There is a double root $u = 1$. Pairs of real poles meet at $s=-4$ and at $s=-6$ and leave the axis. These are **breakaway** points.
- **$K = 49$.** The double root $u=-19$ is the off-axis meeting point $-5 \pm j\sqrt{19}$, not a real-axis point.

**Final result.**
- Break-in point: $s_0 = -5$ at $K = 80/9$.
- Breakaway points: $s_0 = -4$ and $s_0 = -6$, both at $K = 9$.

There are no other real-axis breakaway or break-in points.

**Topic:**
Root-locus breakaway and break-in points

### Q3-050

**Question:**
A plant has the transfer function

$$P(s) = \frac{(2-s)(s+3)(s^2-2s+10)}{(s-1)(s+1)(s+4)(s+5)(s+6)(s^2+2s+5)}.$$

It is controlled by a proportional controller $C(s)=K$ with $K>0$ in a standard negative-feedback loop. The closed-loop poles are therefore the roots of $1 + K P(s) = 0$, which is equivalent to

$$(s-1)(s+1)(s+4)(s+5)(s+6)(s^2+2s+5) + K\,(2-s)(s+3)(s^2-2s+10) = 0.$$

The loop transfer function $KP(s)$ is non-minimum-phase and has relative degree 3.

Define $N_{\infty}$ as the number of closed-loop poles in the open right half-plane, $\mathrm{Re}\,s>0$, counted with multiplicity, for all sufficiently large $K$. This number is constant for large $K$.

Find $N_{\infty}$. Give it as an integer. Justify it by accounting separately for:
- the closed-loop poles that tend to finite open-loop zeros, and
- the closed-loop poles that tend to infinity.

In the second part, state the asymptote angles and the asymptote centroid you use.

**Correct Answer:**
**Setup.** The closed-loop characteristic polynomial is $D(s) + K N(s)$, where:
- $D(s)=(s-1)(s+1)(s+4)(s+5)(s+6)(s^2+2s+5)$, which has degree $n=7$.
- $N(s)=(2-s)(s+3)(s^2-2s+10)$, which has degree $m=4$.

The relative degree is $n-m=3$.

**Sign bookkeeping.** The leading coefficient of $N(s)$ is $-1$, because of the factor $(2-s)$. Write $N(s) = -\tilde N(s)$, where $\tilde N(s)=(s-2)(s+3)(s^2-2s+10)$ is monic. The characteristic equation then becomes

$$D(s) - K\tilde N(s)=0, \qquad \text{that is,} \qquad \frac{K\tilde N(s)}{D(s)} = +1.$$

For $K>0$ this is the complementary (0°) root locus, not the usual 180° locus.

**Branches tending to finite zeros.** As $K\to\infty$, $m=4$ closed-loop poles tend to the open-loop zeros $2$, $-3$ and $1\pm 3j$.
- The zeros $2$ and $1\pm3j$ lie strictly in the RHP, so they contribute 3 RHP poles.
- The zero $-3$ is in the LHP, so it contributes 0.

**Branches tending to infinity.** The other $n-m=3$ poles leave along asymptotes.
- For the 0° locus, the asymptote angles are $\ell\cdot 360^\circ/3 = 0^\circ, 120^\circ, 240^\circ$.
- The sum of the poles is $1-1-4-5-6+(-1-1) = -17$.
- The sum of the zeros is $2-3+(1+1) = 1$.
- The centroid is therefore $\sigma_a=(-17-1)/3=-6$.

Along the $0^\circ$ asymptote, $s\approx -6 + (K)^{1/3}$, so the real part tends to $+\infty$. This branch lies in the RHP for large $K$ and contributes 1.

Along the $120^\circ$ and $240^\circ$ asymptotes, the real part tends to $-\infty$, so they contribute 0. This holds whatever the centroid is.

Note that the usual 180° rule would give asymptotes at $\pm60^\circ$ and $180^\circ$. That would wrongly give $3+2=5$.

**Total.** $N_\infty = 3 + 0 + 1 + 0 = 4$.

**Final answer:** $N_{\infty} = 4$.

**Topic:**
RHP pole count as gain tends to infinity

### Q3-051

**Question:**
Consider the unity negative-feedback loop with loop transfer function

$$L(s) = \frac{K e^{-sT}}{(s+1)(s+2)}, \qquad K = 2,\quad T = 0.5\ \text{s}.$$

Define the phase-crossover frequency $\omega_{pc} > 0$ as the frequency where $\arg L(j\omega) = -\pi$ rad, with the phase taken as the continuous function $\arg L(j\omega) = -\omega T - \arctan\omega - \arctan(\omega/2)$. (This phase is strictly decreasing in $\omega$, so exactly one such frequency exists.) Define the gain margin as $GM_{dB} = -20\log_{10}|L(j\omega_{pc})|$.

Find $GM_{dB}$ in decibels, to 4 significant figures.

**Correct Answer:**
**Phase crossover.** $\omega_{pc}$ solves

$$g(\omega) = 0.5\,\omega + \arctan\omega + \arctan(\omega/2) = \pi .$$

$g$ is strictly increasing because $g'(\omega) = 0.5 + \frac{1}{1+\omega^2} + \frac{0.5}{1+\omega^2/4} > 0$, so there is exactly one root.

- $g(2.2) \approx 3.07715$ and $g(2.3) \approx 3.16617$, so the root lies between them.
- $g(2.27) = 1.135 + 1.155847 + 0.848546 = 3.139393$.
- $g'(2.27) \approx 0.88104$.
- One Newton step gives $\omega_{pc} \approx 2.27250$ rad/s.

**Magnitude at phase crossover.**

$$|L(j\omega_{pc})| = \frac{2}{\sqrt{(1+\omega_{pc}^2)(4+\omega_{pc}^2)}}.$$

With $\omega_{pc}^2 \approx 5.16426$:

- $(1+\omega_{pc}^2)(4+\omega_{pc}^2) = 6.16426 \times 9.16426 \approx 56.4908$
- $\sqrt{56.4908} \approx 7.51604$
- $|L(j\omega_{pc})| \approx 2/7.51604 \approx 0.266098$

**Gain margin.**

$$GM_{dB} = 20\log_{10}(7.51604/2) = 20\log_{10}(3.75802) \approx 11.4992\ \text{dB}.$$

**Final answer: $GM_{dB} \approx 11.50$ dB.** Here $\omega_{pc} \approx 2.2725$ rad/s.

**Topic:**
Gain margin with time delay

### Q3-052

**Question:**
A unity negative-feedback loop has the plant

$$P(s) = \frac{30}{(s+1)(s+3)(s+5)}$$

and a proportional controller $C(s) = K$ with $K > 0$. The loop transfer function is $L(s) = K\,P(s)$.

Use these definitions:

- The gain crossover frequency $\omega_{gc} > 0$ is the frequency where $|L(j\omega_{gc})| = 1$.
- The phase margin is $\varphi_m = 180^\circ + \arg L(j\omega_{gc})$. The phase of $L(j\omega)$ is taken as the continuous function that starts at $0^\circ$ at $\omega = 0$.
- The phase crossover frequency $\omega_{pc} > 0$ is the frequency where $\arg L(j\omega_{pc}) = -180^\circ$.
- The gain margin is the ratio $g_m = 1/|L(j\omega_{pc})|$. It is a plain number, not in dB.

Answer three stages in order:

(a) Find the frequency $\omega_{gc}$ (in rad/s) at which the phase margin is exactly $45^\circ$, i.e. where $\arg L(j\omega) = -135^\circ$.

(b) Find the gain $K > 0$ that places the gain crossover at that frequency, so that $\varphi_m = 45^\circ$ exactly.

(c) With that $K$, find the gain margin $g_m$.

Give each of $\omega_{gc}$, $K$ and $g_m$ as a decimal to 4 significant figures.

(For $K > 0$ the phase of $L(j\omega)$ decreases monotonically from $0^\circ$ to $-270^\circ$. Each of the three quantities is therefore unique.)

**Correct Answer:**
**Setup.** Write the denominator as $D(s) = (s+1)(s+3)(s+5) = s^3 + 9s^2 + 23s + 15$. On the imaginary axis:

$$D(j\omega) = (15 - 9\omega^2) + j(23\omega - \omega^3).$$

Since $K$ and $30$ are positive, $\arg L(j\omega) = -\arg D(j\omega)$.

**(a) Gain crossover frequency.** We need $\arg L = -135^\circ$, so $\arg D = 135^\circ$. This requires $\operatorname{Re}D < 0$, $\operatorname{Im}D > 0$ and $\operatorname{Im}D = -\operatorname{Re}D$:

$$23\omega - \omega^3 = 9\omega^2 - 15 \;\Longleftrightarrow\; \omega^3 + 9\omega^2 - 23\omega - 15 = 0.$$

This cubic has exactly one positive root. Newton's method from $\omega = 2.5$ gives $\omega_{gc} = 2.515243\ldots$ rad/s.

At this root, $9\omega^2 - 15 \approx 41.94 > 0$ and $\omega < \sqrt{23}$, so the sign conditions hold. Hence $\omega_{gc} \approx 2.515$ rad/s.

**(b) Gain.** At $\omega_{gc}$ we have $|\operatorname{Re}D| = |\operatorname{Im}D|$, so

$$|D(j\omega_{gc})| = \sqrt{2}\,(9\omega_{gc}^2 - 15) = \sqrt{2}\,(41.93804) = 59.30934.$$

Setting $|L(j\omega_{gc})| = 30K/|D(j\omega_{gc})| = 1$ gives

$$K = \frac{59.30934}{30} = 1.976978 \approx 1.977.$$

**(c) Gain margin.** $\arg L = -180^\circ$ requires $\operatorname{Im}D = 0$ with $\operatorname{Re}D < 0$. That gives $\omega_{pc}^2 = 23$, so $\omega_{pc} = \sqrt{23} \approx 4.796$ rad/s.

At that frequency $D(j\omega_{pc}) = 15 - 9\cdot 23 = -192$. Then

$$g_m = \frac{1}{|L(j\omega_{pc})|} = \frac{192}{30K} = \frac{192}{59.30934} = 3.237261 \approx 3.237.$$

Cross-check with the Routh test: the characteristic polynomial $s^3 + 9s^2 + 23s + 15 + 30K$ is marginally stable when $9\cdot 23 = 15 + 30K$, i.e. $K_c = 6.4$. Then $g_m = K_c/K = 6.4/1.976978 = 3.2373$, which agrees.

**Final result:** $\omega_{gc} \approx 2.515$ rad/s, $K \approx 1.977$, $g_m \approx 3.237$.

**Topic:**
Proportional gain for 45° phase margin

### Q3-053

**Question:**
A unity negative-feedback loop has loop transfer function

$$L(s) = \frac{12}{s(s+1)(s+4)},$$

so the closed-loop transfer function from reference $r$ to output $y$ is $T(s) = \dfrac{L(s)}{1+L(s)}$.

Define the resonant peak $M_r = \max_{\omega \geq 0} |T(j\omega)|$ and the resonant frequency $\omega_r$ (in rad/s) as the frequency $\omega \geq 0$ at which this maximum is attained. For this system the maximum is attained at exactly one frequency.

(a) Confirm that the closed loop is stable.
(b) Find $\omega_r$ and $M_r$ (as an absolute gain, not in dB). Give each as a decimal to 4 significant figures.

**Correct Answer:**
**Closed loop.** $T(s) = \dfrac{12}{s^3 + 5s^2 + 4s + 12}$.

(a) Routh–Hurwitz for a cubic $s^3 + a_2 s^2 + a_1 s + a_0$ requires all coefficients positive and $a_2 a_1 > a_0$. Here $5 \cdot 4 = 20 > 12$, so the closed loop is stable.

(b) **Magnitude.** Put $s = j\omega$ and $x = \omega^2$:

$$D(j\omega) = (12 - 5\omega^2) + j(4\omega - \omega^3).$$

So

$$|D|^2 = f(x) = (12 - 5x)^2 + x(4 - x)^2,$$

and $|T(j\omega)| = 12/\sqrt{f(x)}$. Maximizing $|T|$ is the same as minimizing $f(x)$ for $x \geq 0$.

**Stationary point.**

$$f'(x) = -10(12 - 5x) + (4 - x)^2 - 2x(4 - x) = 3x^2 + 34x - 104.$$

Setting $f'(x) = 0$:

$$x = \frac{-34 + \sqrt{34^2 + 12 \cdot 104}}{6} = \frac{-34 + \sqrt{2404}}{6}.$$

The other root is negative. $f'(0) = -104 < 0$ and $f' > 0$ beyond this root, so it is the unique global minimizer on $x \geq 0$.

**Resonant frequency.**
- $\sqrt{2404} \approx 49.030603$
- $x \approx 15.030603/6 = 2.505100$
- $\omega_r = \sqrt{x} \approx 1.58275$ rad/s

**Resonant peak.**
- $12 - 5x \approx -0.525502$, which squares to $0.276152$
- $4 - x \approx 1.494900$, which squares to $2.234725$
- $x(4 - x)^2 \approx 5.598210$
- $f \approx 5.874362$ and $\sqrt{f} \approx 2.423708$
- $M_r = 12/2.423708 \approx 4.95109$

For comparison, $|T(0)| = 1$, so this is a genuine resonance.

**Final result:** $\omega_r \approx 1.583$ rad/s and $M_r \approx 4.951$.

**Topic:**
Resonant peak of third-order closed loop

### Q3-054

**Question:**
Consider the single-input, single-output linear system $\dot x = Ax + Bu$, $y = Cx$ with state $x \in \mathbb{R}^4$, written in block upper-triangular form

$A = \begin{bmatrix} A_{11} & A_{12} \\ 0 & A_{22} \end{bmatrix}$, with $A_{11} = \begin{bmatrix} -1 & 1 \\ 0 & -2 \end{bmatrix}$, $A_{12} = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}$, $A_{22} = \begin{bmatrix} -3 & 0 \\ 1 & 2 \end{bmatrix}$,

so that

$A = \begin{bmatrix} -1 & 1 & 1 & 0 \\ 0 & -2 & 0 & 1 \\ 0 & 0 & -3 & 0 \\ 0 & 0 & 1 & 2 \end{bmatrix}$, $B = \begin{bmatrix} 1 \\ 0 \\ 0 \\ 3 \end{bmatrix}$, $C = \begin{bmatrix} 3 & -1 & 2 & 0 \end{bmatrix}$.

Definitions: an eigenvalue $\lambda$ of $A$ is called *controllable* if $\operatorname{rank}\,[\lambda I - A \;\; B] = 4$, and *uncontrollable* otherwise. It is called *observable* if $\operatorname{rank}\begin{bmatrix} \lambda I - A \\ C \end{bmatrix} = 4$, and *unobservable* otherwise.

Give (a) the set of **all** controllable eigenvalues of $A$, and (b) the set of **all** observable eigenvalues of $A$. Each set may contain any number of eigenvalues, from zero to four. Give your answers as sets of exact integers.

**Correct Answer:**
**Eigenvalues.** $A$ is block triangular, so its eigenvalues are those of $A_{11}$ and $A_{22}$. Both blocks are triangular, which gives $\lambda \in \{-1, -2, -3, 2\}$. These are distinct.

**Controllability (left eigenvectors).** An eigenvalue $\lambda$ is uncontrollable exactly when some left eigenvector $w$ (with $wA = \lambda w$) satisfies $wB = 0$. Write $w = (a, b, c, d)$. The condition $wA = \lambda w$ gives:

- $\lambda a = -a$
- $\lambda b = a - 2b$
- $\lambda c = a - 3c + d$
- $\lambda d = b + 2d$

Solving for each eigenvalue:

- $\lambda=-1$: $w = (3, 3, 1, -1)$, so $wB = 3 + 0 + 0 - 3 = 0$. **Uncontrollable.**
- $\lambda=-2$: $w = (0, 4, -1, -1)$, so $wB = -3 \neq 0$. Controllable.
- $\lambda=-3$: $w = (0, 0, 1, 0)$, so $wB = 0$. **Uncontrollable.** This one is visible directly: $\dot x_3 = -3x_3$ is not driven by $u$.
- $\lambda=2$: $w = (0, 0, 1, 5)$, so $wB = 15 \neq 0$. Controllable.

The trap is $\lambda = -1$. Inspection finds $-3$, but $-1$ is also uncontrollable, because its left eigenvector is orthogonal to $B$ through the coupling.

**Observability (right eigenvectors).** An eigenvalue $\lambda$ is unobservable exactly when some right eigenvector $v$ (with $Av = \lambda v$) satisfies $Cv = 0$. Write $v = (p, q, r, s)$. The condition $Av = \lambda v$ gives:

- $\lambda p = -p + q + r$
- $\lambda q = -2q + s$
- $\lambda r = -3r$
- $\lambda s = r + 2s$

Solving for each eigenvalue:

- $\lambda=-1$: $v = (1, 0, 0, 0)$, so $Cv = 3 \neq 0$. Observable.
- $\lambda=-2$: $v = (-1, 1, 0, 0)$, so $Cv = -4 \neq 0$. Observable.
- $\lambda=-3$: $v = (-3, 1, 5, -1)$, so $Cv = -9 - 1 + 10 = 0$. **Unobservable.**
- $\lambda=2$: $v = (1, 3, 0, 12)$, so $Cv = 3 - 3 = 0$. **Unobservable.**

**Consistency check.** The only eigenvalue that is both controllable and observable is $-2$. The transfer function should therefore be first order with a pole at $-2$. Computing directly with $x(0)=0$:

- $x_3 \equiv 0$.
- $X_4 = 3U/(s-2)$ and $X_2 = X_4/(s+2)$.
- $X_1 = (X_2 + U)/(s+1)$.
- $Y = 3X_1 - X_2 = 3U/(s+2)$.

This confirms the result.

**Final result:**
(a) Controllable eigenvalues: $\{-2,\ 2\}$ (uncontrollable: $\{-1, -3\}$).
(b) Observable eigenvalues: $\{-1,\ -2\}$ (unobservable: $\{-3, 2\}$).

**Topic:**
PBH controllability and observability of eigenvalues

### Q3-055

**Question:**
A plant has the transfer function

$$P(s) = \frac{4}{s+3}.$$

It is controlled in a unity negative-feedback loop. The error is $e = r - y$, and the control signal is $U(s) = C(s)E(s)$. The controller is a PID controller whose derivative term has a first-order filter:

$$C(s) = k_p + \frac{k_i}{s} + \frac{k_d\, s}{1 + T_f s}, \qquad T_f = \frac{1}{20}.$$

Here $T_f$ is fixed. The three gains $k_p$, $k_i$, $k_d$ are free real parameters.

The closed-loop characteristic polynomial is defined as the numerator of $1 + P(s)C(s)$ after it is written as a single fraction with denominator $s(s+3)(1+T_f s)$, with no cancellation. This polynomial has degree 3.

Find all triples $(k_p, k_i, k_d)$ for which the closed-loop poles (the roots of this polynomial) are exactly at $s = -2$ (double) and $s = -30$. That is, the monic characteristic polynomial must equal $(s+2)^2(s+30)$.

Give each gain as an exact rational number, and state how many such triples exist.

**Correct Answer:**
**Characteristic polynomial.** Write $1 + PC = 0$ over the common denominator $s(s+3)(1+T_f s)$. The numerator is

$$s(s+3)(1+T_f s) + 4\left[k_p s(1+T_f s) + k_i(1+T_f s) + k_d s^2\right].$$

Expanding and collecting powers of $s$ gives

$$T_f s^3 + \left(1 + 3T_f + 4k_pT_f + 4k_d\right)s^2 + \left(3 + 4k_p + 4k_iT_f\right)s + 4k_i.$$

Dividing by $T_f = 1/20$ makes it monic:

$$s^3 + 20\left(1 + \tfrac{3}{20} + \tfrac{k_p}{5} + 4k_d\right)s^2 + 20\left(3 + 4k_p + \tfrac{k_i}{5}\right)s + 80k_i.$$

**Target polynomial.**

$$(s+2)^2(s+30) = (s^2 + 4s + 4)(s + 30) = s^3 + 34s^2 + 124s + 120.$$

**Match the coefficients.** The system is triangular, so it is solved from the constant term upward.

- Constant term: $80k_i = 120$, so $k_i = \tfrac{3}{2}$.
- Coefficient of $s$: $20\left(3 + 4k_p + \tfrac{3}{10}\right) = 124$. This gives $3.3 + 4k_p = 6.2$, so $k_p = \tfrac{2.9}{4} = \tfrac{29}{40}$.
- Coefficient of $s^2$: $20\left(1.15 + \tfrac{29}{200} + 4k_d\right) = 34$. This gives $1.295 + 4k_d = 1.7$, so $k_d = \tfrac{0.405}{4} = \tfrac{81}{800}$.

The equations are linear in $(k_p, k_i, k_d)$ and the system is triangular with nonzero pivots. Therefore the solution is unique.

**Final result.** Exactly one triple exists:

$$(k_p, k_i, k_d) = \left(\tfrac{29}{40},\ \tfrac{3}{2},\ \tfrac{81}{800}\right) = (0.725,\ 1.5,\ 0.10125).$$

**Topic:**
Filtered PID pole placement, first-order plant

### Q3-056

**Question:**
A first-order plant has the scalar state equation

$$\dot{x}(t) = x(t) + 2\,\big(u(t) + d(t)\big), \qquad y(t) = x(t),$$

where $u$ is the control input and $d$ is a load disturbance that enters at the plant input. The reference is $r(t) = 0$ for all $t$. The tracking error is $e(t) = r(t) - y(t)$.

Integral action is added through the integrator state $z$, defined by $\dot{z}(t) = y(t) - r(t)$. The controller is the state feedback

$$u(t) = -k_1\,x(t) - k_2\,z(t),$$

with real constant gains $k_1, k_2$.

(a) Find the gains $k_1$ and $k_2$ that place both closed-loop eigenvalues of the augmented system (state $(x, z)$) at $-3 \pm 2j$.

(b) Use the gains from (a). Find the closed-loop transfer function $G_{ed}(s) = E(s)/D(s)$ from the load disturbance $d$ to the error $e$.

(c) The system starts at rest with $x(0) = 0$ and $z(0) = 0$. A unit step load disturbance $d(t) = 1$ for $t \geq 0$ is applied. Find the peak error magnitude $\max_{t \geq 0} |e(t)|$. Give an exact expression, and also give its value as a decimal to 4 significant figures.

**Correct Answer:**
**(a)** With $r = 0$ and $d = 0$, the augmented system is

$$\dot{x} = x + 2u, \qquad \dot{z} = x, \qquad u = -k_1 x - k_2 z.$$

This gives

$$\begin{bmatrix}\dot{x}\\ \dot{z}\end{bmatrix} = \begin{bmatrix} 1 - 2k_1 & -2k_2 \\ 1 & 0\end{bmatrix}\begin{bmatrix}x\\ z\end{bmatrix}.$$

The characteristic polynomial is $s^2 + (2k_1 - 1)s + 2k_2$.

The desired polynomial is $(s+3)^2 + 4 = s^2 + 6s + 13$.

Matching coefficients:
- $2k_1 - 1 = 6$, so $k_1 = 7/2 = 3.5$.
- $2k_2 = 13$, so $k_2 = 13/2 = 6.5$.

**(b)** In the Laplace domain with zero initial conditions:
- $sX = X + 2U + 2D$
- $sZ = X$, so $Z = X/s$
- $U = -k_1 X - k_2 X/s$

Substituting and multiplying through by $s$:

$$X\,(s^2 + (2k_1 - 1)s + 2k_2) = 2sD,$$

so

$$\frac{X}{D} = \frac{2s}{s^2 + 6s + 13}.$$

Since $e = -y = -x$,

$$G_{ed}(s) = -\frac{2s}{s^2 + 6s + 13}.$$

**(c)** For $D(s) = 1/s$, the error transform is

$$E(s) = -\frac{2}{(s+3)^2 + 4},$$

so

$$e(t) = -e^{-3t}\sin(2t), \quad t \geq 0.$$

The integrator returns the error to zero in steady state. The magnitude $|e(t)| = e^{-3t}|\sin 2t|$ has stationary points where

$$\frac{d}{dt}\big(e^{-3t}\sin 2t\big) = e^{-3t}(2\cos 2t - 3\sin 2t) = 0,$$

that is, where $\tan 2t = 2/3$.

The first such point is $t^* = \tfrac{1}{2}\arctan(2/3) \approx 0.2940$. Here $\sin 2t^* = 2/\sqrt{13}$.

Later extrema occur every $\pi/2$ in $t$. Each one is smaller than the one before by the factor $e^{-3\pi/2} \approx 0.009$, so the first extremum is the global maximum.

The peak error magnitude is

$$\max_{t\geq 0}|e(t)| = \frac{2}{\sqrt{13}}\,e^{-\frac{3}{2}\arctan(2/3)}.$$

Numerically, $e^{-0.882004} \approx 0.413952$ and $2/\sqrt{13} \approx 0.554700$, which gives $0.229620$.

**Final results:**
- $k_1 = 3.5$, $k_2 = 6.5$
- $G_{ed}(s) = -2s/(s^2 + 6s + 13)$
- $\max_{t \geq 0}|e(t)| = \dfrac{2}{\sqrt{13}}e^{-\frac{3}{2}\arctan(2/3)} \approx \mathbf{0.2296}$, reached at $t \approx 0.2940$, where $e \approx -0.2296$.

**Topic:**
Integral state feedback, load disturbance peak

### Q3-057

**Question:**
A continuous-time plant has transfer function $G(s) = \dfrac{4}{s(s+1)}$. It is controlled by a computer with sampling period $T = 0.5$ s. A zero-order hold (ZOH) applies the control and an ideal sampler measures the output. The discrete-time proportional controller is $u[k] = K\,(r[k] - y[k])$ with $K > 0$. Negative unity feedback is used, and there are no other delays.

Work through the three stages in order.

(a) Find the ZOH-equivalent pulse transfer function $G_d(z) = (1 - z^{-1})\,\mathcal{Z}\{G(s)/s\}$. Write it as $G_d(z) = \dfrac{\beta_1 z + \beta_0}{(z-1)(z-e^{-T})}$ and give $\beta_1$ and $\beta_0$ numerically.

(b) Using your result from (a), write the closed-loop characteristic polynomial $z^2 + c_1(K)\,z + c_0(K)$.

(c) Define the equivalent continuous damping as follows. Take a closed-loop pole pair $z = \rho e^{\pm j\theta}$ with $0 < \theta < \pi$ and $0 < \rho < 1$. Map it with the principal logarithm, $s = \tfrac{1}{T}\ln z$. The damping is then $\zeta = -\operatorname{Re}(s)/|s|$. Find all gains $K > 0$ for which the closed loop has a complex-conjugate pole pair with equivalent continuous damping $\zeta = 0.5$. Give each such $K$ as a decimal to 4 significant figures.

**Correct Answer:**
**(a) ZOH discretization.**

The partial-fraction expansion is $G(s)/s = 4\left[\frac{1}{s^2} - \frac{1}{s} + \frac{1}{s+1}\right]$.

Take the z-transform of each term and multiply by $(1 - z^{-1})$. With $a = e^{-T}$ this gives
$$G_d(z) = 4\,\frac{(T - 1 + a)\,z + (1 - a - Ta)}{(z-1)(z-a)}.$$

With $T = 0.5$ we have $a = e^{-0.5} = 0.6065307$. Then:
- $\beta_1 = 4(0.1065307) = 0.4261226$
- $\beta_0 = 4(0.0902040) = 0.3608160$

**(b) Characteristic polynomial.**

The closed-loop characteristic equation is $(z-1)(z-a) + K(\beta_1 z + \beta_0) = 0$, which gives
$$z^2 + (0.4261226K - 1.6065307)\,z + (0.6065307 + 0.3608160K) = 0.$$

So $c_1 = 0.4261226K - 1.6065307$ and $c_0 = 0.6065307 + 0.3608160K$.

**(c) Damping condition.**

For a complex pair the poles satisfy:
- $\rho^2 = c_0$
- $\cos\theta = -c_1/(2\rho)$

The mapped pole is $s = (\ln\rho \pm j\theta)/T$, so $\zeta = -\ln\rho / \sqrt{\ln^2\rho + \theta^2}$.

Setting $\zeta = 0.5$ gives $\ln^2\rho = \tfrac13(\ln^2\rho + \theta^2)$, so $-\ln\rho = \theta/\sqrt3$. Therefore we must solve
$$F(K) = \tfrac12\ln c_0(K) + \frac{1}{\sqrt3}\arccos\!\left(\frac{-c_1(K)}{2\sqrt{c_0(K)}}\right) = 0.$$

Evaluate $F$ at a few gains:
- $K = 0.125$ (product $4K = 0.5$): $F \approx -0.0546$
- $K = 0.25$: $F \approx +0.0817$
- $K = 0.1685$: $F \approx -1.4\times10^{-4}$
- $K = 0.17$: $F \approx +1.6\times10^{-4}$

Refining gives $4K \approx 0.674501$, so $K \approx 0.168625$.

At this gain the poles are $z \approx 0.7673 \pm 0.2803j$. Here $\rho = 0.81693$ and $\theta = 0.35023$ rad, and indeed $-\ln\rho = 0.20220 = \theta/\sqrt3$.

**Uniqueness.** The root locus has open-loop poles at $1$ and $0.6065$ and a zero at $-0.8467$.
- The complex part of the locus is a circle centred at the zero with radius $\approx 1.638$. It breaks away from the real axis at $z \approx 0.791$.
- The distance $|z|$ along this circle increases monotonically with $\theta$.
- The $\zeta = 0.5$ curve $\rho = e^{-\theta/\sqrt3}$ decreases monotonically with $\theta$.
- So the two curves cross exactly once, before the locus leaves the unit circle at $K = 0.39347/0.36082 \approx 1.0905$.

**Final answer:** exactly one gain, $K \approx 0.1686$.

**Topic:**
Discrete P gain for equivalent damping

### Q3-058

**Question:**
A continuous-time plant has transfer function

$$G(s) = \frac{4(s+2)}{(s+1)(s+4)}.$$

It is discretized with sampling period $T = 0.5$ s using the matched pole-zero method, defined here as follows:

1. Every finite pole $s = p$ of $G(s)$ is mapped to a discrete pole $z = e^{pT}$.
2. Every finite zero $s = q$ of $G(s)$ is mapped to a discrete zero $z = e^{qT}$.
3. $G(s)$ has exactly one zero at $s = \infty$, because its relative degree is 1. This zero is mapped to a discrete zero at $z = -1$.
4. A constant gain $K_d$ is chosen so that the DC gains match: $G_d(1) = G(0)$.

Write the result in the form

$$G_d(z) = K_d \,\frac{(z - z_1)(z - z_2)}{(z - \pi_1)(z - \pi_2)},$$

where every factor is monic in $z$. Thus $K_d = \lim_{z\to\infty} G_d(z)$, which is the first sample $h[0]$ of the discrete impulse response. Note that $K_d$ is **not** the DC gain of $G_d$ and is **not** the leading coefficient of $G(s)$.

(a) Give $G_d(z)$ exactly, with all poles, zeros and $K_d$ written in terms of exponentials.

(b) Give the numerical value of $K_d$ to 4 significant figures.

**Correct Answer:**
**Map the poles.** The poles of $G$ are $s=-1$ and $s=-4$.
- $\pi_1 = e^{-1\cdot 0.5} = e^{-0.5}$
- $\pi_2 = e^{-4\cdot 0.5} = e^{-2}$

**Map the zeros.** The finite zero $s=-2$ gives $z_1 = e^{-2\cdot0.5} = e^{-1}$. The zero at infinity gives $z_2 = -1$.

**Match the DC gains.** The continuous DC gain is

$$G(0) = \frac{4\cdot 2}{1\cdot 4} = 2.$$

Evaluating the discrete form at $z=1$ and setting it equal to 2:

$$G_d(1) = K_d\,\frac{(1-e^{-1})\cdot 2}{(1-e^{-0.5})(1-e^{-2})} = 2.$$

Solving for $K_d$:

$$K_d = \frac{(1-e^{-0.5})(1-e^{-2})}{1-e^{-1}}.$$

**Evaluate numerically.**
- $1-e^{-0.5} = 0.393469$
- $1-e^{-2} = 0.864665$
- $1-e^{-1} = 0.632121$

So $K_d = 0.340219/0.632121 = 0.538219\ldots$

The common mistakes would give $K_d = 2$ (the DC gain) or $K_d = 4$ (the continuous leading coefficient). Neither is correct.

**Final result.**

(a) $$G_d(z) = \frac{(1-e^{-0.5})(1-e^{-2})}{1-e^{-1}}\cdot\frac{(z+1)(z-e^{-1})}{(z-e^{-0.5})(z-e^{-2})}$$

(b) $K_d \approx 0.5382$

**Topic:**
Matched pole-zero discretization gain

### Q3-059

**Question:**
Consider a unity negative-feedback loop with nominal plant and static controller

$$P(s)=\frac{1}{(s+1)^2},\qquad C(s)=2 .$$

The true plant has additive uncertainty, $P_\Delta(s)=P(s)+\Delta(s)$, where $\Delta(s)$ is any proper, real-rational, asymptotically stable transfer function. The loop is $y=P_\Delta u$, $u=C(r-y)$. "Closed-loop stable" means internally asymptotically stable: every closed-loop pole lies in the open left half-plane, so poles on the imaginary axis count as unstable. $\|\Delta\|_\infty=\sup_{\omega\in\mathbb{R}}|\Delta(j\omega)|$.

For a number $\gamma>0$, say the loop is *$\gamma$-robust* if it is closed-loop stable for **every** admissible $\Delta$ with $\|\Delta\|_\infty<\gamma$. The inequality is strict.

Determine the set of **all** $\gamma>0$ for which the loop is $\gamma$-robust. Give it as an interval with exact endpoints, and state explicitly whether each endpoint is included. Justify both directions: why every $\gamma$ in your set works, and why every $\gamma$ outside it fails.

**Correct Answer:**
**Nominal stability.** The equation $1+PC=0$ gives $(s+1)^2+2=s^2+2s+3=0$. Both roots are in the open left half-plane, so the nominal loop is stable.

**Loop seen by $\Delta$.** Write $y=Pu+w$, where $w$ is the output of $\Delta$, and set $u=-Cy$ (with $r=0$). Then $u=-C(Pu+w)$, so

$$u=M w,\qquad M=-\frac{C}{1+PC}=-\frac{2(s+1)^2}{s^2+2s+3}.$$

$M$ is stable, so the uncertain loop is the feedback interconnection of the stable systems $M$ and $\Delta$.

**Peak of $|M|$.** Let $x=\omega^2$. Then

$$|M(j\omega)|^2=\frac{4(x+1)^2}{(3-x)^2+4x}=\frac{4(x+1)^2}{x^2-2x+9}.$$

Differentiate the ratio $(x+1)^2/(x^2-2x+9)$ with respect to $x$. The numerator of the derivative is proportional to

$$(x+1)\big[2(x^2-2x+9)-(x+1)(2x-2)\big]=(x+1)(20-4x).$$

This vanishes at $x=5$. Compare the candidates:

- At $x=5$: $|M|^2=4\cdot36/24=6$.
- At $x=0$: $|M|^2=4/9$.
- As $x\to\infty$: $|M|^2\to4$.

So $\|M\|_\infty=\sqrt6$, and the peak is attained at $\omega_0=\sqrt5$.

**Sufficiency (small gain).** Suppose $\|\Delta\|_\infty<\gamma\leq 1/\sqrt6$. Then $\|M\Delta\|_\infty\leq\|M\|_\infty\|\Delta\|_\infty<\sqrt6\cdot\frac{1}{\sqrt6}=1$. By the small-gain theorem the loop is stable. Because the condition on $\Delta$ is strict, this includes $\gamma=1/\sqrt6$: every $\Delta$ allowed there has norm strictly below $1/\sqrt6$.

**Necessity.** We need a stable $\Delta$ with $\|\Delta\|_\infty=1/\sqrt6$ that satisfies $1-M(j\omega_0)\Delta(j\omega_0)=0$. That is, $\Delta(j\omega_0)=1/M(j\omega_0)$, a complex number of modulus $1/\sqrt6$.

Take $\Delta(s)=\pm\frac{1}{\sqrt6}\frac{a-s}{a+s}$ with $a>0$. This all-pass has constant gain $1/\sqrt6$, and $a$ and the sign can be chosen to match any phase at $\omega_0$. With this $\Delta$ the closed loop has poles at $\pm j\sqrt5$, so it is unstable.

For any $\gamma>1/\sqrt6$, this $\Delta$ satisfies $\|\Delta\|_\infty<\gamma$. So the loop is not $\gamma$-robust for any such $\gamma$.

**Result:**
$$\{\gamma:\ \text{loop is }\gamma\text{-robust}\}=\left(0,\ \tfrac{1}{\sqrt6}\right]=\left(0,\ \tfrac{\sqrt6}{6}\right]\approx(0,\,0.4082].$$

The left endpoint $0$ is excluded because $\gamma>0$ is required. The right endpoint $1/\sqrt6$ is included.

**Topic:**
Small-gain bound, additive uncertainty, endpoint inclusion

### Q3-060

**Question:**
A plant has transfer function

$$G(s) = \frac{8s}{(s+1)^4}$$

with input $u$ and output $y$. It is connected to an ideal relay of output level $d = 2$ in a loop with reference $r = 0$.

**Sign convention (read carefully).** The sensor and relay introduce no sign inversion anywhere in the loop. The relay acts directly on the plant output:

$$u(t) = +d\,\operatorname{sgn}\big(y(t)\big),$$

where $\operatorname{sgn}(y) = +1$ for $y > 0$ and $-1$ for $y < 0$. There is no summing junction with a minus sign. In other words, this is positive feedback through the relay.

Use the describing-function method:

- The ideal relay is replaced by its describing function $N(a) = \dfrac{4d}{\pi a}$, where $a > 0$ is the amplitude of the sinusoid $y(t) \approx a\sin(\omega t)$ at the relay input.
- A predicted limit cycle $(\omega_0, a_0)$ with $\omega_0 > 0$ must satisfy harmonic balance *for the loop exactly as stated above*.
- A predicted limit cycle is called **stable** if two conditions hold when the relay is replaced by the constant gain $N(a)$:
  - for $a$ slightly larger than $a_0$, the resulting linear closed loop is asymptotically stable;
  - for $a$ slightly smaller than $a_0$, the resulting linear closed loop is unstable.

(a) Find all frequencies $\omega_0 > 0$ in rad/s and the corresponding amplitudes $a_0$ at which the describing-function method predicts an oscillation. Give each as an exact closed-form expression.

(b) For each predicted oscillation, state whether it is a stable limit cycle according to the definition above.

**Correct Answer:**
**Harmonic balance for this loop.** With $y = a\sin\omega t$, the first harmonic of $u$ is $N(a)\,y$ with no sign change. Around the loop, $y = G(j\omega)\,N(a)\,y$, so

$$1 - N(a)\,G(j\omega) = 0 \quad\Longleftrightarrow\quad G(j\omega) = \frac{1}{N(a)} = \frac{\pi a}{4d}.$$

The right-hand side is real and positive. We therefore need crossings of the **positive** real axis by $G(j\omega)$. This is not the usual negative-real-axis crossing used for negative feedback.

**Phase condition.** The phase of $G$ is

$$\arg G(j\omega) = 90^\circ - 4\arctan\omega.$$

For $\omega > 0$ this decreases monotonically from $90^\circ$ to $-270^\circ$. It equals $0^\circ$ (mod $360^\circ$) only when $\arctan\omega = 22.5^\circ$. Hence there is exactly one crossing:

$$\omega_0 = \tan 22.5^\circ = \sqrt2 - 1 \approx 0.4142 \text{ rad/s}.$$

(For comparison, negative feedback would instead select the $-180^\circ$ crossing at $\omega = \sqrt2 + 1$.)

**Magnitude condition.** At $\omega_0$:

- $1 + \omega_0^2 = 1/\cos^2 22.5^\circ = \dfrac{4}{2+\sqrt2}$
- $(1+\omega_0^2)^2 = \dfrac{16}{6+4\sqrt2}$

So

$$G(j\omega_0) = \frac{8(\sqrt2-1)(6+4\sqrt2)}{16} = \frac{8(2+2\sqrt2)}{16} = 1+\sqrt2.$$

Setting $1+\sqrt2 = \dfrac{\pi a_0}{4d} = \dfrac{\pi a_0}{8}$ gives

$$a_0 = \frac{8(1+\sqrt2)}{\pi} \approx 6.148.$$

**Stability.** Replace the relay by the gain $N > 0$ and let $g = NK = 8N$. The closed-loop characteristic polynomial is

$$(s+1)^4 - g\,s = s^4 + 4s^3 + 6s^2 + (4-g)s + 1.$$

The Routh array has first-column entries $1,\ 4,\ \tfrac{20+g}{4},\ 4 - g - \tfrac{64}{20+g},\ 1$. With $g > 0$, all of these are positive if and only if

$$(20+g)(4-g) > 64 \iff g^2 + 16g - 64 < 0 \iff g < 8(\sqrt2-1).$$

The critical gain $g = 8(\sqrt2-1)$ corresponds to $N = \sqrt2-1 = 1/(1+\sqrt2)$, which is exactly $N(a_0)$. This is consistent with the harmonic-balance result.

- If $a > a_0$, then $N < N(a_0)$, so $g < 8(\sqrt2-1)$ and the loop is asymptotically stable.
- If $a < a_0$, then $N > N(a_0)$ and the loop is unstable.

The predicted limit cycle is therefore stable.

**Final result.**

(a) There is exactly one predicted oscillation: $\omega_0 = \sqrt2 - 1$ rad/s with amplitude $a_0 = \dfrac{8(1+\sqrt2)}{\pi}$ (≈ 0.4142 rad/s and ≈ 6.148).

(b) It is a stable limit cycle.

**Topic:**
Relay describing function, positive-feedback limit cycle

### Q3-061

**Question:**
A unity negative-feedback loop has open-loop transfer function

$$L(s) = \frac{K\,(s+3)}{s\,(s+1)\,(s^2+4s+13)},$$

with gain $K \geq 0$. The closed-loop poles are the roots of $1 + L(s) = 0$. As $K$ increases from $0$, a root-locus branch leaves the open-loop pole at $s = -2 + 3j$.

The angle of departure is the angle of the direction in which this branch leaves the pole. Measure it counterclockwise from the positive real axis, in degrees, and express it in the interval $(-180^\circ, 180^\circ]$.

Give:
(a) the angle of departure as an exact expression of the form $\pm \arctan(q)$ in degrees, where $q$ is a positive rational number in lowest terms;
(b) its decimal value in degrees to 4 significant figures.

**Correct Answer:**
Open-loop poles: $0,\ -1,\ -2 \pm 3j$. Open-loop zero: $-3$. Let $p = -2 + 3j$.

For $K > 0$ with negative feedback, the angle condition is $\angle L(s) = 180^\circ \pmod{360^\circ}$. Near $p$ the departure angle $\theta_d$ therefore satisfies

$$\theta_d = 180^\circ + \sum \angle(p - z_i) - \sum_{p_j \neq p} \angle(p - p_j).$$

Angles of the vectors to $p$:

- From the zero $-3$: $p + 3 = 1 + 3j$, so the angle is $\arctan 3$.
- From the pole $0$: $p = -2 + 3j$, so the angle is $180^\circ - \arctan(3/2)$.
- From the pole $-1$: $p + 1 = -1 + 3j$, so the angle is $180^\circ - \arctan 3$.
- From the pole $-2 - 3j$: $6j$, so the angle is $90^\circ$.

Substituting:

$$\theta_d = 180^\circ + \arctan 3 - \left(180^\circ - \arctan\tfrac{3}{2}\right) - \left(180^\circ - \arctan 3\right) - 90^\circ = -270^\circ + 2\arctan 3 + \arctan\tfrac{3}{2}.$$

Simplify step by step:

1. Since $\tan(2\arctan 3) = \frac{6}{1-9} = -\frac{3}{4}$ and $2\arctan 3$ lies in $(90^\circ, 180^\circ)$, we have $2\arctan 3 = 180^\circ - \arctan\frac{3}{4}$.
2. So $\theta_d = -90^\circ + \arctan\frac{3}{2} - \arctan\frac{3}{4}$.
3. Using the arctan difference formula: $\arctan\frac{3}{2} - \arctan\frac{3}{4} = \arctan\dfrac{\frac{3}{2} - \frac{3}{4}}{1 + \frac{9}{8}} = \arctan\frac{6}{17}$.
4. Hence $\theta_d = -90^\circ + \arctan\frac{6}{17} = -\left(90^\circ - \arctan\frac{6}{17}\right) = -\arctan\frac{17}{6}$.

This value lies in $(-180^\circ, 180^\circ]$. Numerically, $\arctan(17/6) = 70.5599^\circ$.

**Final result:**
(a) $\theta_d = -\arctan(17/6)$ degrees.
(b) $\theta_d \approx -70.56^\circ$.

**Topic:**
Root locus departure angle, complex pole

### Q3-062

**Question:**
A plant is controlled by a computer with sampling period $h = 0.1$ s. The control signal is applied through a zero-order hold, so $u(t) = u(k)$ for $kh \leq t < (k+1)h$, and the output is sampled as $y(k) = y(kh)$.

Without its transport delay, the ZOH-sampled plant has the pulse transfer function

$$G_0(z) = \frac{0.2z^2 + 0.5z - 0.1}{z^3 - 1.2z^2 + 0.47z - 0.06} = \frac{0.2z^2 + 0.5z - 0.1}{(z-0.5)(z-0.4)(z-0.3)}.$$

The plant also has a pure transport delay of exactly $0.2$ s on its input. Because this delay is an integer multiple of $h$, the complete sampled plant is $G(z) = z^{-2}G_0(z)$.

The loop uses unity negative feedback: $e(k) = r(k) - y(k)$ and $U(z) = C(z)E(z)$, where $C(z)$ is a causal linear time-invariant controller. The controller is designed to meet all of the following requirements:

1. The closed loop is internally stable.
2. The transfer functions from $r$ to $y$ and from $r$ to $u$ are both polynomials in $z^{-1}$. This means the loop is deadbeat and ripple-free: after a step in $r$, both $y$ and $u$ become constant after finitely many samples.
3. For a step in $r$, the steady-state error is zero.
4. Among all designs satisfying 1–3, the polynomial from $r$ to $y$ has the least possible degree in $z^{-1}$.

All signals and states are zero for $k < 0$. A unit step is applied at $k = 0$, so $r(k) = 1$ for $k \geq 0$.

(a) Give the smallest integer $k^\ast$ such that $e(k) = 0$ for all $k \geq k^\ast$.

(b) Give the exact values, as fractions, of $u(0)$, $u(1)$, $u(2)$ and $u(3)$.

**Correct Answer:**
**Write the plant in powers of $z^{-1}$.**

$G_0$ has relative degree 1, which is the one-sample delay introduced by the ZOH:

$$G_0 = \frac{z^{-1}B'(z^{-1})}{A(z^{-1})},$$

with

- $B'(z^{-1}) = 0.2 + 0.5z^{-1} - 0.1z^{-2}$
- $A(z^{-1}) = 1 - 1.2z^{-1} + 0.47z^{-2} - 0.06z^{-3}$

Including the transport delay gives

$$G = \frac{z^{-3}B'(z^{-1})}{A(z^{-1})}.$$

$A$ and $B'$ are coprime: the roots of $B'$ (in $z$) are $\approx 0.186$ and $-2.686$, and neither is a plant pole.

**Find the closed-loop transfer functions.**

Let $T = Y/R$. Then $U/R = T/G = T\,A/(z^{-3}B')$.

- Requirement 2 says $T$ is a polynomial and $TA/(z^{-3}B')$ is a polynomial. Since $A$ and $B'$ are coprime, $z^{-3}B'$ must divide $T$. So $T = z^{-3}B'(z^{-1})Q(z^{-1})$ for some polynomial $Q$.
- Requirement 3 says $T(1) = 1$, so $Q(1) = 1/B'(1)$.
- Requirement 4 (least degree) makes $Q$ the constant $1/B'(1)$.

Here $B'(1) = 0.2 + 0.5 - 0.1 = 0.6$. Therefore

$$T = \frac{z^{-3}(0.2 + 0.5z^{-1} - 0.1z^{-2})}{0.6}, \qquad \frac{U}{R} = \frac{A(z^{-1})}{0.6}.$$

The resulting controller is $C = \dfrac{T}{G(1-T)} = \dfrac{A}{0.6 - z^{-3}B'}$.

- It is causal, because the constant term of the denominator is $0.6 \neq 0$.
- It cancels only the stable plant poles $0.5$, $0.4$ and $0.3$.
- All closed-loop maps are either FIR or have poles at those stable points, so the loop is internally stable.

**(a) Count the samples.**

The impulse response of $T$ is zero for $k \leq 2$, and then

$$t_3 = \tfrac{0.2}{0.6} = \tfrac{1}{3}, \qquad t_4 = \tfrac{5}{6}, \qquad t_5 = -\tfrac{1}{6}.$$

The step response is the running sum of these:

| $k$ | 0 | 1 | 2 | 3 | 4 | 5 and later |
|---|---|---|---|---|---|---|
| $y(k)$ | 0 | 0 | 0 | $1/3$ | $7/6$ | $1$ |

So $e(4) = -1/6 \neq 0$, and $e(k) = 0$ for all $k \geq 5$.

The count is a sum of separate contributions:

- 1 sample from the ZOH,
- 2 samples from the transport delay,
- 2 samples from the degree of the numerator polynomial $B'$, which cannot be cancelled in a ripple-free design.

This gives $1 + 2 + 2 = 5$.

**(b) Compute the first control values.**

$u(k)$ is the running sum of the coefficients of $A$, divided by $0.6$:

- $u(0) = 1/0.6 = 5/3$
- $u(1) = (1 - 1.2)/0.6 = -1/3$
- $u(2) = (1 - 1.2 + 0.47)/0.6 = 9/20$
- $u(3) = (1 - 1.2 + 0.47 - 0.06)/0.6 = 7/20$

The control stays at $u(k) = 7/20$ for all $k \geq 3$. This equals $A(1)/B'(1)$, which is consistent with $y \to 1$.

**Final result:** $k^\ast = 5$; $u(0) = 5/3$, $u(1) = -1/3$, $u(2) = 9/20$, $u(3) = 7/20$.

**Topic:**
Ripple-free deadbeat control with delay

### Q3-063

**Question:**
A unity-gain negative-feedback loop has loop transfer function

$$L(s) = P(s)C(s) = \frac{6\,(s+3)}{(s-2)(s+4)}.$$

The loop forms the closed-loop transfer functions in the usual way, and the sensitivity function is defined as $S(s) = \dfrac{1}{1+L(s)}$. The open-loop system has one pole in the open right half-plane, at $s=2$.

(a) Verify that the closed-loop system is asymptotically stable.

(b) Compute the following quantity exactly:

$$J = \int_{0}^{\infty} \ln\lvert S(j\omega)\rvert \, d\omega .$$

Here $\ln$ is the natural logarithm, the integrand is not in decibels, and $\omega$ is angular frequency in rad/s. The integration runs over nonnegative frequencies only.

Note that $L(s)$ has relative degree one. Do not assume that $J$ equals $\pi$ times the sum of the unstable open-loop poles. Justify any formula you use.

Give $J$ as an exact closed-form expression, for example a rational multiple of $\pi$.

**Correct Answer:**
**(a) Stability.** The closed-loop characteristic polynomial is

$$(s-2)(s+4) + 6(s+3) = s^2 + 2s - 8 + 6s + 18 = s^2 + 8s + 10.$$

Both coefficients are positive and the polynomial is second order, so both roots lie in the open left half-plane. The roots are $-4 \pm \sqrt{6}$, which is approximately $-1.551$ and $-6.449$. The closed loop is therefore asymptotically stable.

**(b) Integral.** The sensitivity function is

$$S(s) = \frac{(s-2)(s+4)}{s^2+8s+10}.$$

**Route 1: Bode sensitivity integral with the relative-degree-one correction.** The closed loop is stable, and the open loop has unstable poles $p_k$. Let $k_\infty = \lim_{s\to\infty} sL(s)$. Then

$$\int_0^\infty \ln|S(j\omega)|\,d\omega = \pi\sum_k \operatorname{Re}(p_k) - \frac{\pi}{2}k_\infty.$$

The correction term $-\tfrac{\pi}{2}k_\infty$ arises because $\ln S(s) \approx -L(s) \approx -k_\infty/s$ on the large semicircle of the Nyquist contour. When the relative degree is at least two, $k_\infty = 0$.

For this loop, $k_\infty = \lim_{s\to\infty} \dfrac{6s(s+3)}{(s-2)(s+4)} = 6$, and the only unstable pole is $p = 2$. So

$$J = 2\pi - \frac{\pi}{2}\cdot 6 = 2\pi - 3\pi = -\pi.$$

**Route 2: Direct evaluation.** Write the squared magnitude of $S$:

$$|S(j\omega)|^2 = \frac{(\omega^2+4)(\omega^2+16)}{(\omega^2+a^2)(\omega^2+b^2)},$$

where $a = 4-\sqrt6$ and $b = 4+\sqrt6$ are the magnitudes of the closed-loop poles. Their sum is $a + b = 8$.

Use the standard integral

$$\int_0^\infty \ln\frac{\omega^2+\alpha^2}{\omega^2+\beta^2}\,d\omega = \pi(\alpha-\beta), \qquad \alpha,\beta>0.$$

This gives

$$J = \tfrac12\,\pi\big[(2+4) - (a+b)\big] = \tfrac12\,\pi(6-8) = -\pi.$$

The two routes agree.

Two answers are easy to reach by mistake:
- $2\pi$ comes from ignoring the relative-degree-one term.
- $-2\pi$ comes from integrating over $(-\infty,\infty)$.

**Final result:** $J = -\pi$ (approximately $-3.142$).

**Topic:**
Bode sensitivity integral, RHP pole

## Submission checklist

- [ ] The YAML block is filled in, including model names and versions.
- [ ] Every pair in Question 2 came from a single-shot prompt.
- [ ] Every Question 2 answer is correct.
- [ ] Every question is self-contained and answerable from its own text alone.
- [ ] The diversity-check prompt passes on Question 2 and on Question 3.
- [ ] No images, screenshots, or links to external files appear in this file.
- [ ] Entry IDs are unique and sequential.
- [ ] This file is submitted as `.md`.
