import json,os,re,subprocess,random,sys
import numpy as np
from PIL import Image
M=os.path.expanduser("~/Library/Mobile Documents/com~apple~CloudDocs/Desktop/Organic Hub/public/media")
R="/Users/aashischalise/Desktop/Ai organic dropshipping/"
d=json.load(open(R+'prompts/caption-library.json'))
random.seed(7)
cands=[x for x in d if os.path.exists(f"{M}/{x['id']}/video.mp4") and x['captions'] and 8<=(x.get('seconds') or 0)]
random.shuffle(cands)
W,H=360,640
def sh(a,dy,dx): return np.roll(np.roll(a,dy,0),dx,1)
def detect(img):
  a=np.asarray(img.convert('RGB')).astype(int)
  mn=a.min(2); mx=a.max(2)
  white=mn>235
  dark=mx<50
  dd=np.zeros_like(dark)
  for dy in range(-3,4):
    for dx in range(-3,4): dd|=sh(dark,dy,dx)
  t=white&dd
  t[:int(H*.04)]=False; t[int(H*.9):]=False
  return t
def lines(t):
  rows=t.sum(1); thr=3
  on=rows>=thr; res=[];i=0
  while i<H:
    if on[i]:
      j=i
      while j<H and (on[j] or (j+1<H and on[j+1]) or (j+2<H and on[j+2])): j+=1
      if j-i>=8:
        cols=np.where(t[i:j].sum(0)>=1)[0]
        res.append((i,j,cols.min(),cols.max(),int(t[i:j].sum())))
      i=j
    else: i+=1
  return res
out=[];os.makedirs('f',exist_ok=True);n=0
for x in cands:
  for ci,c in enumerate(x['captions'][:3]):
    try:
      a,b=[float(v) for v in re.findall(r'[\d.]+',c['t'])[:2]]
    except: continue
    t=a+min(1.5,(b-a)/2)
    fn=f"f/{x['id']}_{ci}.jpg"
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(t),"-i",f"{M}/{x['id']}/video.mp4","-frames:v","1","-vf",f"scale={W}:{H}",fn])
    if not os.path.exists(fn): continue
    im=Image.open(fn); L=lines(detect(im))
    out.append(dict(id=x['id'],ci=ci,text=c['text'],where=c.get('where'),n=len(x['captions']),views=x.get('views'),lines=[list(map(int,l)) for l in L]))
  n+=1
  if n>=220: break
json.dump(out,open('meas.json','w'))
print(len(out))
