"""Local, one-presentation-at-a-time noise evaluation. Run from repo root."""
import hashlib
import itertools
import json
from pathlib import Path
import platform
import secrets
import subprocess
import sys
import time
import wave

import numpy as np
import PIL
from compare import detect, judge, load, plot, read_clip, save
from lab import PITCH, RATE

ROOT = Path("evidence/level3")
STATE = ROOT / "batch-state" / "STUDY_STATUS.json"
PLAN = Path("STUDY_STATUS.json")
SOURCES = ("level3.py", "lab.py", "compare.py", "requirements.txt", "STUDY_PLAN.md", "RUNBOOK.md", "STUDY_STATUS.json")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def signal(order):
    x = np.zeros((3, 12000))
    for part, label in zip(x, order):
        part[:9600] = np.sin(2*np.pi*PITCH[label]*np.arange(9600)/RATE)
    return x


def mix(order, db, seed):
    tone = signal(order)
    noise = np.random.default_rng(seed).standard_normal(tone.shape)
    noise *= np.linalg.norm(tone) / np.linalg.norm(noise[:, :9600]) * 10**(-db/20)
    combined = tone + noise
    gain = 28000 / np.max(np.abs(combined))
    return np.rint(combined * gain).astype("<i2"), float(gain)


def validate(path, item, db):
    samples = read_clip(path, item["wav"])
    expected, gain = mix(item["order"], db, item["seed"])
    if not np.array_equal(expected, samples) or np.abs(samples.astype(float)).max() != 28000:
        raise ValueError("PCM mismatch")
    clean = signal(item["order"])[:, :9600] * gain
    residual = samples[:, :9600] - clean
    measured = 10*np.log10(np.sum(clean**2)/np.sum(residual**2))
    if abs(measured-db) > 0.01:
        raise ValueError("SNR outside tolerance")
    return samples, float(measured)


def create(folder, db):
    orders = list(itertools.permutations(PITCH))
    rng = secrets.SystemRandom()
    rng.shuffle(orders)
    visual = list(range(6))
    rng.shuffle(visual)
    trials = []
    for i, order in enumerate(orders):
        seed = secrets.randbits(64)
        pcm, gain = mix(order, db, seed)
        path = folder / f"{i}.wav"
        with wave.open(str(path), "wb") as f:
            f.setparams((1, 2, RATE, 0, "NONE", ""))
            f.writeframes(pcm.tobytes())
        image = folder / f"{visual.index(i)+6}.png"
        plot(pcm.astype(float)*8000/28000, image)
        item = dict(order=order, seed=seed, gain=gain, wav=digest(path), png=digest(image))
        validate(path, item, db)
        trials.append(item)
    save(folder / "key.json", dict(trials=trials, visual=visual))


def acquire(folder, slot, key):
    if slot >= 12:
        raise ValueError("batch locked")
    path = folder / (f"{slot}.wav" if slot < 6 else f"{slot}.png")
    i = slot if slot < 6 else key["visual"][slot-6]
    if digest(path) != key["trials"][i][path.suffix[1:]]:
        raise ValueError("delivery integrity failure")
    save(folder / f"{slot}.start", time.time())
    return str(path.resolve())


def score_batch(folder, key, db):
    answers = [load(folder / f"{i}.json") for i in range(12)]
    rows = []
    for i, item in enumerate(key["trials"]):
        j = 6 + key["visual"].index(i)
        path = folder / f"{i}.wav"
        samples, measured = validate(path, item, db)
        if digest(folder / f"{j}.png") != item["png"]:
            raise ValueError("image integrity failure")
        row = dict(trial=i+1, image_order=j-5, measured_db=measured, **item)
        for name, slot in (("audio", i), ("visual", j)):
            a = answers[slot]
            row[name] = dict(**a, **judge(item["order"], a["raw"]))
        start = time.perf_counter()
        try:
            prediction, peaks = detect(samples)
            error = None
        except ValueError as exc:
            prediction, peaks, error = ["unavailable"], [], str(exc)
        elapsed = time.perf_counter()-start
        row["fft"] = dict(**judge(item["order"], prediction), seconds=elapsed, peaks=peaks, error=error)
        rows.append(row)
    save(folder / "results.json", rows)


def revision():
    return subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()


def run(action, args):
    state = load(STATE if STATE.exists() else PLAN)
    batch = next((b for b in state if b["status"] == "active"), None)
    pending = next((b for b in state if b["status"] == "pending"), None)
    if action == "status":
        return json.dumps(state)
    if action == "start":
        if batch or not pending or any(b["status"] == "interrupted" for b in state):
            raise ValueError("active batch or no pending batch")
        batch = pending
    if not batch or not args or args[0] != str(batch["batch"]):
        raise ValueError("provide the current batch number")
    folder = ROOT / f"batch-{batch['batch']:02}"
    db = batch["snr_db"]
    if action == "start":
        folder.mkdir()
        create(folder, db)
        batch.update(status="active", started=time.time(), revision=revision(),
                     key_sha256=digest(folder / "key.json"), python=platform.python_version(),
                     numpy=np.__version__, pillow=PIL.__version__,
                     sources={p: digest(Path(p)) for p in SOURCES})
    elif action == "interrupt":
        if len(args) != 2 or args[1] not in ("delivery", "context", "operator", "technical"):
            raise ValueError("supply interruption category")
        batch.update(status="interrupted", reason=args[1], ended=time.time())
    else:
        if digest(folder / "key.json") != batch["key_sha256"] or any(
                digest(Path(p)) != h for p, h in batch["sources"].items()):
            raise ValueError("key or protocol changed")
        key = load(folder / "key.json")
        i = next((n for n in range(12) if not (folder / f"{n}.json").exists()), 12)
        if action == "next":
            return acquire(folder, i, key)
        if action == "answer" and i < 12 and len(args) >= 3 and args[1] == str(i):
            dispatch = load(folder / f"{i}.start")
            now = time.time()
            save(folder / f"{i}.json", dict(raw=args[2:], dispatch=dispatch, utc=now, seconds=now-dispatch))
            return "locked" if i == 11 else f"saved {i}"
        if action != "finish" or i != 12:
            raise ValueError("incorrect slot, command or incomplete batch")
        score_batch(folder, key, db)
        batch.update(status="complete", ended=time.time(), results_sha256=digest(folder / "results.json"))
    STATE.parent.mkdir(exist_ok=True)
    temp = STATE.with_suffix(".tmp")
    temp.write_text(json.dumps(state, indent=2), encoding="utf8")
    temp.replace(STATE)
    return json.dumps(batch)


def main():
    lock = ROOT / ".lock"
    lock.mkdir()
    try:
        print(run(sys.argv[1], sys.argv[2:]))
    finally:
        lock.rmdir()


if __name__ == "__main__":
    main()
