# (2026-12-26) Football door covers + "Other door covers" row + shared football template. English -> (de, fr, it, es).
# Design names stay English in every language (like "Red Devil Legend"); only "Door Cover" is translated.
# Push: python3 -I register_translations.py translations_core translations_door translations_red_devil translations_home translations_descriptions translations_football
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from football_products import FOOTBALL, title, display
LANGS = ("de", "fr", "it", "es")
SEO_DESC = "Turn your bedroom door into a football legend door in 2 minutes. Stretch fabric, elastic edges, no tools, no marks. 30-day guarantee."
T = {
"Other door covers": ("Weitere Türbezüge", "Autres housses de porte", "Altri copriporta", "Otras fundas de puerta"),
SEO_DESC: (
 "Mach deine Zimmertür in 2 Minuten zur Fußball-Legendentür. Stretchstoff, elastische Ränder, ohne Werkzeug, ohne Spuren. 30 Tage Garantie.",
 "Transformez votre porte de chambre en porte de légende du foot en 2 minutes. Tissu extensible, bords élastiques, sans outils, sans traces. Garantie 30 jours.",
 "Trasforma la porta della tua camera in una porta da leggenda del calcio in 2 minuti. Tessuto elastico, bordi elastici, niente attrezzi, nessun segno. Garanzia di 30 giorni.",
 "Convierte la puerta de tu habitación en una puerta de leyenda del fútbol en 2 minutos. Tela elástica, bordes elásticos, sin herramientas, sin marcas. Garantía de 30 días."),
"Turns any plain door into a football legend door\nSlips on in 2 minutes, no tools, no glue\nStretchy fabric with elastic edges, fits most doors\nWashable, removable, leaves no marks": (
 "Macht aus jeder schlichten Tür eine Fußball-Legendentür\nIn 2 Minuten übergezogen, ohne Werkzeug, ohne Kleber\nDehnbarer Stoff mit elastischen Rändern, passt auf die meisten Türen\nWaschbar, abnehmbar, hinterlässt keine Spuren",
 "Transforme une porte banale en porte de légende du foot\nS'enfile en 2 minutes, sans outils ni colle\nTissu extensible à bords élastiques, convient à la plupart des portes\nLavable, amovible, ne laisse aucune trace",
 "Trasforma una porta qualsiasi in una porta da leggenda del calcio\nSi infila in 2 minuti, senza attrezzi né colla\nTessuto elastico con bordi elastici, adatto alla maggior parte delle porte\nLavabile, rimovibile, non lascia segni",
 "Convierte cualquier puerta en una puerta de leyenda del fútbol\nSe pone en 2 minutos, sin herramientas ni pegamento\nTela elástica con bordes elásticos, sirve para la mayoría de puertas\nLavable, se quita fácil y no deja marcas"),
}
for _i, _n, _s in FOOTBALL:
    n = display(_n)
    T[title(n)] = (f"{n} Türbezug", f"Housse de porte {n}", f"Copriporta {n}", f"Funda de puerta {n}")
    T[n] = (n, n, n, n)
    T[f"{title(n)} – Football Fan Door Makeover"] = (
        f"{n} Türbezug – die neue Tür für Fußballfans", f"Housse de porte {n} – la porte des fans de foot",
        f"Copriporta {n} – la porta dei tifosi di calcio", f"Funda de puerta {n} – la puerta de los fans del fútbol")
