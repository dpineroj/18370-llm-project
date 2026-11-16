# Implementation description: 18-370 LLM project

Review date: November 16, 2026.

**Snapshot note:** The detailed review below predates the subsequent execution
upgrades. The working tree now adds `tools/evidence.py`, `tools/sync.py`, strict
evidence/reference hashes, parallel verifier execution, generated metadata commands
and `verify/_lib/` helpers. See the README's evidence-gate section for current
commands and limitations, and `q1_progress.md` for current generated counts.
Statements below describing those features as absent document the earlier snapshot.

## Scope and source of this description

This description covers the local working tree at `C:\Users\david\Documents\18370-llm-project`, whose Git remote is `https://github.com/dpineroj/18370-llm-project.git`. Its checked-out commit is `2e5370ff63f8accbfd74f408e2ab79381f6111e6`. The working tree contains substantial uncommitted changes, including recent problem transcriptions, answer updates, standing rules, progress notes, and verification scripts. Those local changes are included in this description. The GitHub page could not be fetched during this review, so this is not a claim about the remote branch's current contents.

The review covered the project instructions, configuration, Python tooling, tests, problem transcriptions, populated answer records, verification infrastructure, and handoff documents. The assignment handout was read separately from the problem PDF. Existing problem transcriptions were used to understand the corpus; this review did not repeat the visual comparison of every transcription against the original PDF or independently re-solve all 147 problems. Historical solver and red-team activity is attributed to the records that describe it.

## 1. Objective and grading strategy

The repository implements the team's workflow for **Question 1, “The Model as Solver,”** of the Fall 2026 18-370 project. The goal is to use LLMs to solve all **147 assigned control-theory problems** correctly: 7 easy, 68 medium, and 72 hard. Question 1 is worth 25 points. Questions 2 and 3 exist in the official assignment and submission template, but their working directories and processing pipelines have not been implemented here.

Each Q1 problem is graded on its final answer, as correct or incorrect. The first operational target is **80 correct answers without unqualifying answers**, the handout's condition for guaranteeing 85% of Q1's points. The broader target remains all 147. The handout lists checkpoint deadlines of November 18 and December 4, 2026, at 23:59 Eastern, with respective multipliers of 1.1 and 1.05; the final deadline is December 9 at 23:59 Eastern. These incentives explain the repository's emphasis on reaching a verified threshold early while withholding questionable answers.

The corpus spans signal and system norms, modeling, nonlinear equilibria and linearization, state-space realizations, reachability and observability, Lyapunov analysis, transfer functions, time response, root locus, frequency response, internal and robust stability, sensitivity limitations, PID, feedforward, observers, Kalman filtering, coprime factorizations, and controller parameterizations. Some exercises require numerical simulation or plotting. The current metadata identifies 16 problems involving figures and 21 computational exercises.

The implementation treats correctness as a chain of evidence: obtain an accurate statement, identify what must be answered, solve it through independent routes, challenge the result, retain a reproducible check, and submit only the final answer after the record meets the release criteria.

## 2. Repository architecture and data flow

This is a local, file-based research workflow with Python support. It has no database, web application, model API client, or built-in agent scheduler. Model sessions and their orchestration occur outside the Python command-line tooling; the repository stores their resulting evidence and provides validation and assembly functions.

| Location | Responsibility |
|---|---|
| `reference/` | Official assignment handout, problem PDF, submission template, and diversity prompt. Standing rules require preserving these files byte for byte. |
| `problems/<tier>/NN.md` | One structured transcription per problem. |
| `problems/_pages/` | Generated PNG images of the problem PDF, used for visual transcription. |
| `q1/<tier>/NN.md` | One answer and its supporting evidence per problem. |
| `verify/<tier>/NN.py` | Executable checks of a proposed solution. |
| `verify/_check.py` | Shared check reporting and process exit behavior. |
| `tools/` | Configuration, schemas, filesystem operations, PDF rendering, and CLI. |
| `tests/` | Automated tests and fixtures for repository tooling. |
| `config/q1.yaml` | Tier counts, submission inclusion policy, raster resolution, and reporting thresholds. |
| `q1_progress.md` | Human-maintained progress, findings, unresolved issues, and resume instructions. |
| `cross_model_packet.md` | Answer-free prompts for independent review by another model. |
| `build/` | Generated submission material; excluded from Git and regenerated rather than edited. |
| `scratch/` | Ignored session work, intermediate solver material, and local review output. |

