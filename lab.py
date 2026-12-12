"""A small, offline relative-pitch test. No model or audio device required."""
import argparse
import json
import math
from pathlib import Path
import secrets
import struct
import wave

RATE = 24000
PITCH = {"low": 300, "middle": 600, "high": 1200}


def render(path, order, pitches=PITCH):
    with wave.open(str(path), "wb") as out:
        out.setparams((1, 2, RATE, 0, "NONE", ""))
        for label in order:
            hz = pitches[label]
            samples = (int(8000 * math.sin(i * hz * math.pi / 12000))
                       for i in range(9600))
            out.writeframes(struct.pack("<9600h", *samples) + bytes(4800))


def create(folder):
    order = secrets.SystemRandom().sample(list(PITCH), 3)
    folder.mkdir(parents=True, exist_ok=False)
    render(folder / "clip.wav", order)
    (folder / "key.json").write_text(json.dumps(order), encoding="utf-8")


def score(expected, prediction):
    for order in (expected, prediction):
        if not isinstance(order, list) or sorted(order) != sorted(PITCH):
            raise ValueError("Use low, middle and high exactly once each.")
    return {"expected": expected, "prediction": prediction,
            "positions_correct": sum(a == b for a, b in zip(expected, prediction)),
            "exact": expected == prediction}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("new").add_argument("folder", type=Path)
    check = commands.add_parser("score")
    check.add_argument("folder", type=Path)
    check.add_argument("prediction", nargs=3, choices=PITCH)
    args = parser.parse_args()
    try:
        if args.action == "new":
            create(args.folder)
            print("Share only", args.folder / "clip.wav")
        else:
            key = json.loads((args.folder / "key.json").read_text(encoding="utf-8"))
            result = json.dumps(score(key, args.prediction), indent=2)
            with (args.folder / "result.json").open("x", encoding="utf-8") as out:
                out.write(result + "\n")
            print(result)
    except (OSError, ValueError, TypeError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
