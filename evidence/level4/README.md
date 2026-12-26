# Level 4 · Two-voice results

Each cell shows exact target sequences out of six. The last column counts unique WAVs within a batch.

| Batch | Audio | Image | Peak FFT | Harmonic | Unique |
|---|---:|---:|---:|---:|---:|
| 1 · pilot | 4 | 6 | 0 | 6 | 6 |
| 2 · replication | 0 | 6 | 0 | 6 | 6 |
| 3 · louder | 6 | 6 | 6 | 6 | 6 |
| 4 · quieter | 2 | 6 | 0 | 6 | 6 |
| 5 · mellow | 1 | 6 | 0 | 6 | 6 |
| 6 · contrary | 0 | 6 | 0 | 6 | 6 |

32 distinct WAVs across 36 presentations. The pilot and replication can contain identical mixtures.

| Method | Exact /36 | Positions /108 | Distractor /36 | Invalid | Unavailable |
|---|---:|---:|---:|---:|---:|
| audio | 13 | 59 | 3 | 0 | 0 |
| visual | 36 | 108 | 0 | 0 | 0 |
| fft | 6 | 24 | 30 | 0 | 0 |
| harmonic | 36 | 108 | 0 | 0 | 0 |

Audio vs visual · 0 wins, 23 losses, 13 ties.

Audio vs fft · 7 wins, 0 losses, 29 ties.

Audio vs harmonic · 0 wins, 23 losses, 13 ties.

## Interpretation

The peak detector tracked the whistle in 30 mixtures and the target in all six louder-target cases. The harmonic detector knew the candidate fundamentals and overtone structure. Image readers could see the harmonic bands. These results concern synthetic pitch tracking. They cannot establish separation of real instrument tracks.

Four pilot WAVs repeated byte for byte in the replication. Audio predictions changed on two of those four, both from correct to incorrect. The other two target orders had different whistles. The quieter condition exceeded the equal-level replication score, so these batches do not establish a monotonic loudness effect.

## Provenance and replay

[Dashboard](https://angry-tacoz.github.io/ai-audio-capability-lab/#level4) · [Frozen local instructions](../../LEVEL4.md)

Pilot 5e90214 and extension 538b2eb are local collection revisions. The public runner reproduces both settings. Separate subagent contexts requested GPT-6.3 Astra low. Runtime settings were unverified. Earlier-level scores appeared in injected memory. No tester reported Level 4 answer exposure before lock. Time includes orchestration for model answers and local detection for the algorithms. Costs were unavailable.

Each batch folder contains the predictions in results.json and files 0.wav through 5.wav in trial order. Install requirements.txt and run python build.py to regenerate and check the mixtures, images, detector predictions and all four scores. Fresh runs cannot reproduce subjective judgments.
