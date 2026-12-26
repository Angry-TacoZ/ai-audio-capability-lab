"""Local blind musical transition experiment."""

import secrets
import sys
import time
import wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from level3 import digest, revision, save, load

ROOT = Path("runs/level5")
RATE = 12000
KINDS = "timbre crescendo tempo key alternate drop".split()
FILES = ["level5.py", "LEVEL5.md", "compare.py", "level3.py"]


def render(kind, at, seed):
    rng = np.random.default_rng(seed)
    root = rng.uniform(166, 232)
    phase = rng.uniform(0, 6)
    pattern = rng.choice([0, 4, 7, 12], 4)
    beats = []
    for b in range(12):
        now = b / 2
        after = now >= at
        fast = kind == "tempo" and after
        t = np.arange(6000) / RATE
        u = t % .25 if fast else t
        env = np.minimum(1, u*130)*np.exp(-5*u)*np.minimum(1, ((.25 if fast else .5)-u)*160)
        f = root * (2**(5/12) if kind == "key" and after else 1)
        bright = after and (kind == "timbre" or
                            (kind == "alternate" and int(now-at)%2 == 0))
        note = np.zeros_like(t)
        for step, level in [(0, 1), (4, .45), (7, .5), (12+pattern[b%4], .35)]:
            angle = u*2*np.pi*f*2**(step/12)
            note += level*np.sin(angle+phase)
            if bright:
                note += level*(.68*np.sin(3*angle)+.46*np.sin(5*angle))
        note *= env
        note /= np.sqrt(np.mean(note**2))
        if kind == "crescendo":
            note *= 10**(np.clip((now+t-at)/2, 0, 1)*.85)
        if kind == "drop":
            note *= .38 if after else 10**(np.clip((now+t-at+2)/2, 0, 1)*.85)
        beats.append(note)
    x = np.concatenate(beats)
    return np.rint(x*26000/abs(x).max()).astype("<i2")


def picture(x, path):
    img = Image.new("RGB", (950, 420), "#0b1830")
    d = ImageDraw.Draw(img)
    for i, block in enumerate(x.reshape(900, 80)):
        d.line((25+i, 76-block.max()/400, 25+i, 76-block.min()/400), "#55e4cd")
    frames = np.lib.stride_tricks.sliding_window_view(np.pad(x, 600), 1200)[::80][:900]
    spec = abs(np.fft.rfft(frames*np.hanning(1200)))[:, :250]
    shade = (spec/spec.max())**.45
    img.paste(Image.fromarray((shade.T[::-1,:,None]*[255,181,71]).astype("uint8")), (25,149))
    for i in range(7):
        d.line((25+150*i,0,25+150*i,398), "#465268")
        d.text((20+150*i,400), f"{i}s", fill="white")
    img.save(path)


def detector(x):
    a = x.reshape(12,6000).astype(float)
    rms = lambda y: np.sqrt(np.mean(y*y, axis=1))
    delta = np.diff(20*np.log10(rms(a)))
    spectrum = abs(np.fft.rfft(a))**2
    centroid = spectrum @ (np.arange(3001)*2)/spectrum.sum(axis=1)
    low = spectrum[:, 70:161].argmax(axis=1)+70
    pulse = np.where(rms(a[:,3000:]) > .75*rms(a[:,:3000]))[0]
    jumps = np.where(abs(np.diff(centroid))>105)[0]
    if delta.min() < -10:
        return "drop", (delta.argmin()+1)/2
    if (delta>2).sum()>=3:
        return "crescendo", (np.where(delta>2)[0][0]+1)/2
    if len(pulse):
        return "tempo", pulse[0]/2
    if abs(np.diff(low)).max()>15:
        return "key", (abs(np.diff(low)).argmax()+1)/2
    if len(jumps):
        return ("alternate" if len(jumps)>1 else "timbre"), (jumps[0]+1)/2
    return "none", None


