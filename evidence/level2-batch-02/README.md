# Level 2 · Batch 2

December 12, 2026 · [Protocol](../level2/README.md) · unchanged scripts at d933a7586dcef9bb6f9cd2f1883f7d4a4ddb2903. From a new empty working directory with runs and evidence subdirectories, invoke the original level2.py by path with init, audio, visual and score as in the protocol. The key SHA-256 printed before presentation was f4551e2317daef7869df925fc956a8b7c62509d0124856f2c5fe78dbc8e8bcd6.

Six direct WAV presentations followed by six independently shuffled PNG presentations in one fresh Codex chat. First answers saved sequentially without retries or feedback. Both routes locked before inspecting keys, results or prior predictions. [Audio](results.json) and [visual and FFT](comparison.json) share trial numbers. Image order was 3, 2, 4, 5, 6, 1.

| Route | Exact | Positions | Valid | Total elapsed |
|---|---:|---:|---:|---:|
| Audio | 1/6 | 7/18 | 6/6 | 20.71 s |
| Image | 5/6 | 15/18 | 6/6 | 19.10 s |
| FFT | 6/6 | 18/18 | 6/6 | 5.53 ms |

Audio got trial 5 right. Images missed trial 6, the fifth image. Both routes labeled that ascending clip middle, high, low. On exact orders, images beat audio 4 times with 2 ties. FFT beat audio 5 times with 1 tie and images once with 5 ties. Response intervals include tool overhead. Rendering took another 90.65 ms. Six detector calls include file reads and recorded 0 ms CPU at available resolution. Model version, compute and cost unverified.

After scoring, checked the key digest, all WAV hashes, raw responses, mapping, scores and lock timestamps. Each mono 24 kHz PCM16 clip had three 9,600-sample tones followed individually by 2,400 silent samples. Counting nonpositive-to-positive crossings per tone and multiplying by 2.5 confirmed all 18 frequencies and all six permutations. Brightest spectrogram rows at each tone center independently matched each mapped order.

Batch 2 used Python 3.15.0, NumPy 2.5.5 and Pillow 13.0.0. Repeating the rendering and detector checks with Batch 1 versions (3.14.3, 2.4.2 and 12.1.1) reproduced every pixel and FFT peak. All six newly generated WAVs matched Batch 1 bytes by content after reordering. This replicates presentations of six signals. Known permutations allow elimination and shared context allows carryover. The two passes cannot establish a pitch threshold or reliable accuracy.
