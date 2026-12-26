from level5 import FILES, load, digest, wave, np, Path, render, picture, detector, KINDS
ROOT = Path("evidence/level5")
from collections import Counter
import tempfile
import hashlib, subprocess
allrows=[]
for b in range(1,7):
 f=ROOT/f"batch-{b:02}"
 m=load(f/'manifest.json')
 for name in FILES:
  raw=subprocess.check_output(["git","show",m["revision"]+":"+name])
  # The two new files had a single CRLF terminator when frozen in PowerShell.
  original = raw[:-1]+b"\r\n" if name in ("level5.py","LEVEL5.md") else raw.replace(b"\n",b"\r\n")
  assert hashlib.sha256(original).hexdigest()==m["sources"][name]
  assert Path(name).read_bytes().replace(b"\r\n",b"\n")==raw
 rows=load(f/'results.json')
 assert len(rows)==6
 last=0
 assert sorted(r['image_slot'] for r in rows)==list(range(6,12))
 for a in [r['audio'] for r in rows]+[r['visual'] for r in sorted(rows,key=lambda r:r['image_slot'])]:
  assert last<=a['dispatch']<=a['utc']
  last=a['utc']
 for i,r in enumerate(rows):
  j=r['image_slot']
  assert r['trial']==i+1
  with wave.open(str(f/f'{i}.wav')) as w:
   assert w.getparams()[:4]==(1,2,12000,72000)
   x=np.frombuffer(w.readframes(72000),'<i2')
  assert digest(f/f'{i}.wav')==r['wav']
  assert np.array_equal(render(r['kind'],r['at'] or 2,r['seed']),x)
  base=render("none",2,r['seed']).reshape(12,-1)
  beats=x.reshape(12,-1)
  ratio=np.linalg.norm(beats.astype(float),axis=1)/np.linalg.norm(base.astype(float),axis=1)
  corr=np.array([np.corrcoef(a,c)[0,1] for a,c in zip(base,beats)])
  typ=r['kind']
  if typ=='none':
   assert np.array_equal(base,beats)
  elif typ=='drop':
   assert np.argmin(np.diff(ratio))+1==2*r['at']
  elif typ=='crescendo':
   assert np.where(np.diff(ratio)>.01)[0][0]+1==2*r['at']
  else:
   assert np.where(corr<.999)[0][0]==2*r['at']
   if typ=='alternate':assert corr[int(2*r['at'])+2]>.999
  with tempfile.TemporaryDirectory() as tmp:
   p=Path(tmp)/'img.png'
   picture(x,p)
   assert digest(p)==digest(f/f'{j}.png')==r['png']
  for k,slot in [('audio',i),('visual',j)]:
   assert r[k]['label']==r[k]['raw'][0]
   assert r[k]['time']==(None if r[k]['raw'][1]=='-' else float(r[k]['raw'][1]))
  assert detector(x)==(r['dsp']['label'],r['dsp']['time'])
  for k in ['audio','visual','dsp']:
   a=r[k]
   match=a['label']==typ
   timed=r['at'] is not None and a['time'] is not None and abs(a['time']-r['at'])<=.5
   assert a['correct_class']==match and a['timed']==timed and a['success']==(match and (typ=='none' or timed))
  r['batch']=b
 allrows.extend(rows)
 print(b, digest(f/'results.json')[:10])
assert Counter(r['kind'] for r in allrows)==Counter(KINDS*5+['none']*6)
assert len({r['wav'] for r in allrows})==36
methods=['audio','visual','dsp']
for k in methods:
 print(k,sum(r[k]["success"] for r in allrows),"of",len(allrows))
