# sequential, paced Shazam over a tsv (id, views, posted, url, label, src); appends to shazam-results.jsonl
import asyncio, json, subprocess, sys, time
from pathlib import Path
from shazamio import Shazam, HTTPClient
from aiohttp_retry import ExponentialRetry
root=Path('/tmp/trending-music'); out=root/'shazam-results.jsonl'
done={json.loads(l)['id'] for l in out.open()} if out.exists() else set()
rows=[l.rstrip('\n').split('\t') for l in open(sys.argv[1])]
rows=[r for r in rows if r[0] not in done]
GAP=float(sys.argv[2]) if len(sys.argv)>2 else 6
sh=Shazam(http_client=HTTPClient(retry_options=ExponentialRetry(attempts=1)))
def extract(url,dst,tail=False):
    cmd=['ffmpeg','-v','error','-y']+(['-sseof','-9'] if tail else [])+['-i',url,'-vn','-ac','1','-ar','16000','-t','40',str(dst)]
    try: return subprocess.run(cmd,capture_output=True,timeout=90).returncode==0
    except Exception: return False
async def rec(f):
    while True:
        await asyncio.sleep(GAP)
        try: return await asyncio.wait_for(sh.recognize(str(f)),40), None
        except Exception as e:
            m=str(e)
            if '429' in m or 'RateLimited' in type(e).__name__ or 'RateLimited' in m: print(time.strftime('%H:%M'),'rate limited, pausing 10 min',flush=True); await asyncio.sleep(600); continue
            return None, f'{type(e).__name__}:{m[:120]}'
async def main():
    with out.open('a') as fh:
        for i,r in enumerate(rows):
            rid,views,posted,url=r[:4]
            res={'id':rid,'views':int(views or 0),'posted':posted,'label':r[4] if len(r)>4 else '','src':r[5] if len(r)>5 else ''}
            wav=root/'audio'/f'{rid}.wav'
            if not extract(url,wav): res['error']='extract'
            else:
                for part in ('full','tail'):
                    f=wav
                    if part=='tail':
                        f=root/'audio'/f'{rid}-tail.wav'
                        if not extract(str(wav),f,True): break
                    j,err=await rec(f)
                    if err: res['error']=err
                    t=(j or {}).get('track')
                    if t:
                        res.pop('error',None)
                        res.update(key=t.get('key'),title=t.get('title'),artist=t.get('subtitle'),part=part,
                          genre=(t.get('genres') or {}).get('primary'),
                          preview=next((a.get('uri') for o in (t.get('hub',{}).get('actions') or []) for a in [o] if 'audio' in (a.get('uri') or '')), None))
                        break
            for p in root.glob(f'audio/{rid}*'): p.unlink()
            fh.write(json.dumps(res)+'\n'); fh.flush()
            if i%10==0: print(time.strftime('%H:%M'),i,len(rows),flush=True)
asyncio.run(main())
