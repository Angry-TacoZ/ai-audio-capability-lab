import base64
import json
from pathlib import Path
from compare import ROOT, load, read_clip, detect, judge, plot


def collect():
    data = []
    for file in sorted(ROOT.glob("batch-*/comparison.json")):
        folder = file.parent
        rows = load(file)["rows"]
        native = load(folder / "results.json")
        assert len(native) == len(rows) == 6
        assert sorted(r["image_order"] for r in rows) == list(range(1, 7))
        for a, b in zip(native, sorted(rows, key=lambda r: r["trial"])):
            assert a["trial"] == b["trial"] == len(data)+1
            assert a["sha256"] == b["sha256"]
            path = folder / f"{a['trial']:02}.wav"
            samples = read_clip(path, a["sha256"])
            pred, peaks = detect(samples)
            assert (pred, peaks) == (b["dsp"]["prediction"], b["dsp"]["peaks"])
            for r in (a, b["visual"], b["dsp"]):
                for k, v in judge(a["expected"], r["prediction"]).items():
                    assert r.get(k, "valid") == v
            data.append(dict(**b, audio=a))
    return data


if __name__ == "__main__":
    data = collect()
    out = Path("docs")
    out.mkdir(exist_ok=True)
    for row in data:
        n = row["trial"]
        path = ROOT / f"batch-{(n-1)//6+1:02}" / f"{n:02}.wav"
        plot(read_clip(path, row["sha256"]), out / f"{n}.png")
        row["wav"] = base64.b64encode(path.read_bytes()).decode()
    page = Path("templates/dashboard.html").read_text(encoding="utf-8-sig")
    (out / "index.html").write_text(page.replace("/*DATA*/", json.dumps(data).replace("<", r"\u003c")), encoding="utf8", newline="\n")
    for k in ("audio", "dsp", "visual"):
        print(k, sum(r[k]["exact"] for r in data), "of", len(data))
