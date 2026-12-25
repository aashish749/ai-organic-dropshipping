# Red Devil Legend Door Cover: English -> (de, fr, it, es). Store text: DE du, FR vous, IT tu, ES tú.
# Push: python3 -I register_translations.py translations_red_devil
LANGS = ("de", "fr", "it", "es")

def _body(p1, li, last):
    return "<p>" + p1 + "</p>\n<ul>" + "".join(f"<li><strong>{a}</strong> {b}</li>" for a, b in li) + "</ul>\n<p>" + last + "</p>"

EN = _body("Turn any plain bedroom door into a red devil legend door in under 2 minutes. The full-door print brings the floodlit stadium, the roaring red crowd, the trophy and the legend celebrating on the pitch right into your room. The stretch-fabric cover slips over the door like a fitted sheet, the elastic edges grip all four sides, and one small cut lets your handle through.",
  [("Fits:", "most standard interior doors"), ("Material:", "soft, stretchy polyester fabric with elastic edges"), ("Print:", "bright, fade-resistant full-door print"),
   ("Install:", "no tools, no glue, no damage. Pull it over, cut a small slit for the handle, done"), ("Care:", "machine washable, cold, gentle cycle")],
  "The perfect gift for football fans who bleed red.")
DE = _body("Mach aus jeder schlichten Zimmertür in unter 2 Minuten eine rote Fußball-Legendentür. Der Druck über die ganze Tür holt das Stadion unter Flutlicht, die tobende rote Fankurve, den Pokal und die jubelnde Legende auf dem Rasen direkt in dein Zimmer. Der Bezug aus Stretchstoff gleitet wie ein Spannbettlaken über die Tür, die elastischen Ränder halten an allen vier Seiten, und ein kleiner Schnitt lässt die Türklinke durch.",
  [("Passt auf:", "die meisten Standard-Innentüren"), ("Material:", "weicher, dehnbarer Polyesterstoff mit elastischen Rändern"), ("Druck:", "kräftiger, farbechter Druck über die ganze Tür"),
   ("Montage:", "ohne Werkzeug, ohne Kleber, ohne Schäden. Überziehen, kleinen Schlitz für die Klinke schneiden, fertig"), ("Pflege:", "maschinenwaschbar, kalt, Schonwaschgang")],
  "Das perfekte Geschenk für Fußballfans, die Rot im Blut haben.")
FR = _body("Transformez n'importe quelle porte de chambre en porte rouge de légende du foot en moins de 2 minutes. L'impression sur toute la porte fait entrer dans votre chambre le stade sous les projecteurs, la foule rouge en délire, le trophée et la légende qui célèbre sur la pelouse. La housse en tissu extensible s'enfile sur la porte comme un drap-housse, les bords élastiques tiennent sur les quatre côtés, et une petite fente laisse passer la poignée.",
  [("Convient à :", "la plupart des portes intérieures standard"), ("Matière :", "tissu polyester doux et extensible avec bords élastiques"), ("Impression :", "couleurs vives sur toute la porte, résistantes à la décoloration"),
   ("Installation :", "sans outils, sans colle, sans dégâts. Enfilez-la, faites une petite fente pour la poignée, c'est fini"), ("Entretien :", "lavable en machine, à froid, cycle délicat")],
  "Le cadeau parfait pour les fans de foot qui ont le rouge dans le sang.")
IT = _body("Trasforma qualsiasi porta della cameretta in una porta rossa da leggenda del calcio in meno di 2 minuti. La stampa su tutta la porta fa entrare nella tua stanza lo stadio illuminato dai riflettori, la folla rossa in delirio, il trofeo e la leggenda che esulta sul campo. Il copriporta in tessuto elasticizzato si infila sulla porta come un lenzuolo con angoli, i bordi elastici tengono su tutti e quattro i lati e un piccolo taglio fa passare la maniglia.",
  [("Adatto a:", "la maggior parte delle porte interne standard"), ("Materiale:", "tessuto in poliestere morbido ed elastico con bordi elastici"), ("Stampa:", "colori vivaci su tutta la porta, resistenti allo sbiadimento"),
   ("Montaggio:", "niente attrezzi, niente colla, nessun danno. Infilalo, fai un piccolo taglio per la maniglia, fatto"), ("Lavaggio:", "in lavatrice, a freddo, ciclo delicato")],
  "Il regalo perfetto per i tifosi che hanno il rosso nel sangue.")
