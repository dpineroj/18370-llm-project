# Q1 progress

Updated: 2026-11-15 (calibration batch done; waiting for OK to scale)

## Counts

| Tier | Total | Transcribed | Double-checked | Drafted | Verified | Flagged |
|---|---|---|---|---|---|---|
| easy | 7 | 7 | 7 | 0 | 3 | 0 |
| medium | 68 | 68 | 68 | 0 | 9 | 0 |
| hard | 72 | 0 | 0 | 0 | 0 | 0 |
| **all** | **147** | **75** | **75** | 0 | **12** | 0 |

Threshold: 80 verified. Checkpoint 1: Nov 18, 23:59 ET.

## Current batch

Calibration batch (12): Easy 1, 2, 7; Medium 2, 6, 7, 8, 10, 14, 26, 50, 63.
All 12 verified: A/B agreement, verify script PASS, red team found no error.
Cross-model packet: 1.7.easy, 1.2.medium, 1.14.medium, 1.63.medium
(confidence 0.92-0.94, interpretation risk, not math risk).

## Models used (for the submission header)

- Transcription: Claude Fable 5.1 (`claude-fable-5-1`), pages 1-15, orchestrator and
  blind passes; Claude Opus 5.5 (`claude-opus-5-5`), pages 16-26.
- Solving, verification, red team (calibration batch): Claude Opus 5.5
  (`claude-opus-5-5`), effort not set explicitly.

## Flagged problems

None.

## Where to resume

1. Wait for the user's OK on the calibration report.
2. Then: Easy 3-6 (Easy 1, 2, 7 done), Medium numeric/symbolic/boolean, and in
   parallel transcribe Hard (pages 27-52) with blind double transcription.
