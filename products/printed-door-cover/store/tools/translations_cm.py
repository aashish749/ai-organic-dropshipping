"""de/fr/it/es for the CM master theme on Door Cover USA (theme section/template/group settings).
English text -> {de, fr, it, es}. DE = du, FR = vous, IT = tu, ES = tú (same as Shopify's checkout + the old theme).
Door cover = Türbezug / housse de porte / copriporta / funda de puerta (same words as the product titles).
Register with: python3 register_cm_translations.py   (matches theme keys by English value + digest)."""

T = {
# bars + header/footer
"NEW YEAR SALE": {"de": "NEUJAHRS-SALE", "fr": "SOLDES DU NOUVEL AN", "it": "SALDI DI CAPODANNO", "es": "REBAJAS DE AÑO NUEVO"},
"BUY 2 TO GET FREE SHIPPING": {"de": "KAUFE 2 FÜR KOSTENLOSEN VERSAND", "fr": "ACHETEZ-EN 2 POUR LA LIVRAISON GRATUITE", "it": "COMPRANE 2 PER LA SPEDIZIONE GRATUITA", "es": "COMPRA 2 Y EL ENVÍO ES GRATIS"},
"Language": {"de": "Sprache", "fr": "Langue", "it": "Lingua", "es": "Idioma"},
"Pick your door": {"de": "Wähle deine Tür", "fr": "Choisissez votre porte", "it": "Scegli la tua porta", "es": "Elige tu puerta"},
# buy box top
"[avg]/5 | [count] reviews": {"de": "[avg]/5 | [count] Bewertungen", "fr": "[avg]/5 | [count] avis", "it": "[avg]/5 | [count] recensioni", "es": "[avg]/5 | [count] reseñas"},
"<p>🚪 Turns a plain door into your dream door</p><p>⚡ Slips on in 60 seconds, no tools</p><p>🧺 Stretch fabric, machine washable</p>": {
  "de": "<p>🚪 Macht aus einer schlichten Tür deine Traumtür</p><p>⚡ In 60 Sekunden übergezogen, ohne Werkzeug</p><p>🧺 Stretchstoff, waschmaschinenfest</p>",
  "fr": "<p>🚪 Transforme une porte banale en porte de rêve</p><p>⚡ Se pose en 60 secondes, sans outils</p><p>🧺 Tissu extensible, lavable en machine</p>",
  "it": "<p>🚪 Trasforma una porta anonima nella porta dei tuoi sogni</p><p>⚡ Si infila in 60 secondi, senza attrezzi</p><p>🧺 Tessuto elasticizzato, lavabile in lavatrice</p>",
  "es": "<p>🚪 Convierte una puerta sosa en la puerta de tus sueños</p><p>⚡ Se pone en 60 segundos, sin herramientas</p><p>🧺 Tela elástica, lavable a máquina</p>"},
# tiers
"<p>Buy 1</p>": {"de": "<p>1 kaufen</p>", "fr": "<p>Achetez-en 1</p>", "it": "<p>Comprane 1</p>", "es": "<p>Compra 1</p>"},
"<p>Buy 2 – mix any designs</p>": {"de": "<p>2 kaufen – Designs frei kombinierbar</p>", "fr": "<p>Achetez-en 2 – modèles au choix</p>", "it": "<p>Comprane 2 – design a scelta</p>", "es": "<p>Compra 2 – combina los diseños</p>"},
"+ shipping": {"de": "+ Versand", "fr": "+ livraison", "it": "+ spedizione", "es": "+ envío"},
"BEST VALUE": {"de": "BESTER PREIS", "fr": "MEILLEURE OFFRE", "it": "MIGLIOR OFFERTA", "es": "MEJOR OFERTA"},
"FREE shipping\nPick any 2 designs\nAll 3 free gifts": {
  "de": "KOSTENLOSER Versand\nZwei Designs nach Wahl\nAlle 3 Gratis-Geschenke",
  "fr": "Livraison OFFERTE\n2 modèles au choix\nLes 3 cadeaux offerts",
  "it": "Spedizione GRATUITA\n2 design a scelta\nTutti e 3 i regali",
  "es": "Envío GRATIS\nElige 2 diseños\nLos 3 regalos gratis"},
"Free shipping\nLifetime Fit Guarantee\nPriority Production": {
  "de": "Kostenloser Versand\nLebenslange Passgarantie\nBevorzugte Produktion",
  "fr": "Livraison offerte\nGarantie d'ajustement à vie\nProduction prioritaire",
  "it": "Spedizione gratuita\nGaranzia di vestibilità a vita\nProduzione prioritaria",
  "es": "Envío gratis\nGarantía de ajuste de por vida\nProducción prioritaria"},
# gifts (names + the text written on the order)
"Free": {"de": "Gratis", "fr": "Offert", "it": "Gratis", "es": "Gratis"},
"Locked": {"de": "Gesperrt", "fr": "Verrouillé", "it": "Bloccato", "es": "Bloqueado"},
"Shipping Protection": {"de": "Versandschutz", "fr": "Protection de livraison", "it": "Protezione spedizione", "es": "Protección de envío"},
"Lifetime Fit Guarantee": {"de": "Lebenslange Passgarantie", "fr": "Garantie d'ajustement à vie", "it": "Garanzia di vestibilità a vita", "es": "Garantía de ajuste de por vida"},
"Priority Production": {"de": "Bevorzugte Produktion", "fr": "Production prioritaire", "it": "Produzione prioritaria", "es": "Producción prioritaria"},
"Shipping Protection (free reship if lost or damaged in transit)": {
  "de": "Versandschutz (kostenloser Neuversand bei Verlust oder Transportschaden)",
  "fr": "Protection de livraison (renvoi gratuit en cas de perte ou de dommage pendant le transport)",
  "it": "Protezione spedizione (nuova spedizione gratuita se perso o danneggiato durante il trasporto)",
  "es": "Protección de envío (reenvío gratis si se pierde o se daña en el transporte)"},
"Lifetime Fit Guarantee (free replacement if it doesn't fit)": {
  "de": "Lebenslange Passgarantie (kostenloser Ersatz, wenn er nicht passt)",
  "fr": "Garantie d'ajustement à vie (remplacement gratuit si elle ne va pas)",
  "it": "Garanzia di vestibilità a vita (sostituzione gratuita se non va bene)",
  "es": "Garantía de ajuste de por vida (reemplazo gratis si no te queda bien)"},
"Priority Production (printed first)": {
  "de": "Bevorzugte Produktion (wird zuerst gedruckt)", "fr": "Production prioritaire (imprimée en premier)",
  "it": "Produzione prioritaria (stampato per primo)", "es": "Producción prioritaria (se imprime primero)"},
# 2nd-design chooser
"Tap a design for your 2nd door": {"de": "Tippe auf ein Design für deine 2. Tür", "fr": "Touchez un modèle pour votre 2e porte", "it": "Tocca un design per la tua 2ª porta", "es": "Toca un diseño para tu 2.ª puerta"},
"Same design": {"de": "Gleiches Design", "fr": "Même modèle", "it": "Stesso design", "es": "Mismo diseño"},
"2nd door": {"de": "2. Tür", "fr": "2e porte", "it": "2ª porta", "es": "2.ª puerta"},
"Change": {"de": "Ändern", "fr": "Modifier", "it": "Cambia", "es": "Cambiar"},
"Choose this design": {"de": "Dieses Design wählen", "fr": "Choisir ce modèle", "it": "Scegli questo design", "es": "Elegir este diseño"},
"✓ Chosen – done": {"de": "✓ Gewählt – fertig", "fr": "✓ Choisi – terminé", "it": "✓ Scelto – fatto", "es": "✓ Elegido – listo"},
# buy button + urgency
"Add to cart": {"de": "In den Warenkorb", "fr": "Ajouter au panier", "it": "Aggiungi al carrello", "es": "Añadir al carrito"},
"Sale ends in [timer]": {"de": "Sale endet in [timer]", "fr": "Les soldes se terminent dans [timer]", "it": "I saldi finiscono tra [timer]", "es": "Las rebajas terminan en [timer]"},
"then back to full price": {"de": "danach wieder zum vollen Preis", "fr": "puis retour au prix normal", "it": "poi torna il prezzo pieno", "es": "luego vuelve el precio normal"},
# testimonials (review text translated, names kept)
"I have bought 3 and will continue to buy more when they have more design's for my Team. They work great for my Football Room.": {
  "de": "Ich habe 3 gekauft und werde weitere kaufen, sobald es mehr Designs für mein Team gibt. Sie passen super in mein Fußballzimmer.",
  "fr": "J'en ai acheté 3 et j'en achèterai d'autres dès qu'il y aura plus de modèles pour mon équipe. Elles sont parfaites dans ma salle foot.",
  "it": "Ne ho comprati 3 e continuerò a comprarne quando ci saranno più design per la mia squadra. Stanno benissimo nella mia stanza del calcio.",
  "es": "He comprado 3 y seguiré comprando cuando haya más diseños de mi equipo. Quedan genial en mi cuarto de fútbol."},
"Looks fantastic. Was more than easy to install and we have received nothing but complements on its appearance.": {
  "de": "Sieht fantastisch aus. War kinderleicht anzubringen, und wir bekommen nur Komplimente für den Look.",
  "fr": "Superbe. Plus que facile à installer, et nous n'avons reçu que des compliments sur son allure.",
  "it": "Ha un aspetto fantastico. Montarlo è stato facilissimo e abbiamo ricevuto solo complimenti.",
  "es": "Se ve fantástico. Fue facilísimo de poner y solo hemos recibido elogios por cómo queda."},
"It's not often that an online product looks just like it's picture and is as easy to install as claimed. But this one achieves both.": {
  "de": "Selten sieht ein Online-Produkt genau aus wie auf dem Bild und ist so einfach anzubringen wie versprochen. Dieses schafft beides.",
  "fr": "Il est rare qu'un produit acheté en ligne ressemble exactement à sa photo et soit aussi facile à installer qu'annoncé. Celui-ci réussit les deux.",
  "it": "Non capita spesso che un prodotto online sia identico alla foto e facile da montare come promesso. Questo ci riesce in entrambe le cose.",
  "es": "No es habitual que un producto online sea igual que en la foto y tan fácil de poner como dicen. Este consigue ambas cosas."},
# dropdowns
"Shipping & Delivery": {"de": "Versand & Lieferung", "fr": "Expédition et livraison", "it": "Spedizione e consegna", "es": "Envío y entrega"},
"30-Day Returns": {"de": "30 Tage Rückgabe", "fr": "Retours sous 30 jours", "it": "Resi entro 30 giorni", "es": "Devoluciones en 30 días"},
"Size & Fit": {"de": "Größe & Passform", "fr": "Taille et ajustement", "it": "Misure e vestibilità", "es": "Tamaño y ajuste"},
"<p>Buy 2 or more and shipping is free. A single door cover ships for $5 (€5 in Europe).</p><p>Your order is made and dispatched in 1–3 business days, then delivered in about 5–9 business days. The tracking link comes by email.</p>": {
  "de": "<p>Ab 2 Stück ist der Versand kostenlos. Ein einzelner Türbezug kostet 5 € Versand.</p><p>Deine Bestellung wird in 1–3 Werktagen gefertigt und verschickt und kommt dann in etwa 5–9 Werktagen an. Den Tracking-Link bekommst du per E-Mail.</p>",
  "fr": "<p>À partir de 2 housses, la livraison est offerte. Une seule housse de porte coûte 5 € de livraison.</p><p>Votre commande est fabriquée et expédiée sous 1 à 3 jours ouvrés, puis livrée en 5 à 9 jours ouvrés environ. Le lien de suivi vous est envoyé par e-mail.</p>",
  "it": "<p>Da 2 pezzi la spedizione è gratuita. Un solo copriporta costa 5 € di spedizione.</p><p>Il tuo ordine viene prodotto e spedito in 1–3 giorni lavorativi e arriva in circa 5–9 giorni lavorativi. Il link di tracciamento ti arriva via e-mail.</p>",
  "es": "<p>Desde 2 unidades el envío es gratis. Una sola funda de puerta cuesta 5 € de envío.</p><p>Tu pedido se fabrica y se envía en 1–3 días laborables y llega en unos 5–9 días laborables. Recibirás el enlace de seguimiento por e-mail.</p>"},
"<p>Not happy? Tell us within 30 days of delivery and we refund or replace it. Arrived damaged? We send a new one.</p>": {
  "de": "<p>Nicht zufrieden? Sag uns innerhalb von 30 Tagen nach der Lieferung Bescheid und wir erstatten oder ersetzen ihn. Beschädigt angekommen? Wir schicken dir einen neuen.</p>",
  "fr": "<p>Pas satisfait ? Prévenez-nous dans les 30 jours suivant la livraison et nous la remboursons ou la remplaçons. Arrivée abîmée ? Nous vous en envoyons une nouvelle.</p>",
  "it": "<p>Non sei soddisfatto? Scrivici entro 30 giorni dalla consegna e ti rimborsiamo o lo sostituiamo. È arrivato danneggiato? Te ne mandiamo uno nuovo.</p>",
  "es": "<p>¿No te convence? Avísanos en los 30 días siguientes a la entrega y te devolvemos el dinero o te la cambiamos. ¿Llegó dañada? Te enviamos una nueva.</p>"},
"<p>One size: about 81 × 200 cm (32 × 79 in) of stretch fabric with elastic edges.</p><p>It fits most standard interior doors, usually 76–86 cm (30–34 in) wide and 198–203 cm (78–80 in) tall. You cut one small slit for the handle.</p>": {
  "de": "<p>Eine Größe: etwa 81 × 200 cm Stretchstoff mit elastischen Kanten.</p><p>Er passt auf die meisten Standard-Innentüren, meist 76–86 cm breit und 198–203 cm hoch. Für die Klinke schneidest du einen kleinen Schlitz.</p>",
  "fr": "<p>Taille unique : environ 81 × 200 cm de tissu extensible à bords élastiques.</p><p>Elle s'adapte à la plupart des portes intérieures standard, en général 76–86 cm de large et 198–203 cm de haut. Vous faites une petite fente pour la poignée.</p>",
  "it": "<p>Taglia unica: circa 81 × 200 cm di tessuto elasticizzato con bordi elastici.</p><p>Si adatta alla maggior parte delle porte interne standard, di solito larghe 76–86 cm e alte 198–203 cm. Per la maniglia fai un piccolo taglio.</p>",
  "es": "<p>Talla única: unos 81 × 200 cm de tela elástica con bordes elásticos.</p><p>Sirve para la mayoría de puertas interiores estándar, normalmente de 76–86 cm de ancho y 198–203 cm de alto. Para la manilla haces un pequeño corte.</p>"},
# row headings
"Made for fan rooms": {"de": "Gemacht für Fan-Zimmer", "fr": "Pensé pour les chambres de fans", "it": "Fatto per le stanze dei tifosi", "es": "Hecho para cuartos de fans"},
"Door cover in a room": {"de": "Türbezug in einem Zimmer", "fr": "Housse de porte dans une pièce", "it": "Copriporta in una stanza", "es": "Funda de puerta en una habitación"},
"See it in real rooms": {"de": "So sieht es in echten Zimmern aus", "fr": "Découvrez-la dans de vraies pièces", "it": "Guardalo in stanze vere", "es": "Mírala en habitaciones reales"},
"More designs": {"de": "Weitere Designs", "fr": "Plus de modèles", "it": "Altri design", "es": "Más diseños"},
"⚡ 60-Second Install": {"de": "⚡ In 60 Sekunden angebracht", "fr": "⚡ Pose en 60 secondes", "it": "⚡ Montaggio in 60 secondi", "es": "⚡ Se pone en 60 segundos"},
"🎁 Free Gifts": {"de": "🎁 Gratis-Geschenke", "fr": "🎁 Cadeaux offerts", "it": "🎁 Regali gratis", "es": "🎁 Regalos gratis"},
"🚚 Free Shipping on 2": {"de": "🚚 Kostenloser Versand ab 2", "fr": "🚚 Livraison offerte dès 2", "it": "🚚 Spedizione gratis da 2", "es": "🚚 Envío gratis desde 2"},
# description band
"2-minute makeover": {"de": "Neuer Look in 2 Minuten", "fr": "Relooking en 2 minutes", "it": "Restyling in 2 minuti", "es": "Cambio de look en 2 minutos"},
"Pull it over. That's it.": {"de": "Drüberziehen. Fertig.", "fr": "Enfilez-la. C'est tout.", "it": "Infilalo. Fatto.", "es": "Pónsela. Y listo."},
"<p>The stretch fabric slips over your door like a fitted sheet.</p><p>Elastic edges grip all four sides, so it sits tight and flat.</p>": {
  "de": "<p>Der Stretchstoff gleitet wie ein Spannbettlaken über deine Tür.</p><p>Elastische Kanten greifen an allen vier Seiten, so sitzt er straff und glatt.</p>",
  "fr": "<p>Le tissu extensible s'enfile sur votre porte comme un drap-housse.</p><p>Les bords élastiques tiennent les quatre côtés, elle reste bien tendue et plate.</p>",
  "it": "<p>Il tessuto elasticizzato si infila sulla porta come un lenzuolo con gli angoli.</p><p>I bordi elastici tengono tutti e quattro i lati, così resta teso e liscio.</p>",
  "es": "<p>La tela elástica se pone sobre tu puerta como una sábana bajera.</p><p>Los bordes elásticos sujetan los cuatro lados, así queda tensa y lisa.</p>"},
"Shop now": {"de": "Jetzt shoppen", "fr": "Acheter maintenant", "it": "Acquista ora", "es": "Comprar ahora"},
# FAQ
"FAQs": {"de": "Häufige Fragen", "fr": "Questions fréquentes", "it": "Domande frequenti", "es": "Preguntas frecuentes"},
"Will it fit my door?": {"de": "Passt er auf meine Tür?", "fr": "Va-t-elle sur ma porte ?", "it": "Va bene per la mia porta?", "es": "¿Le sirve a mi puerta?"},
"<p>It fits most standard interior doors (about 76–86 cm / 30–34 in wide and 198–203 cm / 78–80 in tall). The stretch fabric and elastic edges adjust to small differences in size and thickness.</p>": {
  "de": "<p>Er passt auf die meisten Standard-Innentüren (etwa 76–86 cm breit und 198–203 cm hoch). Der Stretchstoff und die elastischen Kanten gleichen kleine Unterschiede in Größe und Dicke aus.</p>",
  "fr": "<p>Elle s'adapte à la plupart des portes intérieures standard (environ 76–86 cm de large et 198–203 cm de haut). Le tissu extensible et les bords élastiques compensent les petites différences de taille et d'épaisseur.</p>",
  "it": "<p>Si adatta alla maggior parte delle porte interne standard (circa 76–86 cm di larghezza e 198–203 cm di altezza). Il tessuto elasticizzato e i bordi elastici compensano piccole differenze di misura e spessore.</p>",
  "es": "<p>Sirve para la mayoría de puertas interiores estándar (unos 76–86 cm de ancho y 198–203 cm de alto). La tela elástica y los bordes elásticos se adaptan a pequeñas diferencias de tamaño y grosor.</p>"},
"Will it damage my door?": {"de": "Beschädigt er meine Tür?", "fr": "Va-t-elle abîmer ma porte ?", "it": "Rovina la mia porta?", "es": "¿Daña mi puerta?"},
"<p>No. Nothing sticks to the door: no glue, no tape, no nails. It comes off without leaving a mark.</p>": {
  "de": "<p>Nein. Nichts klebt an der Tür: kein Kleber, kein Klebeband, keine Nägel. Er lässt sich ohne Spuren abnehmen.</p>",
  "fr": "<p>Non. Rien ne colle à la porte : ni colle, ni ruban adhésif, ni clous. Elle s'enlève sans laisser de trace.</p>",
  "it": "<p>No. Non si attacca niente alla porta: niente colla, niente nastro, niente chiodi. Si toglie senza lasciare segni.</p>",
  "es": "<p>No. No se pega nada a la puerta: ni pegamento, ni cinta, ni clavos. Se quita sin dejar marca.</p>"},
"Can I wash it?": {"de": "Kann ich ihn waschen?", "fr": "Puis-je la laver ?", "it": "Posso lavarlo?", "es": "¿Se puede lavar?"},
"<p>Yes. Machine wash cold on a gentle cycle and hang it to dry.</p>": {
  "de": "<p>Ja. In der Maschine kalt im Schonwaschgang waschen und zum Trocknen aufhängen.</p>",
  "fr": "<p>Oui. Lavez-la en machine à froid, cycle délicat, puis faites-la sécher suspendue.</p>",
  "it": "<p>Sì. Lavalo in lavatrice a freddo con un ciclo delicato e stendilo ad asciugare.</p>",
  "es": "<p>Sí. Lávala a máquina en frío con un programa suave y tiéndela para que se seque.</p>"},
"What about the door handle?": {"de": "Und die Türklinke?", "fr": "Et la poignée de porte ?", "it": "E la maniglia?", "es": "¿Y la manilla de la puerta?"},
"<p>Pull the cover on, find the handle with your hand and cut one small slit. Push the handle through and the door opens and closes as usual.</p>": {
  "de": "<p>Zieh den Bezug über, ertaste die Klinke und schneide einen kleinen Schlitz. Schieb die Klinke durch, und die Tür geht wie gewohnt auf und zu.</p>",
  "fr": "<p>Enfilez la housse, repérez la poignée avec la main et faites une petite fente. Passez la poignée au travers : la porte s'ouvre et se ferme comme d'habitude.</p>",
  "it": "<p>Infila il copriporta, trova la maniglia con la mano e fai un piccolo taglio. Fai passare la maniglia e la porta si apre e si chiude come sempre.</p>",
  "es": "<p>Pon la funda, busca la manilla con la mano y haz un pequeño corte. Pasa la manilla y la puerta se abre y se cierra como siempre.</p>"},
"How long does shipping take?": {"de": "Wie lange dauert der Versand?", "fr": "Combien de temps prend la livraison ?", "it": "Quanto tempo ci vuole per la spedizione?", "es": "¿Cuánto tarda el envío?"},
"<p>Orders are made and dispatched in 1–3 business days, then delivered in about 5–9 business days with tracking. Shipping is free when you buy 2 or more.</p>": {
  "de": "<p>Bestellungen werden in 1–3 Werktagen gefertigt und verschickt und kommen dann in etwa 5–9 Werktagen mit Sendungsverfolgung an. Ab 2 Stück ist der Versand kostenlos.</p>",
  "fr": "<p>Les commandes sont fabriquées et expédiées sous 1 à 3 jours ouvrés, puis livrées en 5 à 9 jours ouvrés environ avec suivi. La livraison est offerte dès 2 achetées.</p>",
  "it": "<p>Gli ordini vengono prodotti e spediti in 1–3 giorni lavorativi e consegnati in circa 5–9 giorni lavorativi con tracciamento. Da 2 pezzi la spedizione è gratuita.</p>",
  "es": "<p>Los pedidos se fabrican y se envían en 1–3 días laborables y llegan en unos 5–9 días laborables con seguimiento. Desde 2 unidades el envío es gratis.</p>"},
"Can I return it?": {"de": "Kann ich ihn zurückgeben?", "fr": "Puis-je la retourner ?", "it": "Posso restituirlo?", "es": "¿Puedo devolverla?"},
"<p>Yes. You have 30 days from delivery. Tell us and we refund or replace it.</p>": {
  "de": "<p>Ja. Du hast 30 Tage ab Lieferung. Sag uns Bescheid und wir erstatten oder ersetzen ihn.</p>",
  "fr": "<p>Oui. Vous avez 30 jours à compter de la livraison. Prévenez-nous et nous la remboursons ou la remplaçons.</p>",
  "it": "<p>Sì. Hai 30 giorni dalla consegna. Scrivici e ti rimborsiamo o lo sostituiamo.</p>",
  "es": "<p>Sí. Tienes 30 días desde la entrega. Avísanos y te devolvemos el dinero o te la cambiamos.</p>"},
# reviews section
"Reviews": {"de": "Bewertungen", "fr": "avis", "it": "recensioni", "es": "reseñas"},
"Verified": {"de": "Verifiziert", "fr": "Vérifié", "it": "Verificato", "es": "Verificado"},
"Show all reviews": {"de": "Alle Bewertungen anzeigen", "fr": "Voir tous les avis", "it": "Mostra tutte le recensioni", "es": "Ver todas las reseñas"},
"Sort by": {"de": "Sortieren nach", "fr": "Trier par", "it": "Ordina per", "es": "Ordenar por"},
"Most recent": {"de": "Neueste", "fr": "Plus récents", "it": "Più recenti", "es": "Más recientes"},
"Highest rating": {"de": "Beste Bewertung", "fr": "Meilleure note", "it": "Voto più alto", "es": "Mejor valoración"},
"Lowest rating": {"de": "Schlechteste Bewertung", "fr": "Note la plus basse", "it": "Voto più basso", "es": "Peor valoración"},
"Photos first": {"de": "Fotos zuerst", "fr": "Photos d'abord", "it": "Prima le foto", "es": "Fotos primero"},
"Only reviews with photos": {"de": "Nur Bewertungen mit Fotos", "fr": "Uniquement les avis avec photos", "it": "Solo recensioni con foto", "es": "Solo reseñas con fotos"},
"Showing [n] reviews": {"de": "[n] Bewertungen", "fr": "[n] avis affichés", "it": "[n] recensioni", "es": "[n] reseñas"},
"Clear": {"de": "Zurücksetzen", "fr": "Effacer", "it": "Azzera", "es": "Borrar"},
"Show more reviews": {"de": "Mehr Bewertungen anzeigen", "fr": "Voir plus d'avis", "it": "Mostra altre recensioni", "es": "Ver más reseñas"},
# cart drawer
"Your Cart": {"de": "Dein Warenkorb", "fr": "Votre panier", "it": "Il tuo carrello", "es": "Tu carrito"},
"(You save [amount])": {"de": "(Du sparst [amount])", "fr": "(Vous économisez [amount])", "it": "(Risparmi [amount])", "es": "(Ahorras [amount])"},
"Your free gifts ([count])": {"de": "Deine Gratis-Geschenke ([count])", "fr": "Vos cadeaux offerts ([count])", "it": "I tuoi regali gratis ([count])", "es": "Tus regalos gratis ([count])"},
"FREE": {"de": "GRATIS", "fr": "OFFERT", "it": "GRATIS", "es": "GRATIS"},
"Savings": {"de": "Ersparnis", "fr": "Économies", "it": "Risparmio", "es": "Ahorro"},
"Subtotal": {"de": "Zwischensumme", "fr": "Sous-total", "it": "Subtotale", "es": "Subtotal"},
"Check out": {"de": "Zur Kasse", "fr": "Paiement", "it": "Vai alla cassa", "es": "Pagar"},
"Your cart is empty": {"de": "Dein Warenkorb ist leer", "fr": "Votre panier est vide", "it": "Il tuo carrello è vuoto", "es": "Tu carrito está vacío"},
"Continue shopping": {"de": "Weiter einkaufen", "fr": "Continuer mes achats", "it": "Continua lo shopping", "es": "Seguir comprando"},
# tracking + contact pages
"Track your order": {"de": "Sendung verfolgen", "fr": "Suivre votre commande", "it": "Traccia il tuo ordine", "es": "Sigue tu pedido"},
"Enter your tracking number to see where your order is.": {"de": "Gib deine Sendungsnummer ein, um zu sehen, wo deine Bestellung ist.", "fr": "Saisissez votre numéro de suivi pour voir où en est votre commande.", "it": "Inserisci il numero di tracciamento per vedere dov'è il tuo ordine.", "es": "Introduce tu número de seguimiento para ver dónde está tu pedido."},
"Tracking number": {"de": "Sendungsnummer", "fr": "Numéro de suivi", "it": "Numero di tracciamento", "es": "Número de seguimiento"},
"e.g. YT2412345678901234": {"de": "z. B. YT2412345678901234", "fr": "ex. YT2412345678901234", "it": "es. YT2412345678901234", "es": "p. ej. YT2412345678901234"},
"Please enter your tracking number.": {"de": "Bitte gib deine Sendungsnummer ein.", "fr": "Veuillez saisir votre numéro de suivi.", "it": "Inserisci il numero di tracciamento.", "es": "Introduce tu número de seguimiento."},
"Track my order": {"de": "Sendung verfolgen", "fr": "Suivre ma commande", "it": "Traccia il mio ordine", "es": "Seguir mi pedido"},
"<p>Your tracking number is in your shipping confirmation email. Can't find it? <a href=\"/pages/contact\">Contact us</a> and we'll help right away.</p>": {
  "de": "<p>Deine Sendungsnummer steht in deiner Versandbestätigung per E-Mail. Du findest sie nicht? <a href=\"/de/pages/contact\">Schreib uns</a> und wir helfen dir sofort.</p>",
  "fr": "<p>Votre numéro de suivi se trouve dans l'e-mail de confirmation d'expédition. Vous ne le trouvez pas ? <a href=\"/fr/pages/contact\">Contactez-nous</a> et nous vous aidons tout de suite.</p>",
  "it": "<p>Il numero di tracciamento è nell'e-mail di conferma della spedizione. Non lo trovi? <a href=\"/it/pages/contact\">Scrivici</a> e ti aiutiamo subito.</p>",
  "es": "<p>Tu número de seguimiento está en el e-mail de confirmación de envío. ¿No lo encuentras? <a href=\"/es/pages/contact\">Escríbenos</a> y te ayudamos enseguida.</p>"},
"Name": {"de": "Name", "fr": "Nom", "it": "Nome", "es": "Nombre"},
"Email": {"de": "E-Mail", "fr": "E-mail", "it": "E-mail", "es": "E-mail"},
"Message": {"de": "Nachricht", "fr": "Message", "it": "Messaggio", "es": "Mensaje"},
"Send": {"de": "Senden", "fr": "Envoyer", "it": "Invia", "es": "Enviar"},
"Thanks! We'll get back to you within 2 business days.": {"de": "Danke! Wir melden uns innerhalb von 2 Werktagen bei dir.", "fr": "Merci ! Nous vous répondons sous 2 jours ouvrés.", "it": "Grazie! Ti rispondiamo entro 2 giorni lavorativi.", "es": "¡Gracias! Te respondemos en un plazo de 2 días laborables."},
}
# names stay as they are
KEEP = {"Terry W.", "Dennis R.", "Steven C."}
