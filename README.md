# Can an AI hear what hooks me in a song?

**James Lane · AI audio evaluation · December 12, 2026**

I wanted to find new music by figuring out what grabs me in the first five seconds of a song. I picked *The Other Side of Paradise* by Glass Animals and asked Codex to listen. The first surprise was how many ways we could get a **playing** song without getting a **listenable** sample into the model.

## Testing levels

<!-- When publishing a level, add its verified dashboard link, status, exact scores and evidence here. -->

Select a level to play the clips and inspect individual predictions. Levels 1–4 score pitch order. Level 5 scores transition type and timing within half a second, including six unchanged controls.

| Interactive dashboard | Status | Native audio | Spectrogram | Signal processing | Evidence |
|---|---|---:|---:|---:|---|
| [Level 1 · Wide intervals](https://angry-tacoz.github.io/ai-audio-capability-lab/#level1) | Paused at 12 of 60 | 12/12 | 12/12 | 12/12 | [Rules and results](evidence/pitch60/README.md) |
| [Level 2 · Close pitches](https://angry-tacoz.github.io/ai-audio-capability-lab/#level2) | Complete · 4 batches | 2/24 | 21/24 | 24/24 | [Results and limitations](evidence/level2-batch-04/README.md) |
| [Level 3 · White noise](https://angry-tacoz.github.io/ai-audio-capability-lab/#level3) | Complete · 5 batches | 24/30 | 30/30 | 30/30 | [Batch evidence](evidence/level3/README.md) |
| [Level 4 · Competing voices](https://angry-tacoz.github.io/ai-audio-capability-lab/#level4) | Complete · 6 batches | 13/36 | 36/36 | 6/36 | [Evidence and harmonic comparator (36/36)](evidence/level4/README.md) |
| [Level 5 · Musical transitions](https://angry-tacoz.github.io/ai-audio-capability-lab/#level5) | Complete · 6 batches | 34/36 | 36/36 | 36/36 | [Timeline results and limits](evidence/level5/README.md) |

[Level 3 protocol](STUDY_PLAN.md) · [Fresh-chat runbook](RUNBOOK.md)

Level 1 repeated six distinct signals in one chat. Level 2 used 18 distinct signals with 20 Hz between adjacent pitches. Only the 600 Hz set was repeated.

**Level 2 batches** · [600 Hz pilot](evidence/level2/README.md) · [600 Hz replication](evidence/level2-batch-02/README.md) · [500 Hz](evidence/level2-batch-03/README.md) · [800 Hz](evidence/level2-batch-04/README.md)

## Explore the experiment

[Engineering log](evidence/setup.md) · [Comparison protocol](COMPARISON.md) · [Two exploratory trials](evidence/trials.json) · [Run a blind test](#run-a-fresh-blind-check)

[Try the 20-second pipeline](#try-the-20-second-pipeline) · [Adapt my daily capability monitor](templates/capability-monitor.md)

## How we got from a link to a listening test

| What we tried | What happened | What I asked us to try next |
| --- | --- | --- |
| YouTube Music link and offline download | The web tool couldn't open the link. Ten browser storage files produced zero decoded audio samples. | Could we capture what the computer was already playing? |
| Windows speaker loopback | We measured a signal, but the audio item was omitted. Later attempts to catch the opening returned no usable clip even as the player clock advanced. | Could a screen recording give us a repeatable source? |
| Screen recording | The first window capture was black. Switching capture methods and recording speaker audio separately gave us a verified 5:21 file. | Could the model hear the file directly, beyond measuring frequencies? |
| Native audio input | A short WAV worked. A 40-second transfer was truncated. We divided the recording into 16 clips and checked each payload before delivery. | Could we test accuracy against an answer we knew? |

The turning point was questioning the assistant's account of its own capabilities. I remembered the Astra release announcement and asked Codex to check it. We had been treating a missing tool result as evidence about the model. A small test gave us a way to separate those questions.

[OpenAI describes direct sound perception in GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/). I wanted to see whether that translated into a correct answer on a simple listening task.

## Two checks, two different outcomes

| Trial | Generated pitches in Hz | Reported order | Exact match |
| --- | --- | --- | --- |
| 1 | 1200 → 300 → 600 | high → low → middle | Yes, self-reported |
| 2 | 300 → 1200 → 600 | middle → high → low | No, 1 of 3 positions |

[Trial evidence](evidence/trials.json) records both outcomes. The first answer comes from a session summary. I cannot independently verify when it was made. The second prediction was recorded before revealing the key. Neither run had an independently verified model build ID. The original sessions used ad hoc Python generators. This repo reconstructs those inputs and scores.

**What I learned:** successful delivery, perceptual accuracy and personal usefulness are separate questions. Two attempts cannot estimate reliability. Random guessing has a 1 in 6 chance of an exact match. No previous model was tested head to head.

## Run a fresh blind check

Use Python 3.10+ in the repository root. The core lab needs only the standard library. It never calls an API.

1. Run `python lab.py new runs/first` to create a randomized 1.5-second clip and a separate answer key.
2. Give only `runs/first/clip.wav` to a listener or an audio-capable model in a separate session without file or tool access. Keep the key and all examples hidden. For a direct listening test, exclude spectrum analysis and code execution.
3. Ask this question and save the response before scoring.

> You will hear three tones, one each of low, middle and high pitch. List the three labels in playback order. If audio is unavailable, say unavailable.

4. Enter the three labels in the order returned. Example syntax: `python lab.py score runs/first high low middle`. The command writes result.json once. A wrong answer is a valid result. Record unavailable audio, refusals and malformed output separately. Never guess on the listener’s behalf.

Use a new folder for each attempt. Record the model ID shown by the client, date, input path, response and whether any tools were used. The key is a local file, so sharing the folder defeats blinding.

## Reproduce the evidence

~~~sh
python replay.py
python -m pip install -r requirements.txt
python -m unittest -v
~~~

Replay regenerates the historical tone sequences in runs/replay and recomputes scores. It cannot reproduce a past model response. Each 24 kHz mono WAV contains three 400 ms sine tones, each followed by 100 ms of silence. Tests count rising zero crossings independently for all six permutations, check silence and WAV metadata, reject malformed labels, protect existing trials and verify the historical scores. CI runs only these offline tests.

## What changed in the music experiment

In the opening of *The Other Side of Paradise* by Glass Animals, FFmpeg measured roughly 0.54 seconds of near silence before a bass entrance. Direct audio added a description of a breathy sound, a swelling synth and a sharp snap. I could then ask whether the timing, texture or contrast drew me in. That description is a listening impression, not a verified instrument label.

I then marked two moments in *The Hype (Berlin)* by twenty one pilots. Comparing the same vocal phrase around 0:27 and 1:41 drew attention to a drum hit that recedes on the repeat. That gave me a more specific idea to test across songs: do I like the pitch change itself, or the space the arrangement gives it? I haven't established that this predicts my preferences.

I expanded an existing daily monitor to check official releases, try safe local tests where supported and record working methods and limitations for later sessions. GPT-6 Luna was configured for the 8 AM checks. The automation is local and separate from this repository. Its configuration was verified, not its future results.

## Try the 20-second pipeline

You can test the same FFmpeg conversion path on any platform with Python and FFmpeg on PATH. These commands generate 41 seconds of synthetic audio with no speaker playback or model calls.

~~~sh
python lab.py new runs/demo
ffmpeg -v error -n -f lavfi -i "sine=frequency=440:sample_rate=48000:duration=41" -ac 2 runs/demo/source.wav
python capture_windows.py --wav runs/demo/source.wav --segments runs/demo/clips
~~~

Expect three numbered files lasting **20, 20 and 1 seconds**. Offline replay processes the file as fast as possible. Use a fresh directory for every run. The test suite also checks that the first clip exists before the next block arrives. Without FFmpeg, two conversion tests skip locally.

### Windows speaker capture

Use Python 3.14 on Windows with PyAudioWPatch and FFmpeg installed. This records **all sound on the default playback device**, including notifications or calls. Close unrelated audio, use only material you have permission to record and keep the results private. It selects a loopback endpoint and does not open a microphone.

~~~powershell
py -3.14 -m pip install PyAudioWPatch==0.2.12.9
py -3.14 capture_windows.py --seconds 45 --segments runs/live --confirm-speaker-capture
~~~

Play a synthetic clip while capture is active. The WASAPI callback queues PCM blocks while FFmpeg converts each completed 20 seconds into a 16 kHz mono WAV. A shorter tail is flushed on normal completion. A separate listener can open each file after the **Ready** message. No audio is uploaded. To repeat the listening step, provide each finished clip in order to an audio-capable client and ask for timestamped observations. Model access, transfer limits and response latency depend on the client.

The time limit is wall time (up to 600 seconds). Some devices stop delivering samples during silence. Check the reported audio duration against elapsed time and discard incomplete runs or any run that ends in error. For a single original-format WAV, omit `--segments` and use at most 30 seconds. Move any old `runs/speakers.wav` before repeating.

See [verification notes](evidence/segments.md) for what was tested and how this differs from the original session.

## Why we paused Level 1

Paused on December 12, 2026 after seeing 12/60 results. All three methods ranked all six distinct signals correctly. This apparent ceiling motivated a post-hoc stop to prioritize closer pitches. The original schedule and 48 unused trials remain private for possible reliability testing. No claim of perfect reliability follows. See the [Level 2 findings](evidence/level2-batch-04/README.md) and the [comparison design and musical preference follow-up](COMPARISON.md).

I directed the investigation, selected the listening examples and requested the verification and automation. Codex assisted with implementation, measurements and test execution.