def prepare():
    ROOT.mkdir(parents=True)
    rng = secrets.SystemRandom()
    plan = KINDS*5 + ["none"]*6
    rng.shuffle(plan)
    for b in range(1,7):
        f = ROOT/f"batch-{b:02}"
        f.mkdir()
        order = rng.sample(range(6),6)
        items = []
        for i in range(6):
            kind = plan.pop()
            at = rng.choice([2,2.5,3,3.5,4])
            seed = secrets.randbits(53)
            pcm = render(kind, at, seed)
            wav, png = f/f"{i}.wav", f/f"{order.index(i)+6}.png"
            with wave.open(str(wav),"wb") as w:
                w.setparams((1,2,RATE,0,"NONE",""))
                w.writeframes(pcm.tobytes())
            picture(pcm,png)
            items.append(dict(kind=kind, at=at if kind!="none" else None, seed=seed,
                              wav=digest(wav),png=digest(png)))
        save(f/"key.json",dict(items=items,visual=order))
        save(f/"manifest.json",dict(key=digest(f/"key.json"),revision=revision(),
                                    sources={p:digest(Path(p)) for p in FILES}))


def grade(item, label, at):
    valid = (label=="none" and at is None) or (label in KINDS and at is not None and 0<=at<=6)
    status = "valid" if valid else "unavailable" if label=="unavailable" else "invalid"
    match = valid and label==item["kind"]
    timed = valid and at is not None and item["at"] is not None and abs(at-item["at"])<=.5
    return dict(label=label, time=at, status=status, correct_class=match,
                timed=timed, success=match and (label=="none" or timed))


def finish(f,key):
    answers=[load(f/f"{i}.json") for i in range(12)]
    rows=[]
    for i,item in enumerate(key["items"]):
        j=key["visual"].index(i)+6
        wav=f/f"{i}.wav"
        if digest(wav)!=item["wav"] or digest(f/f"{j}.png")!=item["png"]:
            raise ValueError("changed input")
        with wave.open(str(wav)) as w:
            pcm=np.frombuffer(w.readframes(72000),"<i2")
        if not np.array_equal(pcm,render(item["kind"],item["at"] or 2,item["seed"])):
            raise ValueError("PCM mismatch")
        row=dict(**item,trial=i+1,image_slot=j)
        for name,slot in [("audio",i),("visual",j)]:
            a=answers[slot]
            label,stamp=a["raw"][:2]
            try:
                at=None if stamp=="-" else float(stamp)
            except ValueError:
                at=None
                label="invalid"
            row[name]=dict(**a,**grade(item,label,at))
        begin=time.perf_counter()
        label,at=detector(pcm)
        at=None if at is None else float(at)
        row["dsp"]=dict(seconds=time.perf_counter()-begin,**grade(item,label,at))
        rows.append(row)
    save(f/"results.json", rows)
    return digest(f/"results.json")


def run(action,b,*args):
    f=ROOT/f"batch-{int(b):02}"
    m=load(f/"manifest.json")
    if digest(f/"key.json")!=m["key"] or any(digest(Path(p))!=h for p,h in m["sources"].items()):
        raise ValueError("changed protocol")
    key=load(f/"key.json")
    i=next((n for n in range(12) if not (f/f"{n}.json").exists()),12)
    if action=="next" and i<12:
        path=f/(f"{i}.wav" if i<6 else f"{i}.png")
        item=key["items"][i if i<6 else key["visual"][i-6]]
        if digest(path)!=item[path.suffix[1:]]:
            raise ValueError("changed input")
        save(f/f"{i}.start",time.time())
        return str(path.resolve())
    if action=="answer" and i<12 and len(args)>=4 and args[0]==str(i):
        start=load(f/f"{i}.start")
        now=time.time()
        save(f/f"{i}.json",dict(dispatch=start,utc=now,seconds=now-start,raw=args[1:]))
        return "locked" if i==11 else f"saved {i}"
    if action=="finish" and i==12:
        return finish(f,key)
    raise ValueError("incorrect slot or incomplete batch")


if __name__=="__main__":
    if sys.argv[1:]==["prepare"]:
        prepare()
    else:
        print(run(*sys.argv[1:]))
