---
# Q1 answer record template.
#
# `python -m tools init` copies this into q1/<tier>/NN.md and fills in `id`,
# `tier` and `number`. Generated files do not keep these comments; the allowed
# values are listed here and enforced by tools/schema.py.
#
# Never put data in a field that did not come from real work. Unknown stays
# null or empty. Nothing sets `status: verified` automatically.
#
# Body sections, exact headings, in this order:
#   ## Final Answer   the ONLY text that goes into the submission. LaTeX math
#                     ($...$ inline, $$ alone on its own lines for display);
#                     no images, links, URLs or headings.
#   ## Working        derivations, prompts, model output, scratch. Never submitted.
#   ## Verification   how the answer was independently checked. Never submitted.
#
# One solved_by entry per model run that produced or checked the answer:
#   solved_by:
#   - model: <model name>
#     version: <exact version string>
#     effort: <reasoning effort setting, or null>
#     tools: [<tool>, ...]   # e.g. [code_interpreter]; [] if none
id: "1.1.easy"        # must match tier + number; validator checks
tier: easy
number: 1
answer_type: null     # numeric | symbolic | boolean | proof | design | computational | multi_part
status: unsolved      # unsolved | drafted | verified | flagged | omitted
confidence: null      # 0.0-1.0 or null
solved_by: []         # list of {model, version, effort, tools}
verification:
  method: ""          # how the answer was independently checked
  agrees: null        # true / false / null
topics: []            # e.g. [routh_hurwitz, margins]; see README
twists: []            # answer-changing details that differ from the textbook version
deliverables_count: null   # how many separate things the problem asks for
checks:               # verification gate; each is pass | fail | n/a.
  ab_agree: n/a       #   `pass` only after the check actually ran and passed.
  deliverables: n/a   #   `verified` needs no `fail` anywhere and `pass` for
  twists: n/a         #   ab_agree, deliverables, conventions and red_team.
  conventions: n/a
  limiting_cases: n/a
  units: n/a
  red_team: n/a
  type_specific: n/a
  cross_problem: n/a
triage_rounds: 0      # how many A/B disagreement or failed-check rounds were needed
verify_script: ""     # e.g. verify/medium/03.py; must exist if set
notes: ""
---

## Final Answer

## Working

## Verification
