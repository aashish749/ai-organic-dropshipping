"""Door-cover policies: old Holy Glow translations with only the changed sentences swapped."""
import json, re
LANGS = ("de", "fr", "it", "es")
old = json.load(open('/tmp/pz-oldtr.json'))
R, TOS, CI = "gid://shopify/ShopPolicy/47657386133", "gid://shopify/ShopPolicy/47657451669", "gid://shopify/ShopPolicy/47657484437"
SW = {
 R: {
  "de": [("30 Nächte Geld-zurück-Garantie", "30 Tage Geld-zurück-Garantie"), (r"Ihr Holy Glow soll jede Nacht im Wort friedlicher machen", "Sie sollen Ihre neue Tür lieben"),
         (r"Kommt Ihr Licht beschädigt an oder funktioniert es innerhalb von 30 Tagen nicht mehr", "Kommt Ihr Türbezug beschädigt an oder ist er innerhalb von 30 Tagen fehlerhaft")],
  "fr": [("Garantie satisfait ou remboursé de 30 nuits", "Garantie satisfait ou remboursé de 30 jours"), (r"Nous voulons que votre Holy Glow rende chaque soirée dans la Parole plus paisible", "Nous voulons que vous adoriez votre nouvelle porte"),
         (r"Si votre lumière arrive endommagée ou cesse de fonctionner dans les 30 jours", "Si votre housse de porte arrive endommagée ou défectueuse dans les 30 jours")],
  "it": [("Garanzia soddisfatti o rimborsati di 30 notti", "Garanzia soddisfatti o rimborsati di 30 giorni"), (r"Vogliamo che il tuo Holy Glow renda ogni sera nella Parola più serena", "Vogliamo che tu ami la tua nuova porta"),
         (r"Se la tua luce arriva danneggiata o smette di funzionare entro 30 giorni, mandaci una foto o un video: te ne inviamo una nuova", "Se il tuo copriporta arriva danneggiato o difettoso entro 30 giorni, mandaci una foto o un video: te ne inviamo uno nuovo")],
  "es": [("Garantía de devolución de 30 noches", "Garantía de devolución de 30 días"), (r"Queremos que tu Holy Glow haga cada noche en la Palabra más tranquila", "Queremos que te encante tu nueva puerta"),
         (r"Si tu luz llega dañada o deja de funcionar en 30 días", "Si tu funda de puerta llega dañada o defectuosa en 30 días")]},
 TOS: {
  "de": [("betrieben von Holy Glow", "betrieben von Puertazo"), ("30-Nächte-Geld-zurück-Garantie", "30-Tage-Geld-zurück-Garantie"),
         (r"<p>Verwenden Sie das Leselicht[^<]*</p>", "<p>Bringen Sie den Türbezug wie in der Anleitung beschrieben an. Achten Sie darauf, dass er das Schließen der Tür nicht behindert, und halten Sie ihn von offenen Flammen und Wärmequellen fern.</p>")],
  "fr": [("exploité par Holy Glow", "exploité par Puertazo"), ("garantie satisfait ou remboursé de 30 nuits", "garantie satisfait ou remboursé de 30 jours"),
         (r"<p>Utilisez la lampe[^<]*</p>", "<p>Installez la housse de porte comme indiqué dans la notice. Veillez à ce qu'elle n'empêche pas la porte de se fermer et tenez-la éloignée des flammes et des sources de chaleur.</p>")],
  "it": [("gestito da Holy Glow", "gestito da Puertazo"), ("rimborsati di 30 notti", "rimborsati di 30 giorni"),
         (r"<p>Usa la luce da lettura[^<]*</p>", "<p>Monta il copriporta come indicato nelle istruzioni. Assicurati che non impedisca alla porta di chiudersi e tienilo lontano da fiamme libere e fonti di calore.</p>")],
  "es": [("lo gestiona Holy Glow", "lo gestiona Puertazo"), ("devolución de 30 noches", "devolución de 30 días"),
         (r"<p>Usa la luz de lectura[^<]*</p>", "<p>Pon la funda de puerta según las instrucciones. Asegúrate de que no impida que la puerta se cierre y mantenla lejos de llamas y fuentes de calor.</p>")]},
 CI: {l: [("<strong>Holy Glow</strong>", "<strong>Puertazo</strong>")] for l in LANGS},
}
OUT = {}
for rid, by in SW.items():
    OUT[rid] = {}
    for l, pairs in by.items():
        t = old[rid][l]
        for a, b in pairs:
            n = len(re.findall(a, t))
            if n != 1: raise SystemExit(f"{rid} {l}: pattern found {n}x: {a}")
            t = re.sub(a, lambda m: b, t)
        if re.search(r"Holy Glow|Nächte|nuits|notti|noches|Licht|lumière|luce|luz", t): raise SystemExit(f"leftover in {rid} {l}")
        OUT[rid][l] = t
for _rid in OUT:
    for _l in OUT[_rid]: OUT[_rid][_l] = OUT[_rid][_l].replace("Puertazo", "Door Cover USA")
