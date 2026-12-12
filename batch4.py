import sys
import level2 as run
from compare import Path, LABELS, present, visual
run.folder = Path("evidence/level2-batch-04")
run.work = Path("runs/level2-batch-04")
run.hz = dict(zip(LABELS, [780, 800, 820]))
action,*answer = sys.argv[1:]
if action == "init":
    run.init()
elif action == "audio":
    present(run.work, answer, lambda i: run.folder / f"{i+1:02}.wav")
elif action == "visual":
    visual(run.folder, answer)
elif action == "score":
    run.score_all()
