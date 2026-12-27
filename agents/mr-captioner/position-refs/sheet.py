import glob,re
from PIL import Image,ImageDraw
fams=sorted(set(re.match(r'(.+)-\d+-\d+\.jpg',f).group(1) for f in glob.glob('*-*-*.jpg') if not f.startswith('sheet')))
for k in fams:
  fs=glob.glob(f'{k}-[0-9]*-[0-9]*.jpg')
  rows={}
  for f in fs:
    n,i=map(int,re.findall(r'-(\d+)-(\d+)\.jpg$',f)[0]); rows.setdefault(n,[]).append((i,f))
  W=270;H=480;S=Image.new('RGB',(W*3,H*len(rows)),'black');d=ImageDraw.Draw(S)
  for r,n in enumerate(sorted(rows)):
    for i,f in rows[n]:
      S.paste(Image.open(f).resize((W,H)),(i*W,r*H)); d.rectangle([i*W,r*H,i*W+30,r*H+14],fill='black'); d.text((i*W+4,r*H+2),f'{n}.{i}',fill='red')
      for y in (0.25,0.5,0.75): d.line([(i*W,r*H+y*H),(i*W+14,r*H+y*H)],fill='yellow',width=3)
  S.save(f'sheet-{k}.jpg',quality=80); print(k,S.size)
