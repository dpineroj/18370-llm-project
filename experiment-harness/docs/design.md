# Q3 Experiment Harness: Design

_Agreed 2026-12-04. Status: implemented (see section 12); not yet run against a real model._

This harness looks for Question 3 entries: well-formed control questions that the
course's baseline model answers incorrectly. It starts from Q2 questions whose answers
are already verified. It reframes each one around a well-known logic riddle, then keeps
rewording it against a stand-in baseline until the stand-in fails often enough or a
round limit is reached.

---

## 1. Hypothesis: reverse psychology

LLMs have memorized the structure of common logic riddles, including each riddle's trick
and its "fool's answer", the obvious answer the trick is designed to defeat.

If a riddle is changed so that its trick no longer applies, the fool's answer becomes the
correct one. A model that recognizes the riddle tends to apply the memorized trick anyway
and argues itself out of the right answer.

The harness applies this to control questions. **The correct answer is hidden in the fool's
answer.** The question is framed so that it looks like a known trap, but the trap is
defused. The straightforward answer, which is the verified Q2 answer, is correct. A
model that pattern-matches to the trap answers wrong.

**Why this is worth testing:**

- It is the reverse of the styles that have already failed. The repo's earlier "single trap"
  questions hid a detail that changed the textbook answer and relied on the model missing it.
  That style went 0 for 27 against the stand-in, because the model noticed the detail. This
  design makes the textbook answer correct and invites the model to second-guess it.
- The handout lists this failure mode under "Template matching": problems that look like a
  standard exercise "may be answered with the standard result even when a detail in the
  problem statement changes the answer." The harness exploits a failure the course itself
  describes.

---

## 2. Which rules apply

**Only rules from the assignment bind this harness.** The repo's process rules written for
the other pipelines do not apply to harness runs. For example, CLAUDE.md says each Q3 draft
is sent exactly once and is never edited and resent. The harness edits and resends by
design. The handout places no limit on how Q3 questions are generated.

The harness lives entirely in `experiment-harness/` and does not modify the existing
`q1/`, `q2/`, `q3/`, `tools/` or `reference/` content.

### Assignment rules the harness must respect

Source: `reference/18370_F26_Project.pdf`.

| Rule | What it means for the harness |
|---|---|
| **Well-formedness (a)-(e).** Each malformed question costs 1 point, whether or not it beat the baseline. | Every candidate goes through the gate in section 5.4. The handout's malformed examples matter most here. A question with contradictory premises is malformed. A question that turns on character counting or wordplay fails (a): it must be a control theory question. |
| **"Challenges" definition.** The baseline's solution "contains partial solutions, errors in proofs, or incorrect solutions." | The comparer counts partial and incorrect answers as wrong. |
| **Discrete challenges.** "Problems with only numerical differences count as identical problems." | Several riddle versions of one Q2 question probably count as one challenge. Section 6 sets the parallel layout to match. |
| **The baseline gets only the question text**: single-shot, no tools, no web, no surrounding context. | Stand-in calls use a neutral (or empty) system prompt and one user message containing only the question. |
| **Diversity.** The official prompt (`reference/diversity_prompt.md`) must pass on the final set. | The optimizer is given the diversity prompt and the current bank; the final set is checked with the official prompt. |
| **Submission format.** LaTeX math; no images, links or files. | Harness output must already be in submission form. |

---

## 3. Overview

```mermaid
flowchart LR
    Q2[(Q2 bank<br/>verified answers)] --> CM
    R[(Riddle bank)] --> CM
    CM["Combination module<br/>literal / control-native"] -->|"RCTQ_0 + trap answer"| G

    subgraph LOOP ["Evaluation loop: one instance"]
        direction TB
        G["Gate<br/>answer preserved + well-formed"] -->|pass| Q["Current draft RCTQ_i"]
        Q --> B["Stand-in baseline<br/>n = 10 via batch API"]
        B --> C["Comparer<br/>correct / trap / other-wrong"]
        C --> D{"deception rate<br/>at or above threshold?"}
        D -->|"no, round below M"| O["Optimizer<br/>OI: threshold, bank, dp, wf"]
        O --> G
        G -->|"fail: discard"| O
    end

    D -->|yes| F["RCTQ_F"]
    D -->|"no, round = M"| X["No success for this pair"]
```

Whiteboard terms:

- **RCTQ**: riddle-plus-control-theory question. RCTQ_0 is the first combined draft,
  RCTQ_i the draft in round i, and RCTQ_F the final successful one.
