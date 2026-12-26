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


def voices(out):
    import level4 as study
    for batch in study.CONDITIONS:
        study.BATCH = batch
        folder = Path(f"evidence/level4/batch-{batch:02}")
        rows = load(folder / "results.json")
        assert len(rows) == 6
        for i, row in enumerate(rows):
            assert row["trial"] == i+1
            path = folder / f"{i}.wav"
            samples = read_clip(path, row["wav"])
            study.verify(samples, row["order"], row["other"])
            image = f"voices-{batch}-{i}.png"
            plot(samples.astype(float)*8000/28000, out / image)
            assert study.digest(out / image) == row["png"]
            for k, detector in (("fft", detect), ("harmonic", study.harmonic)):
                assert detector(samples) == (row[k]["prediction"], row[k]["peaks"])
                row[k]["ms"] = row[k]["seconds"]*1000
            for method in ("audio", "visual", "fft", "harmonic"):
                a = row[method]
                assert all(a[k] == v for k,v in judge(row["order"], a["prediction"]).items())
            row["dsp"] = row.pop("fft")
            row["sha256"] = row.pop("wav")
            row.update(level=4, batch=batch, image=image, wav=base64.b64encode(path.read_bytes()).decode(),
                       target=[study.TARGET[k] for k in row["order"]])
            yield row
    study.BATCH = 1


def transitions(out):
    import shutil
    import wave
    import numpy as np
    from level3 import digest

    for batch in range(1, 7):
        folder = Path(f"evidence/level5/batch-{batch:02}")
        for row in load(folder / "results.json"):
            stem = f"transition-{batch}-{row['trial']}"
            wav = folder / f"{row['trial']-1}.wav"
            png = folder / f"{row['image_slot']}.png"
            assert digest(wav) == row["wav"] and digest(png) == row["png"]
            with wave.open(str(wav)) as source:
                samples = np.frombuffer(source.readframes(72000), "<i2")
            shutil.copyfile(wav, out / (stem + ".wav"))
            shutil.copyfile(png, out / (stem + ".png"))
            row.update(level=5, batch=batch, image=stem+".png", src=stem+".wav",
                       sha256=row.pop("wav"), envelope=abs(samples.reshape(900,80)).max(axis=1).tolist())
            for k in ("audio", "visual", "dsp"):
                row[k]["exact"] = row[k]["success"]
            row["dsp"]["ms"] = row["dsp"]["seconds"] * 1000
            yield row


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
    data.extend(voices(out))
    data.extend(transitions(out))
    page = Path("templates/dashboard.html").read_text(encoding="utf-8-sig")
    (out / "index.html").write_text(page.replace("/*DATA*/", json.dumps(data).replace("<", r"\u003c")), encoding="utf8", newline="\n")
    for level in (1, 2, 3, 4, 5):
        for k in ("audio", "dsp", "visual"):
            results = [r[k] for r in data if r["level"] == level]
            print(level, k, sum(r["exact"] for r in results), "of", len(results))
