# for each candidate: clean download -> mp3 -> quality check -> Gemini description -> Hub upload. resumable via done.jsonl
import json, os, re, subprocess, sys, urllib.request, ssl, base64
sys.path.insert(0,'/tmp/trending-music'); import hubmcp
root='/tmp/trending-music/'; os.makedirs(root+'clean',exist_ok=True)
ctx=ssl.create_default_context(cafile='/etc/ssl/cert.pem')
def base(t):
    t=(t or '').lower(); t=re.sub(r'\(.*?\)|\[.*?\]|- ?remaster.*|feat\..*','',t); return re.sub(r'[^a-z0-9]','',t)
done={base(json.loads(l)['title']) for l in open(root+'done.jsonl')} if os.path.exists(root+'done.jsonl') else set()
done|={base(m['name'].split(' – ')[0]) for m in json.loads(hubmcp.call('list_music',{}))}
cands=[c for c in json.load(open(root+'candidates.json')) if c.get('clean') and base(c['title']) not in done]
limit=int(sys.argv[1]) if len(sys.argv)>1 else len(cands)
SKIP_LANG=re.compile(r'Vocals:[^;]*\b(hindi|punjabi|bengali|urdu|tamil|telugu|marathi|bhojpuri|arabic)\b',re.I)
def slug(s): return re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower())).strip('-')[:80]
def describe(path,name,genre):
    prompt=f"""You are cataloguing a song for a team that edits short Instagram Reels for organic dropshipping (viral product, gift, gadget, faith, grandma/family, pets, fashion videos). Listen to this audio: "{name}" (genre hint: {genre or 'unknown'}).
Return ONE paragraph, max 70 words, plain text, in this exact order:
Mood: ...; Genre: ...; Energy/tempo: low/medium/high, approx BPM; Vocals: female/male/none, language; Lyrics: what they are about (or 'instrumental'); Best for: 2-4 concrete reel types it fits (e.g. emotional gift reveal to grandma, fast gadget demo, funny fail, Christmas unboxing, cozy home find); Avoid for: one line.
Judge only from what you hear plus the title. No intro, no markdown."""
    body={"model":"google/gemini-3.8-flash","messages":[{"role":"user","content":[{"type":"text","text":prompt},{"type":"input_audio","input_audio":{"data":base64.b64encode(open(path,'rb').read()).decode(),"format":"mp3"}}]}],"temperature":0.2}
    req=urllib.request.Request("https://openrouter.ai/api/v1/chat/completions",data=json.dumps(body).encode(),headers={"Authorization":"Bearer "+os.environ['OPENROUTER_API_KEY'],"Content-Type":"application/json"})
    return json.load(urllib.request.urlopen(req,timeout=180,context=ctx))['choices'][0]['message']['content'].strip()
n=0
for c in cands:
    if n>=limit: break
    name=f"{c['title']} – {c['artist']}"; rec={'title':c['title'],'name':name}
    raw=root+'clean/'+slug(name)+'.src'; mp3=root+'clean/'+slug(name)+'.mp3'
    try:
        urllib.request.urlretrieve(c['clean'],raw) if False else open(raw,'wb').write(urllib.request.urlopen(urllib.request.Request(c['clean'],headers={'User-Agent':'Mozilla/5.0'}),timeout=60,context=ctx).read())
        subprocess.run(['ffmpeg','-v','error','-y','-i',raw,'-vn','-map_metadata','-1','-c:a','libmp3lame','-b:a','192k',mp3],check=True,timeout=120)
        dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',mp3],capture_output=True,text=True).stdout)
        vol=subprocess.run(['ffmpeg','-i',mp3,'-af','volumedetect','-f','null','-'],capture_output=True,text=True).stderr
        mean=float(re.search(r'mean_volume: (-?[\d.]+)',vol).group(1))
        if dur<12 or mean<-40: rec['skip']=f'bad audio dur={dur:.0f}s mean={mean}dB'; raise StopIteration
        desc=describe(mp3,name,c.get('genre'))
        if SKIP_LANG.search(desc): rec['skip']='non-English vocals for our markets'; rec['desc']=desc; raise StopIteration
        src='Instagram song catalog (full clean track)' if c['clean_src']=='instagram-catalog' else 'official 30s clean preview'
        desc+=f" Popular: used in {c['reels']} viral niche reel{'s' if c['reels']>1 else ''} ({c['views']:,} views total), e.g. {c['examples'][0]}. Source: {src}."
        st=json.loads(hubmcp.call('start_music_upload',{'ext':'mp3','size':os.path.getsize(mp3)}))
        cmd=st['curl'].replace('<FILE>',mp3)
        r=subprocess.run(cmd,shell=True,capture_output=True,text=True,timeout=300)
        if r.returncode: raise RuntimeError('upload '+r.stderr[:200])
        fin=hubmcp.call('finish_music_upload',{'url':st['url'],'name':name,'duration_s':round(dur,1),'description':desc[:2000]})
        rec.update(track=fin,dur=round(dur,1),desc=desc); n+=1
    except StopIteration: pass
    except Exception as e: rec['error']=f'{type(e).__name__}: {str(e)[:200]}'
    finally:
        if os.path.exists(raw): os.remove(raw)
    open(root+'done.jsonl','a').write(json.dumps(rec)+'\n')
    print(name,'|',rec.get('track') or rec.get('skip') or rec.get('error'),flush=True)
