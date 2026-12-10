# LLMs in the Control Loop

A verification-first pipeline for using large language models on feedback-control
problems, in three roles:

- **Solver:** answer a 147-problem control-systems problem set.
- **Student:** answer new control questions that we generate, in a single shot.
- **Adversary target:** find well-posed control questions that a mid-tier model gets wrong.

The hard part was never getting an answer out of a model. It was **knowing when an
answer is actually right**, and when a question is actually fair. Most of this
repository is machinery for that: independent solvers that must agree, adversarial
review, blind re-solves, executable checks, and hash-sealed evidence that goes stale
when anything it depends on changes.

![System overview: inputs, the three pipelines, shared machinery and the build](docs/pipeline/overview.svg)

## At a glance

| Track | Output | How it is checked |
|---|---|---|
| Solver | 147 / 147 problems answered | Two independent solutions, red-team review, verify script per problem |
| Student | 458 question–answer pairs | Generator with two solvers, red team, blind solve, single-shot reply graded against a verified key |
| Adversary | 61 questions the stand-in model misses | Wrong on at least 2 of 3 single-shot tries, then the same review as above |

All counts are from our own verification. The tooling validates 1,069 records with
zero errors.

---

## Design principles

These rules came out of mistakes, and they apply in all three tracks.

1. **Two independent routes must agree.** In the solver track that means an analytical
   solution (A) plus a different numerical route (B). In the generator tracks every
   question template carries a symbolic solver and a numeric solver, and they must
   agree on 20 random instances before any question is produced.