The intended flow is:

```text
Official problem PDF
    -> rendered page images
    -> transcription and visual double-check
    -> deliverables, twists, and convention analysis
    -> separate analytical and numerical solutions
    -> independent verification script and adversarial review
    -> recorded checks and explicit answer status
    -> whole-repository validation
    -> ordered Q1 submission section
```

Numbers restart in each tier. For example, medium problem 5 uses `problems/medium/05.md`, `q1/medium/05.md`, and normally `verify/medium/05.py`. Its submission identifier is `1.5.medium`. Including the tier in the identifier avoids collisions between three different problem 5s. Repository notes say the tier-qualified submission heading format was confirmed by a TA; the preserved official template still shows generic `1.N` placeholders.

## 3. Problem ingestion and transcription safeguards

The repository explicitly rejects copying problem statements from the PDF text layer because mathematical notation is lost or scrambled. `tools/rasterize.py` uses PyMuPDF to render each PDF page to a PNG, normally at the configured **300 DPI**. Page names are padded to at least two digits, such as `page-07.png`, with wider padding for larger documents.

Rendering skips existing images unless `--force` is requested. It checks that the PDF exists and accepts resolutions from 36 to 1200 DPI. Each page is first written to a `.partial.png` file and then renamed, reducing the chance that an interrupted run leaves a truncated image under its final filename. Dry runs report planned work without creating the output directory.

Each transcription has YAML metadata for `tier`, `number`, `source_page`, `has_figure`, `figure_notes`, `computational`, and `transcription_status`, followed by the problem statement. The transcription states are `todo`, `transcribed`, and `double_checked`. A figure is described in words, including signal names, junction signs, connections, and relevant captions. This is particularly important for feedback diagrams, where a mistaken sign or a missing feedforward block changes the solution.

The intended second pass compares the transcription against the rendered source. The progress notes also describe a blind second transcription for the remaining hard pages. A concrete example of careful figure handling is the distinction between Greek nu and Latin v in the basic feedback-loop diagrams, which records say was checked at 1200 DPI.

The validator rejects empty statements marked `transcribed` or `double_checked`. A missing figure description for a transcribed figure problem produces a warning. It validates page numbers as positive integers or null, but does not compare them to the PDF's actual page count. It also does not verify visual fidelity or require `double_checked` before allowing an answer to be marked verified. Those are procedural responsibilities.

## 4. Answer records and evidence model

Each answer is Markdown with a strict YAML frontmatter schema and exactly three second-level body headings, in this order:

```markdown
## Final Answer

## Working

## Verification
```

`Final Answer` contains the material eligible for submission. `Working` records the derivation, requested deliverables, changed assumptions, and solution routes. `Verification` records the checks and adversarial findings. Keeping these sections separate lets the team retain detailed evidence without automatically submitting all internal discussion.

| Metadata | Meaning |
|---|---|
| `id`, `tier`, `number` | Identity, checked against directory and filename. |
| `answer_type` | Numeric, symbolic, boolean, proof, design, computational, multi-part, or null. |
| `status` | `unsolved`, `drafted`, `verified`, `flagged`, or `omitted`. |
| `confidence` | Optional number from 0 to 1; a recorded judgment, without automated calibration. |
| `solved_by` | List of model runs, each with model name, version, effort setting, and tools. |
| `verification.method`, `verification.agrees` | Description of independent checking and whether it agreed. |
| `topics` | Free-text topic labels. |
| `twists` | Answer-changing details that could defeat textbook pattern matching. |
| `deliverables_count` | Number of separately requested outputs, or null. |
| `checks` | Named results, each `pass`, `fail`, or `n/a`. |
| `triage_rounds` | Nonnegative count of disagreement or failed-check resolution rounds. |
| `verify_script` | Path to the executable verification evidence. |
| `notes` | Ambiguities, corrections, source checks, and unresolved issues. |

