import json,subprocess,os,re,sys
B=os.path.expanduser("~/Library/Mobile Documents/com~apple~CloudDocs/Desktop/Organic Hub/public/media")
fams=json.load(open("/Users/aashischalise/Desktop/Ai organic dropshipping/prompts/caption-formats.json"))
want=sys.argv[1:]
for f in fams:
  if f['key'] not in want: continue
  ms=sorted(f['members'],key=lambda m:-(m.get('views') or 0))
  tiles=[];n=0
  for m in ms:
    v=f"{B}/{m['id']}/video.mp4"
    if not os.path.exists(v) or len(m.get('captions') or [])<1: continue
    for i,c in enumerate(m['captions'][:3]):
      a,b=[float(x) for x in re.findall(r'[\d.]+',c['t'])[:2]]
      t=a+min(1.2,(b-a)/2)
      o=f"{f['key']}-{n}-{i}.jpg"
      subprocess.run(["ffmpeg","-v","error","-y","-ss",str(t),"-i",v,"-frames:v","1","-vf","scale=270:480",o])
      if os.path.exists(o): tiles.append(o)
    print(f['key'],n,m['views'],m['link'],[ (c['t'],c['text'],c.get('where')) for c in m['captions']])
    n+=1
    if n>=6: break
  # sheet
  args=[]
  for t in tiles: args+=["-i",t]
  k=len(tiles); cols=min(k,6)
  subprocess.run(["ffmpeg","-v","error","-y",*args,"-filter_complex","".join(f"[{i}]" for i in range(k))+f"xstack=inputs={k}:grid={cols}x{(k+cols-1)//cols}:fill=black" if k>1 else "null",f"sheet-{f['key']}.jpg"])
