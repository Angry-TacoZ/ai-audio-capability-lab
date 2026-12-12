"""Recreate the two public stimuli without rerunning any model."""
import json
from pathlib import Path

from lab import PITCH, render, score

if __name__ == "__main__":
    trials = json.loads(Path("evidence/trials.json").read_text(encoding="utf-8-sig"))
    folder = Path("runs/replay")
    folder.mkdir(parents=True, exist_ok=True)
    labels = {hz: label for label, hz in PITCH.items()}
    for trial in trials:
        order = [labels[hz] for hz in trial["hz"]]
        render(folder / f"trial-{trial['trial']}.wav", order)
        print(trial["trial"], score(order, trial["prediction"]))
