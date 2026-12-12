"""Six matched close-pitch trials. Reveal keys only after both routes lock."""
import hashlib
import itertools
import secrets
import sys
from compare import ROOT, LABELS, load, save, prepare, visual, finish, judge, Path, present
from lab import render

folder = ROOT.parent / "level2"
work = Path("runs/level2")
hz = dict(zip(LABELS, [580, 600, 620]))


def init():
    work.mkdir(exist_ok=False)
    folder.mkdir(exist_ok=False)
    orders = list(itertools.permutations(LABELS))
    secrets.SystemRandom().shuffle(orders)
    rows = []
    for n, order in enumerate(orders, 1):
        path = folder / f"{n:02}.wav"
        render(path, order, hz)
        rows.append(dict(trial=n, expected=order, sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
    save(work / "key.json", rows)
    prepare(folder, rows)
    print(hashlib.sha256((work / "key.json").read_bytes()).hexdigest())


def score_all():
    for i in range(6):
        load(Path("runs") / ("visual-" + folder.name) / f"{i}.json")
    answers = [load(work / f"{i}.json") for i in range(6)]
    rows = load(work / "key.json")
    for row, a in zip(rows, answers):
        row.update(judge(row["expected"], a["raw"]), seconds=a["seconds"])
    save(folder / "results.json", rows)
    finish(folder)


if __name__ == "__main__":
    action, *answer = sys.argv[1:]
    if action == "init":
        init()
    elif action == "audio":
        present(work, answer, lambda i: folder / f"{i+1:02}.wav")
    elif action == "visual":
        visual(folder, answer)
    elif action == "score":
        score_all()

