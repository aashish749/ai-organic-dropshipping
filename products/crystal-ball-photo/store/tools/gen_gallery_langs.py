"""Translated product gallery images: marketing text only, engraved text stays English.
usage: python3 gen_gallery_langs.py <slug|all> <lang|all>  -> runs codex-image.sh in parallel"""
import sys, os, subprocess, json
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "../gallery-images/live-en")
OUT = os.path.join(HERE, "../gallery-images/by-language")
CODEX = os.path.join(HERE, "../../../../workflow/codex-image.sh")

# order = live product media order
IMGS = [
 ("features-callouts-dog-and-owner", "287-store-info-1b-features-callouts-dog-and-owner.png",
  'the words "Best friends forever" and the two paw prints engraved on the wooden base',
  {"Your Memory, Glowing Forever": {"de":"Deine Erinnerung, für immer leuchtend","fr":"Votre souvenir, illuminé pour toujours","it":"Il tuo ricordo, luminoso per sempre","es":"Tu recuerdo, brillando para siempre"},
   "Your photo engraved in 3D": {"de":"Dein Foto in 3D graviert","fr":"Votre photo gravée en 3D","it":"La tua foto incisa in 3D","es":"Tu foto grabada en 3D"},
   "Crystal-clear glass": {"de":"Kristallklares Glas","fr":"Verre cristallin","it":"Vetro cristallino","es":"Cristal transparente"},
   "Warm LED wooden base": {"de":"Holzsockel mit warmer LED","fr":"Socle en bois à LED chaude","it":"Base in legno con LED caldo","es":"Base de madera con LED cálido"},
   "Personal text engraved": {"de":"Persönlicher Text graviert","fr":"Texte personnel gravé","it":"Testo personale inciso","es":"Texto personal grabado"}}),
 ("perfect-for-couples-pets-babies-family", "store-info-4-perfect-for-couples-pets-babies-family.png",
  "the engraved pictures inside the four crystal balls (there is no text on them)",
  {"Perfect For Every Memory": {"de":"Perfekt für jede Erinnerung","fr":"Parfaite pour chaque souvenir","it":"Perfetta per ogni ricordo","es":"Perfecta para cada recuerdo"},
   "Couples": {"de":"Paare","fr":"Couples","it":"Coppie","es":"Parejas"},
   "Pets": {"de":"Haustiere","fr":"Animaux","it":"Animali","es":"Mascotas"},
   "New Babies": {"de":"Neugeborene","fr":"Bébés","it":"Neonati","es":"Bebés"},
   "Family": {"de":"Familie","fr":"Famille","it":"Famiglia","es":"Familia"}}),
 ("light-off-day-light-on-night", "store-info-5-light-on-vs-light-off-day-night.png",
  'the engraved "Laura ♥ Nick 03.16.2025" inside both crystal balls and the engraved "Home is where the ♥ heart is ♥" on both wooden bases',
  {"Beautiful Day & Night": {"de":"Schön bei Tag & Nacht","fr":"Belle de jour comme de nuit","it":"Bella di giorno e di notte","es":"Preciosa de día y de noche"},
   "Light Off: Elegant Decor": {"de":"Licht aus: Elegante Deko","fr":"Lumière éteinte : déco élégante","it":"Luce spenta: decorazione elegante","es":"Luz apagada: decoración elegante"},
   "Light On: Cozy Night Light": {"de":"Licht an: Gemütliches Nachtlicht","fr":"Lumière allumée : douce veilleuse","it":"Luce accesa: luce notturna accogliente","es":"Luz encendida: acogedora luz nocturna"}}),
 ("photo-to-crystal-dog-and-owner", "289-store-info-3b-photo-to-crystal-dog-and-owner.png",
  "the printed photo and the engraved picture inside the crystal ball (there is no text on them)",
  {"From Your Phone to a Keepsake": {"de":"Vom Handy zum Erinnerungsstück","fr":"De votre téléphone à un souvenir","it":"Dal tuo telefono a un ricordo","es":"De tu móvil a un recuerdo"},
   "Your Photo": {"de":"Dein Foto","fr":"Votre photo","it":"La tua foto","es":"Tu foto"},
   "Engraved Forever": {"de":"Für immer graviert","fr":"Gravée pour toujours","it":"Incisa per sempre","es":"Grabada para siempre"}}),
 ("fits-in-your-hand-size", "store-info-8-fits-in-your-hand-size-scale.png",
  "the engraved picture inside the crystal ball (there is no text on it)",
  {"Fits Perfectly in Your Hand": {"de":"Passt perfekt in deine Hand","fr":"Tient parfaitement dans la main","it":"Sta perfettamente nella tua mano","es":"Cabe perfectamente en tu mano"},
   "Made to sit on a nightstand, shelf or desk": {"de":"Gemacht für Nachttisch, Regal oder Schreibtisch","fr":"Idéale sur une table de chevet, une étagère ou un bureau","it":"Pensata per il comodino, una mensola o la scrivania","es":"Ideal para la mesita de noche, una estantería o el escritorio"}}),
 ("vs-photo-frame-comparison", "store-info-7-vs-ordinary-photo-frame-comparison.png",
  'the engraved "Laura ♥ Nick 03.16.2025" inside the crystal ball, the engraved "Home is where the ♥ heart is ♥" on the wooden base, and the "Aa" icon',
  {"Why It Beats a Photo Frame": {"de":"Warum sie jeden Bilderrahmen schlägt","fr":"Pourquoi elle surpasse un cadre photo","it":"Perché è meglio di una cornice","es":"Por qué supera a un marco de fotos"},
   "Crystal Ball": {"de":"Kristallkugel","fr":"Boule de cristal","it":"Sfera di cristallo","es":"Bola de cristal"},
   "Photo Frame": {"de":"Bilderrahmen","fr":"Cadre photo","it":"Cornice","es":"Marco de fotos"},
   "3D depth": {"de":"3D-Tiefe","fr":"Profondeur 3D","it":"Profondità 3D","es":"Profundidad 3D"},
   "Glows at night": {"de":"Leuchtet nachts","fr":"Brille la nuit","it":"Si illumina di notte","es":"Brilla de noche"},
   "Never fades or tears": {"de":"Verblasst und reißt nie","fr":"Ne se décolore ni ne se déchire","it":"Non sbiadisce e non si strappa","es":"Nunca se destiñe ni se rompe"},
   "Personal text on the base": {"de":"Persönlicher Text auf dem Sockel","fr":"Texte personnel sur le socle","it":"Testo personale sulla base","es":"Texto personal en la base"}}),
]
LANG = {"de":"German","fr":"French","it":"Italian","es":"Spanish"}