Unknown and missing schema keys are errors. Types are checked explicitly: for example, Python booleans are excluded from integer and numeric fields even though `bool` subclasses `int`. Model versions must be strings or null, preventing a YAML numeric interpretation from silently changing a version identifier.

The tooling never promotes an answer to `verified`. A person or external model session must make that decision and record its basis. It also never fills in unknown confidence values, model runs, or verification results. These restrictions prevent initialization or a reporting command from manufacturing evidence.

## 5. Solving and independent verification workflow

The documented workflow starts with an orchestrator identifying all deliverables, differences from familiar textbook exercises, and the conventions that govern the answer. Examples of conventions include feedback sign, initial conditions, physical versus normalized time, gain-margin definition, units, and the exact meaning of stability.

Solver A develops an analytical solution. Solver B works separately through a different numerical or computational route. Methods in populated records include symbolic algebra paired with ODE simulation, closed-form pole calculations paired with eigenvalue sweeps, transfer-function algebra paired with direct numerical loop-equation solves, and symbolic coefficients paired with identification from simulated trajectories.

An independent verifier is intended to receive the problem and proposed answer without the solver's derivation, then write `verify/<tier>/NN.py`. This reduces the chance that it merely repeats the solver's reasoning. An adversarial reviewer is asked to search for an error under the premise that the solution contains at least one. That review also rechecks the deliverables and convention choices against the original problem, because two solvers can agree on an incomplete answer or share the same wrong assumption.

Disagreements and findings trigger correction and another check. `triage_rounds` and notes preserve that history. For design exercises, agreement means that the independent designs satisfy the same requirements; the controllers need not be identical. Medium 10 explicitly records this distinction.

The nine named checks are:

| Check | Intended failure mode |
|---|---|
| `ab_agree` | Independent solution routes disagree. |
| `deliverables` | A requested quantity, explanation, derivation, comparison, or numerical case is missing. |
| `twists` | A familiar textbook answer ignores a changed coefficient, hypothesis, input order, or other detail. |
| `conventions` | Feedback, normalization, definitions, source edition, or interpretation is inconsistent. |
| `limiting_cases` | The result fails an endpoint, scaling, special case, or asymptotic check. |
| `units` | Dimensions or reported units are inconsistent. |
| `red_team` | Adversarial review remains incomplete or found an unresolved error. |
| `type_specific` | The answer lacks the appropriate proof, counterexample, stability, simulation, or design check. |
| `cross_problem` | Related exercises expose inconsistent results. |

`n/a` means either not applicable or not run. The standing rules require `pass` only after the check actually ran. The schema does not encode role assignments, separate agent identities, session boundaries, or a state-transition history; it checks the resulting record.

## 6. The enforced verification gate

For an answer with `status: verified`, the validator requires:

1. A nonempty final answer and the required three-section body layout.
2. `verification.agrees: true`.
3. A nonempty `verification.method`.
4. No `fail` anywhere in the nine checks.
5. Explicit `pass` for `ab_agree`, `deliverables`, `conventions`, and `red_team`.
6. A nonempty `verify_script` path pointing to an existing file.

The other five checks may remain `n/a`, but may not be `fail`. Missing answer type or an empty model-run list on a verified answer generates a warning rather than a blocking error. A short final answer for proof, design, computational, or multi-part types also generates a warning; the configured threshold is 40 characters.

There are important limits to this gate. The tool does not execute the script, inspect whether it contains meaningful checks, or bind it to a hash of the current answer. It requires the `Verification` heading but does not require substantive text under that heading. It also does not automatically confirm that `deliverables_count` matches the question or that all requested deliverables appear in the final answer. These properties depend on the solving and review workflow.

Script paths are checked for file existence relative to the root; the implementation does not enforce the conventional `verify/<tier>/NN.py` location, a `.py` extension, or confinement inside the repository. The gate therefore enforces evidence-record structure and declared outcomes, while mathematical validity and evidence freshness require review and execution.

## 7. Executable mathematical checks

Verification scripts use NumPy, SciPy, SymPy, python-control, mpmath, and sometimes Matplotlib. The shared `Checks` helper records named boolean results, prints `PASS` or `FAIL` for each, and exits with code 1 if any recorded check failed or 0 otherwise. A script error also normally produces a nonzero process exit.

The scripts contain several complementary forms of evidence:

