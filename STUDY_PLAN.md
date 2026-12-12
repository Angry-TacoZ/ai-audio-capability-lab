# Level 3 · Pitch ranking in white noise

Frozen design, December 12, 2026. Reference implementation c6b67d960d91e36fe36fc2914e59a03c5f9acd10. The first public commit containing this plan defines the candidate. Each session records its actual HEAD and source hashes. This is an exploratory workflow comparison. No older model is invoked.

## Question and predictions

How does ranking three widely separated pitches change as noise rises? Expect more errors with noise and expect the detector to benefit from known timing and bin-aligned frequencies. A competing possibility is that all methods remain near ceiling. The earlier clean pilot is historical context only. No contemporaneous clean control or causal estimate of model improvement is planned.

| Batch | Active signal to noise power ratio |
|---|---:|
| 1 | +20 dB |
| 2 | +10 dB |
| 3 | 0 dB |
| 4 | −10 dB |
| 5 | −20 dB |

Run one fresh chat per batch in this order, six permutations once per batch, 30 WAVs and 90 method responses. Stop after five batches regardless of results. Document interruptions and exclude interrupted batches from matched analysis. No replacements without a dated amendment. Do not change settings after inspecting outcomes.

## Inputs and scoring

Mono PCM16, 24 kHz, three 400 ms sine tones at 300, 600 and 1200 Hz, each followed by 100 ms without tone. Independent NumPy PCG64 Gaussian white noise throughout each clip, including gaps. Scale noise once over all active samples to target 10 log10(clean power / noise power). Normalize the mixture to peak 28000 before rounding. Normalize the image input to peak 8000 for the existing waveform display. Reject hash, format or regenerated PCM mismatches and measured active SNR errors over 0.01 dB after quantization. Save seeds and order for regeneration with the recorded NumPy version. Fresh runs use fresh seeds.

Direct audio first, then independently shuffled waveform and spectrogram images. Each route sees one item at a time. Use the prompt in RUNBOOK.md. After both locks, run the unchanged 400 ms FFT detector on identical PCM. The image uses the existing 1200-sample Hann window and 60-sample hop. Both spectral methods have access to structured representations. The FFT knows the exact boundaries. Procedural isolation only, since the operator can access files.

Primary outcome is exact order per six attempts per route and noise level. Secondary outcomes are positions per 18, valid coverage, invalid and unavailable counts, and paired exact wins, ties and losses. Invalid and unavailable attempts score zero. An observed lead requires more wins than losses on the same clips. Report all per-case predictions, errors, seeds and elapsed intervals. Audio and image times include delivery and response overhead. FFT time covers detection only. Record model settings if known, otherwise mark unknown. Service cost, tokens and model compute are unobserved.

One noise draw per order and condition, shared chat within each batch, possible elimination, fixed session order, peak scaling and differing noise realizations limit inference. Do not infer a hearing threshold, general music performance or a native model limitation from these data alone.

## Verification

Run python -m unittest -v before study launch. Synthetic harness tests are separate from study observations. Require all integrity checks and 12 locked responses before batch completion. Retain failures. Publish observed results only after review and approval.