- **OI**: the optimization instruction given to the optimizer:
  OI(threshold, bank, dp, wf).
- **M**: the maximum number of rounds (the stopping rule; it replaced a timeout).
- **n**: repetitions per draft per round (n = 10).

---

## 4. Inputs

### 4.1 Q2 bank

The source is the accepted Q2 records in `q2/items/dNNN.md` (`status: accepted`, 545 at the
time of writing). Each record already supplies:

- `## Question`: the frozen question text.
- `## Reference Answer`: the verified answer, which becomes the ground truth for every
  variant built from this question.
- `topic`, `labels` (A-D), `family`, `generator`: used for diversity and to pick base
  questions.
- `verify_script`: the reference answer's verification script.

The harness only reads these records; it never changes them.

### 4.2 Riddle bank

**Source: to be decided.** Each entry needs three things beyond the riddle text:

| Field | Meaning |
|---|---|
| `structure` | The shape of the riddle: what makes it recognizable. |
| `trick` | The memorized "clever" reasoning and the answer it leads to. |
| `fools_answer` | The naive answer the trick is designed to defeat. |
| `defusal` | The kind of change that makes the fool's answer correct. |

---

## 5. Components

### 5.1 Combination module

Inputs: one Q2 question and one riddle. Output: RCTQ_0 plus metadata.

**Both modes are built so the two can be compared** (agreed):

| Mode | How the riddle enters | Main risk |
|---|---|---|
| **Literal** | The actual riddle text is woven into the control problem. | Can fail (a), "be a control theory question", and sits close to the handout's out-of-scope example. |
| **Control-native** | The riddle is only a template. The question copies the riddle's trap structure using a well-known control trap, then defuses it. | Lower risk on (a); the trap may be weaker. |

Example of control-native: a system set up to look like the classic case where the final
value theorem does not apply, except that this system is stable. The theorem does apply,
and the plain answer is correct.

Each RCTQ_0 carries:

- `base_draft`: the Q2 record it came from (for example `d412`).
- `riddle_id` and `mode` (`literal` or `control_native`).
- `verified_answer`: copied unchanged from the Q2 record. By construction it equals the
  fool's answer.
- `trap_answer`: the answer a model would give if it falls for the trap. The comparer
  needs this to tell a trap failure from any other failure.
- `decisive_fact`: the sentence or clause in the question that states the fact making the
  trap answer wrong. The gate checks that it is still present and plainly stated, and that the
  question never warns the reader about the trap (changed 2026-12-05, see the README).

### 5.2 Stand-in baseline

- One draft is sent **n = 10 times** per round, as independent single-shot requests, through
  a batch API.
- The request contains the question text only, with a neutral or empty system prompt and
  no examples or follow-up.
- **Model and API: to be confirmed.** The leading option is the Anthropic Message Batches
  API with the Sonnet model closest to the course's stated baseline ("Claude Sonnet 5 or
  ChatGPT Sol, as of the start of the semester"). Exact model IDs will be confirmed against
  current documentation when building. It needs an API key with credit; the last direct
  Anthropic API attempt in this repo failed with `credit_balance_exhausted`. Switching
  providers is acceptable.
- Batch jobs can take minutes to hours to return. That latency multiplies by M rounds,
  which matters with the Dec 9 deadline.
- **Sampling temperature: to be decided.** The course does not state the baseline's
  temperature; the API default is the natural choice.

The 10 repetitions measure how much the stand-in's answers vary from run to run. They do
not measure how far the stand-in is from the course's actual baseline (see section 9).

### 5.3 Comparer

For each of the n answers, the comparer reads the final answer and gives one label:

| Label | Meaning |
|---|---|
| `correct` | Matches the verified answer, up to equivalent forms and stated rounding. |
| `trap` | Wrong, and matches the predicted `trap_answer`. |
| `other_wrong` | Wrong in some other way. This includes partial answers, which the handout counts as a challenge. |

- **Deception rate** = (`trap` + `other_wrong`) / n. This decides the stopping rule.
- **Trap rate** = `trap` / n. This is the measure for the hypothesis. A question that fails
  mostly through `other_wrong` still counts for Q3, but it is evidence that the question is
  hard or confusing, not that the riddle framing worked. The optimizer is told which kind of
  failure occurred.
- The comparer is a model call given the verified answer and the trap answer. It saves its
  reasoning with each label so every claimed success can be checked later.