- Exact symbolic residuals, polynomial identities, Laplace transforms, ranks, and boundary factorizations.
- Independent ODE simulations and measured response quantities.
- Dense frequency and parameter sweeps, refined by root finding or optimization.
- Randomized tests with fixed seeds for repeatability.
- Counterexample and falsification searches for true/false claims.
- Negative controls that deliberately perturb a correct model or remove a hypothesis and require the check to detect the change.

Representative implementations illustrate the intended strength of the checks:

- **Easy 3:** derives the circuit from Kirchhoff's current law, checks observability rank and the PBH condition, compares indistinguishable trajectories, and verifies that mismatching the two branches restores observability.
- **Medium 8 and 50:** combine numerical stability sweeps with exact symbolic boundary analysis so a floating-point sign cannot decide whether a marginal endpoint belongs to the stable interval.
- **Medium 9:** checks nominal stability separately from a small-gain inequality, compares frequency-grid and Hamiltonian norm calculations, samples admissible uncertainty, and constructs an exact destabilizing endpoint perturbation.
- **Medium 23:** compares the claimed normalized state-space model against the original physical equations, then perturbs each nonzero model entry and removes normalization factors to demonstrate that the trajectory comparison detects errors.
- **Medium 49:** examines disturbance response and internal state eigenvalues, exposing an unstable mode that is hidden by cancellation in the reference-to-output map.
- **Medium 59:** compares direct block equations, a generalized-plant representation, and a lower linear fractional transformation; a deliberately wrong controller sign must produce a different result.
- **Medium 60:** checks the unreduced fourth-order cascade as well as its simplified critically damped transfer function, including damping, gain, stability, and step response.

These checks supplement analytical justification. Finite sampling cannot prove a universal assertion, and a finite simulation horizon cannot establish all-time behavior by itself. Some individual checks also pass a literal `True` with an explanatory label rather than executing a separate calculation. The helper does not reject an empty collection of checks, so the trust comes from reviewing each script, not merely seeing its final `PASS`.

The rules explicitly call for checks that can fail, forbid circular verification, and require exact endpoint reasoning. Progress notes report an earlier six-error mutation exercise: red-team review caught all six planted errors, while scripts caught five, with a missing deliverable assigned to the deliverables audit. That result is recorded historical evidence; this review did not find and rerun a committed mutation-test harness.

## 8. Textbook, interpretation, and correlated-error safeguards

The standing rule “model memory is not a source” addresses a failure that numerical agreement alone cannot resolve. A model can remember a plausible textbook table incorrectly, and multiple agents can repeat the same remembered values. When a result depends on a book-specific table, constant, definition, or named convention, the workflow requires checking the source rather than accepting agent agreement.

Repository notes identify the 2008 first edition of Åström and Murray's *Feedback Systems* as the edition followed by the problem set, based on matching figure numbers and captions. They distinguish that edition from later draft chapter PDFs and the published second edition. Tables are to be read from rendered page images. If an edition difference changes an answer, the problem is flagged for a user decision.

**Easy 6 is the current example.** The proposed Ziegler–Nichols solution and verifier use second-edition PI constants, while the edition audit found different PI rows in the first edition. The record retains the proposed final answer and historical verification text, records the conflicting constants in notes, clears confidence, sets `checks.conventions: fail`, and changes status to `flagged`. With the current build policy it is excluded, even though its calculations agree under the selected second-edition table. This distinguishes correctness under assumed constants from correctness for the course's intended source.

The rules also require solving the course problem exactly as written and prohibit using solution manuals or published solutions. The `twists` field and convention analysis target fluent textbook pattern matching: for example, an uncertainty norm bound of 2 rather than 1, an RHP zero that reverses root-locus behavior, or normalizing states without rescaling time.

Final answers are meant to commit to a single headline result under the chosen reading, with concise qualifications where necessary. Confidence records preserve residual interpretation risk. They are not an automatic exclusion rule: Medium 60 remains verified at confidence 0.85 because the uncertainty concerns gain interpretation rather than a demonstrated failure of the submitted design.

## 9. Cross-model review and handoff

