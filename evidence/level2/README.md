# Level 2 · Close pitches

December 12, 2026. Reference d832ccd. Freeze before presentations. Run exactly six trials covering all permutations of 580, 600 and 620 Hz, shuffled once per route. Adjacent pitches differ by 20 Hz, one bin in the original image transform and eight bins in the FFT detector. Hold waveform, duration, amplitude, sample rate, rendering, scoring and detector settings fixed from Level 1. Compare all three routes on identical WAVs. No additional text route in this pilot.

In the same existing Codex chat, present one audio item at a time, then one independently shuffled image at a time. Label three pitches in time order using low, middle and high once each or report unavailable. Save each first answer before advancing. No retries, analysis, key inspection or feedback until both sets lock. Known permutations and shared context permit elimination and carryover. This is procedural blinding. No independent model version verification.

Primary outcome is exact orders out of six. Secondary outcomes are correct positions out of 18, coverage, paired differences and elapsed time as defined in [comparison rules](../../COMPARISON.md). Count missing and malformed answers as misses. Report any observed differences descriptively. One pass cannot establish reliability or a discrimination threshold. Verify hash, boundaries and tone frequencies independently by zero crossings.

Private key SHA-256 e4415fdf60be0a5d57b135d18db70d368feaab18bec5f15d3b8353c437488629. For a fresh run in a separate checkout without generated Level 2 evidence, run python level2.py init, then python level2.py audio. Present the returned file and append the three answer labels to the same command. Repeat until locked. Do the same with visual, then run python level2.py score.

## Observations

Frozen implementation 8248397. [Listen and inspect the predictions](https://angry-tacoz.github.io/ai-audio-capability-lab/#level2) · [Audio responses](results.json) · [Image and FFT responses](comparison.json)

| Route | Orders | Positions | Valid |
|---|---:|---:|---:|
| Audio | 1/6 | 6/18 | 6/6 |
| FFT | 6/6 | 18/18 | 6/6 |
| Image | 6/6 | 18/18 | 6/6 |

Only trial 5 was correct by ear. Against each comparator direct audio recorded five losses, one tie and zero wins. This equals the expected exact count under uniform random guessing, which does not establish guessing. All clips and images were presented once without interruptions. Both response sets were saved before scoring. The schedule digest matched. Timing includes tool overhead for model responses. Model effort, compute and plan usage were unavailable.

The frequency detector knew the segment boundaries. Image results depend on this specific rendering. Fixed frequencies, shared context and one pass limit generalization. This compares routes within a session, with no inference about older models.
