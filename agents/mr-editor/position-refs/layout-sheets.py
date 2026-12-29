import json,re,random,sys
from PIL import Image,ImageDraw
rows=json.load(open('rows2.json'));allrows=json.load(open('rows.json'))
W,H=360,640
def tile(fn,label,ticks=True):
  im=Image.open(fn).convert('RGB').resize((W,H));d=ImageDraw.Draw(im)
  if ticks:
    for p in (10,15,20,25,30):
      y=p/100*H; d.line([(0,y),(18,y)],fill=(255,230,0),width=2); d.text((20,y-5),str(p),fill=(255,230,0))
    for p in (10,90):
      x=p/100*W
      d.line([(x,H-14),(x,H)],fill=(0,255,255),width=2)
  d.rectangle([0,H-26,W,H-14],fill='black');d.text((3,H-25),label,fill='red')
  return im
def sheet(tiles,cols,out):
  rws=(len(tiles)+cols-1)//cols;S=Image.new('RGB',(W*cols,H*rws),'black')
  for i,t in enumerate(tiles):S.paste(t,((i%cols)*W,(i//cols)*H))
  S.save(out,quality=82);print(out,S.size)
random.seed(3)
def lab(r):return f"top{r['top']:.0f} ctr{r['cen']:.0f} bot{r['bot']:.0f} w{max(r['w1'],r['w2'] or 0):.0f}%"
one=[r for r in allrows if r['nl']==1 and 14<=r['top']<=22 and r['words']>=3 and r['id'] and r['w1']>50]
two=[r for r in rows if 13<=r['top']<=22]
random.shuffle(one);random.shuffle(two)
t=[tile(f"f/{r['id']}_{r['ci']}.jpg",'1 line '+lab(r)) for r in one[:6]]+[tile(f"f/{r['id']}_{r['ci']}.jpg",'2 lines '+lab(r)) for r in two[:12]]
sheet(t,6,sys.argv[1]+'/sheet-default-height.jpg')
# split sheet
def pick(sp,n=6):
  c=[r for r in rows if tuple(r['split'])==sp and 13<=r['top']<=24 and r['w1']>=60]
  random.shuffle(c);return c[:n]
t=[]
for sp in [(4,2),(5,3),(4,3)]:
  for r in pick(sp,4): t.append(tile(f"f/{r['id']}_{r['ci']}.jpg",f"est {sp[0]}+{sp[1]} "+lab(r),False))
for sp in [(3,3),(5,1),(5,2)]:
  for r in pick(sp,4): t.append(tile(f"f/{r['id']}_{r['ci']}.jpg",f"est {sp[0]}+{sp[1]} "+lab(r),False))
sheet(t,6,sys.argv[1]+'/sheet-line-split.jpg')
pr=json.load(open('pairs.json'))
t=[]
for k in (16,32,46,39,44,40,27,3,36,31,14,37):
  p=[x for x in pr if x['k']==k][0]
  t.append(tile(f"f/pair_{k}.jpg",f"two-part: {p['t2'][:12]}",True))
sheet(t,6,sys.argv[1]+'/sheet-two-part.jpg')
