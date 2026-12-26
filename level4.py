"""Local two-voice batches. See LEVEL4.md."""
import itertools
import secrets
import sys
import time
import wave
from pathlib import Path

import numpy as np
from compare import LABELS, detect, judge, load, plot, read_clip, save
from lab import RATE
from level3 import acquire, digest, revision

ROOT = Path("runs/level4")
TARGET = dict(zip(LABELS, [250, 400, 650]))
OTHER = dict(zip(LABELS, [310, 470, 730]))
WEIGHTS = np.array([1., .65, .35])
SOURCES = ["level4.py", "LEVEL4.md", "level3.py", "compare.py", "lab.py"]


# Batch 1 is the original pilot. Each invocation runs a single condition.
CONDITIONS = {1: "pilot", 2: "replication", 3: "louder", 4: "quieter", 5: "mellow", 6: "contrary"}
BATCH = 1


def components():
    weights = np.array([1., .22, .12]) if BATCH == 5 else WEIGHTS
    db = {3: 6, 4: -6}.get(BATCH, 0)
    return weights / np.linalg.norm(weights) * 10**(db/20)


def synth(order, other):
    pcm = np.zeros((3, 12000))
    phase = np.arange(9600)*2*np.pi/RATE
    for block, t, d in zip(pcm, order, other):
        tone = sum(w*np.sin(h*TARGET[t]*phase) for h, w in enumerate(components(), 1))
        block[:9600] = tone + np.sin(OTHER[d]*phase)
    return np.rint(pcm*28000/np.max(abs(pcm))).astype("<i2")


def verify(pcm, order, other):
    if not np.array_equal(pcm, synth(order, other)) or pcm[:, 9600:].any():
        raise ValueError("PCM mismatch")
    for block, t, d in zip(pcm, order, other):
        hz = np.array([TARGET[t]*h for h in (1, 2, 3)] + [OTHER[d]])
        amp = np.sin(2*np.pi*hz[:, None]*np.arange(9600)/RATE) @ block[:9600] / 4800
        if amp[-1] <= 0 or not np.allclose(amp[:3]/amp[-1], components(), atol=.0001):
            raise ValueError("component mismatch")


def harmonic(pcm):
    power = abs(np.fft.rfft(pcm[:, :9600]))**2
    candidates = np.array(list(TARGET.values()))
    bins = (candidates[:, None]*[2, 3]/2.5).astype(int)
    peaks = candidates[power[:, bins].sum(axis=2).argmax(axis=1)]
    if len(set(peaks)) != 3:
        raise ValueError("tied estimates")
    return [LABELS[i] for i in peaks.argsort().argsort()], peaks.tolist()


def start():
    ROOT.mkdir(parents=True)
    rng = secrets.SystemRandom()
    perms = list(itertools.permutations(LABELS))
    visual = rng.sample(range(6), 6)
    trials = []
    for i, order in enumerate(rng.sample(perms, 6)):
        if BATCH == 6:
            other = tuple(LABELS[2-LABELS.index(a)] for a in order)
        else:
            other = rng.choice([p for p in perms if all(a != b for a, b in zip(order, p))])
        pcm = synth(order, other)
        verify(pcm, order, other)
        path = ROOT/f"{i}.wav"
        with wave.open(str(path), "wb") as f:
            f.setparams((1, 2, RATE, 0, "NONE", ""))
            f.writeframes(pcm.tobytes())
        image = ROOT/f"{visual.index(i)+6}.png"
        plot(pcm.astype(float)*8000/28000, image)
        trials.append(dict(order=order, other=other, wav=digest(path), png=digest(image)))
    save(ROOT/"key.json", dict(trials=trials, visual=visual))
    info = dict(batch=BATCH, condition=CONDITIONS[BATCH], revision=revision(), started=time.time(), key=digest(ROOT/"key.json"),
                sources={p:digest(Path(p)) for p in SOURCES})
    save(ROOT/"manifest.json", info)
    return info["key"]


def finish(key):
    answers = [load(ROOT/f"{i}.json") for i in range(12)]
    rows = []
    for i, item in enumerate(key["trials"]):
        j = 6 + key["visual"].index(i)
        pcm = read_clip(ROOT/f"{i}.wav", item["wav"])
        verify(pcm, item["order"], item["other"])
        if digest(ROOT/f"{j}.png") != item["png"]:
            raise ValueError("image mismatch")
        row = dict(trial=i+1, image_order=j-5, **item)
        for name, slot in (("audio", i), ("visual", j)):
            a = answers[slot]
            row[name] = dict(**a, **judge(item["order"], a["raw"]))
        for name, method in (("fft", detect), ("harmonic", harmonic)):
            begin = time.perf_counter()
            try:
                pred, peaks = method(pcm)
                error = None
            except ValueError as exc:
                pred, peaks, error = ["unavailable"], [], str(exc)
            elapsed = time.perf_counter()-begin
            row[name] = dict(**judge(item["order"], pred), seconds=elapsed, peaks=peaks, error=error)
        rows.append(row)
    save(ROOT/"results.json", rows)
    return digest(ROOT/"results.json")


def run(action, *args):
    if action == "start":
        return start()
    info = load(ROOT/"manifest.json")
    if digest(ROOT/"key.json") != info["key"] or any(digest(Path(p)) != h for p,h in info["sources"].items()):
        raise ValueError("protocol or key changed")
    key = load(ROOT/"key.json")
    slot = next((i for i in range(12) if not (ROOT/f"{i}.json").exists()), 12)
    if action == "next":
        return acquire(ROOT, slot, key)
    if action == "answer" and slot < 12 and len(args)>=2 and args[0]==str(slot):
        dispatch = load(ROOT/f"{slot}.start")
        now = time.time()
        save(ROOT/f"{slot}.json", dict(raw=list(args[1:]), dispatch=dispatch, utc=now, seconds=now-dispatch))
        return "locked" if slot==11 else f"saved {slot}"
    if action == "finish" and slot==12:
        return finish(key)
    raise ValueError("incorrect slot or incomplete batch")


if __name__ == "__main__":
    action, batch, *args = sys.argv[1:]
    BATCH = int(batch)
    if BATCH not in CONDITIONS:
        raise ValueError("unknown batch")
    if BATCH != 1:
        ROOT = ROOT / f"batch-{BATCH:02}"
    print(run(action, *args))
