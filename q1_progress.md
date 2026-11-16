# Q1 progress

Updated: 2026-11-15 (Phase 1 done for Easy + Medium; calibration batch next)

## Counts

| Tier | Total | Transcribed | Double-checked | Drafted | Verified | Flagged |
|---|---|---|---|---|---|---|
| easy | 7 | 7 | 7 | 0 | 0 | 0 |
| medium | 68 | 68 | 68 | 0 | 0 | 0 |
| hard | 72 | 0 | 0 | 0 | 0 | 0 |
| **all** | **147** | **75** | **75** | 0 | **0** | 0 |

Threshold: 80 verified. Checkpoint 1: Nov 18, 23:59 ET.

## Transcription method (Easy + Medium, pages 1-26)

- Each page transcribed by me from the 300 DPI image, and independently by a
  fresh subagent from the image alone; the two were diffed.
- Disagreements, resolved against the image at 1200 DPI:
  - Figures 8.7 and 11.1: the signal entering $P(s)$ is Greek $\nu$, not Latin v
    (blind pass was right). Fixed in Easy 7 and Medium 47, 59, 61.
  - Medium 59: text prints $P$, $C$ in italic; only Figure 11.2 is calligraphic
    (my reading kept).
- Secondary checks: all 601 math fragments parse in matplotlib mathtext (13 use
  macros mathtext lacks and were brace-checked only); counts 7 / 68.

## Ambiguities logged

- Medium 59: the text writes $z = (\eta, v)$; the glyph looks like Latin v, while
  the figure labels the same signal $\nu$. Treated as the same signal (note in
  `q1/medium/59.md`). Does not affect the math.

## Flagged problems

None.

## Where to resume

1. Calibration batch (12 problems, Easy + Medium, all answer types):
   Easy 1, 2, 7; Medium 2, 6, 7, 8, 10, 14, 26, 50, 63.
2. After the user's OK: transcribe Hard (pages 27-52) while solving Easy/Medium.
