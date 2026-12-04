# Q3 experiment harness

Takes an accepted Q2 question (verified answer) and a logic riddle, frames the question so it
resembles the riddle's memorized trap with the trap defused, and rewords it against a stand-in
baseline until enough replies are wrong. Design and rationale: [docs/design.md](docs/design.md).

The riddle bank in `riddles/placeholder.yaml` is **placeholder test data**. Replace it before
drawing conclusions.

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
      the defusing statement (or declares the pair infeasible).
   2. **Gate:** given values unchanged (mechanical), defusal quote present, independent solve
      reaches the verified answer, and a well-formedness judge passes (a)-(e). Failure means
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
