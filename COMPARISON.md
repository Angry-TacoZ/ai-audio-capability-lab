# Comparing routes to the same answer

Design fixed after the first 12 listening trials at 0706864b993f2b1c507f427ab89bffb6c6725fd5, before running comparison methods. Treat those 12 as retrospective. Report 13–60 separately. Only use completed, locked batches. Preserve the [listening rules](evidence/pitch60/README.md). This compares workflows. No earlier model is running.

* A · Direct listening. Reuse the saved response to each WAV.
* B · Signal processing. Read the same bytes, take the largest non-DC FFT magnitude in each known 400 ms interval and rank the three peak frequencies. Reject malformed WAVs, silent intervals and ties. This method knows the boundaries. The independent zero-crossing check remains separate.
* C · Image only. Randomly shuffle each completed batch, hide IDs and show only a waveform and spectrogram, one image at a time. Use the same label instruction with “image” replacing “audio”. Save the first response before advancing. Reveal mapping only after locking. Record prior exposure and any deviations. Keep future batches in fresh contexts.

Primary metric is exact orders per attempted clip. Secondary metrics are positions correct, valid coverage and paired wins, losses and ties. Invalid and unavailable responses receive zero. Pending trials are excluded. Report an observed advantage only for more paired wins than losses on the same completed set. Six unique signals limit generalization even with 60 presentations. No significance or model upgrade claim.

Report elapsed intervals separately. A includes orchestration, B includes local file read and FFT, C includes image delivery through answer write with preprocessing separate. Count logical presentations or detector calls. Record local CPU where measurable. Model compute, tokens and service cost are unknown. No speedup ratio across different timing boundaries.

## Follow-up study · musical preference

Before collecting results, choose 12 original or cleared excerpts in six matched pairs. Include sparse and layered arrangements, gradual builds and abrupt transitions. Have the listener privately mark preferred takes, timestamps and reasons before seeing any generated comments. Keep two pairs for calibration and four unseen for evaluation. Remove names, titles and metadata.

Give each route the same excerpts and prompt. For B give a text-only interpreter a fixed table of short-window loudness, spectral centroid and onset changes. Ask for a preferred take, a timestamp and one audible reason. Freeze the preference description after calibration. Randomize response order and hide methods from the listener. Score preference hits out of four, timestamp hits within two seconds and listener-rated specificity from 0 (generic) to 2 (specific and accurate). Count unsupported claims separately. Report ties, omissions and individual ratings. Repeat in three fresh sessions and group by pair. Keep private notes local. This is a single-listener pilot with no results yet.
