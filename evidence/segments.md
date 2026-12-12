# Segment delivery checks

Baseline commit `faf2577` saved one WAV after a bounded recording. The candidate is the revision containing this document and [test_segments.py](../test_segments.py). Run `git rev-parse HEAD` to identify the exact checkout. The reference is sample count divided by rate. No model judgment is needed.

Run `python -m unittest -v` with FFmpeg on PATH. The cases below use deterministic PCM, generated in memory or in a temporary directory. No speaker or microphone access is required.

| Case | Expected and observed in the local run |
| --- | --- |
| 41 seconds at 48 kHz stereo, levels 1000, 2000 and 3000 | First clip visible before second interval, then 320000, 320000 and 16000 mono frames at 16 kHz. Midpoint levels in order within two sample units. |
| WAV ending at exactly 20 seconds | One file, no empty tail. |
| No capture confirmation | CLI exits with status 2 before opening an audio device. |
| One second of digital silence, then reuse the folder | Reject silence and refuse the existing destination. |
| Simulated encoder failure | Raise an error and publish no finished clip. |

These checks cover file generation, timing in sample units and input handling. The synthetic producer does not exercise the Windows callback, real-time scheduling, actual speaker routing or model delivery. A full live check needs a quiet Windows playback session with authorized test audio and a listener that receives the first file while capture continues.

The earlier music session used a growing WAV and manual tool calls. This implementation uses a bounded queue and renames validated files into place. Both allow a listener to consume finished segments during playback. The code does not guarantee a fixed 20-second delay.
