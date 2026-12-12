"""Run only against locked evidence. No access to the private schedule."""
import hashlib
import io
import json
from pathlib import Path
import platform
import secrets
import sys
import time
import wave

import numpy as np
from PIL import Image, ImageDraw
from lab import RATE, score

ROOT = Path("evidence/pitch60")
LABELS = ["low", "middle", "high"]


def read_clip(path, digest):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError("hash mismatch")
    with wave.open(io.BytesIO(data)) as wav:
        if wav.getparams()[:4] != (1, 2, RATE, 36000):
            raise ValueError("unexpected format")
        return np.frombuffer(wav.readframes(36000), "<i2").reshape(3, 12000)


def detect(samples):
    spectrum = abs(np.fft.rfft(samples[:, :9600]))[:, 1:]
    peaks = (spectrum.argmax(axis=1) + 1) * RATE / 9600
    if not spectrum.max(axis=1).all() or len(set(peaks)) != 3:
        raise ValueError("silent or tied pitches")
    return [LABELS[i] for i in peaks.argsort().argsort()], peaks.tolist()


def plot(samples, path):
    x = samples.flatten().astype(float)
    img = Image.new("RGB", (640, 300), "#0b1830")
    pen = ImageDraw.Draw(img)
    for i, block in enumerate(x.reshape(600, 60)):
        pen.line((20+i, 52-block.max()/220, 20+i, 52-block.min()/220), "#55e4cd")
    frames = np.lib.stride_tricks.sliding_window_view(np.pad(x, 600), 1200)[::60][:600]
    spec = abs(np.fft.rfft(frames * np.hanning(1200)))[:, :81]
    shade = np.sqrt(spec / max(1, spec.max()))
    pixels = (shade.T[::-1, :, None] * [245, 183, 80]).astype("uint8")
    img.paste(Image.fromarray(pixels).resize((600, 162)), (20, 105))
    pen.text((20, 275), "Time  ->                                    Frequency increases upward", fill="white")
    img.save(path)


def save(path, data):
    with path.open("x", encoding="utf8") as f:
        json.dump(data, f, indent=2)
        f.write("\n")


def load(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def prepare(folder, rows=None):
    if rows is None:
        rows = load(folder / "results.json")
    if len(rows) != 6:
        raise ValueError("complete batches only")
    work = Path("runs") / ("visual-" + folder.name)
    work.mkdir(parents=True, exist_ok=False)
    secrets.SystemRandom().shuffle(rows)
    mapping = []
    for i, row in enumerate(rows):
        start = time.perf_counter()
        samples = read_clip(folder / f"{row['trial']:02}.wav", row["sha256"])
        plot(samples, work / f"{i}.png")
        mapping.append(dict(trial=row["trial"], render_ms=(time.perf_counter()-start)*1000))
    save(work / "map.json", mapping)


def visual(folder, answer):
    work = Path("runs") / ("visual-" + folder.name)
    present(work, answer, lambda i: work / f"{i}.png")


def present(work, answer, path):
    for i in range(6):
        result = work / f"{i}.json"
        if result.exists():
            continue
        dispatch = work / f"{i}.start"
        if dispatch.exists():
            if not answer:
                raise ValueError("already dispatched")
            save(result, dict(raw=answer, seconds=time.time()-load(dispatch)))
            answer = []
        else:
            if answer:
                raise ValueError("start first")
            save(dispatch, time.time())
            print(path(i).resolve())
            return
    print("locked")


def judge(expected, raw):
    if raw == ["unavailable"] or sorted(raw) != sorted(LABELS):
        return dict(prediction=raw, exact=False, positions_correct=0,
                    status="unavailable" if raw == ["unavailable"] else "invalid")
    return dict(**score(expected, raw), status="valid")


def finish(folder):
    work = Path("runs") / ("visual-" + folder.name)
    answers = [load(work / f"{i}.json") for i in range(6)]
    rows = {r["trial"]: r for r in load(folder / "results.json")}
    output = []
    for i, (item, ans) in enumerate(zip(load(work / "map.json"), answers)):
        row = rows[item["trial"]]
        path = folder / f"{item['trial']:02}.wav"
        cpu = time.process_time_ns()
        start = time.perf_counter_ns()
        try:
            pred, peaks = detect(read_clip(path, row["sha256"]))
            error = None
        except (ValueError, wave.Error, EOFError, OSError) as exc:
            pred, peaks, error = ["unavailable"], [], str(exc)
        ms = (time.perf_counter_ns()-start)/1e6
        cpu_ms = (time.process_time_ns()-cpu)/1e6
        output.append(dict(**item, image_order=i+1, sha256=row["sha256"],
            visual=dict(**judge(row["expected"], ans["raw"]), seconds=ans["seconds"]),
            dsp=dict(**judge(row["expected"], pred), peaks=peaks, error=error, ms=ms, cpu_ms=cpu_ms)))
    save(folder / "comparison.json", dict(python=platform.python_version(), numpy=np.__version__,
         pillow=Image.__version__, platform=platform.system(), rows=output))


if __name__ == "__main__":
    action, batch, *answer = sys.argv[1:]
    folder = ROOT / f"batch-{int(batch):02}"
    if action == "prepare":
        prepare(folder)
    elif action == "visual":
        visual(folder, answer)
    elif action == "finish":
        finish(folder)
    else:
        raise SystemExit("use prepare, visual or finish")
