claude code prompt:
Continue the 18-370 Q1 project in this repository. Review the existing work before editing, preserve other contributors' changes, and execute the next batch rather than merely proposing a plan.

Read:
- CLAUDE.md and any applicable AGENTS.md
- README.md
- config/conventions.md
- q1_progress.md
- config/claude_handoff_review.md
- config/claude_nov17_handoff_review.md
- implementation_description.md

Expected handoff state:
- 80/147 answers marked verified: 7 easy, 57 medium, 16 hard.
- All 147 problem transcriptions double-checked.
- 67 unsolved: Medium 43, 51, 53, 54, 56, 58, 64-68; Hard 17-72.
- Medium 43 and 51 have independent Claude A/B drafts under
  scratch/claude-nov17/wave6/solve/A1 and B1.
- Scratch files and generated build files may not be tracked in Git.
Verify the actual files and counts; these notes are not proof of completion.

First inspect git status and recent commits, then run:
python -m tools validate --run-verify

Use the repository's existing virtual environment. If the recovered drafts are missing, independently solve the problems instead of inventing or claiming access to prior work.

Important: "verified" means the repository's checks passed, not guaranteed mathematical correctness. Existing handoff notes flag weaker review independence for Easy 6, Medium 52/57, and Hard 1-8. Preserve those limitations honestly and schedule fresh independent reviews. Do not present numerical sweeps as proofs of universal statements.

Immediate work:
1. Finish Medium 43 and 51 using the recovered drafts where available.
2. Independently check the derivations against the exact problem statements.
3. Write substantive verification scripts and perform adversarial review.
4. Resolve every discrepancy before promotion.
5. Continue the remaining Medium problems, then Hard 17 onward.

For Medium 43, review the handoff's concerns about n=1, finite-difference truncation order, and assumptions behind Kalman optimality claims.

Required safeguards:
- Preserve existing reference/ files byte-for-byte.
- Inspect rendered problem pages for source ambiguities; never use the PDF text layer or published solutions.
- Follow the verified 2008 first-edition conventions in config/conventions.md. Do not substitute textbook tables recalled from memory.
- Only "Final Answer" is submitted: put all necessary assumptions, qualifications and proof there.
- Preserve the exact frontmatter schema and three required sections.
- Retain historical model provenance. Record actual current model/version/effort only when known; otherwise use null or explicitly unknown.
- Never mark checks as passed unless actually performed.
- Require independent A/B work, executable verification, and adversarial review.
- Use exact boundary analysis where needed. For ODE simulations, compare two integrators at rtol=1e-10 and atol=1e-12.
- Do not weaken tolerances or remove failing checks merely to obtain a pass.
- Save records with LF line endings, preferably using the repository serializer.
- Never hand-edit generated build files.

You may use parallel agents with distinct assignments and isolated files. Keep independent solvers separate and coordinate writes.

After each completed batch:
python -m tools validate --run-verify --bind-evidence
python -m tools build
python -m tools disclosures
python -m tools packet
python -m tools sync-progress

Run relevant tests and Ruff; run the full test suite if modifying tools/.
If any gate fails, investigate and fix it before claiming completion.

Keep q1_progress.md current with the exact count, review limitations, corrections, and next resume point. Report completed work and actual test results. Do not claim 147/147 until all required work is finished.
```