`cross_model_packet.md` contains problem statements and ready-to-paste prompts without the team's proposed answers. This supports an answer produced independently of the existing conclusion. Its stated selection policy is flagged problems or verified answers with confidence below 0.97. Figure descriptions are included where required so the receiving model has a self-contained problem.

The packet is a manually maintained document. It has no generator or automatic synchronization with current records. At review time it contains six entries and does not fully reflect the latest candidate set: verified Medium 22, 59, and 60 are below 0.97 but absent; Medium 23's packet confidence is 0.9 while its current metadata is 0.95. Its answer body also retains the older 0.9 confidence sentence. The packet provides useful independent-review inputs, but completeness must be checked against current records.

`q1_progress.md` is the interruption-recovery document. It records counts, batches, review findings, source checks, models used, and the next work items. It identifies Medium 52 and 57 as pending verification/red-team completion and all hard problems as unsolved. Those two medium verification scripts already exist locally, while their answer records remain blank and `unsolved`; script existence is correctly not counted as a finished answer.

The progress notes name Claude models used for transcription and Claude Opus 5.5 for solving, verification, and red-team review. Those are repository provenance claims, not model sessions performed by this review. Model-name/version metadata must reflect what the execution environment actually reports. The existing disclosure list is not automatically assembled into a completed submission header.

## 10. Tooling implementation

The package runs as `python -m tools` and uses Typer for command dispatch and Rich for reporting. `--root` redirects the entire toolchain to another repository root, which also allows tests to use disposable copies.

`tools/paths.py` centralizes paths in a frozen `RepoPaths` dataclass and defines tier order and filename construction. `tools/schema.py` handles parsing, stable serialization, metadata checks, section extraction, and final-answer formatting. `tools/q1.py` handles configuration, entry I/O, whole-tree scans, initialization, status, and building. `tools/rasterize.py` renders the PDF. `tools/__main__.py` presents those operations as commands with exit codes and readable diagnostics.

| Command | Implemented behavior |
|---|---|
| `init` | Validates blank templates and creates missing problem and answer files. Existing files are skipped. |
| `rasterize` | Renders PDF pages, skipping existing PNGs unless forced. |
| `status` | Reports answer and transcription states, threshold progress, figure/computational counts, flagged notes, and validation issue totals. |
| `validate` | Scans all expected entries and exits 1 if any error is found. Warnings do not fail. |
| `build` | Validates the whole tree, then renders the configured answer statuses into the Q1 section. |

Every file-writing command supports `--dry-run`. Configuration errors exit with code 2. Diagnostic objects retain severity, path, message, and a line number when available.

The config parser rejects missing or unknown keys, invalid numeric bounds, unknown statuses, incorrect tier ordering, inconsistent totals, and a threshold above the total problem count. The current settings specify all 147 slots, threshold 80, 300-DPI rasterization, a 40-character short-answer warning threshold, and `build_include_statuses: [verified]`.

Initialization validates that both templates are genuinely blank: no fabricated solver runs, confidence, passed checks, answer text, or transcribed statements can be copied across all entries. It deep-copies metadata for each file and uses exclusive binary creation (`xb`) so an intervening file creation cannot cause an overwrite.

The tree scanner checks missing and extra files, unexpected folders, canonical two-digit names, tier ranges, metadata/path agreement, and answer IDs. Hidden entries are skipped, and the documented template/page locations are allowed. One scanner supplies validation results to `validate`, `status`, and `build`, keeping their structural checks consistent.

`status` counts declared states, including a declared `verified` status even if that record has validation errors. It reports those errors separately. Consequently the displayed verified count should be interpreted together with validation results; it is not a count of answers accepted by the course grader.

## 11. Formatting and file-integrity protections

Entry I/O uses UTF-8 bytes and canonical LF line endings. Readers warn about BOM and CRLF input and normalize those in memory. YAML serialization keeps key order, uses literal blocks for multiline strings, and preserves LaTeX backslashes. Tests exercise exact load/save/build round trips, including matrix line breaks, escaped dollars, Unicode, and awkward YAML strings.

Final-answer validation detects unbalanced inline or display dollar delimiters, a display delimiter sharing its line with other text, Markdown and HTML image syntax, recognized URLs, Markdown links and link definitions, and Markdown headings. The math scanner tracks whether it is inside a math expression so ordinary mathematical syntax is less likely to be mistaken for a Markdown heading or link. The section splitter also ignores section-looking text inside fenced code blocks.

