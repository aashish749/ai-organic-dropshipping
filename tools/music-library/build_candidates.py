# merge Apify licensed songs + Shazam-identified songs -> candidates.json (deduped, ranked)
import json, re, collections, urllib.parse, urllib.request, ssl, time
root='/tmp/trending-music/'
ctx=ssl.create_default_context(cafile='/etc/ssl/cert.pem')
def base(t): 
    t=(t or '').lower(); t=re.sub(r'\(.*?\)|\[.*?\]|- ?remaster.*|feat\..*','',t); return re.sub(r'[^a-z0-9]','',t)
skip_bases={base(x) for x in ['Faded love','All I Want for Christmas Is You','Diva','Ordinary','A Thousand Years']}
songs={}
def add(title,artist,views,src,clean=None,via='instagram'):
    b=base(title)
    if not b or b in skip_bases or title.lower().startswith('original audio'): return
    s=songs.setdefault(b,{'title':title,'artist':artist,'reels':0,'views':0,'examples':[],'clean':None,'via':via,'versions':collections.Counter()})
    s['reels']+=1; s['views']+=views or 0; s['versions'][(title,artist)]+=1
    if src and len(s['examples'])<3: s['examples'].append(src)
    if clean and not s['clean']: s['clean']=clean
for r in json.load(open(root+'apify-reels.json')):
    if r['lic']: add(r['title'],r['artist'],r['views'],r['src'],r['clean'])
for l in open(root+'shazam-results.jsonl'):
    x=json.loads(l)
    if x.get('key'): add(x['title'],x['artist'],x.get('views'),x.get('src'),None,'shazam')
out=[]
for s in songs.values():
    (t,a),_=s['versions'].most_common(1)[0]; s['title'],s['artist']=t,a; s.pop('versions')
    out.append(s)
out.sort(key=lambda s:(-s['reels'],-s['views']))
# clean source fallback: Apple's official 30s preview via iTunes Search
def itunes(t,a):
    q=urllib.parse.quote(f"{re.sub(r'\(.*?\)','',t)} {a.split(',')[0]}")
    try: res=json.load(urllib.request.urlopen(f"https://itunes.apple.com/search?term={q}&entity=song&limit=5",timeout=30,context=ctx))['results']
    except Exception: return None
    for r in res:
        if base(r['trackName'])==base(t) and (base(a.split(',')[0])[:6] in base(r['artistName']) or base(r['artistName'])[:6] in base(a)): return r.get('previewUrl'),r.get('primaryGenreName')
    return None
for s in out:
    if not s['clean']:
        m=itunes(s['title'],s['artist']); time.sleep(3.2)
        if m: s['clean'],s['genre']=m; s['clean_src']='apple-preview'
    else: s['clean_src']='instagram-catalog'
json.dump(out,open(root+'candidates.json','w'),indent=1)
print('songs',len(out),'with clean source',sum(1 for s in out if s['clean']))
