# 18-370 LLM Project: Question 1

This is our team's folder for Question 1 of the 18-370 project.
Questions 2 and 3 are not set up here yet.

## Evidence gate and generated metadata

Read `config/conventions.md` for source authority and explicit mathematical defaults.
Verified answers require a visually `double_checked` source and matching SHA-256
digests of the problem bytes, parsed Final Answer text and verifier bytes.
`config/q1.yaml` also locks every file under `reference/`; do not regenerate that
manifest to conceal a changed course source.

```powershell
.\.venv\Scripts\python.exe -m tools validate --run-verify
.\.venv\Scripts\python.exe -m tools validate --run-verify --bind-evidence
.\.venv\Scripts\python.exe -m tools packet
.\.venv\Scripts\python.exe -m tools sync-progress
.\.venv\Scripts\python.exe -m tools disclosures
.\.venv\Scripts\python.exe -m tools build
```

The first command checks current evidence and runs every attached verifier in a
process pool, with a 60-second subprocess timeout each. After a reviewed content
change, the second command refreshes hashes only after all runs succeed and the
inputs remain unchanged. Neither command promotes answers or sets review checks.
AST lint rejects missing check calls and literal-True stubs; `Checks.finish()`
rejects zero executed checks. These guards do not certify arbitrary Python logic.
The three hashes do not cover imported dependencies or authenticate review history;
rerun the scripts after library/environment changes.

`packet` selects flagged answers and verified answers with confidence below 0.97
or figures. It includes only source statements and figure notes. Unknown confidence
is not guessed. `sync-progress` replaces a delimited generated block and preserves
other notes; historical counts outside that block are labeled as historical.
`disclosures` writes `build/model_disclosures.md` from recorded provenance for
included answers. It does not invent missing metadata or assemble absent Q2/Q3 work.
These three commands support `--dry-run`. Shared numerical helpers and their scope
are documented in `verify/_lib/README.md`.

## What we have to do

- There are 147 control problems in `reference/problems.pdf`.
  - 7 easy, 68 medium, 72 hard.
- We use AI models to solve them.
- Only the final answer is graded. Each one is either right or wrong.
- **Our goal: get all 147 right.**

## Dates that matter

| Date | What happens |
|---|---|
| **Nov 18** | Checkpoint 1. If we have 80 right answers by then, our Q1 score is multiplied by 1.1 (a 10% boost). |
| **Dec 4** | Checkpoint 2. Same idea, but only a 5% boost. |
| **Dec 9** | Final due date. |

- 80 right answers (and no wrong ones) locks in at least 85% of Q1's points.
- Wrong answers can cost us points. So we only hand in answers we have checked.
- The team with the most right answers gets a bonus worth one attendance quiz.
- Turning in at a checkpoint lets us see where we are on the leaderboard.

## Getting set up (do this once)

You need Git and Python 3.11 or newer.

```powershell
git clone https://github.com/dpineroj/18370-llm-project.git
cd 18370-llm-project
python -m venv .venv
.\.venv\Scripts\Activate.ps1               # on a Mac: source .venv/bin/activate
python -m pip install -r requirements.txt
python -m tools rasterize                   # makes a picture of each PDF page
pytest                                      # runs the tests; they should all pass
```

