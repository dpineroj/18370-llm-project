# 18-370 F26 LLM Project

Team repository for the 18-370 (Fundamentals of Control) Fall 2026 project,
"LLMs in the Control Loop." The project has three parts:

| Part | Task | What counts |
|---|---|---|
| **Q1: Model as solver** (25 pts) | Answer 147 textbook control problems with AI help | Correct final answers |
| **Q2: Model as student** (30 pts) | Write our own control questions; record a model's single-shot answer | Well-formed questions with correct recorded answers |
| **Q3: Model as adversary** (45 pts) | Write control questions a baseline model gets wrong | Well-formed questions the baseline answers incorrectly |

A malformed question costs a point in Q2 and Q3, so the whole project is built
around **never submitting something we have not independently checked**.

---

## Status at a glance (Nov 30, 2026)

| Part | Result | Course threshold | Notes |
|---|---|---|---|
| **Q1** | 147 / 147 marked verified; validation pending | 80 | All 147 scripts passed a rerun with a 180-second limit. Six edited answers currently have stale evidence hashes and line-ending warnings. The additional [blind cross-check](https://github.com/dpineroj/18370-llm-project/blob/q1-correction-review-2026-11-22/config/q1_api_crosscheck_2026-11-27/report.md) saved 67 solver replies and produced zero judge verdicts. |
| **Q2** | **363 accepted pairs** | 60 (85% guaranteed with all pairs qualifying) | All 363 are selected. The [November 30 audit](https://github.com/dpineroj/18370-llm-project/blob/q1-correction-review-2026-11-22/q2/reviews/diversity_363_2026-11-30.md) passed all six course diversity rules. |
| **Q3** | **1 accepted; 14 additional candidates in progress** | 30 | Replies are being collected and graded for d102–d115. There are 100 rejected records. The official baseline result is unknown. |

These counts describe the working branch `q1-correction-review-2026-11-22`
and its local working tree on November 30, including work
awaiting commit. Answered Q3 candidates still need grading and acceptance.
Official grading determines correctness, well-formedness and diversity.

The tracked `build/submission_draft.md` is the Q1-only Checkpoint 1 snapshot.

### Dates

| Date | Event |
|---|---|
| Nov 18 | Checkpoint 1 (x1.10 bonus on questions submitted then). |
| **Dec 4** | **Checkpoint 2 (x1.05 bonus).** Q1 and Q2 already exceed their thresholds. |
| **Dec 9** | Final deadline, 23:59 ET. |

---

## How we work

Two AI assistants share the work, and a human (the team) makes the decisions:

- **Codex** (OpenAI) built most of the Q2/Q3 pipeline and wrote the first four
  batches of question generators.
- **Claude Code** (Anthropic) contributed generators, reviews, API runs and grading.
- **Codex and Claude Code** both contribute repository changes. Review records and
  Git history identify individual contributions.
- **External models** answered questions. Each Q2 record identifies its answering
  model. Q3 has used `gpt-6.2-sol` as a baseline stand-in, with additional
  Sonnet receipts appearing in the current batch. Consult each record and receipt
  for the actual answering model and result.

Every model that touched an answer is recorded in its file, and
`python -m tools disclosures` builds the model list the submission requires.

### The safeguards, used across all three parts

1. **Two independent solutions must agree.** In Q1 that is an analytical solution
   and a separate numerical one. In Q2/Q3 every question generator carries a
   symbolic solver and an independent numeric solver that must agree on 20 random
   variants before a question is created.
2. **An adversarial review.** A reviewer is told "this contains at least one error;
   find it," and checks the course's well-formedness criteria (a) to (e).
3. **A blind second solve.** A separate model solves each Q2/Q3 question from the
   question text alone, with no access to our answer key.
4. **Executable verification with tamper detection.** Each answer has a script that
   prints PASS or FAIL, and its record stores hashes of the inputs. Editing a
   question, answer or generator afterwards marks the record stale until re-verified.
5. **No fabrication.** Nothing is marked passed, verified or correct unless the check
   actually ran. Wrong replies are recorded, never re-rolled or hidden.

---

## Q1: Model as solver

**Goal:** all 147 problems correct (7 easy, 68 medium, 72 hard).

**How each problem was done:**

1. **Transcribe** the problem from a picture of the PDF page (never from the PDF's
   text layer, which scrambles math), then double-check it against the picture.
2. **Solve** it with an AI model and record the working.
3. **Check it a second way**, by a different method (usually Python with `scipy` or
   `control`), plus an adversarial red-team review.
4. **Write a verify script** that recomputes the answer and could fail.
5. **Mark it verified** only when all checks pass and agree.

We follow the 1st edition of Astrom and Murray, *Feedback Systems* (2008), because
the problem set's figure numbering matches it. Any answer that depends on a
textbook-specific constant must be checked against the book itself, not against a
model's memory.

All 147 records remain marked verified, with no flagged records. A complete rerun
passed all 147 verifier scripts using a 180-second per-script timeout after some
scripts exceeded the normal 60-second limit. Current record validation reports
six stale evidence hashes and six CRLF warnings following edits to Easy 5, Easy 6,
Medium 44, Hard 2, Hard 55 and Hard 71. Evidence binding and the final submission
rebuild remain pending.

The recent local review compared the main results of 67 saved blind replies and
made corrections to bounds, derivation details and submission wording. Easy 6's
explicit textbook citation was removed from its Final Answer. Medium 2 still
states both the literal sign ambiguity and the positive-gain convention.

Fresh API comparison attempts returned `credit_balance_exhausted`. Eight Medium
problems (13, 38, 51, 53, 58, 66, 67, 68) and all 72 Hard problems still lack fresh
blind API replies. The existing source-page review covers all 147 and discloses
prior exposure. Passing local scripts alone does not establish every proof or
interpretation in the submitted answers.

**Final safety nets:**
- `config/self_check_list_2026-11-22.md`: 33 problems for a human to re-solve by hand.
- `config/q1_api_crosscheck_2026-11-27/`: saved blind solver replies and failed
  request records. The planned second-stage API comparison has no verdicts yet.

---

## Q2: Model as student

The configured target of 200 has been exceeded. All 363 accepted pairs are selected
for submission, with 16 rejected records and no pending Q2 questions. Further work
focuses on question quality and diversity while developing Q3 generators.

**Pipeline:**

1. **Generate.** Each question comes from a small Python *generator* in
   `generators/<topic>/`. It renders the question text and contains two
   independent solvers. A question is only created if both solvers agree across
   20 variants. Each generator is used once. The course-prompt diversity audit
   checks the resulting set for near-duplicates.
2. **Review.** A hostile red-team review against criteria (a) to (e) and a blind
   solve from the question text alone. Ambiguous, out-of-scope or inconsistent
   questions are rejected and replaced, never quietly edited.
3. **Answer once.** The frozen question is sent once to the answering model in a fresh request. The reply is stored verbatim in
   `q2/raw/`, with a receipt in `logs/`.
4. **Grade and accept.** The reply's final answer is compared with the verified
   reference answer, and the grader's reasoning is recorded. Correct pairs receive
   a permanent ID (`Q2-001`, `Q2-002`, ...).

The selected 363 pairs span ten topic labels. The two largest labels each cover
48 questions. The course-prompt audit identified 18 questions in near-duplicate
clusters and passed all six rules.

**What we learned:** scope matters as much as correctness. Review rejected
questions that were really signals-and-systems (two-sided transforms, stand-alone
filters), questions with an ambiguous phrase ("on the root locus at this gain"),
and context sentences that sat inconsistently with the model. Each was replaced.

---

## Q3: Model as adversary

**Goal:** well-formed control questions that a mid-tier baseline model (the course
names "Claude Sonnet 5 or ChatGPT Sol, as of the start of the semester," single
shot, no tools) answers incorrectly.

The first 71 reviewed questions produced the following results.

| Style | Idea | Tested | Beat the stand-in |
|---|---|---|---|
| Single trap | One nonstandard detail that changes the textbook answer | 27 | 0 |
| Stacked traps | Two independent pitfalls in one question | 16 | 0 |
| Stated precision | Answers needing root-finding to 3-4 significant figures | 6 | 0 |
| Multiple deliverables | One setup, three required answers | 4 | 0 |
| Long exact computation | Routh special cases, residues, block reduction | 2 | 0 |
| Distractor context | True but unneeded context before the key data | 8 | 0 |
| Sandwich context | Unneeded context before and after the key data | 8 | 0 |

The first recorded proxy miss involved cancelling a common sensor drift. The local
Q3 set now contains one accepted question, with 14 further candidates in progress
(d102 through d115). Their generators cover hidden modes and cancellations,
delay margins, Nyquist tables, Routh special cases, signal-flow equations,
PI pole placement, nonlinear modeling, sensor lag and sampled dynamics.
The course grades against its own
baseline. Earlier candidates the stand-in solved can be reused in Q2 with
identical wording using `python -m tools gen reuse`.

The immediate work is to finish collecting and grading this batch, verify each
accepted question, and evaluate diversity before adding it to the submission.
Text descriptions of Nyquist data and signal-flow connections are already part
of the current generator work.

---

## Repository layout

| Path | Contents |
|---|---|
| `reference/` | Official course files, kept byte-identical (never edited). |
| `problems/` | Q1 problem statements, one file each, transcribed from page images. |
| `q1/` | Q1 answers, one file each, with the final answer, working and checks. |
| `verify/` | Verify scripts: `verify/<tier>/NN.py` for Q1, `verify/q2/`, `verify/q3/`. |
| `generators/` | Q2/Q3 question generators, grouped by topic. |
| `q2/items/`, `q3/items/` | One record per question: question, reference answer, labels, reviews, grade. |
| `q2/raw/`, `q3/raw/` | Verbatim model replies. |
| `q2/reviews/` | Batch reports and every red-team and blind-solve report. |
| `logs/` | API request and response receipts. |
| `config/` | Settings, conventions, audits and review notes. |
| `tools/` | The command-line helper (`python -m tools ...`). |
| `tests/` | Tests for the helper. |
| `build/` | Generated submission files (never hand-edited). |

Q1 numbering restarts per tier: medium problem 5 is `problems/medium/05.md`, and
its answer is `q1/medium/05.md`.

---

## Getting started

Requires Git and Python 3.11 or newer.

```powershell
git clone https://github.com/dpineroj/18370-llm-project.git
cd 18370-llm-project
python -m venv .venv
.\.venv\Scripts\Activate.ps1               # Mac/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python -m tools rasterize                   # page pictures of the problem PDF
pytest                                      # all tests should pass
```

If Windows blocks `Activate.ps1`, run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once.

API calls need an OpenAI key in the `OPENAI_API_KEY` environment variable. Never
commit a key or paste it into a file in this repository.

### Everyday commands

| Command | What it does |
|---|---|
| `python -m tools status` | Q1 progress summary. |
| `python -m tools validate --run-verify` | Checks every Q1 record and runs every verify script. |
| `python -m tools q2 status` / `q3 status` | Q2/Q3 counts by status. |
| `python -m tools q2 validate --run-verify` | Checks every Q2 record and runs its verify scripts. |
| `python -m tools q2 diversity` | Local estimate of the course diversity rules; also writes the official prompt input. |
| `python -m tools gen emit topic.slug` | Creates a question from a generator (once per generator). |
| `python -m tools gen reuse topic.slug` | Re-emits a Q3 question the baseline solved as a Q2 question. |
| `python -m tools q2 run-api dNNN` | Sends one Q2 question once to the answering model. |
| `python -m tools build-submission` | Rebuilds all sections and disclosures into the submission file. |
| `python -m tools disclosures` | Builds the list of models used. |

Add `--help` to any command for details.

---

## Submission rules we enforce

- Only the final answer is graded in Q1, and each answer commits to one result.
- All math is LaTeX: `$...$` inline, `$$` on its own line for displays.
- No images, links or headings in submitted answers or questions.
- Questions must satisfy the course's well-formedness criteria: (a) control content
  from this course, (b) self-contained, (c) exactly one correct answer, (d) clear
  about what is asked and in what form, (e) answerable in text.
- Single-shot only for Q2/Q3: one prompt, one reply, no follow-ups, no re-rolls.
- Model disclosure is required for every part.

---

## Technical reference

### Evidence gate

`config/conventions.md` sets source authority and mathematical defaults. A Q1
answer is `verified` only with a `double_checked` transcription and matching
SHA-256 digests of the problem text, parsed Final Answer and verify script.
`config/q1.yaml` also locks every file under `reference/`.

```powershell
python -m tools validate --run-verify                  # check evidence, run all verifiers
python -m tools validate --run-verify --bind-evidence  # refresh hashes after a reviewed change
```

Verifiers run in a process pool with a 60-second timeout each. Lint rejects
scripts with no checks or with literal `True` checks. The hashes do not cover
imported libraries, so re-run the verifiers after environment changes. Shared
numerical helpers are documented in `verify/_lib/README.md`.

### Q1 answer statuses

| Status | Meaning |
|---|---|
| `unsolved` | Not started. |
| `drafted` | Answered but not yet checked. |
| `verified` | Checked a second way, and it matched. |
| `flagged` | A check disagreed or something looks off. |
| `omitted` | Deliberately left out. |

### Writing a generator

A generator in `generators/<topic>/<slug>.py` defines `META` (labels, target
section, family), a `CONVENTIONS` dictionary whose keys appear word-for-word in the
question, `render(seed)`, `solve_symbolic` and `solve_numeric` (which must import
its numeric helper from `verify._lib`). Decimal answers use `META["sig_figs"]` and
are refused if the value sits near a rounding boundary; multi-part answers return
a tuple. See `generators/feedback/static_gain.py` for a minimal example. Never edit
an emitted generator except for a lint-only fix followed by re-binding evidence;
otherwise reject the record and write a new generator.

### Further reading

- `q2/README.md`: Q2/Q3 record format and workflow.
- `q2/reviews/`: batch reports and all review reports.
- `config/review_release_2026-11-18.md`: the Nov 18 corrections release.
- `q1_progress.md`: Q1 progress log.