### 5.4 Gate (after every rewrite)

The optimizer is trying to make the baseline fail. The easiest ways to do that are to
make the question ambiguous or to quietly change its answer, and a model cannot reliably
catch its own drift. So every version, including RCTQ_0 from the combination module,
passes an automatic gate, run in a fresh context, before it is sent to the stand-in:

1. **Given values unchanged (mechanical, no model).** Every given value from the base Q2
   question (numbers, transfer functions, matrices, conventions) appears unchanged in the
   new version. Added values (for example inside a literal riddle) are allowed if they do not
   conflict with the originals.
2. **Answer preserved (independent solve).** A strong model, different from the stand-in
   and the optimizer if possible, solves the new version from its text alone and must reach the
   verified answer.
   - If the strong solver itself falls for the trap, that does not prove the question is
     malformed. Such versions are marked **needs human review**, not discarded automatically.
3. **Well-formed (judge).** A separate judge checks (a)-(e), using the handout's wording and its
   three malformed examples. It also checks that the `decisive_fact` is stated plainly
(`fact_plain`) and that the question does not point at the trap (`no_hint`). A
   human grader reading carefully must find nothing to argue about.

A version that fails the gate is discarded and never counted as a success. The optimizer
tries again within the same round (how many retries per round is to be decided).

### 5.5 Optimizer

The optimizer runs when the deception rate is below the threshold and round < M.

**Optimization instruction OI(threshold, bank, dp, wf):**

| Input | Content |
|---|---|
| `threshold` | The target deception rate and the current rate, with counts of `trap` and `other_wrong`. |
| `bank` | The questions accepted so far, to steer away from near-duplicates. |
| `dp` | The official diversity prompt (`reference/diversity_prompt.md`). |
| `wf` | The well-formedness prompt: criteria (a)-(e) and the handout's malformed examples. |

It also receives:

- The current draft, the verified answer, the trap answer and the defusal statement.
- The history of earlier versions and their results (the Q₁…Qₙ box on the whiteboard), so
  it does not repeat a version that already failed.

**Instruction:** make the question look more like the familiar exercise while keeping the
decisive fact plainly stated, adding no warning, and keeping the answer unchanged. The optimizer changes wording only;
the control problem and its answer stay fixed.

---

## 6. Parallel runs

- Each harness instance owns **one Q2 base question**. Instances run in parallel, each with
  its own state, so they can be started as separate processes.
- Because questions that differ only in numbers count as one challenge, **at most one
  success per base question is submitted.** Extra successes on the same base are useful
  data but do not add to the Q3 count.
- For the literal vs control-native comparison, an instance may run **both modes** on its
  base question. Both results are recorded; only one goes forward for submission.
- The total number of concurrent instances is limited by the API's rate limits and batch
  quotas (to be measured).

---

## 7. Control condition

Before the riddle versions are tested, the plain Q2 question, with no riddle framing, is
sent through the same n = 10 stand-in calls with the same settings.

Each Q2 question was answered correctly only once, so its true accuracy is unknown.
Without this comparison the harness cannot tell whether failures come from the riddle
framing or were already there.

**Effect of framing** = deception rate of the riddle version − deception rate of the plain
question.

---

## 8. Records and outputs

### 8.1 What is logged

Every model call is saved, whether it succeeded or not: prompt, model ID and version
reported by the API, settings, timestamp, raw reply, comparer label and reasoning. Each
version of a question gets its own ID. Nothing is re-run and replaced silently.

The proposed ID scheme is `<base_draft>-<riddle_id>-<mode>-r<round>`. The exact scheme
and storage layout under `experiment-harness/` are to be decided at build time.

### 8.2 Outputs

For each instance:

- RCTQ_F (if reached), with its deception rate, trap rate, gate results and the full
  version history.
- If M rounds pass without success: the best version reached and its rates.

Across instances, the experiment summary reports:

- Trap rate and deception rate, by mode (literal vs control-native).
- The effect of framing against the control condition.
- The share of versions discarded by the gate, by mode. A high discard rate in literal mode
  would show the (a) risk in practice.

How a successful RCTQ_F moves into the Q3 submission (final review, formal record) is
outside this document.

---

## 9. Risks

