# Product descriptions v2 (2026-12-25, operator rule: 230-280 visible chars in English). English -> (de, fr, it, es).
# Store text: DE du, FR vous, IT tu, ES tú. Push: python3 -I update_descriptions.py (updates Shopify + registers these).
LANGS = ("de", "fr", "it", "es")
_MID = (
 "Der Bezug aus Stretchstoff gleitet wie ein Spannbettlaken über die Tür und hält an allen vier Kanten, ganz ohne Werkzeug und ohne Kleber. Er passt auf die meisten Innentüren und lässt sich ohne Spuren wieder abnehmen.",
 "La housse en tissu extensible s'enfile comme un drap-housse et tient sur les quatre bords, sans outils ni colle. Elle convient à la plupart des portes intérieures et s'enlève sans laisser de trace.",
 "Il copriporta in tessuto elasticizzato si infila come un lenzuolo con angoli e tiene su tutti e quattro i bordi, senza attrezzi e senza colla. Si adatta alla maggior parte delle porte interne e si toglie senza lasciare segni.",
 "La funda de tela elástica se pone como una sábana ajustable y sujeta los cuatro bordes, sin herramientas ni pegamento. Sirve para la mayoría de puertas interiores y se quita sin dejar marcas.")
EN_MID = "The stretch-fabric cover slips on like a fitted sheet and grips all four edges, with no tools and no glue. It fits most interior doors and comes off without a mark."

def _p(*s): return "<p>" + " ".join(s) + "</p>"

DESC = {
 "red-devil-legend-door-cover": (
  _p("Turn a plain bedroom door into a floodlit football stadium in 2 minutes.", EN_MID, "The perfect gift for any football fan."),
  (_p("Verwandle eine schlichte Zimmertür in 2 Minuten in ein Fußballstadion unter Flutlicht.", _MID[0], "Das perfekte Geschenk für jeden Fußballfan."),
   _p("Transformez une simple porte de chambre en stade de foot sous les projecteurs en 2 minutes.", _MID[1], "Le cadeau parfait pour tous les fans de foot."),
   _p("Trasforma una semplice porta della cameretta in uno stadio di calcio illuminato dai riflettori in 2 minuti.", _MID[2], "Il regalo perfetto per ogni tifoso di calcio."),
   _p("Convierte una puerta de habitación sencilla en un estadio de fútbol iluminado por los focos en 2 minutos.", _MID[3], "El regalo perfecto para cualquier fan del fútbol."))),
 "pixel-block-door-cover": (
  _p("Turn a plain bedroom door into a bright pixel-art block world in 2 minutes.", EN_MID, "The perfect gift for young gamers."),
  (_p("Verwandle eine schlichte Zimmertür in 2 Minuten in eine bunte Pixel-Block-Welt.", _MID[0], "Das perfekte Geschenk für junge Gamer."),
   _p("Transformez une simple porte de chambre en univers de blocs en pixel art aux couleurs vives en 2 minutes.", _MID[1], "Le cadeau parfait pour les jeunes gamers."),
   _p("Trasforma una semplice porta della cameretta in un mondo di blocchi in pixel art dai colori vivaci in 2 minuti.", _MID[2], "Il regalo perfetto per i giovani gamer."),
   _p("Convierte una puerta de habitación sencilla en un mundo de bloques en pixel art de colores vivos en 2 minutos.", _MID[3], "El regalo perfecto para los jóvenes gamers."))),
}
# (2026-12-26) ONE shared description for all 13 football door covers (operator: no individual texts). 272 visible chars.
FOOTBALL_DESC = (
  _p("Turn a plain bedroom door into a giant football poster in 2 minutes.", EN_MID, "The perfect gift for any football fan."),
  (_p("Verwandle eine schlichte Zimmertür in 2 Minuten in ein riesiges Fußballposter.", _MID[0], "Das perfekte Geschenk für jeden Fußballfan."),
   _p("Transformez une simple porte de chambre en poster de foot géant en 2 minutes.", _MID[1], "Le cadeau parfait pour tous les fans de foot."),
   _p("Trasforma una semplice porta della cameretta in un poster di calcio gigante in 2 minuti.", _MID[2], "Il regalo perfetto per ogni tifoso di calcio."),
   _p("Convierte una puerta de habitación sencilla en un póster de fútbol gigante en 2 minutos.", _MID[3], "El regalo perfecto para cualquier fan del fútbol.")))
try:
    from football_products import FOOTBALL, handle as _h
    for _i, _n, _s in FOOTBALL: DESC[_h(_n)] = FOOTBALL_DESC
except ImportError:
    pass
T = {en: tr for en, tr in DESC.values()}
