# LLMs in the Control Loop

Team **claude fc**'s project for 18-370 *Fundamentals of Control* (CMU, Fall 2026).
We used large language models three ways: as a **solver** for a 147-problem set,
as a **student** answering control questions we wrote, and as an **adversary
target**, writing questions that a mid-tier model gets wrong.

Every number we submitted had to survive two independent solutions, an
adversarial review and an executable check, because the course takes a point
off for every malformed question.

![How the whole system fits together: course inputs, the three pipelines, shared machinery and the submission build](docs/pipeline/overview.svg)

## Final submission (December 9, 2026, revised)

| Part | Task | Submitted | Course threshold |
|---|---|---|---|
| **Q1** Model as solver (25 pts) | Answer the assigned problem set | **147 / 147** answers, all verified | 80 |
| **Q2** Model as student (30 pts) | Our questions with a model's correct, single-shot answer | **458** question–answer pairs | 60 |
| **Q3** Model as adversary (45 pts) | Well-formed questions the baseline model answers wrongly | **61** questions | 30 |

The submitted file is [`submission_claude_fc.md`](submission_claude_fc.md).
Pre-submission checks on that exact file:

- **Format:** template headings and field labels intact, all IDs unique and in order,
  no images or links. All three validators report 0 errors (Q1 147 records,
  Q2 632, Q3 290).
- **Course scope (criterion (a)):** every Q2 and Q3 question was checked against the
  class syllabus, the official topic list and the assigned problem set
  ([`config/scope_audit_2026-12-09/`](config/scope_audit_2026-12-09/decision.md)).
  44 Q2 and 2 Q3 questions on untaught topics (mostly nonlinear and time-varying
  systems) were withdrawn, then 35 easy numeric Q2 questions to keep the task-type mix
  balanced.
- **Diversity (official course prompt):** Q2 PASS in 2 of 2 runs on the final 458
  (Claude Opus 5.5; GPT-5.4 credits had run out). Q3 PASS in 2 of 3 GPT-5.4 runs; the failing run found too many near-duplicate Nyquist-table questions.
- **Well-formedness:** an independent GPT-5.4 audit passed every Q2 question. For
  Q3 it flagged 9 of 66. Neutral adjudication withdrew one and completed one
  answer key; the rest stood.

The course grades correctness and runs its own baseline, so these are our checks,
not the grade.

---

## How we worked

The two of us made the decisions. Two coding agents, **Claude Code** (Anthropic)
and **Codex** (OpenAI), wrote most of the tooling, generators, solutions and
reviews. Other models answered and reviewed questions. Every model that touched
an entry is recorded in that entry's file, and `python -m tools disclosures`
builds the model list the submission requires.

### Five safeguards used everywhere

1. **Two independent solutions must agree:** an analytical solution plus a
   different numerical route, or two solvers inside a question generator that
   must agree on 20 random variants.
2. **Adversarial review.** The reviewer is told "this contains at least one error;
   find it" and checks the course's well-formedness criteria: (a) course control
   content, (b) self-contained, (c) exactly one correct answer, (d) clear about what
   is asked, (e) answerable in text.
3. **Blind second solve.** A separate model solves the question from its text
   alone, without our answer key.
4. **Verify scripts with tamper detection.** Each answer has a script that prints
   PASS or FAIL, using checks that could actually fail, and its record stores
   SHA-256 hashes of the inputs. Editing a sealed question, answer or script makes
   the record stale until it is re-verified.
5. **No fabrication.** Nothing is marked passed or correct unless the check ran.
   Wrong model replies are recorded, never re-rolled or hidden.

---

## Q1: Model as solver

![Q1 pipeline](docs/pipeline/q1.svg)

Each problem was transcribed from an image of the PDF page, never from the PDF's
text layer, which scrambles math. Each was solved twice (A analytical, B numeric
in Python), attacked by a red team and checked by a verify script before it
counted.

**The trap we learned to avoid:** model memory is not a source. Every agent
"remembered" the same Ziegler–Nichols constants. The problem set follows the 1st
edition (2008) of Åström & Murray, *Feedback Systems*, which we identified from
its figure numbering, so any textbook-specific table or constant was checked
against that edition's rendered page. The course staff also changed details from
the textbook versions, so every problem was solved exactly as written.

- Problems: `problems/<tier>/NN.md`. Answers: `q1/<tier>/NN.md`. Verifiers:
  `verify/<tier>/NN.py`.
- Tiers restart their numbering (7 easy, 68 medium, 72 hard), so submission
  headings are `### 1.N.easy`, `### 1.N.medium` and `### 1.N.hard`.

## Q2: Model as student