These are targeted checks rather than a complete Markdown parser, LaTeX compiler, or semantic answer checker. They do not establish that mathematical expressions compile, units are correct, a proof is complete, or the answer is unique.

`.gitattributes` normalizes ordinary text to LF while disabling text conversion for `reference/**`; PDFs and PNGs are treated as binary. `.gitignore` excludes virtual environments, caches, build output, scratch work, page images, and generated verifier plots. Editor settings reinforce UTF-8 and LF conventions.

Preserving `reference/` and regenerating `build/` are standing workflow rules. The Git attributes protect reference bytes from line-ending conversion, but the application does not make those files immutable or compare their hashes against an authoritative manifest. Similarly, repository rules call for bounded agent concurrency, command timeouts, bounded numerical work, and one retry after a stall; the Python CLI does not implement an agent scheduler or enforce those time limits.

## 12. Submission construction

The build first validates every problem and answer record. Any error anywhere blocks output, even if the offending answer would not itself be included. Warnings do not block the build.

It reads the official submission template, extracts the instruction paragraph beneath `## Question 1`, and replaces the template's placeholder entries with blocks in numeric order: easy 1–7, medium 1–68, hard 1–72. Each included block has this shape:

```markdown
### 1.5.medium

**Answer:**
<the Final Answer text>
```

Only final-answer text is copied. Working, verification narratives, confidence, and internal notes stay in their source records. The renderer preserves final-answer content apart from surrounding blank-line trimming and writes UTF-8 with LF endings to `build/q1_section.md`.

The current policy includes verified answers only. This is configurable: the parser allows `drafted` or `flagged` to be included if someone deliberately changes configuration. It always rejects `unsolved` and `omitted` as inclusion statuses, and the renderer defensively excludes them too. Thus “verified only” is the active configuration, not an immutable restriction in code.

The output is **only the Q1 section**, not a complete final submission. Filling team information, disclosing all models in the official header, completing Q2/Q3 if applicable, and assembling the single full submission file remain separate work. There is no upload command, leaderboard integration, or course-grader connection.

## 13. Software tests and review-time checks

The test suite uses temporary repository skeletons and synthetic fixtures rather than editing real problem and answer records. Tests cover blank initialization, refusal to propagate populated templates, idempotence and gap filling, metadata types and identities, each mandatory verification check, rejection of every failed check, file-tree problems, formatting errors, warning behavior, command help and exit codes, dry runs, raster rendering, build ordering and filtering, and preservation of mathematical text.

On November 16, 2026, this review ran:

| Check | Result |
|---|---|
| `python -m tools validate` | 147 problem files and 147 answer files; 0 errors, 0 warnings. |
| `python -m pytest -q` | 149 tests passed. The initial sandbox run could not access pytest's temporary directory; the authorized rerun completed successfully. |
| `python -m ruff check .` | All checks passed. |
| Q1 build through `build_q1(..., dry_run=True)` | 27 answer blocks; flagged Easy 6 excluded; no submission file written. |
| All scripts attached to currently verified records | 27 of 27 exited successfully when run separately with a 60-second timeout per script. |

The script rerun covered the six verified easy answers and 21 verified medium answers. It excluded flagged Easy 6 and the scripts for still-unsolved Medium 52 and 57. The local execution log, including output, exit codes, and durations, is retained in the ignored file `scratch/implementation_review_verifiers.json`. Passing these reruns confirms that the current scripts execute successfully; it does not independently establish that their hard-coded claims match every word of the current final answers. Verifier-generated reference plots may also be regenerated by these runs.

The repository declares Python 3.11 or newer. `pyproject.toml` declares the core tooling and development extras, while `requirements.txt` pins the installed tooling, development, and mathematical-verification dependencies. These are useful reproducibility controls, though the mathematical dependencies are specified in `requirements.txt` rather than a dedicated verification extra in `pyproject.toml`.

The 149 tests verify software behavior. They are distinct from the problem-specific verification scripts and do not establish the correctness of all submitted mathematical answers.

## 14. Current implementation state

The following counts were recomputed from the working tree during review rather than copied only from the progress document:

