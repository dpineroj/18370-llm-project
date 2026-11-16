# Q1 progress

Updated: 2026-11-15 (Phase 1 in progress; paused on usage limit)

## Counts

| Tier | Total | Transcribed | Double-checked | Drafted | Verified | Flagged |
|---|---|---|---|---|---|---|
| easy | 7 | 7 | 0 | 0 | 0 | 0 |
| medium | 68 | 40 | 0 | 0 | 0 | 0 |
| hard | 72 | 0 | 0 | 0 | 0 | 0 |
| **all** | **147** | **47** | 0 | 0 | **0** | 0 |

Threshold: 80 verified. Checkpoint 1: Nov 18, 23:59 ET.

## Current batch

Phase 1: transcription of Easy + Medium (pages 1-26).

Done (pages 1-15, Easy 1-7 and Medium 1-40): my transcription from the page
image and an independent blind transcription by a fresh subagent were diffed;
every page agreed symbol for symbol, including the figure descriptions for
Easy 3, Easy 7, Medium 23 and Medium 35. Status is `transcribed`, not
`double_checked`: the cold second-pass read and the mathtext render check have
not been run yet.

Not done: pages 16-26 (Medium 41-68). Blind transcribers for pages 16-21 were
launched and all failed on the 5-hour usage limit (resets 11:20 pm ET,
2026-11-15) before producing anything.

## Flagged problems

None.

## Where to resume

1. Relaunch blind transcribers for pages 16-21 (prompt template in the
   scratchpad, `blind_prompt.txt`; outputs go to `scratchpad/blind/page-NN.md`).
   Read pages 16-21 myself, write `scratchpad/mine/page-16-21.md`, diff, and
   write with `put_problems.py` (page map needed for Medium 41-68).
2. Same for pages 22-26.
3. Cold second-pass read + mathtext check for pages 1-26, then set
   `double_checked`.
4. Pick the ~12-problem calibration batch across all answer types and tiers
   from Easy 1-7 and Medium 1-68, and run the full pipeline on it.
