# Level 4 · Local extension

Freeze after the six-trial pilot at 5e90214. One fresh tester per batch. Each batch writes only to its own runs/level4/batch-NN directory. Independent testers may run concurrently. Substitute the assigned number for 1 in every pilot command below. Use the exact same prompt, timing, scoring and verification for all batches. Stop after six orders each, no retries. Report any exposure to prior results. Store a session note after all locks. All work stays local.

| Batch | Variation from pilot |
|---|---|
| 2 | Replication with new shuffles and freshly drawn distractor orders |
| 3 | Target +6 dB relative to whistle |
| 4 | Target −6 dB relative to whistle |
| 5 | Mellow target with harmonic amplitudes 0.22 and 0.12, equal RMS |
| 6 | Contrary motion, reversing the pitch ranks of the target at each step, equal RMS |

Batch 6 includes one shared middle rank, so exact target and distractor orders still differ. Only the named factor changes in each condition, subject to randomization. Compare each condition to the pilot and replication separately. Hypotheses include greater peak-detector success for louder targets and greater confusion with weaker harmonics. No significance claim. Conditions are confounded with session, and some mixtures can repeat. Count unique WAV hashes. The harmonic method retains prior knowledge throughout.

## Original pilot instructions

Local exploratory pilot, frozen before listening. One batch of six. This tests target pitch tracking in mixtures, not waveform reconstruction or recognition of real instruments.

Use a fresh tester. Follow RUNBOOK.md for the Level 3 presentation helper only, substituting level4.py and N=1. Use level4.py start 1, next 1, answer 1 SLOT LABEL LABEL LABEL, finish 1. Answer unavailable for a missing presentation. Run once, slots 0–5 audio then 6–11 independently shuffled images. No retries, feedback, code inspection, metadata, reference answers or earlier results before both locks. If interrupted stop and preserve local files. Report all methods after scoring. No publication.

Prompt for both routes: “Two voices play together. Follow the buzzy voice with harmonics. Ignore the pure sine whistle. Rank the three fundamentals of the buzzy voice in time order, using low, middle and high once each.”

All six target orders once, independently randomized presentation. Targets 250, 400, 650 Hz with second and third harmonic amplitudes 0.65 and 0.35 relative to fundamental. Sine distractors 310, 470, 730 Hz in a different permutation with no matching rank at any slot. Equal RMS per voice. The distractor may have the strongest individual spectral peak. Each clip uses Level 3 timing, peak scaling and image transformation. The original FFT is an unmodified strongest-peak baseline, not a source separator. Include a target-aware comparator ranking the candidate fundamentals by combined second and third harmonic energy. It knows the target synthesis recipe and has an information advantage. Keep it separate.

Hypothesis: peak picking may track the whistle. Count exact target orders out of six, positions out of 18, exact distractor matches, invalids and unavailable per route. Invalid or unavailable counts as zero. Compare paired wins, losses and ties descriptively. Record dispatch to answer times including tool overhead and local detection times separately. Verify all component frequencies and gains by Fourier projections before accepting results. Shared context, elimination, fixed timbres, a tiny sample and known pitch vocabulary limit interpretation.
