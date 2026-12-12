"""Optional Windows speaker capture. Only run with your own test playback."""
import argparse
from pathlib import Path
import wave

import pyaudiowpatch as pa

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--seconds", type=int, choices=range(1, 31), required=True)
parser.add_argument("--confirm-speaker-capture", action="store_true", required=True)
args = parser.parse_args()
path = Path("runs/speakers.wav")
path.parent.mkdir(exist_ok=True)
with pa.PyAudio() as audio:
    device = audio.get_default_wasapi_loopback()
    if not device["isLoopbackDevice"]:
        parser.error("No speaker loopback available.")
    rate = int(device["defaultSampleRate"])
    channels = device["maxInputChannels"]
    frames = bytearray()

    def collect(data, count, timing, status):
        if status:
            return None, pa.paAbort
        frames.extend(data)
        return None, pa.paContinue

    print("Capturing all default output. Play your test audio now.", flush=True)
    import time
    stream = audio.open(format=pa.paInt16, channels=channels, rate=rate,
                        input=True, input_device_index=device["index"],
                        stream_callback=collect)
    try:
        time.sleep(args.seconds)
        if not stream.is_active():
            parser.error("Stream stopped early. Retry with other audio apps closed.")
    finally:
        stream.close()
if not any(frames):
    parser.error("No audio received. Check the default playback device.")
with path.open("xb") as file, wave.open(file, "wb") as out:
    out.setparams((channels, 2, rate, 0, "NONE", ""))
    out.writeframes(frames)
print(path, round(len(frames) / (rate * channels * 2), 2), "seconds received")