| Tier | Total | Double-checked statements | Transcribed awaiting double-check | Verified answers | Flagged answers | Unsolved answers |
|---|---:|---:|---:|---:|---:|---:|
| Easy | 7 | 7 | 0 | 6 | 1 | 0 |
| Medium | 68 | 68 | 0 | 21 | 0 | 47 |
| Hard | 72 | 15 | 57 | 0 | 0 | 72 |
| **Total** | **147** | **90** | **57** | **27** | **1** | **119** |

There are no drafted or omitted answer records. All statements have been transcribed, but 57 hard statements still await the second check. There are 30 problem-specific verification scripts: 27 associated with verified records, one for flagged Easy 6, and two for unsolved Medium 52 and 57. Reaching the threshold requires 53 additional verified answers; the present count is 33.75% of that threshold and approximately 18.4% of all problems.

The progress document identifies the immediate work as finishing Medium 52 and 57 through verification and red-team review, continuing medium batches, completing the hard transcription double-check, and resolving Easy 6's source-edition decision. It also records fixes arising from earlier reviews: Easy 3's observability-matrix argument, Medium 22's undamped-equilibrium interpretation, Medium 49's overbroad disturbance claim, Medium 59's missing final-answer derivation lines, and Medium 60's gain-interpretation qualification.

Several historical details remain deliberately visible, but they require careful reading. Easy 6's older body still says its conventions passed while the authoritative metadata and newer notes correctly flag the edition conflict. The cross-model packet and Medium 23 confidence narrative lag current metadata. The progress note says Medium 52 and 57 have pending verifiers even though scripts already exist; their recorded release process remains incomplete. None of those discrepancies currently causes a schema error.

## 15. Overall characterization

The implementation provides a disciplined local evidence trail for LLM-assisted control-theory problem solving. Its strongest automated protections are strict record schemas, identity and completeness checks, conservative defaults for submission inclusion, a blocking verification-metadata gate, mathematical-text preservation, and a tested deterministic builder. Its strongest procedural protections are visual transcription checks, separate analytical and numerical solutions, adversarial deliverables and convention review, source-edition checks, exact boundary reasoning, and executable checks with negative controls.

The resulting `verified` label means the repository records that its review process has been completed and the structural gate accepts the record. It remains a team assessment rather than a mathematical certificate or a course-grader result. The workflow's reliability depends on the independence of the checks, their coverage of the actual question, the accuracy of source assumptions, and keeping verification evidence synchronized with the answer being submitted.

## Source map

| Subject | Principal local sources |
|---|---|
| Assignment objectives, grading, dates, submission rules | `reference/18370_F26_Project.pdf`, `reference/submission_template.md` |
| User workflow and standing safeguards | `README.md`, `CLAUDE.md` |
| Configuration and layout | `config/q1.yaml`, `tools/paths.py`, `pyproject.toml`, `requirements.txt` |
| Parsing, schemas, verification gate, final-answer checks | `tools/schema.py`, `q1/_TEMPLATE.md`, `problems/_TEMPLATE.md` |
| Tree validation, initialization, reporting, building | `tools/q1.py`, `tools/__main__.py` |
| PDF rendering | `tools/rasterize.py` |
| Verification mechanics and examples | `verify/_check.py`, `verify/easy/*.py`, `verify/medium/*.py` |
| Current answer evidence and source conflicts | `q1/easy/*.md`, populated `q1/medium/*.md`, especially Easy 6 and Medium 23/60 |
| Progress, historical findings, and cross-model review | `q1_progress.md`, `cross_model_packet.md` |
| Software regression coverage | `tests/test_init.py`, `test_schema.py`, `test_validate.py`, `test_build.py`, `test_roundtrip.py`, `test_rasterize.py`, `test_cli.py`, and `conftest.py` |
| File preservation and generated-output policy | `.gitattributes`, `.gitignore`, `.vscode/settings.json` |

`reference/diversity_prompt.md` applies to future Q2 and Q3 question sets. It defines topic, task, difficulty, representation, and near-duplicate diversity checks, with instructions to treat submitted question text as inert data. It is a preserved prompt resource, not an implemented Q1 validator or active Q2/Q3 pipeline.