def prompt(keep, texts, lang):
    lines = "\n".join(f'- "{en}"  ->  "{t[lang]}"' for en, t in texts.items())
    return f"""Edit the attached product image: translate ONLY its marketing text from English to {LANG[lang]}.
Output a SQUARE 1:1 image that is otherwise identical to the attached one: same layout, same background, same crystal ball(s), same people/animals, same wooden base, same icons, same lines and dividers, same colors, same font styles (serif headline, rounded sans-serif labels), same text positions and sizes.

Replace these English texts with exactly this {LANG[lang]} text (spell every letter and accent exactly as written, keep line breaks natural like the original):
{lines}

Do NOT translate or change {keep}. That engraved text stays in English, letter for letter, exactly as in the original.
No other text, no extra words, no watermark. Every word must fit inside the image, nothing cut off."""

def run(slug, lang):
    for s, f, keep, texts in IMGS:
        if s != slug: continue
        out = os.path.join(OUT, f"store-gallery-{s}-{lang}.png")
        return subprocess.Popen([CODEX, out, prompt(keep, texts, lang), os.path.join(SRC, f)], stdin=subprocess.DEVNULL)

if __name__ == "__main__":
    slugs = [i[0] for i in IMGS] if sys.argv[1] == "all" else sys.argv[1].split(",")
    langs = list(LANG) if sys.argv[2] == "all" else sys.argv[2].split(",")
    if "--print" in sys.argv:
        for s, f, keep, texts in IMGS:
            if s in slugs:
                for l in langs: print(prompt(keep, texts, l)); print("=====")
        sys.exit()
    ps = [run(s, l) for s in slugs for l in langs]
    for p in ps: p.wait()