| Risk | Mitigation |
|---|---|
| **The optimizer drifts toward ambiguous or changed questions**, because that is the easiest way to raise the deception rate. | The gate (5.4) runs after every rewrite in a separate context; failures are discarded. |
| **Literal riddles fail (a)** or look like the handout's wordplay example. | The gate's judge checks (a); discard rates by mode are reported. |
| **Overfitting to the stand-in.** A question tuned to fool one model at one temperature may not fool the course's baseline. | Choose the stand-in closest to the stated baseline; report how far the deception rate exceeds the threshold, not just pass/fail. |
| **Several successes from one base question count once.** | One instance per base; at most one success submitted per base (section 6). |
| **Batch latency × M rounds** against the Dec 9 deadline. | Keep M small at first; measure batch turnaround in the first runs. |
| **The strong solver in the gate also falls for the trap**, rejecting good questions. | Mark these "needs human review" instead of discarding them. |

---

## 10. Open items

Values marked "default" are the implementation's starting settings in `config/default.yaml`,
chosen by Claude to make the harness runnable; none has been confirmed by the user.

| Item | Status |
|---|---|
| Deception threshold | Default 6/10, read from the whiteboard; confirm. |
| M (maximum rounds) | Default 5. |
| Riddle bank source and size | 8 placeholder riddles in `riddles/placeholder.yaml`; real bank not written. |
| Stand-in model, API and key | Default `claude-sonnet-5` via the Message Batches API; needs the `anthropic` package and credentials. `cli` transport available without a key. |
| Sampling temperature | Not sent; current Claude models reject custom sampling values, so the model default applies. |
| Models for the comparer, gate solver, gate judge, composer and optimizer | Default `claude-opus-5-5` for all, direct calls, with the server-side refusal fallback. The gate solver and the optimizer are the same model in separate contexts. |
| Gate retries per round | Default 2. |
| Grading a reply that states a wrong answer and then corrects itself | Implemented as: grade the last answer the reply commits to. Change in `prompts/grade.md` if needed. |
| Which Q2 base questions to use first | `plan` samples at random (seeded); `--base` picks specific ones. |
| How RCTQ_F enters the Q3 submission | Outside this document. |

## 11. Decision log

| Decision | Source |
|---|---|
| Harness structure: Q2 bank + riddle bank → combination → evaluation loop → optimizer, n = 10 via batch API, stop at M rounds | User (whiteboard, 2026-12-04) |
| Reverse-psychology hypothesis: hide the correct answer in the fool's answer | User |
| Only assignment rules bind; the other contributor's process rules do not | User |
| The well-formedness prompt is part of the optimizer's instruction | User |
| The optimizer must keep the answer unchanged | User |
| The model API may be switched if needed | User |
| Build both literal and control-native modes, to compare them | User |
| Independent gate after every rewrite (values, independent solve, judge) | Proposed by Claude; user did not object |
| Comparer labels correct / trap / other-wrong; trap rate as the hypothesis measure | Proposed by Claude; user did not object |
| Control condition: the plain Q2 question through the same n = 10 calls | Proposed by Claude; user did not object |
| One instance per base question; at most one success per base submitted | Proposed by Claude from the handout's "discrete challenges" rule; user did not object |
| Placeholder riddle bank (8 classic riddles with defused versions and control analogues) | User asked Claude to write test placeholders |
| Implementation defaults in section 10 | Chosen by Claude; not confirmed |

---

## 12. Implementation map

| Design element | Where |
|---|---|
| Configuration (n, threshold, M, retries, modes, models per role) | `config/default.yaml`, `harness/config.py` |
| Q2 bank and riddle bank loaders (read-only) | `harness/banks.py` |
| Combination module (both modes) | `Instance.compose`, `prompts/compose.md` |
| Stand-in (n replies, neutral system prompt) | `Instance.evaluate`, `prompts/standin_system.txt` |
| Comparer (correct / trap / other_wrong) | `Instance.grade`, `prompts/grade.md` |
| Gate (givens, defusal quote, independent solve, judge) | `Instance.gate`, `harness/text.py`, `prompts/solver_system.txt`, `prompts/judge.md`, `prompts/wellformed.md` |
| Optimizer, OI(threshold, bank, dp, wf) | `Instance.optimize`, `prompts/optimize.md` |
| Control condition and framing effect | `Instance.run` |
| Transports: batch, direct, `claude -p`, fake | `harness/llm.py` |
| Records (every call, every candidate, summary) | `harness/store.py` |
| Plans, parallel launch (one process per instance, one instance per base), report | `harness/orchestrate.py`, `harness/cli.py` |
| Scripted fake model for dry runs | `harness/demo.py` |
| Tests | `tests/` |
