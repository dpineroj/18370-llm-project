# Question 2: the model as student

Source: `reference/18370_F26_Project.pdf` (Question 2; Grading and the
Leaderboard; Submission Instructions) and `reference/submission_template.md`.

## What the course requires

- We write our own control questions. A model answers each one **single-shot**:
  one self-contained prompt, the first response, no worked examples in the
  prompt, no follow-up turns.
- A pair qualifies only if the question is **well-formed** and the recorded
  answer is **correct**. 60 qualifying pairs with no unqualifying pairs
  guarantees 85%. Top 3 teams by count get a bonus. Checkpoint 2 is Dec 4
  (5% boost), final deadline Dec 9.
- A malformed question costs 1 point. Well-formed means (Section 1.2):
  (a) control theory from this course; (b) self-contained: every parameter,
  transfer function, matrix, initial condition and convention given;
  (c) exactly one correct answer, up to equivalent forms and stated rounding;
  (d) states what is asked and in what form; (e) answerable in text, with no
  figure, plot or file.
- Diversity is judged by `reference/diversity_prompt.md` (rules R1-R6).
- Submission block per pair: `### Q2-NNN`, then `**Question:**`,
  `**Model answer:**`, `**Topic:**`. IDs are sequential and are never
  renumbered after a checkpoint submission. All math in LaTeX; no images or links.
- A wrong answer to a well-formed question is not a Q2 pair. It is a Q3 candidate.

## Our workflow (one record per question: `q2/items/dNNN.md`)

1. `python -m tools q2 new` creates `q2/items/dNNN.md` and `verify/q2/dNNN.py`.
2. Write the question under `## Question`. Fill `topic`, `labels`
   (diversity axes A/B/C/D from the course prompt) and `family` (a short key;
   two questions with the same A, B and family count as near-duplicates).
3. Solve it ourselves under `## Reference Answer` and write a verify script
   with checks that could fail (independent route, not a restatement).
4. Review the question against (a)-(e); set each `wellformed` key to `pass`
   only after an actual check. A red-team pass asks: "this question is
   malformed in at least one way; find it."
5. `python -m tools q2 send dNNN` freezes the question text and writes
   `build/q2_prompts/dNNN.txt`. Paste exactly that text as one prompt into a
   fresh conversation with the answering model. No system tweaks, no examples,
   no follow-ups. Save the full reply to a file.
6. `python -m tools q2 record dNNN --response reply.md --model ... --version ... --date YYYY-MM-DD`
   stores the reply verbatim in `q2/raw/dNNN.md` and fills `## Model Answer`
   with a mechanical normalization only (LaTeX delimiters, headings turned
   bold). Never hand-edit the Model Answer.
7. Grade: compare the model's final answer with the Reference Answer. Set
   `grade.correct`, `grade.method`, `grade.graded_by`, and add notes under
   `## Grading`. Correct and well-formed: `python -m tools q2 accept dNNN`
   assigns the next `Q2-NNN`. Otherwise set `status: rejected` (and, if the
   question was well-formed and the model was wrong, note it as a Q3 candidate).
8. `python -m tools q2 validate --run-verify`, `q2 diversity`, `q2 build`.
   `q2 diversity` writes `build/q2_diversity_input.md`: the official prompt
   with our questions pasted in, ready to run.

Changing a question after `send` invalidates the response (hash check), and
changing anything after `accept` is flagged until it is re-graded.