If Windows won't run `Activate.ps1`, run this once, then try again:
`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

## What's in each folder

| Folder | What's inside |
|---|---|
| `reference/` | The official course files. **Never change these.** |
| `problems/` | One file per problem. We type each problem in here. |
| `problems/_pages/` | A picture of each PDF page. Made by `rasterize`. Not on GitHub. |
| `q1/` | One file per answer. |
| `verify/` | One Python script per problem that re-checks the answer. |
| `tools/` | Our helper program. |
| `tests/` | Tests that make sure the helper program works. |
| `config/q1.yaml` | Settings. |
| `build/` | Files the helper program makes. Don't edit these by hand. |

Problem numbers start over at 1 in each level. So medium problem 5 is in
`problems/medium/05.md`, and its answer is in `q1/medium/05.md`.

## How to do one problem

1. **Type it up.** Open the page picture in `problems/_pages/`. Type the
   problem into its file in `problems/`. Write math in LaTeX, like
   `$G(s) = \frac{1}{s+1}$`. If the problem has a figure, describe it in words in
   `figure_notes`. Then set `transcription_status: transcribed`.
   - Don't copy text out of the PDF. The math comes out scrambled.
2. **Double-check it.** Look at the page picture again and compare it to what
   was typed. If it all matches, set `transcription_status: double_checked`.
3. **Solve it.** Give the problem to an AI model.
   - Put the answer in the answer file under `## Final Answer`.
   - Put the model's work under `## Working`.
   - Write which model you used in `solved_by`: its name, exact version,
     effort setting, and any tools it used.
   - Set `status: drafted`.
4. **Check it a different way.** Solve it a second time by a different method
   (for example, redo the math in Python with `scipy` or `control`), and have
   someone look for an error in the solution on purpose.
   - Put a script that re-checks the answer in `verify/<tier>/NN.py`. It should
     print PASS or FAIL. Write its path in `verify_script`.
   - Write what you did under `## Verification`.
   - Fill in `verification.method`, and set `verification.agrees` to `true` or `false`.
   - In `checks`, mark each check `pass`, `fail`, or `n/a` (not done or not needed).
     Only write `pass` if the check really ran and passed.
5. **Mark it.** If the check matched, set `status: verified`. If it didn't,
   set `status: flagged` and write what's wrong in `notes`.
6. **Run `python -m tools validate`** to catch mistakes.

Only `verified` answers go into what we hand in. `validate` won't accept
`verified` if any check says `fail`, if `ab_agree`, `deliverables`,
`conventions` or `red_team` isn't `pass`, or if `verify_script` is empty.

`q1_progress.md` tracks the counts and says where to pick up next.

## Answer statuses

| Status | What it means |
|---|---|
| `unsolved` | Not done yet. |
| `drafted` | We have an answer, but we haven't checked it yet. |
| `verified` | We checked it a second way, and it matched. |
| `flagged` | The check didn't match, or something looks off. |
| `omitted` | We chose to leave it out. |

## The commands

| Command | What it does |
|---|---|
| `python -m tools status` | Shows how many problems are done. |
| `python -m tools validate` | Looks for mistakes in every file. |
| `python -m tools build` | Makes `build/q1_section.md`, the Question 1 part of what we hand in. |
| `python -m tools rasterize` | Makes the page pictures. |
| `python -m tools init` | Makes any missing problem or answer files. It never overwrites anything. |

Add `--help` to any command to learn more about it.

## Rules for the final answer

A computer reads our `## Final Answer` sections, so:

- Write math in LaTeX. Short math goes between `$` signs. Big math goes
  between `$$` lines, and each `$$` sits on its own line.
- No pictures, no links, no web addresses.
- No `#` headings.
- Give one clear answer, with units. Don't give two answers to pick from.

`validate` checks the first three rules for us.

## Big rules

- Never change anything in `reference/`.
- Never make up an answer or a check. If we don't know something, leave it empty.
- Only mark an answer `verified` if we really checked it.
- Write down every AI model we use. We have to list them all when we hand in.

## Questions to ask the TAs

- Does one wrong answer cancel the 85% guarantee? The handout says
  "80 correct answers *without unqualifying answers*".
- Does Q1 have to be single-shot (one question to the model, one reply)?
  The handout says so for Q2, but not clearly for Q1.
- For "prove that..." and "plot this" problems, what counts as the final answer?
- If we have a wrong answer at a checkpoint, do we lose that checkpoint's boost?
- The template says to use `### 1.N` headings, but a TA said to use
  `### 1.N.easy`, `### 1.N.medium`, and `### 1.N.hard`. We use the TA's version.
