# Level 3 · White noise

Completed, December 13, 2026. All 30 scheduled WAVs were evaluated. Each cell gives exact sequences and individual positions.

| SNR | Native audio | Spectrogram | Peak FFT |
|---|---|---|---|
| +20 dB | 6/6 · 18/18 | 6/6 · 18/18 | 6/6 · 18/18 |
| +10 dB | 6/6 · 18/18 | 6/6 · 18/18 | 6/6 · 18/18 |
| 0 dB | 6/6 · 18/18 | 6/6 · 18/18 | 6/6 · 18/18 |
| −10 dB | 6/6 · 18/18 | 6/6 · 18/18 | 6/6 · 18/18 |
| −20 dB | 0/6 · 4/18 | 6/6 · 18/18 | 6/6 · 18/18 |
| Total | 24/30 · 76/90 | 30/30 · 90/90 | 30/30 · 90/90 |

All 90 responses were valid. Against each baseline audio had 0 wins, 6 losses and 24 ties. The baselines tied on all 30. All six misses occurred in the final batch. There was one fresh noise draw per order per condition. Batch, session and noise level covary. The two hardest conditions warrant replication before estimating a threshold.

Rechecked original result and schedule hashes, regenerated PCM and images, verified SNR tolerance, timestamps and saved predictions, replayed the FFT and rescored all three methods. The first two sessions used separate chats. Batches 3–5 used fresh subagent contexts with GPT-6.3 Astra low requested. Testers 4 and 5 reported injected earlier aggregate outcomes. They reported no previous trial answers. Exact runtime settings unverified.

[Play all trials](https://angry-tacoz.github.io/ai-audio-capability-lab/#level3) · [Protocol](../../STUDY_PLAN.md)

[Batch 1](published-01/results.json) · [Batch 2](published-02/results.json) · [Batch 3](published-03/results.json) · [Batch 4](published-04/results.json) · [Batch 5](published-05/results.json)

Batches 3–5 used revision 8b92bd0. Each folder contains trial results and six WAVs numbered 0–5. Run python build.py to verify all five batches.

## Earlier collection notes

## Batch 2 · +10 dB

All three methods tied on every trial. The largest absolute SNR error was under 0.000006 dB. Across both batches each method scored 12/12 sequences and 36/36 positions.

| Metric | Native audio | Visual | FFT baseline |
|---|---:|---:|---:|
| Exact sequences | 6/6 | 6/6 | 6/6 |
| Exact accuracy | 100% | 100% | 100% |
| Correct positions | 18/18 | 18/18 | 18/18 |
| Invalid | 0 | 0 | 0 |
| Unavailable | 0 | 0 | 0 |

The first preflight stopped before dispatch because the worktree was changing. Collection began in the same chat once the checkout was clean. All twelve responses were locked before scoring. No replays were reported. Exact model settings were unknown.

Collection revision a146d1d04a754b4cc95804a7f30fe57f14c86e8e used the same Python, NumPy and Pillow versions as Batch 1. Results SHA-256 `2d5d2eace32ec3a43bdaff2174851b0b05810c9cb991d4dcea5be4544026504c`. The replay instructions below cover both batches.

## Batch 1 · +20 dB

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
