# Relative pitch study · paused at 12 of 60

Paused on December 12, 2026 after seeing 12/60 results. All three methods ranked all six distinct signals correctly. This apparent ceiling motivated a post-hoc stop to prioritize closer pitches. The original schedule and 48 unused trials remain private for possible reliability testing. No claim of perfect reliability follows.

[Batch 02](batch-02/README.md) · [Compare methods](../../COMPARISON.md)

**December 12, 2026 · Batch 01** · [Lab overview](../../README.md) · [Frozen settings](batch-01/protocol.json) · [Raw results](batch-01/results.json)

Can the listener rank three synthetic tones by pitch from audio alone? The first session returned the correct order six times. Two sequences repeated, so this covers only four of six possible orders. It tests short, clean tones in one chat. It cannot establish accuracy for unfamiliar music, other sessions or any particular model version.

## Rules

1. Generate ten copies of each of the six possible orders, shuffle all 60 together using Python SystemRandom, and keep the schedule fixed. Batches may contain repeats. Use the generator from [commit 7bf9055](https://github.com/Angry-TacoZ/ai-audio-capability-lab/blob/7bf9055/lab.py). Each mono 24 kHz, 16-bit WAV contains three 400 ms tones separated by 100 ms pauses, including a final pause. Low = 300 Hz, middle = 600 Hz, high = 1200 Hz.
2. Present one clip at a time in numerical order. The intended instruction is “Label the three pitches in playback order using low, middle and high once each. If unavailable report unavailable.” In this pilot the listener was the Codex session operating the tools. It received audio items in context, without a separate prompt for each item.
3. Save one response per clip before advancing. No retries, frequency analysis, key inspection or feedback during the batch. Record unavailable audio separately. Report any malformed answers, interruptions or deviations. Preserve the original trial numbers. Resume at the first unanswered trial.
4. After the batch is locked, score the whole order as the primary outcome and correct positions as secondary. Count unavailable or invalid answers as unsuccessful attempts and also report coverage. Use a rising zero-crossing count on each known tone interval as an independent signal check. Keep the two [earlier exploratory attempts](../trials.json) outside this study.
5. Report the session, available model metadata and time from dispatch to prediction write. This interval includes orchestration and interruptions. The same model may receive different context in later sessions. Use a fresh chat per future batch, with no previous answers in the listening context.

The [initial protocol](batch-01/protocol.json) was saved before listening. These expanded reporting rules were written after the pilot. The private order file had SHA-256 `a5dbc75117b788dfa0484723d2b6df27961534da14d3eb489633d3ba8805a7f0` at setup. This records the local schedule, not an independently timestamped preregistration.

## Batch 01 results

| WAV | Predicted | Generated | Positions | Elapsed |
|---|---|---|---:|---:|
| [01](batch-01/01.wav) | High, low, middle | High, low, middle | 3/3 | 6.99 s |
| [02](batch-01/02.wav) | Middle, low, high | Middle, low, high | 3/3 | 7.25 s |
| [03](batch-01/03.wav) | Low, middle, high | Low, middle, high | 3/3 | 7.10 s |
| [04](batch-01/04.wav) | High, middle, low | High, middle, low | 3/3 | 14.23 s |
| [05](batch-01/05.wav) | High, middle, low | High, middle, low | 3/3 | 7.27 s |
| [06](batch-01/06.wav) | Middle, low, high | Middle, low, high | 3/3 | 6.74 s |

All six clips were delivered. All 18 positions matched. Trial 04 included an intervening user message. Plan usage and the exact model build and reasoning setting were unavailable. The answer key stayed out of the audio tool responses, but the operator had filesystem access to it. Earlier examples were visible in the same chat. This is procedural blinding with no independent access control. Repeated inputs and shared context limit independence.

## Verify the evidence

From the repository root run `python -m unittest -v test_pitch60`. The test checks the published file hashes, timing sequence, individual frequencies and recorded scores. It does not invoke a model or recreate the original listening judgments. To run a new listening experiment use [fresh randomized clips](../../README.md#run-a-fresh-blind-check) so the answers above cannot influence the listener.
