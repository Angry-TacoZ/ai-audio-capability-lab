# Level 2 · Batch 3 · December 12, 2026

[Protocol](../level2/README.md) · [Audio](results.json) · [Visual and FFT](comparison.json) · [Locks and independent measurements](audit.json)

The controlled change was a 100 Hz downward shift to 480, 500 and 520 Hz. Adjacent spacing stayed at 20 Hz. Primary outcome was exact sequence accuracy. Secondary measures were correct positions, coverage, paired wins and elapsed time. All methods returned six valid answers. No missing, invalid or interrupted trials occurred.

| Method | Exact | Correct positions | Missed trials | Total elapsed |
|---|---:|---:|---|---:|
| Native audio | 0/6 | 2/18 | 1–6 | 19.152 s |
| Visual | 4/6 | 14/18 | 1, 6 | 16.170 s |
| FFT | 6/6 | 18/18 | None | 5.499 ms |

Visual won four paired orders against audio with two ties. FFT won six against audio and two against visual with four visual ties. Response times include tool delivery and saving answers. Rendering added 81.757 ms. FFT includes file reads and known tone boundaries. CPU time rounded to zero. Timing boundaries differ, so speed ratios would mislead. Model build, effort, cost and compute were unverified.

## Comparison

Each cell gives exact orders out of six followed by correct positions out of 18.

| Batch | Hz | Audio | Visual | FFT |
|---|---|---|---|---|
| [1](../level2/README.md) | 580, 600, 620 | 1, 6 | 6, 18 | 6, 18 |
| [2](../level2-batch-02/README.md) | 580, 600, 620 | 1, 7 | 5, 15 | 6, 18 |
| 3 | 480, 500, 520 | 0, 2 | 4, 14 | 6, 18 |

Audio and visual each scored one fewer full order than in Batch 2. FFT scores held steady. Visual accuracy already varied by one order between runs on identical signals. Just one lower-range run cannot isolate a frequency effect from presentation order or response variability. The relative interval grew as the center frequency fell. The two earlier wide-interval Level 1 batches each scored 6/6 across methods under a retrospective design. These observations establish neither a threshold nor performance on music.

## Procedure and verification

Base e3e18c14b24b41600e3298c46aa29df18d8f8f96, unchanged generation, plotting and scoring functions. Windows, Python 3.15.0, NumPy 2.5.5 and Pillow 13.0.0. The operator saw the protocol and tooling before dispatch. Previous scores, predictions and keys remained unseen through both locks. One fresh chat received six direct WAVs in shuffled trial order 1–6, then six unlabeled waveform/spectrogram images independently shuffled to trials 2, 3, 4, 6, 5, 1. First answers only, no corrective feedback. Shared context and known permutations permit carryover and elimination. Blinding was procedural.

Pre-presentation key SHA-256 was 4b64a476b916f32853e734866c8754e904fe8aa78f035b47a73968cd81b9b6db. Verified that digest before scoring. After scoring, checked raw answers and lock chronology, mapping, SHA-256 WAV identities, all scores and the rank of the brightest image rows. Each mono 24 kHz PCM16 signal contained three 9,600-sample tones each followed by 2,400 zero samples. Nonpositive-to-positive crossings divided by 0.4 seconds independently confirmed all 18 FFT frequencies and six permutations. Dashboard images matched the presented pixels.

For a fresh randomized run, use an empty directory containing empty runs and evidence folders. Invoke batch3.py from this revision by absolute path with Python and the init action, then audio. Present only the returned WAV and call audio again with the three labels in order until locked. Repeat with visual and the returned PNGs. Use low, middle and high once each or unavailable. Run score only after both locks. To replay saved evidence from the repository root, run python -m unittest and python build.py. These checks cannot reproduce subjective responses.
