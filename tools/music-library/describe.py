# describe a clean song with Gemini (OpenRouter, audio input). usage: describe.py file.mp3 "Title – Artist" [genre]
import base64, json, os, sys, urllib.request
f,name=sys.argv[1],sys.argv[2]; genre=sys.argv[3] if len(sys.argv)>3 else ''
key=os.environ['OPENROUTER_API_KEY']
prompt=f"""You are cataloguing a song for a team that edits short Instagram Reels for organic dropshipping (viral product, gift, gadget, faith, grandma/family, pets, fashion videos). Listen to this audio: "{name}" (Shazam genre: {genre or 'unknown'}).
Return ONE paragraph, max 70 words, plain text, in this exact order:
Mood: ...; Genre: ...; Energy/tempo: low/medium/high, approx BPM; Vocals: female/male/none, language; Lyrics: what they are about (or 'instrumental'); Best for: 2-4 concrete reel types it fits (e.g. emotional gift reveal to grandma, fast gadget demo, funny fail, Christmas unboxing, cozy home find); Avoid for: one line.
Judge only from what you hear plus the title. No intro, no markdown."""
body={"model":"google/gemini-3.8-flash","messages":[{"role":"user","content":[{"type":"text","text":prompt},{"type":"input_audio","input_audio":{"data":base64.b64encode(open(f,'rb').read()).decode(),"format":"mp3"}}]}],"temperature":0.2}
req=urllib.request.Request("https://openrouter.ai/api/v1/chat/completions",data=json.dumps(body).encode(),headers={"Authorization":"Bearer "+key,"Content-Type":"application/json"})
r=json.load(urllib.request.urlopen(req,timeout=120))
print(r['choices'][0]['message']['content'].strip())
