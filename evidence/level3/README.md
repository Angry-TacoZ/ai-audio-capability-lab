# Level 3 · White noise · Batch 1 of 5

[Play the six trials](https://angry-tacoz.github.io/ai-audio-capability-lab/#level3) · [Trial data](published-01/results.json) · [Frozen plan](../../STUDY_PLAN.md) · [Runbook](../../RUNBOOK.md)

At +20 dB, signal power during the tones was 100 times the noise power. The largest measured deviation from the target was 0.000013 dB. All six comparisons tied across all three methods. This single condition cannot establish robustness at higher noise levels.

| Metric | Native audio | Visual | FFT baseline |
|---|---:|---:|---:|
| Exact sequences | 6/6 | 6/6 | 6/6 |
| Exact accuracy | 100% | 100% | 100% |
| Correct positions | 18/18 | 18/18 | 18/18 |
| Invalid | 0 | 0 | 0 |
| Unavailable | 0 | 0 | 0 |

The session presented six WAVs followed by six shuffled images, once each. No deviations were reported. The exact model variant and settings were unverified. The initial chat summary omitted FFT. All six FFT outputs were present in the original results and matched a replay. The runbook clarification at 225713b changed reporting only.

Collection revision 9b40bdd21ad8cbf838c5860537c44445d71a8232 used Python 3.14.3, NumPy 2.4.2 and Pillow 12.1.1. Results SHA-256 `5c8f8050c5af7fb691e9467b6920756ff479cb58a974d4d10d731ddd920bd280`. WAVs 0–5 correspond to trials 1–6. Run `python build.py` with the pinned dependencies to check WAV hashes, regenerate PCM from seeds, measure SNR, replay detection, check scores and reconstruct the displayed images. The browser exports seeds as strings to preserve all digits.

The public schedule is the original design. Collection progress and private working files remain local.
