"""Bounded Windows loopback capture or offline PCM WAV replay."""
import argparse
from pathlib import Path
from queue import Empty, Full, Queue
import shutil
import subprocess
import time
import wave


def live(seconds):
    import pyaudiowpatch as pa

    with pa.PyAudio() as audio:
        device = audio.get_default_wasapi_loopback()
        if not device["isLoopbackDevice"]:
            raise ValueError("No speaker loopback available.")
        rate = int(device["defaultSampleRate"])
        channels = device["maxInputChannels"]
        pending = Queue(maxsize=100)
        errors = []
        deadline = time.monotonic() + seconds

        def collect(data, count, timing, status):
            if time.monotonic() >= deadline:
                return None, pa.paComplete
            try:
                if not status:
                    pending.put_nowait(data)
                    return None, pa.paContinue
            except Full:
                pass
            errors.append("Capture interrupted or queue full. Discard this run.")
            return None, pa.paAbort

        print("Capturing all default speaker output.", flush=True)
        stream = audio.open(format=pa.paInt16, channels=channels, rate=rate,
                            input=True, input_device_index=device["index"],
                            frames_per_buffer=rate // 10, stream_callback=collect)
        try:
            while time.monotonic() < deadline:
                if errors:
                    raise ValueError(errors[0])
                try:
                    yield rate, channels, pending.get(timeout=0.1)
                except Empty:
                    continue
        finally:
            stream.close()
        if errors:
            raise ValueError(errors[0])
        while not pending.empty():
            yield rate, channels, pending.get_nowait()


def replay(path):
    with wave.open(str(path), "rb") as src:
        if src.getsampwidth() != 2:
            raise ValueError("Expected 16-bit PCM WAV.")
        rate, channels = src.getframerate(), src.getnchannels()
        while data := src.readframes(max(1, rate // 10)):
            yield rate, channels, data


def encode(folder, index, data, rate, channels):
    target = folder / f"clip-{index:03}.wav"
    tmp = target.with_suffix(".part")
    try:
        subprocess.run(["ffmpeg", "-v", "error", "-n", "-f", "s16le",
                        "-ar", str(rate), "-ac", str(channels), "-i", "pipe:0",
                        "-ac", "1", "-ar", "16000", "-c:a", "pcm_s16le",
                        "-f", "wav", str(tmp)], input=data, check=True, timeout=15)
        with wave.open(str(tmp), "rb") as wav:
            expected = len(data) * 16000 / (2 * channels * rate)
            if (wav.getparams()[:3] != (1, 2, 16000) or not wav.getnframes()
                    or abs(wav.getnframes() - expected) > 1):
                raise ValueError("Unexpected output format or duration.")
        tmp.rename(target)
        print("Ready", target, flush=True)
    finally:
        tmp.unlink(missing_ok=True)


def save(blocks, folder=None):
    if folder:
        folder.mkdir(parents=True, exist_ok=False)
    buf = bytearray()
    total = 0
    audible = False
    index = 1
    for rate, channels, data in blocks:
        total += len(data)
        audible = audible or any(data)
        buf.extend(data)
        size = 20 * rate * channels * 2
        while folder and len(buf) >= size:
            encode(folder, index, buf[:size], rate, channels)
            del buf[:size]
            index += 1
    if not audible:
        raise ValueError("No nonzero audio received. Discard this run.")
    if folder:
        if buf:
            encode(folder, index, buf, rate, channels)
    else:
        path = Path("runs/speakers.wav")
        path.parent.mkdir(exist_ok=True)
        with path.open("xb") as file, wave.open(file, "wb") as out:
            out.setparams((channels, 2, rate, 0, "NONE", ""))
            out.writeframes(buf)
        print(path)
    print(round(total / (rate * channels * 2), 3), "seconds received")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--wav", type=Path, help="Offline replay, no audio device")
    source.add_argument("--confirm-speaker-capture", action="store_true")
    parser.add_argument("--seconds", type=int)
    parser.add_argument("--segments", type=Path, help="New folder for 20-second clips")
    args = parser.parse_args()
    if args.wav and (not args.segments or args.seconds is not None):
        parser.error("--wav requires --segments and excludes --seconds")
    limit = 600 if args.segments else 30
    if not args.wav and not 1 <= (args.seconds or 0) <= limit:
        parser.error(f"Specify --seconds between 1 and {limit}")
    if args.segments and not shutil.which("ffmpeg"):
        parser.error("Install FFmpeg and put it on PATH.")
    if not args.segments and Path("runs/speakers.wav").exists():
        parser.error("Move runs/speakers.wav before recording again.")
    blocks = replay(args.wav) if args.wav else live(args.seconds)
    try:
        save(blocks, args.segments)
    except (OSError, ValueError, ImportError, wave.Error, EOFError,
            subprocess.SubprocessError) as exc:
        parser.error(f"Capture failed. Discard partial output. {exc}")
    finally:
        blocks.close()


if __name__ == "__main__":
    main()
