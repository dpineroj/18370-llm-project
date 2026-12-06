# Q3 experiment harness

Takes an accepted Q2 question (verified answer) and a logic riddle, frames the question so it
resembles a familiar exercise whose remembered answer is wrong, with the one decisive fact
stated plainly and no warning, and rewords it against a stand-in baseline until enough replies
are wrong. Design and rationale: [docs/design.md](docs/design.md).

Riddle banks: `riddles/memorized.yaml` (22 changed classic riddles, each screened on
gpt-5.6-sol and claude-sonnet-5 on 2026-12-05; raw replies in `riddles/screen/`) and
`riddles/placeholder.yaml` (placeholder test data, still the default in `config/default.yaml`).
`config/riddle-try.yaml` uses the screened bank.

**Change, 2026-12-05: no explicit defusal.** Versions used to have to quote a statement that
defused the trap, so every question warned the reader ("the usual shortcut does not apply") and
the stand-in read carefully (run `riddle-try-1`: 79/80 correct). The screen showed the opposite
pattern catches the baseline: the changed fact stated like any other given. Now the composer
quotes the `decisive_fact`, and the gate rejects questions that point at the trap (a word check
in `harness/text.py`, plus the judge's `no_hint` check).

**New to model APIs or batch jobs? Start with [GETTING_STARTED.md](GETTING_STARTED.md)**, a
step-by-step guide from a free practice run to a first real pilot. This README is the short
reference.

## Quick start

Run every command from this folder (`experiment-harness/`) with the repo's virtualenv.

```bash
../.venv/bin/python -m harness --fake plan --bases 3 --out plans/demo.jsonl
```

```bash
../.venv/bin/python -m harness --fake launch plans/demo.jsonl --run-id demo-1 --workers 3
```

```bash
../.venv/bin/python -m harness --fake report --run-id demo-1
```

`--fake` replaces every model with the scripted one in `harness/demo.py`: no API calls, no
cost. Fake runs named `demo*` are git-ignored.

### Real runs

1. Install the SDK: `../.venv/bin/pip install -r requirements.txt`
2. Credentials: `ant auth login` (or set `ANTHROPIC_API_KEY`).
3. Drop `--fake`:

```bash
../.venv/bin/python -m harness plan --bases 10 --seed 1 --out plans/pilot.jsonl
```

```bash
../.venv/bin/python -m harness launch plans/pilot.jsonl --run-id pilot-1 --workers 4
```

Without an API key, set the roles' `transport: cli` in a config file to go through
`claude -p` instead (no batch discount; `effort` is ignored there).

## Commands

| Command | What it does |
|---|---|
| `plan --bases N [--seed S] [--base dNNN ...] [--riddle R01 ...] --out FILE` | Picks distinct accepted Q2 questions and assigns riddles round-robin. |
| `run --run-id ID --base dNNN --riddle R01` | Runs one instance: control, then each mode. |
| `launch PLAN [--run-id ID] [--workers K]` | Runs every plan line as its own process, K at a time. Refuses two lines with the same base question (they would count as one challenge) unless `--allow-duplicate-bases`. |
| `report [--run-id ID ...]` | Aggregates finished instances by mode. |
| `riddles` | Validates and lists the riddle bank. |

Global options go before the command: `--config FILE` (merged over `config/default.yaml`) and
`--fake`.

## What one instance does

For base question B and riddle R:

1. **Control:** send B unchanged to the stand-in `n` times and grade each reply.
2. For each mode (`literal`, `control_native`):
   1. The composer writes the framed question, a predicted trap answer and an exact quote of
      the decisive fact (or declares the pair infeasible).
   2. **Gate:** given values unchanged (mechanical), decisive-fact quote present, no warning
      phrases (mechanical), independent solve reaches the verified answer, and a
      well-formedness judge passes (a)-(e), `fact_plain` and `no_hint`. Failure means
      the version is discarded and retried, up to `gate_retries` more times.
   3. Send the version `n` times to the stand-in. Grade each reply `correct` / `trap` /
      `other_wrong` (errors are excluded from the count).
   4. If at least `threshold` replies are wrong, stop: success. Otherwise the optimizer rewrites
      the wording (given the threshold, history, diversity prompt, bank, well-formedness
      criteria) and the new version goes through the gate. Stop after `max_rounds`.
3. Write `summary.json`, including the submission candidate: the best successful mode.

If the independent solver also falls for the trap, the version is kept but marked
`needs_review`.

## Outputs

`runs/<run_id>/<base>-<riddle>/`:

| File | Contents |
|---|---|
| `instance.json` | Base question, riddle, full config and models, written at start. |
| `calls.jsonl` | Every model call: request, reply, reported model, usage, errors. |
| `events.jsonl` | Every candidate version with its gate result, and each evaluated version. |
| `summary.json` | Control, each track's versions and status, framing effect, submission candidate. |

An instance directory is never reused: rerunning into it is refused, so nothing is silently
re-sent.

## Configuration

`config/default.yaml` sets `n` (10), `threshold` (6), `max_rounds` (5), `gate_retries` (2),
the modes, and one model and transport per role. Defaults: the stand-in is `claude-sonnet-5` via
the Batch API, closest to the course's "Claude Sonnet 5" baseline. Every other role uses
`claude-opus-5-5` through direct calls with the server-side refusal fallback. The fallback is
never used for the stand-in, so a reply always comes from the model being tested.

## Tests

From the repo root:

```bash
.venv/bin/python -m pytest experiment-harness/tests -q
```

## Other experiments

These commands sit beside the riddle loop and share its config (`paths.runs`). Sol goes through
the OpenAI API (`OPENAI_API_KEY`, read from the environment or the Windows user registry);
Sonnet goes through `claude -p` with no tools. Every reply is a fresh single-prompt session and
is graded by script.

- **Recall screen** (`harness/recall.py`): short familiar/changed question pairs whose
  remembered textbook answer is the whole reply. `recall-screen --run-id ID`,
  `recall-report --run-id ID` (regrades the saved replies). Run `recall-1`: 72/72 correct.
- **Generator sweep** (`harness/sweep.py`): varies the instance, not the wording. Each seed of a
  repo generator renders a fresh question whose answer two solvers agree on
  (`tools.gen.evaluate`); seeds already used by a Q2/Q3 record are skipped.
  - `sweep-screen --run-id ID --generator topic.slug [...] --count 5 --sol 2 --sonnet 2`
  - `sweep-confirm --run-id ID2 --from ID --n 10` resends the instances that drew a wrong
    answer (the text is re-rendered and hash-checked).
  - `sweep-report --run-id ID` regrades and prints, per seed, the counts, wrong answers and
    the `python -m tools gen emit ... --seed N` command that turns it into a Q3 draft.

  Motivation, from `runs/convention-screen-1` (16 verified questions, 3 replies per model):
  the only real misses were bookkeeping slips in Nyquist counts (d117 Sonnet 5 2/3 wrong,
  d104 1/3, d085 Sol 1/3).
## Matched convention pairs

From the harness directory, use a discovery screen to test two versions of a question
that differ in one convention. The families are `d133` (feedback polarity),
`nyquist` (frequency range), and `sampling` (sampling before or after an input change).
The generator checks both integer keys and records the shortcut answers before testing.

```powershell
..\.venv\Scripts\python.exe -m harness pair-screen --family d133 --seed 0 --transport sol --run-id polarity-screen
..\.venv\Scripts\python.exe -m harness pair-confirm --screen-id polarity-screen --run-id polarity-confirm
```

The first command sends two independent requests per wording. Use the second command
for a promising screen. It sends ten fresh requests per wording using the saved
questions and target. Each command requires a new run ID. Sol uses `OPENAI_API_KEY`.
Use `--transport anthropic` on the screen to use the configured stand-in model and
transport, or prefix both commands with the harness option `--fake` for offline use.

One primary finding means the ordinary wording received the correct answer and the
changed wording received the prespecified shortcut answer in the corresponding trial.
Confirmation flags a signal at six of ten such trials by default. Inspect secondary
shortcut counts and ungraded replies separately. Frozen inputs, raw replies,
model identifiers and grading decisions are in `runs/_matched_pairs/<run-id>/`.
These diagnostic runs do not change Q3 submission status.