ES = _body("Convierte cualquier puerta de habitación en una puerta roja de leyenda del fútbol en menos de 2 minutos. El estampado en toda la puerta trae a tu habitación el estadio iluminado por los focos, la afición roja rugiendo, el trofeo y la leyenda celebrando en el césped. La funda de tela elástica se pone sobre la puerta como una sábana ajustable, los bordes elásticos sujetan los cuatro lados y un pequeño corte deja pasar la manilla.",
  [("Sirve para:", "la mayoría de puertas interiores estándar"), ("Material:", "tela de poliéster suave y elástica con bordes elásticos"), ("Estampado:", "colores vivos en toda la puerta, resistentes a la decoloración"),
   ("Instalación:", "sin herramientas, sin pegamento, sin daños. Pónsela, haz un pequeño corte para la manilla y listo"), ("Cuidado:", "lavable a máquina, en frío, ciclo delicado")],
  "El regalo perfecto para los fans del fútbol que llevan el rojo en la sangre.")

T = {
"Red Devil Legend Door Cover": ("Red Devil Legend Türbezug", "Housse de porte Red Devil Legend", "Copriporta Red Devil Legend", "Funda de puerta Red Devil Legend"),
EN: (DE, FR, IT, ES),
"Red Devil Legend": ("Red Devil Legend", "Red Devil Legend", "Red Devil Legend", "Red Devil Legend"),
"Red Devil Legend Door Cover – Football Fan Door Makeover": (
 "Red Devil Legend Türbezug – die neue Tür für Fußballfans", "Housse de porte Red Devil Legend – la porte des fans de foot",
 "Copriporta Red Devil Legend – la porta dei tifosi di calcio", "Funda de puerta Red Devil Legend – la puerta de los fans del fútbol"),
"Turn your bedroom door into a red devil football legend door in 2 minutes. Stretch fabric, elastic edges, no tools, no marks. 30-day guarantee.": (
 "Mach deine Zimmertür in 2 Minuten zur roten Fußball-Legendentür. Stretchstoff, elastische Ränder, ohne Werkzeug, ohne Spuren. 30 Tage Garantie.",
 "Transformez votre porte de chambre en porte rouge de légende du foot en 2 minutes. Tissu extensible, bords élastiques, sans outils, sans traces. Garantie 30 jours.",
 "Trasforma la porta della tua camera in una porta rossa da leggenda del calcio in 2 minuti. Tessuto elastico, bordi elastici, niente attrezzi, nessun segno. Garanzia di 30 giorni.",
 "Convierte la puerta de tu habitación en una puerta roja de leyenda del fútbol en 2 minutos. Tela elástica, bordes elásticos, sin herramientas, sin marcas. Garantía de 30 días."),
"Turns any plain door into a red devil legend door\nSlips on in 2 minutes, no tools, no glue\nStretchy fabric with elastic edges, fits most doors\nWashable, removable, leaves no marks": (
 "Macht aus jeder schlichten Tür eine rote Fußball-Legendentür\nIn 2 Minuten übergezogen, ohne Werkzeug, ohne Kleber\nDehnbarer Stoff mit elastischen Rändern, passt auf die meisten Türen\nWaschbar, abnehmbar, hinterlässt keine Spuren",
 "Transforme une porte banale en porte rouge de légende du foot\nS'enfile en 2 minutes, sans outils ni colle\nTissu extensible à bords élastiques, convient à la plupart des portes\nLavable, amovible, ne laisse aucune trace",
 "Trasforma una porta qualsiasi in una porta rossa da leggenda del calcio\nSi infila in 2 minuti, senza attrezzi né colla\nTessuto elastico con bordi elastici, adatto alla maggior parte delle porte\nLavabile, rimovibile, non lascia segni",
 "Convierte cualquier puerta en una puerta roja de leyenda del fútbol\nSe pone en 2 minutos, sin herramientas ni pegamento\nTela elástica con bordes elásticos, sirve para la mayoría de puertas\nLavable, se quita fácil y no deja marcas"),
"Legend door in 2 minutes|No tools, no glue|Fits most doors|Buy 2, free shipping": (
 "Legendentür in 2 Minuten|Ohne Werkzeug, ohne Kleber|Passt auf die meisten Türen|Kauf 2, Versand gratis",
 "Porte de légende en 2 minutes|Sans outils ni colle|Pour la plupart des portes|2 achetées, livraison offerte",
 "Porta da leggenda in 2 minuti|Senza attrezzi né colla|Per la maggior parte delle porte|Comprane 2, spedizione gratis",
 "Puerta de leyenda en 2 minutos|Sin herramientas ni pegamento|Para la mayoría de puertas|Compra 2, envío gratis"),
}
