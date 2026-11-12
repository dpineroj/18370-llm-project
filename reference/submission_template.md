# 18-370 Fall 2026 Project Submission

## Team and models

Fill in every field inside the block below. Keep the ```` ```yaml ```` fence
around it. If you are working alone, delete the second entry under `members`.

```yaml
team_name: ""
members:
  - name: ""
    andrew_id: ""
  - name: ""
    andrew_id: ""
models:
  question_1:
    name: ""
    version: ""
  question_2:
    name: ""
    version: ""
  question_3:
    name: ""
    version: ""
```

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

### 1.1

**Answer:**

### 1.2

**Answer:**

### 1.3

**Answer:**

### 1.4

**Answer:**

### 1.5

**Answer:**

## Question 2

One entry per question-answer pair. Each pair must come from a single-shot
prompt: one prompt in, one response out, no follow-up turns and no worked
examples in the prompt.

A pair counts only if the model's answer is correct. Questions the model gets
wrong belong in Question 3.

Run the diversity-check prompt on this section and iterate until it passes.

### Q2-001

**Question:**

**Model answer:**

**Topic:**

### Q2-002

**Question:**

**Model answer:**

**Topic:**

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

**Correct Answer:**

**Topic:**

### Q3-002

**Question:**

**Correct Answer:**

**Topic:**

## Submission checklist

- [ ] The YAML block is filled in, including model names and versions.
- [ ] Every pair in Question 2 came from a single-shot prompt.
- [ ] Every Question 2 answer is correct.
- [ ] Every question is self-contained and answerable from its own text alone.
- [ ] The diversity-check prompt passes on Question 2 and on Question 3.
- [ ] No images, screenshots, or links to external files appear in this file.
- [ ] Entry IDs are unique and sequential.
- [ ] This file is submitted as `.md`.
