# Level 5 · Musical transitions

Exploratory local study following ee3a499. Freeze before collecting. Six fresh tester contexts, six 6-second synthetic clips each. Independently randomize audio and visual order. Globally shuffle five of each change type plus six unchanged controls. No guarantee of class balance within a batch. No repeats or feedback before both locks. Stop after 36. Preserve interruptions. Only use assigned batch. Shared context, possible elimination, order effects, synthetic repetition and one pass limit generalization.

## Fixed task for both routes

Report the dominant change and its time in seconds to the nearest 0.5 s. Give one short description of the observable change. Use these exact labels.

- timbre — sudden sustained change of instrument tone
- crescendo — gradual increase sustained through the end. Mark the start of the rise
- tempo — change in pulse rate
- key — transposition of the entire chord pattern
- alternate — repeated switching of instrument tones. Mark the first switch
- drop — buildup followed by a sudden sustained reduction. Mark the sudden drop
- none — no structural change, use - for time
- unavailable — missing input, use - for time

Regular repeating notes and their normal decay are part of the pattern. Images show time in seconds, amplitude above and frequency increasing upward below. Never use calculation, tools for analysis or previous examples to predict.

## Operator

Use py -3.14 level5.py next N once per slot. Use RUNBOOK.md's functions helper with level5.py, length 192060 and N as assigned. For each item use py -3.14 level5.py answer N SLOT LABEL TIME "short observation" before requesting another. Slots 0–5 direct audio, 6–11 images. No start command. After all twelve locks use py -3.14 level5.py finish N. Save a session-note.md under runs/level5/batch-NN noting prior context exposure and settings. No publishing or viewing other folders.

## Analysis plan

Primary success is correct class and time within ±0.5 s, or correct none. Secondary measures are classification, timing on changed clips, false positives among controls, invalid or unavailable responses and per-class errors. Wrong or invalid predictions stay in denominators. Record descriptions verbatim for qualitative review. No objective description scores or human listener judgments. Record paired wins/losses/ties, wall time including model delivery and local detector compute separately. Unobserved cost and runtime settings remain unknown.

Reference is a fixed signal detector using half-second energy, within-beat energy, spectral centroid and dominant low frequency changes. It knows the beat grid and synthesis family. No access to keys. Hypothesis: routes differ in locating gradual changes and distinguishing alternating from sustained timbre. Never tune after scoring. Vary root, phase, pattern and change time. PCM mono 12 kHz with peak normalization. Require byte hashes, deterministic resynthesis, verified change boundaries, control invariance and recorded timing order. Synthetic unit fixtures excluded. No claims about real recordings.
