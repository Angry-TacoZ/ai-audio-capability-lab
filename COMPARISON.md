# Comparing routes to the same answer

Paused on December 12, 2026 after seeing 12/60 results. All three methods ranked all six distinct signals correctly. This apparent ceiling motivated a post-hoc stop to prioritize closer pitches. The original schedule and 48 unused trials remain private for possible reliability testing. No claim of perfect reliability follows.

Design fixed after the first 12 listening trials at 0706864b993f2b1c507f427ab89bffb6c6725fd5, before running comparison methods. Treat those 12 as retrospective. Report 13–60 separately. Only use completed, locked batches. Preserve the [listening rules](evidence/pitch60/README.md). This compares workflows. No earlier model is running.

* A · Direct listening. Reuse the saved response to each WAV.
* B · Signal processing. Read the same bytes, take the largest non-DC FFT magnitude in each known 400 ms interval and rank the three peak frequencies. Reject malformed WAVs, silent intervals and ties. This method knows the boundaries. The independent zero-crossing check remains separate.
* C · Image only. Randomly shuffle each completed batch, hide IDs and show only a waveform and spectrogram, one image at a time. Use the same label instruction with “image” replacing “audio”. Save the first response before advancing. Reveal mapping only after locking. Record prior exposure and any deviations. Keep future batches in fresh contexts.

Primary metric is exact orders per attempted clip. Secondary metrics are positions correct, valid coverage and paired wins, losses and ties. Invalid and unavailable responses receive zero. Pending trials are excluded. Report an observed advantage only for more paired wins than losses on the same completed set. Six unique signals limit generalization even with 60 presentations. No significance or model upgrade claim.

Report elapsed intervals separately. A includes orchestration, B includes local file read and FFT, C includes image delivery through answer write with preprocessing separate. Count logical presentations or detector calls. Record local CPU where measurable. Model compute, tokens and service cost are unknown. No speedup ratio across different timing boundaries.

## Follow-up study · musical preference

Before collecting results, choose 12 original or cleared excerpts in six matched pairs. Include sparse and layered arrangements, gradual builds and abrupt transitions. Have the listener privately mark preferred takes, timestamps and reasons before seeing any generated comments. Keep two pairs for calibration and four unseen for evaluation. Remove names, titles and metadata.

Give each route the same excerpts and prompt. For B give a text-only interpreter a fixed table of short-window loudness, spectral centroid and onset changes. Ask for a preferred take, a timestamp and one audible reason. Freeze the preference description after calibration. Randomize response order and hide methods from the listener. Score preference hits out of four, timestamp hits within two seconds and listener-rated specificity from 0 (generic) to 2 (specific and accurate). Count unsupported claims separately. Report ties, omissions and individual ratings. Repeat in three fresh sessions and group by pair. Keep private notes local. This is a single-listener pilot with no results yet.

## Reproduce and extend

Protocol revision 48e015b. Detector and image generator a766a3e. Native evidence through 0706864. The operator had prior exposure to the listening experiment and pilot answers. Both shuffled image batches ran in the same chat, one image per response without audio or feedback during the run. Each method made 12 logical attempts with no missing or malformed results. Exact model build and effort were unavailable. Windows CPU counters can round short intervals to zero. See [first batch](evidence/pitch60/batch-01/comparison.json) and [second batch](evidence/pitch60/batch-02/comparison.json) for presentation order, render times, frequencies, CPU and wall times.

With Python 3.14 run the following from the root.

```sh
python -m pip install -r requirements.txt
python -m unittest -v
python build.py
```

Open docs/index.html. The build replays the detector and checks stored scores. It preserves observed timings. Figures use 1,200-sample Hann windows at 60-sample hops. The image files must stay alongside the HTML.

For a new locked six-trial folder matching batch-02, substitute its number below. Use a fresh listener with only the returned image. Keep the operator separate. Replace the placeholders with the actual response, including unavailable when necessary. Never rerun a dispatched item.

```sh
python compare.py prepare 3
python compare.py visual 3
python compare.py visual 3 LABEL LABEL LABEL
# Repeat the answer command until locked
python compare.py finish 3
```

The runner accepts raw labels and saves invalid responses. Save session deviations alongside the results. The build currently requires valid native rows and replayable WAVs. Retain any failed batches for investigation before extending the dashboard. Use the batch selector to separate retrospective and future results.
