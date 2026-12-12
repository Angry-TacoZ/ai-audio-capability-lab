# How we got audio into the model

[Back to the lab](../README.md) · December 12, 2026 · Windows, Chrome and Codex

I directed the experiment and chose the musical moments. Codex operated the player, wrote the capture scripts and ran the checks. This is a reconstruction from our session observations and the saved recording. The public lab reproduces the synthetic tests. It includes no commercial audio or private session logs.

## 1. A track ID was a false lead

The web tool couldn't open my YouTube Music link, so I pointed Codex to my offline download. Chrome's IndexedDB contained the song ID and ten data files totaling about 10 MB. Codex initially said it had found the song. That was premature.

FFmpeg tried each file and one combined byte stream. All eleven attempts produced zero decoded audio bytes. We had evidence of a database entry, but we couldn't establish which files belonged to the track or why decoding failed. Encryption was one possibility we never confirmed. We stopped there and switched to normal playback.

## 2. The play button, the speakers and the model were separate checks

I asked whether Computer Use could listen through the browser. It could operate the player and read its clock. We still needed an audio source. We selected the default speaker loopback with PyAudioWPatch and checked the device's loopback flag before opening it.

- **Signal present.** A six-second capture produced nonzero samples. A separate short frequency check found low-end peaks. Those measurements established that Windows was delivering audio.
- **Delivery unconfirmed.** The tool result said it had omitted the audio item. Numerical measurements were available, but we couldn't claim direct listening.
- **Start missed.** To isolate the first five seconds, I paused other playback. In one retry the player reached 0:06 while the recorder returned zero buffers after 35 seconds. Continuous reads and a silent output stream also failed to yield a usable opening in those attempts.

We changed several things on the next pass. We never isolated the cause of those empty captures. A moving playback clock alone would have been a poor success criterion.

## 3. Build a reference recording we could inspect twice

I suggested screen recording so we could go back to the exact same performance. The first FFmpeg window grab using `gdigrab` produced a black frame. With `gfxcapture` on the same Chrome window, we could see the player. We cropped the browser chrome, started the recorder before playback and played the queued song from zero.

The screen and sound took different paths. FFmpeg captured the window. Python captured 48 kHz stereo PCM from WASAPI loopback in 100 ms blocks. We kept the microphone out of the recording and verified its Windows state afterward. Loopback can include other apps, so this did not prove perfect source isolation.

We checked the player clock against recorded frames, located the gap before autoplay and combined the streams. FFmpeg decoded the resulting MP4 through the end without errors. FFprobe reported 321 seconds of stereo audio and 320.7 seconds of video. The first, middle and last sampled frames showed the intended track. That established coverage, with no claim of sample-accurate synchronization.

### What the first five seconds actually showed

We used FFmpeg's silence detector with a threshold of −75 dB and a minimum duration of 0.4 seconds. These times are relative to the saved file, including its quiet lead-in.

| Event | File time | Relative to first audible sound |
| --- | ---: | ---: |
| End of quiet lead-in | 0.777 s | 0.000 s |
| Start of the first gap | 1.162 s | 0.385 s |
| End of the first gap | 1.699 s | 0.922 s |
| Second gap | 2.897–3.573 s | 2.120–2.796 s |

The first gap lasted 0.537 seconds. That was enough to locate the change. The description of a breathy sound giving way to a swelling synth came later, from listening. The threshold alone cannot identify the instrument.

## 4. Challenge the capability claim

I asked why Codex was still relying on frequency measurements when OpenAI had announced native audio. After checking the [Astra announcement](https://openai.com/index/introducing-gpt-6-3-astra/), we retried with a short, complete WAV from the saved file. The session produced a listening description. We then tested the delivery path at a larger size.

| Transfer | Observed result |
| --- | --- |
| 5 seconds, mono, 24 kHz | A complete WAV reached the audio input. |
| 40 seconds, mono, 16 kHz | The returned string contained 1,048,604 characters. The audio payload alone required over 1.7 million base64 characters. We rejected the incomplete result. |
| 20 seconds, mono, 16 kHz | 853,440 characters per WAV. Fifteen clips plus a final 21-second clip covered all 321 seconds. |

For this quiet recording we applied 20 dB of gain. That setting could clip louder material. The helper checked the WAV prefix and minimum encoded length before passing a data URL to the audio tool. Those checks catch obvious truncation. For a stronger test, decode the returned bytes and compare their digest with the source WAV.

The 40-second failure occurred while transporting encoded data. We did not establish a model audio-duration limit. The successful segmented pass took about 39 seconds from the first extraction attempt to the final timing check, using a file already on disk. Recording had taken real time. Neither that interval nor FFmpeg's much faster decode rate measures model inference speed in isolation.

## 5. Simplify the setup and test the listener

For later songs we dropped screen capture. While playback continued, FFmpeg read finished sections of a growing WAV and the session passed them to an audio input tool. This let us replay a phrase alongside its repeat without waiting for the whole song. The [public helper](../capture_windows.py) now queues incoming audio in memory and publishes finished clips during capture. It leaves delivery to the listener.

Musical descriptions are hard to grade. We switched to synthetic tones with a known order, hid the key and asked for relative pitch. The [two records](trials.json) have different evidentiary strength. On the better-documented repeat the listener identified the highest tone but reversed the other two. That is why the [offline tests](../test_lab.py) check the generated audio and scorer independently of any claims about listening accuracy.

## 6. Change what happens next time

I added a standing instruction to check current documentation, try a safe example, and record what worked before declaring a capability unavailable. I also expanded my existing 8 AM update monitor to keep brief release notes and a separate local verification log. The monitor uses GPT-6 Luna at low reasoning effort. Its job includes flagging tests that require another model.

The configuration was checked during setup. A scheduled run was still pending at that point. The [sanitized template](../templates/capability-monitor.md) shows how to adapt the workflow. This repository's GitHub Actions workflow only runs the synthetic offline tests. It has no access to my desktop monitor.
