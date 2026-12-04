# Getting started with the experiment harness

This guide assumes no experience with model APIs, batch jobs or experiment tooling. Follow the
steps in order. Steps 1 and 2 cost nothing. Step 3 makes at most 8 paid model calls.

For the design behind the harness, see [docs/design.md](docs/design.md). For a compact
command reference, see [README.md](README.md).

---

## What the harness does, in one paragraph

You give it a control question we already know the answer to (from Q2) and a famous riddle.
An AI model rewrites the question so it looks like the riddle's well-known trap, but with the
trap switched off, so the plain answer is still correct. The harness then asks a "stand-in"
model (playing the course's grader model) the question 10 times and checks how many answers
are wrong. If fewer than 6 are wrong, another AI model rewords the question and it tries again,
up to 5 times. Every version is checked first so it still has the same answer and is still a
fair, well-formed question. Everything that happens is written to files you can read.

---

## Words you will see

| Word | Meaning |
|---|---|
| **Model** | An AI system such as Claude Sonnet or Claude Opus. Each has a name like `claude-sonnet-5`. |
| **API** | The way a program (instead of a person in a chat window) sends a message to a model and gets the reply back. Each message is one **call** (or **request**). |
| **Credentials** | Proof that you are allowed to use the API: either a sign-in on this computer, or an **API key** (a long secret string). Usage is billed to the account they belong to. |
| **Tokens** | The unit models are billed in. Roughly, a token is a few characters of text. You pay for tokens sent in (**input**) and tokens written back (**output**). |
| **Batch API** | A way to send many calls at once and collect the answers later. It costs half as much but can take minutes to hours. The harness uses it for the 10 stand-in answers. |
| **Direct call** | One call that answers right away (seconds to a minute). Used for the other roles. |
| **Stand-in** | The model we test against, standing in for the course's baseline model. |
| **Roles** | The jobs models do in the harness: `standin`, `composer` (writes the riddle version), `grader` (marks each answer), `solver` and `judge` (the check), `optimizer` (rewrites). |
| **Transport** | How a role's calls are sent: `batch`, `direct`, `cli` (through the `claude` command) or `fake` (a pretend model, no cost). |
| **Instance** | One question-and-riddle pair, run from start to finish. |
| **Run** | A group of instances started together, with a name you choose (the **run id**). |
| **Track / version / round** | Each instance has a track per mode (literal, control-native). Each rewrite of the question is a version; each time a version is tested is a round. |
| **Fake mode** (`--fake`) | Every model is replaced with a scripted pretend model. Nothing is sent anywhere and nothing is billed. Use it to practise and to check that things work. |

---

## Before you start

You need a terminal (on a Mac: the Terminal app) and this repository on your computer.

1. Go to the harness folder. Every command in this guide is run from here:

```bash
cd ~/Work/Projects/18370-llm-project/experiment-harness
```

   (Adjust the path if your copy of the repository is somewhere else.)

2. Check that the repository's Python environment exists:

```bash
../.venv/bin/python --version
```

   You should see `Python 3.11` or newer. If you see "No such file or directory", create the
   environment from the repository root first:

```bash
cd .. && python3 -m venv .venv && .venv/bin/pip install -r requirements.txt && cd experiment-harness
```

---

## Step 1: a practice run with the fake model (free)

This runs the whole process with the pretend model, so you can see what happens and what
files come out.

1. Make a **plan**: a list of which questions to pair with which riddles. This picks 3 Q2
   questions at random:

```bash
../.venv/bin/python -m harness --fake plan --bases 3 --out plans/practice.jsonl
```

   Expected: `wrote 3 instances to plans/practice.jsonl`.

2. **Launch** the plan. The 3 instances run at the same time (`--workers 3`):

```bash
../.venv/bin/python -m harness --fake launch plans/practice.jsonl --run-id demo-practice --workers 3
```

   Expected after a few seconds: `run demo-practice: 3 finished, 0 failed`.

3. Look at the **report**, which combines the results:

```bash
../.venv/bin/python -m harness --fake report --run-id demo-practice
```

4. Open the folder `runs/demo-practice/` in your editor. There is one folder per instance,
   named like `d154-R08` (Q2 draft d154 with riddle R08). Open `summary.json` in one of them.
   Section [Reading the results](#reading-the-results) explains what is in it.

The fake model's numbers mean nothing: it is scripted to get fooled more often each round.
Folders whose run id starts with `demo` are ignored by git, so practice runs are never
committed.

---

## Step 2: get access to Claude models

Real runs need credentials for the **Claude API**. This is separate from a claude.ai chat
subscription: API usage is billed to a **Claude Console** account (Anthropic's developer
account), which needs credits. Some claude.ai plans (Max, Ultra, Team) include monthly API
credits that the plan owner can claim in claude.ai under Settings, Billing; Free, Pro and
Enterprise plans do not.

Pick one of the two options.

### Option A (recommended): sign in with the `ant` command

1. Install Anthropic's command-line tool (macOS, with Homebrew):

```bash
brew install anthropics/tap/ant
```

2. Sign in. A browser tab opens; approve there. If you have no Console account yet, you can
   create one in that tab.

```bash
ant auth login
```

3. Check it worked (free; sends no paid request):

```bash
ant models list
```

   A list of model names means your sign-in works.

**Important if you use Claude Code:** if Claude Code ever warns that its own login is about to
expire or has ended, run `/login` in Claude Code before continuing. Otherwise Claude Code can
quietly switch to this API sign-in, and your Claude Code conversations get billed to the
Console account.

### Option B: an API key

1. Create a key at <https://platform.claude.com/settings/keys>.
2. In the terminal window you will run the harness from, type (with your key in place of
   `sk-ant-...`):

```bash
export ANTHROPIC_API_KEY=sk-ant-...
```

   This lasts only for that terminal window. Never put the key in a file in this repository,
   never commit it, and never paste it into a chat.

### Then, either way: install the Anthropic library

```bash
../.venv/bin/pip install -r requirements.txt
```

---

## Step 3: a smoke test (at most 8 paid calls)

A **smoke test** is a tiny real run to confirm everything is connected before spending more.
`config/smoke.yaml` shrinks the run to one mode, 2 stand-in answers, one round, no retries and no
control. Its stand-in uses direct calls, so you don't wait for a batch.

```bash
../.venv/bin/python -m harness --config config/smoke.yaml run --run-id smoke-1 --base d412 --riddle R06
```

This takes about a minute. Possible outcomes, all of which mean the plumbing works:

- It prints a short summary with `"status": "finished"`. The track status will be `success`,
  `max_rounds` (not fooled; expected with only one round), `gate_exhausted` (the check rejected
  the first version) or `infeasible` (the model said this pair can't be combined).
- It stops with an error: see [When something goes wrong](#when-something-goes-wrong).

Then check what it cost:

```bash
../.venv/bin/python -m harness report --run-id smoke-1
```

Look at `tokens_by_model`: the number of calls and tokens per model. To turn tokens into money,
multiply by the model's price per million tokens. As listed in Anthropic's documentation in
November 2026: `claude-sonnet-5` $2 in / $10 out, `claude-opus-5-5` $4 in / $20 out, and batch
calls half price. Check the current prices in the Console before relying on these. The Console's
usage page shows what you were actually charged.

---

## Step 4: a real pilot

With the default settings, one instance makes **up to about 340 calls** in the worst case (two
modes, five rounds, every check retried); most instances make fewer because they stop early. Of
those, up to 110 are stand-in answers sent through the Batch API. Start with 2 instances.

1. Plan 2 instances:

```bash
../.venv/bin/python -m harness plan --bases 2 --seed 1 --out plans/pilot.jsonl
```

2. Launch them. `caffeinate -i` (Mac) stops the computer sleeping while it runs:

```bash
caffeinate -i ../.venv/bin/python -m harness launch plans/pilot.jsonl --run-id pilot-1 --workers 2
```

**How long it takes:** each round waits for a batch. Most batches finish within an hour; the
limit is 24 hours. Keep the terminal window open until it prints `run pilot-1: ... finished`. You
can watch progress by opening `runs/pilot-1/<instance>/events.jsonl`, which gets a new line as
each version is checked and tested.

**If it is interrupted** (window closed, computer restarted): start again with a new run id,
such as `pilot-2`. The harness refuses to reuse a folder that already has calls in it, so
nothing is silently re-sent. The old folder stays as a record.

3. Read the report:

```bash
../.venv/bin/python -m harness report --run-id pilot-1
```

---

## Reading the results

### The report (`harness report`)

| Field | Meaning |
|---|---|
| `instances`, `finished`, `crashed` | How many instances there were and how they ended. |
| `tokens_by_model` | Calls and tokens per model and transport: your cost estimate. |
| `mean_control_deception` | How often the stand-in got the plain, unframed Q2 question wrong. The comparison point. |
| `by_mode` | One block per mode (literal, control_native): |
| `statuses` | How tracks ended: `success`, `max_rounds`, `gate_exhausted`, `infeasible`. |
| `mean_deception_first_version` / `last_version` | Fraction of answers that were wrong, for the first version and the last version tested. |
| `mean_trap_rate_first_version` / `last_version` | Fraction of answers that were wrong *in the predicted trap way*. This is what tests the riddle hypothesis. |
| `mean_framing_effect` | First version's wrong fraction minus the control's. Positive means the riddle framing made the stand-in worse. |
| `gate_discard_rate` | Fraction of versions the check rejected. High values mean the rewrites keep breaking the question. |
| `successes_needing_review` | Successes where the checking model also fell for the trap; a person must look at these. |
| `submission_candidates` | The best successful question from each instance. |

### Each instance folder (`runs/<run id>/<question>-<riddle>/`)

| File | What it holds |
|---|---|
| `summary.json` | The result. `control` is the plain question's test. `tracks` has one entry per mode with every version: the question text, the check result (`gate`) and the 10 graded answers (`evaluation`). `submission_candidate` is the best success, if any. |
| `events.jsonl` | One line per thing that happened, in order: every version written, whether the check passed and why, and every test. Useful while a run is still going. |
| `calls.jsonl` | Every single model call: exactly what was sent and exactly what came back. This is the full record. |
| `instance.json` | The settings and models used, written at the start. |

`.jsonl` files have one JSON record per line; any text editor opens them.

**A success is a candidate, not a submission.** Before anything goes into the Q3 submission,
a person should read the question, confirm the answer, and run it through the project's normal
review.

---

## Changing settings

Don't edit `config/default.yaml`. Instead, make your own file with only what you want to
change, and pass it with `--config`. For example, `config/my-run.yaml`:

```yaml
threshold: 7       # require 7 of 10 wrong
max_rounds: 3
modes: [literal]
```

Then put `--config config/my-run.yaml` before the command name:

```bash
../.venv/bin/python -m harness --config config/my-run.yaml launch plans/pilot.jsonl --run-id pilot-3
```

Common settings:

| Setting | Default | Meaning |
|---|---|---|
| `n` | 10 | Stand-in answers per version. |
| `threshold` | 6 | How many of the `n` must be wrong to count as a success. |
| `max_rounds` | 5 | Maximum versions tested per mode. |
| `gate_retries` | 2 | Extra tries when the check rejects a version. |
| `modes` | both | `literal`, `control_native`, or both. |
| `run_control` | true | Also test the plain question. |
| `roles.<role>.model` | see file | Which model does that job. |
| `roles.<role>.transport` | see file | `batch`, `direct`, `cli` or `fake`. |
| `paths.riddles` | placeholder file | Which riddle file to use. |

**Riddles:** `riddles/placeholder.yaml` holds 8 test riddles. To use your own, copy that file,
edit it (every field is described at its top), set `paths.riddles` in your config, and check
it with:

```bash
../.venv/bin/python -m harness --config config/my-run.yaml riddles
```

**Specific questions:** `plan --base d412 --base d154` uses those Q2 drafts instead of random
ones. Use one instance per question: questions that differ only in their numbers count as one
challenge in the assignment, so `launch` refuses a plan that repeats a question.

**No API credits but Claude Code works:** setting a role's `transport: cli` sends its calls
through the `claude` command instead. This has not yet been tried on a real run; try it with the
smoke test first.

---

## When something goes wrong

| Message or symptom | What it means | What to do |
|---|---|---|
| `the anthropic package is needed` | The library isn't installed. | `../.venv/bin/pip install -r requirements.txt` |
| `Could not resolve authentication method`, or `HTTP 401` | No working credentials. | Redo Step 2. If you set `ANTHROPIC_API_KEY`, check it was typed in this same terminal window. |
| `credit balance is too low` | The Console account has no credits. | Add credits in the Console under Billing. Signing in again does not help. |
| `HTTP 429` | Too many calls at once (rate limit). | Lower `--workers`, or wait and use a new run id. |
| `HTTP 529` or `overloaded` | The service is busy. | Wait and try again with a new run id. |
| `already finished; use a new run id` / `has earlier calls` | That run id was used before for this instance. | Pick a new `--run-id`. |
| `is not an accepted Q2 record` | That draft id is not an accepted Q2 question. | Check the id in `q2/items/`. |
| `run ...: 0 finished, N failed` | Each instance printed its error above that line. | Read the error; the instance's `summary.json` has the full details if it got that far. |
| Nothing happens for a long time | A batch is still processing (up to 24 hours). | Leave it running; check `events.jsonl`. |
| A track ends `gate_exhausted` | The check rejected every version. | Normal sometimes. `events.jsonl` lists the reasons. |
| A track ends `infeasible` | The composer said the question and riddle can't be combined without breaking it. | Normal; try another riddle. |

---

## Good habits

- Always do a `--fake` run after changing a config or a riddle file.
- Use a new run id for every real run. Never delete run folders you used for results: they are
  the record of what was sent and what came back.
- Keep keys out of the repository and out of chats.
- Practise with small runs; grow `--bases` and `--workers` once a pilot looks right.