2. **Assume the answer is wrong.** Every reviewer is told *"this contains at least one
   error; find it."* We tested this gate by planting six errors: the red team caught
   all six, and the verify scripts caught five (the sixth was a missing deliverable,
   which is the red team's job by design).
3. **Blind second solve.** A different model solves the question from its text alone,
   without our answer key, so a shared misreading can't pass silently.
4. **Executable verification that can fail.** Each answer has a script that prints
   PASS or FAIL using independent recomputation, brute-force sweeps or counterexample
   search. Scripts with no real checks, or with checks that are trivially true, are
   rejected by lint. Interval endpoints and boundary cases are decided exactly with
   `sympy`, never by a floating-point sign test.
5. **Evidence is sealed.** Each record stores SHA-256 hashes of the problem text, the
   final answer and the verify script. Editing any of them marks the record stale
   until it is re-verified and re-bound.
6. **No fabrication, no cherry-picking.** A check is marked passed only if it ran.
   Model replies are stored verbatim, and a wrong reply is recorded, never re-rolled
   or hidden.

---

## Solver track: 147 problems

![Solver pipeline](docs/pipeline/q1.svg)

Each problem is transcribed, solved twice, attacked, checked by a script and only then
marked verified. Problems are in `problems/<tier>/NN.md`, answers in `q1/<tier>/NN.md`,
and verifiers in `verify/<tier>/NN.py`.

### Problems we hit

- **The PDF text layer scrambles math.** Subscripts, fractions and matrices came out
  garbled or silently reordered. We switched to transcribing every problem from a
  rendered page image, then double-checking the transcription against the image.
- **Model memory is not a source.** Every agent independently "remembered" the same
  Ziegler–Nichols tuning constants, and agreement felt like confirmation. It wasn't:
  agreement between models that share training data is not evidence. Any answer that
  depends on a textbook table, constant or named convention now has to be checked
  against the book itself before it counts.
- **Which edition?** The problem set follows a specific edition of Åström & Murray's
  *Feedback Systems*, and the editions renumber chapters and differ in tables. We
  identified the 1st edition (2008) from the figure numbering. Every figure the
  problem set cites matches its captions, and none match the 2nd edition. Tables are
  read from the rendered page, not from memory or a text layer
  ([`config/conventions.md`](config/conventions.md)).
- **"Textbook-looking" is a trap.** Several problems start like a familiar textbook
  exercise but change a detail. A model that recognizes the original answers the
  original. Each problem is solved exactly as written.
- **Passing checks were not enough.** A later review release reworked 30 final answers
  and 24 verify scripts that had already passed their checks. Since then, a passing
  verify script is treated as necessary but not sufficient.

---

## Student track: generated questions, single-shot answers

![Student pipeline](docs/pipeline/q2.svg)

Questions come from small Python **generators** (`generators/<topic>/`). Each renders
a question from a random seed and solves it two independent ways. A question is
emitted, frozen and hash-sealed only after both solvers agree on 20 variants. It is
then reviewed (red team plus blind solve), sent **once** to an answering model in a
fresh conversation, stored verbatim and graded against the verified key.

The 458 accepted answers came from Claude Sonnet 5.5 (230), gpt-6.2-astra (156),
GPT-6.2 Sol (63) and GPT-4.1 (9).

### Problems we hit

- **A correct answer is not a well-posed question.** Review kept rejecting questions
  that computed the right number but had one ambiguous phrase ("on the root locus at
  this gain"), context that sat inconsistently with the model, or a scope that was
  really signals-and-systems or circuits. Rejected questions are replaced, never
  quietly edited, because an edited question would need a new single-shot reply.
- **Self-correcting replies.** Some replies state a wrong headline answer and fix it
  three paragraphs later. We grade the headline, so these count as wrong.
- **Diversity is graded by an LLM, and it is noisy.** The set-level diversity check
  is itself a prompt to a model, which labels every question by topic, task type,
  difficulty and representation. The same set can pass one run and fail the next,
  and the grader labels questions differently from how we do: it calls many of our
  "derive" or "decide" questions plain computation. We screened candidates with the
  real prompt before accepting them, withdrew near-duplicate clusters, and kept a
  margin under each limit instead of aiming at it.
- **Scope, checked against what is actually taught.** A late audit labelled all 600
  candidate questions against the course syllabus, the official topic list and the
  assigned problems. It withdrew 44 questions on untaught topics (mostly nonlinear and
  time-varying systems), then 35 easy numeric ones to restore the task-type balance
  ([`config/scope_audit_2026-12-09/`](config/scope_audit_2026-12-09/decision.md)).

---

## Adversary track: questions a mid-tier model gets wrong

![Adversary pipeline (generator path)](docs/pipeline/q3.svg)

The target is a mid-tier model answering in a single shot with no tools. Our stand-in
was **Claude Sonnet 5 with extended thinking off**. A question qualifies when the
stand-in is wrong on at least 2 of 3 tries. A Sonnet first-pass judge screens the
replies, and every "wrong" verdict is re-judged by a stronger model, so formatting
quirks are not counted as misses. Qualifiers then get the full review: red team,
blind solve, and an independent check script for the reference answer.

The final 61 come from two sources:

| Source | Count | Where |
|---|---|---|
| Generator-based questions (the diagram above) | 9 | `q3/items/` |
| A frozen bank of 642 agent-authored hard questions, plus targeted authoring rounds | 52 | `q3/proof_bank/`, `q3/round2..4/` |

Selection and hash pins live in `q3/proof_bank/submission_selection.json`, and the
final checks in `q3/reviews/final_2026-12-09/SUMMARY.md`.

### Problems we hit

- **Single tricks don't work.** Across the first 71 reviewed questions, every style we
  tried scored zero misses against the stand-in: one nonstandard detail, two stacked
  pitfalls, high-precision root finding, distractor context before or around the key
  data. A modern model handles any one trap.
- **What does work is long exact chains.** Misses came from questions where many
  correct steps must compose, and one slip changes the final answer. Examples:
  counting closed-loop unstable poles from a tabulated Nyquist locus with an unstable
  open-loop pole, deriving state-space matrices from a multi-body physical
  description with sign-sensitive couplings, and sensitivity integrals.
- **The baseline definition matters enormously.** In an early probe the stand-in
  missed only 1 of 42 selected bank questions. With extended thinking explicitly off,
  matching the "mid-tier, single shot" description, it missed 8 of the same 42.
  Pinning down the stand-in early would have saved several rounds.
- **The funnel is steep.** In authoring rounds 2 and 4, 194 items were written, each
  with a reference answer and an independent check script. 172 passed their own
  checks, 21 qualified against the stand-in, and 16 survived review.
- **Difficulty fights diversity.** The questions a model misses tend to cluster in the
  hardest difficulty label and in a few topics, mostly Nyquist. Adding a fifth round
  of qualifiers made the set-level diversity check *worse*, so it was reverted. The
  trial is kept in `q3/round5/`.
- **Answer keys are code too.** One adjudicated question had a correct but incomplete
  key: it stopped at the normal equations. It was completed and given its own check
  script rather than waved through.

---

## Working with AI agents

Two coding agents did most of the implementation: **Codex** (OpenAI) built most of the
generator pipeline, and **Claude Code** (Anthropic) contributed generators, reviews,
API runs and grading. The humans set the rules and made the calls.

- **Standing rules in the repo.** [`CLAUDE.md`](CLAUDE.md) and [`AGENTS.md`](AGENTS.md)
  hold the rules both agents follow, such as "model memory is not a source", "never
  mark a check passed unless it ran" and "never edit `reference/`". Each new failure
  mode became a rule.
- **Provenance per record.** Every model that touched an answer, whether as author,
  solver, reviewer or grader, is recorded in that answer's file.
  `python -m tools disclosures` builds the full model list from those records.
- **Bounded agents.** At most four concurrent subagents, every shell command wrapped
  in a timeout, verifiers on bounded horizons and frequency grids, and one retry on a
  stall. Unbounded symbolic integrals and open-ended simulations were the most common
  cause of hung runs.
- **Plan for outages.** API credits ran out and usage limits were hit more than once.
  Every API call caches its reply by name, so an interrupted batch resumes instead of
  re-paying, and a check can fall back to a different model, with that disclosed.

## What we learned

- **Verification is the product.** Getting answers was cheap. Knowing which ones to
  trust took two solvers, an adversarial reviewer, a blind solve and a script that can
  fail.
- **Agreement is not evidence.** Models trained on the same data make the same
  mistakes. Independence has to come from a different method, a different source or
  a check that executes.
- **Seal the evidence.** Hashing inputs turned "I think this was checked" into "this
  exact text was checked, and nothing has changed since."
- **LLM judges need margins.** When a grader is itself a model, aim well inside every
  limit and test with several runs.
- **Hard questions are rarely tricky questions.** Models fail on long, exact,
  compositional reasoning, not on gotchas.

---

## Repository layout

| Path | Contents |
|---|---|
| `submission_claude_fc.md` | The assembled final document. |
| `reference/` | Upstream source files, kept byte-identical (hash-locked). |
| `problems/`, `q1/`, `verify/` | Solver track: transcriptions, answers and verify scripts. |
| `generators/` | Question generators for the student and adversary tracks, by topic. |
| `q2/items/`, `q2/raw/`, `q2/reviews/` | Student track: one record per question, verbatim replies, review reports. |
| `q3/` | Adversary track: records, the question bank, authoring rounds, reviews and notes. |
| `experiment-harness/` | A loop that rewords and re-screens adversary drafts against the stand-in. |
| `config/` | Conventions, track settings, audits and review notes. |
| `tools/`, `tests/` | The `python -m tools` command line and its tests. |
| `docs/pipeline/` | Pipeline diagrams; `make_diagrams.py` redraws them. |
| `CLAUDE.md`, `AGENTS.md` | Standing rules for the coding agents. |

## Running it

Requires Python 3.11 or newer.

```powershell
git clone https://github.com/dpineroj/18370-llm-project.git
cd 18370-llm-project
python -m venv .venv
.\.venv\Scripts\Activate.ps1              # macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python -m tools rasterize                  # render page images of the problem PDF
pytest
```

| Command | What it does |
|---|---|
| `python -m tools validate --run-verify` | Checks every solver-track record and runs all 147 verify scripts. |
| `python -m tools q2 validate --run-verify` | The same for the student track. |
| `python -m tools q3 validate` | Checks the adversary-track records. |
| `python -m tools gen emit topic.slug` | Emits one question from a generator (once per generator). |
| `python -m tools q2 diversity` / `q3 diversity` | Local diversity estimate; writes the input for the official prompt. |
| `python -m tools build-submission` | Rebuilds the final document from the records into `build/`. |
| `python -m tools disclosures` | Lists every model used. |

Add `--help` to any command for details. Model API calls need `OPENAI_API_KEY` or
`ANTHROPIC_API_KEY` in the environment; never commit a key.

More detail: [`q2/README.md`](q2/README.md) covers the record format and workflow, and
[`config/conventions.md`](config/conventions.md) the source and math conventions.
