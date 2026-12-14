import base64
import json
from pathlib import Path
from compare import ROOT, load, read_clip, detect, judge, plot


def close_folder(batch):
    return ROOT.parent / ("level2" if batch == 1 else f"level2-batch-{batch:02}")


def collect(close=False, batch=1):
    data = []
    files = [close_folder(batch) / "comparison.json"] if close else sorted(ROOT.glob("batch-*/comparison.json"))
    for file in files:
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
            data.append(dict(**b, audio=a, batch=batch if close else (a["trial"]-1)//6+1, level=2 if close else 1))
    return data


def noise_trials(out, batch, target_db):
    from level3 import ROOT as noise_root, digest, validate

    folder = noise_root / f"published-{batch:02}"
    rows = load(folder / "results.json")
    assert [r["trial"] for r in rows] == list(range(1, 7))
    assert sorted(r["image_order"] for r in rows) == list(range(1, 7))
    for r in rows:
        n = r["trial"]
        path = folder / f"{n-1}.wav"
        samples, db = validate(path, r, target_db)
        assert abs(db - r["measured_db"]) < 1e-8
        assert detect(samples) == (r["fft"]["prediction"], r["fft"]["peaks"])
        for method in ("audio", "visual", "fft"):
            answer = r[method]
            for k, v in judge(r["order"], answer["prediction"]).items():
                assert answer[k] == v
        image = f"noise-b{batch}-{n}.png"
        plot(samples.astype(float)*8000/28000, out / image)
        assert digest(out / image) == r["png"]
        # JSON numbers in browser exports cannot preserve arbitrary 64-bit seeds.
        yield dict(level=3, batch=batch, target_db=target_db, trial=n, image=image, sha256=r["wav"],
                   wav=base64.b64encode(path.read_bytes()).decode(), seed=str(r["seed"]),
                   measured_db=r["measured_db"], image_order=r["image_order"],
                   audio=r["audio"], visual=r["visual"],
                   dsp=dict(r["fft"], ms=1000*r["fft"]["seconds"]))


if __name__ == "__main__":
    data = collect()
    for batch in range(1, 5):
        data.extend(collect(True, batch))
    out = Path("docs")
    out.mkdir(exist_ok=True)
    for row in data:
        n = row["trial"]
        folder = close_folder(row["batch"]) if row["level"] == 2 else ROOT / f"batch-{(n-1)//6+1:02}"
        path = folder / f"{n:02}.wav"
        row["image"] = ("close-" if row["level"] == 2 else "") + f"{n}.png"
        if row["level"] == 2 and row["batch"] > 1:
            row["image"] = f"close-b{row['batch']}-{n}.png"
        plot(read_clip(path, row["sha256"]), out / row["image"])
        row["wav"] = base64.b64encode(path.read_bytes()).decode()
    for batch, target_db in enumerate((20, 10, 0, -10, -20), 1):
        data.extend(noise_trials(out, batch, target_db))
    page = Path("templates/dashboard.html").read_text(encoding="utf-8-sig")
    (out / "index.html").write_text(page.replace("/*DATA*/", json.dumps(data).replace("<", r"\u003c")), encoding="utf8", newline="\n")
    for level in (1, 2, 3):
        for k in ("audio", "dsp", "visual"):
            results = [r[k] for r in data if r["level"] == level]
            print(level, k, sum(r["exact"] for r in results), "of", len(results))
