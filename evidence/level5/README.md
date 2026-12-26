# Level 5 · Musical transitions

[Interactive timeline](https://angry-tacoz.github.io/ai-audio-capability-lab/#level5) · [Protocol](../../LEVEL5.md) · 36 six-second synthetic clips. Exact requires the right type and a timestamp within half a second. Controls require a correct none.

| Condition | Audio | Image | Signal detector |
|---|---:|---:|---:|
| timbre | 4/5 | 5/5 | 5/5 |
| crescendo | 4/5 | 5/5 | 5/5 |
| tempo | 5/5 | 5/5 | 5/5 |
| key | 5/5 | 5/5 | 5/5 |
| alternate | 5/5 | 5/5 | 5/5 |
| drop | 5/5 | 5/5 | 5/5 |
| none | 6/6 | 6/6 | 6/6 |
| total | 34/36 | 36/36 | 36/36 |

audio · 35/36 correct classes, 29/30 timestamps within tolerance irrespective of class, 0/6 false alarms. 0 invalid, 0 unavailable. Mean 4.95065 s.

visual · 36/36 correct classes, 30/30 timestamps within tolerance irrespective of class, 0/6 false alarms. 0 invalid, 0 unavailable. Mean 3.96816 s.

dsp · 36/36 correct classes, 30/30 timestamps within tolerance irrespective of class, 0/6 false alarms. 0 invalid, 0 unavailable. Mean 0.00107 s.

Audio vs visual · 0 wins, 2 losses, 34 ties.

Audio vs dsp · 0 wins, 2 losses, 34 ties.

## Two audio misses

- Batch 5, trial 6. The rise started at 2.5 s. Audio reported crescendo at 3.5 s, one second late.
- Batch 6, trial 5. Audio located the change at 4 s but called it alternating. The brighter sound continued to the end.

## Trial log

| Batch.trial | Truth | Audio | Image | Detector |
|---|---|---|---|---|
| 1.1 | crescendo 4 | crescendo 4.0 | crescendo 4.0 | crescendo 4.5 |
| 1.2 | drop 2 | drop 2.0 | drop 2.0 | drop 2.0 |
| 1.3 | timbre 2 | timbre 2.0 | timbre 2.0 | timbre 2.0 |
| 1.4 | alternate 3.5 | alternate 3.5 | alternate 3.5 | alternate 3.5 |
| 1.5 | alternate 2.5 | alternate 2.5 | alternate 2.5 | alternate 2.5 |
| 1.6 | none  | none  | none  | none  |
| 2.1 | drop 2 | drop 2.0 | drop 2.0 | drop 2.0 |
| 2.2 | timbre 4 | timbre 4.0 | timbre 4.0 | timbre 4.0 |
| 2.3 | drop 2 | drop 2.0 | drop 2.0 | drop 2.0 |
| 2.4 | crescendo 4 | crescendo 4.0 | crescendo 4.0 | crescendo 4.5 |
| 2.5 | drop 3.5 | drop 3.5 | drop 3.5 | drop 3.5 |
| 2.6 | none  | none  | none  | none  |
| 3.1 | none  | none  | none  | none  |
| 3.2 | tempo 4 | tempo 4.0 | tempo 4.0 | tempo 4.0 |
| 3.3 | key 4 | key 4.0 | key 4.0 | key 4.0 |
| 3.4 | crescendo 3.5 | crescendo 4.0 | crescendo 4.0 | crescendo 4.0 |
| 3.5 | tempo 2.5 | tempo 2.5 | tempo 2.5 | tempo 2.5 |
| 3.6 | key 2.5 | key 2.5 | key 2.5 | key 2.5 |
| 4.1 | timbre 3.5 | timbre 3.5 | timbre 3.5 | timbre 3.5 |
| 4.2 | none  | none  | none  | none  |
| 4.3 | key 3.5 | key 3.5 | key 3.5 | key 3.5 |
| 4.4 | key 2 | key 2.0 | key 2.0 | key 2.0 |
| 4.5 | drop 2.5 | drop 2.5 | drop 2.5 | drop 2.5 |
| 4.6 | key 3 | key 3.0 | key 3.0 | key 3.0 |
| 5.1 | timbre 3 | timbre 3.0 | timbre 3.0 | timbre 3.0 |
| 5.2 | tempo 4 | tempo 4.0 | tempo 4.0 | tempo 4.0 |
| 5.3 | alternate 4 | alternate 4.0 | alternate 4.0 | alternate 4.0 |
| 5.4 | alternate 4 | alternate 4.0 | alternate 4.0 | alternate 4.0 |
| 5.5 | none  | none  | none  | none  |
| 5.6 | crescendo 2.5 | crescendo 3.5 | crescendo 3.0 | crescendo 3.0 |
| 6.1 | alternate 3 | alternate 3.0 | alternate 3.0 | alternate 3.0 |
| 6.2 | tempo 2 | tempo 2.5 | tempo 2.0 | tempo 2.0 |
| 6.3 | crescendo 4 | crescendo 4.0 | crescendo 4.0 | crescendo 4.5 |
| 6.4 | tempo 2 | tempo 2.0 | tempo 2.0 | tempo 2.0 |
| 6.5 | timbre 4 | alternate 4.0 | timbre 4.0 | timbre 4.0 |
| 6.6 | none  | none  | none  | none  |

## Timing detail

| Route | Exact timestamp | Mean absolute error | Within 0.5 s |
|---|---:|---:|---:|
| audio | 27/30 | 0.067 s (30 timed responses) | 29/30 |
| visual | 28/30 | 0.033 s (30 timed responses) | 30/30 |
| dsp | 25/30 | 0.083 s (30 timed responses) | 30/30 |

## Verification and limits

Frozen protocol and reference implementation 52be761. Use a full clone with Git history. Run `python -m unittest` and `python verify5.py` from the repository root with the pinned requirements. Both the reference and the candidate responses use the same clips. Files 0–5 are WAVs and 6–11 are image presentations. Each results file records image slots, raw observations, timestamps and detector outputs. The private schedule and session notes remain in runs/level5.

Each tester received six audio clips before six shuffled images in one fresh context. This permits cross-modal carryover. Earlier project context was present. GPT-6.3 Astra low was requested. Exact runtime settings and cost were unverified. Model times include orchestration. Detector time covers local signal analysis. Only labels and times were scored. No human review scores for the free text.

The detector knows the half-second grid and signal family. A key change here is a sustained transposition. The drop reduces amplitude. Single changes in short, otherwise repeating patterns are simpler than overlapping musical changes in commercial recordings.
