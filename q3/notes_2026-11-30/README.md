# Q3 working notes, 2026-11-30

- `ta_question_q3.md`: question to post to the TAs (not yet sent).
- `sonnet_baseline.py`: single-shot Sonnet baseline runner (`claude -p`, no tools); usage in its docstring.
- `check20.py`: runs the same 20-seed gate as `tools.gen.replay` on generators before emitting.
- `seed42_prompts.md`: seed-42 renders of the first 10 new generators.
- `review_prompts/`: exact prompts sent for the d105 red-team review and blind solve.

Status at push time: Q3 accepted 2 (Q3-001 d101, Q3-002 d105). d102-d115 sent to Sonnet;
13 answered correctly (rejected), d105 missed. Five more generators written and in the
20-seed gate but are not yet emitted: frequency.nyquist_table_integrator,
frequency.nyquist_table_imaginary_axis_poles, frequency.nyquist_delay_unstable_count,
sampling.nyquist_unit_circle_table, locus.conditional_stability_intervals.
Known pre-existing breakage (committed Nov 26, untouched): generators/feedback/ms_gain_margin_bound.py
and generators/frequency/heater_margin_distractor.py are truncated.
locus.conditional_stability_intervals takes ~220 s for its 21 replays; speed it up before
emitting (verify-script limit is 300 s).

Next planned batch (user request): multi-step algebra where a sign error is easy to make,
checked against the Q3 rules (self-contained, single answer, distinct problems, diversity caps
in config/q3.yaml).