![Q2 pipeline](docs/pipeline/q2.svg)

Each question comes from a small Python **generator** (`generators/<topic>/`)
containing a symbolic solver and an independent numeric solver. A question is
created only if the two agree on 20 variants. It is then frozen, reviewed (red
team plus blind solve), sent **once** in a fresh conversation, and graded against
the verified reference answer. The reply is stored verbatim in `q2/raw/`.

The 458 accepted answers came from Claude Sonnet 5.5 (230), gpt-6.2-astra (156),
GPT-6.2 Sol (63) and GPT-4.1 (9). New candidates were screened with the official
diversity prompt before acceptance, so no topic or difficulty label could take
over the set.

**What we learned:** scope matters as much as correctness. Review rejected
questions that were really signals-and-systems questions, questions with one
ambiguous phrase, and context that conflicted with the model.

## Q3: Model as adversary

The course baseline is "a mid-tier general-purpose model … single-shot with no
tools." Our stand-in was **Claude Sonnet 5 with extended thinking off**. A
question qualified when the stand-in was wrong on at least 2 of 3 tries. Every
qualifier then went through the same review as Q2: red team, blind solve by a
stronger model, and an independent check script for the reference answer.

The final 61 come from two sources:

| Source | Count | Where |
|---|---|---|
| Generator-based questions (original pipeline, [diagram](docs/pipeline/q3.svg)) | 9 | `q3/items/` |
| Hard-question bank and targeted authoring rounds 2–4 | 52 | `q3/proof_bank/`, `q3/round2..4/` |

Selection and hash pins: `q3/proof_bank/submission_selection.json`. Final checks:
`q3/reviews/final_2026-12-09/SUMMARY.md`.

**What we learned:**
- **Single tricks fail.** Across the first 71 reviewed questions, none of the
  styles beat the stand-in: one nonstandard detail, stacked pitfalls,
  high-precision root finding, distractor context. What did work was long exact
  reasoning chains, such as Nyquist encirclement counts from tabulated data, hidden
  cancellations and multi-step derivations, where one slip changes the final
  answer.
- **Diversity fights difficulty.** The questions the baseline misses tend to
  cluster in one difficulty label. A fifth authoring round made the official
  diversity check *worse* and was reverted; the trial is kept in `q3/round5/`.

---

## Repository layout

| Path | Contents |
|---|---|
| `submission_claude_fc.md` | The submitted file. |
| `reference/` | Official course files, kept byte-identical (hash-locked). |
| `problems/`, `q1/`, `verify/` | Q1 transcriptions, answers and verify scripts. |
| `generators/` | Q2/Q3 question generators, grouped by topic. |
| `q2/items/`, `q2/raw/`, `q2/reviews/` | One record per Q2 question, verbatim replies, review reports. |
| `q3/` | Q3 records, the question bank, authoring rounds, reviews and notes. |
| `experiment-harness/` | Loop that rewords and re-screens Q3 drafts against the stand-in. |
| `config/` | Conventions, course rubric settings, audits and review notes. |
| `tools/`, `tests/` | The `python -m tools` command line and its tests. |
| `docs/pipeline/` | The pipeline diagrams (`make_diagrams.py` redraws them). |
| `CLAUDE.md`, `AGENTS.md` | Standing rules given to the coding agents. |
| `q1_progress.md` | Q1 working log. |

---

## Reproducing the checks

Requires Python 3.11 or newer.

```powershell
git clone https://github.com/dpineroj/18370-llm-project.git
cd 18370-llm-project
python -m venv .venv
.\.venv\Scripts\Activate.ps1              # macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python -m tools rasterize                  # page images of the problem PDF
pytest
```

| Command | What it does |
|---|---|
| `python -m tools validate --run-verify` | Checks every Q1 record and runs all 147 verify scripts. |
| `python -m tools q2 validate --run-verify` | The same for Q2. |
| `python -m tools q3 validate` | Checks the Q3 records. |
| `python -m tools q2 diversity` / `q3 diversity` | Local diversity estimate; writes the official-prompt input to `build/`. |
| `python -m tools build-submission` | Rebuilds the submission from the records into `build/` (team header left blank). |
| `python -m tools disclosures` | Lists every model used. |

Add `--help` to any command for details. Calls to a model API need
`OPENAI_API_KEY` or `ANTHROPIC_API_KEY` in the environment. Never commit a key.

More detail: [`q2/README.md`](q2/README.md) covers the Q2/Q3 record format, and
[`config/conventions.md`](config/conventions.md) the Q1 source and math
conventions.

## Team

David Pinero-Jacome and James Ashby, with Claude Code and Codex.
