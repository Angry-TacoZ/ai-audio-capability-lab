# Level 2 · Batch 4 and four-batch analysis

December 12, 2026 · [Protocol](../level2/README.md) · [Native audio and key](results.json) · [Visual and FFT](comparison.json) · [First answers and independent measurements](audit.json)

At 780, 800 and 820 Hz, listening missed every full order. Both other methods recovered every order. Exact order was primary. A position counts when the predicted rank equals the true rank at that point in the clip.

| Batch 4 | Exact | Positions | Low / middle / high hits (each of 6) | Total elapsed |
|---|---|---|---|---|
| Audio | 0/6 | 4/18 (22.2%) | 3 / 1 / 0 | 20.096 s |
| Visual | 6/6 | 18/18 | 6 / 6 / 6 | 17.997 s |
| FFT | 6/6 | 18/18 | 6 / 6 / 6 | 4.948 ms |

All 18 responses were valid. Audio missed trials 1–6. Visual and FFT tied six times and each beat audio six times. No delivery failures, retries or feedback. Rendering took another 73.516 ms. Response times span dispatch through answer submission including tool overhead. FFT includes local file reading, hashing and computation with known boundaries. These times cannot establish relative inference speeds. Model build, resource use and cost were unverified.

## Observations across batches

Cells show exact orders followed by individual positions. Totals weight each presentation equally.

| Batch | Center Hz | Native audio | Visual | FFT |
|---|---:|---|---|---|
| [1](../level2/) | 600 | 1/6 · 6/18 | 6/6 · 18/18 | 6/6 · 18/18 |
| [2](../level2-batch-02/) | 600 | 1/6 · 7/18 | 5/6 · 15/18 | 6/6 · 18/18 |
| [3](../level2-batch-03/) | 500 | 0/6 · 2/18 | 4/6 · 14/18 | 6/6 · 18/18 |
| 4 | 800 | 0/6 · 4/18 | 6/6 · 18/18 | 6/6 · 18/18 |
| Total | | 2/24 · 19/72 | 21/24 · 65/72 | 24/24 · 72/72 |
| Percent | | 8.3% · 26.4% | 87.5% · 90.3% | 100% · 100% |

Only 18 WAVs are distinct. Matching the repeated 600 Hz set by SHA-256, audio gave identical answers on 2/6 clips. Both successes came from the same low–high–middle WAV in slot five. Equal batch scores therefore hide inconsistent responses. Visual repeated 5/6 answers and FFT repeated all six. Across all batches visual beat audio on 19 orders with five ties and no losses. FFT beat visual three times.

Audio showed no monotonic trend with center frequency. A uniform random permutation averages 1/6 exact and 1/3 per position, or four orders and 24 positions here. Falling below those expectations in this small, dependent sample does not demonstrate systematic inversion. Visual reached ceiling at 800 Hz but also did so once at 600 Hz.

## Hypotheses and limits

Fixed 20 Hz gaps shrink from 4% to 2.5% of center frequency between 500 and 800 Hz. Relative spacing or audio preprocessing could affect listening. Neither was isolated. Each outer range had one run, so session, order and frequency are confounded. Shared chat context, audio first and knowledge of all permutations allow carryover or elimination. Independent shuffles do not remove these effects.

The visual route reads FFT-derived spectrograms. A gap is one 20 Hz bin, about two displayed pixels. Image scaling may influence errors. The detector has 2.5 Hz bins and clean bin-aligned tones. Agreement here cannot establish a hearing threshold or generalize to music. A stronger follow-up would repeat each center in randomized blocks, isolate routes in separate contexts and compare fixed-Hz with fixed-ratio intervals.

## Audit and reproduction

Base 58fee8b99020fda86d467c8e29b1f658bc0f95fc. Batch 4 adapted level2.py paths and frequencies. Environment versions are in comparison.json. Previous results, predictions and keys were withheld until both locks. The pre-dispatch key digest 8559041138203b3604a62372bfbb8b5dd3d90bb7cfb8ee6001fbc4a333d370c0 matched before scoring. Audio used shuffled orders numbered 1–6. Independently shuffled images appeared as 2, 3, 4, 5, 1, 6. Locks are procedural, with Unix dispatch times and elapsed seconds.

After scoring, nonpositive-to-positive crossings divided by 0.4 s confirmed all 18 frequencies against FFT and key. Each mono 24 kHz PCM16 tone had 9,600 samples followed by 2,400 silent samples. Verified six permutations, WAV hashes, response chronology and identical dashboard PNG bytes.

Run python -m unittest and python build.py from the repository root to verify saved evidence and rebuild. For a fresh run use a separate empty directory with runs and evidence subdirectories. Invoke batch4.py by absolute path with Python and init, then audio. Present only the returned file, then invoke audio with three labels (low, middle, high in perceived order) or unavailable until locked. Repeat using visual, then invoke score. Fresh runs cannot recreate subjective predictions.
