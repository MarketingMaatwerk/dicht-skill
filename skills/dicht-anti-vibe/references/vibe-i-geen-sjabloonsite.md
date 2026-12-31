# VIBE I: Geen sjabloonsite

Compacte regels van `dicht-anti-vibe`. Waarom, aanvalsvoorbeeld, fout en goed, bron en de toelichting van de tegenlezer staan per ID in `research/anti-vibe.md` (regelnummer in `regel-index.tsv`).

### VIBE-60 De ontwerprichting staat vast voordat er gebouwd wordt
middel · hard · website | wp-thema | klantproject · tegenlezer: niet tegengelezen
- Regel: Voor de eerste regel thema-code staat in de repo een kort ontwerpdocument met: het onderwerp van dit bedrijf dat de pagina draagt, 4 tot 6 kleuren met code en precies één actiekleur, het lettertype met rol, de stijl en het licht van het beeld in woorden, het ene opvallende onderdeel, en wat er bewust niet in komt. Een klant met een huisstijl: die huisstijl is de richting.
- Bewijs: pad van het document en `git log --format=%cI -1 -- <document>` naast de datum van de eerste thema-commit; daarna één zin per pagina hoe het ontwerp het document volgt, met schermafbeelding. Afgevinkt met pad en datum van het ontwerpdocument.
- Norm: Geen externe norm; eigen opleverregel van Marketing Maatwerk.
- Bron: Instagram Dg9IUcmJe7F (0:02 tot 0:41, "give it direction"), DhVoEHivT7y, DhINHlhBKuU.

### VIBE-61 Geen sjabloonversiering bij koppen en knoppen
middel · richtlijn · website | wp-thema | klantproject · tegenlezer: niet tegengelezen
- Regel: Deze tekens staan er niet, tenzij ze iets betekenen: een pijl in elke knop, sterretjes of glinsters, een pil boven de titel ("Now in beta"), een klein label boven elke kop, een knipperende statusstip, 01 02 03 bij iets dat geen volgorde heeft, middenpuntjes tussen losse woorden, één cursief of gekleurd woord in de kop, en vinkjes als standaardopsomming.
- Bewijs: `vibe_meet.py` regel VIBE-61 telt op elke gemeten pagina pijlen in knoppen, sterretjes, labels in kapitalen vlak boven een kop, genummerde labels en reeksen met middenpuntjes. Pil, stip en accentwoord met het oog op de schermafbeelding van 1440 en 390 px. Blijft er één staan: noem wat het betekent. Afgevinkt met de uitvoer.
- Norm: Geen externe norm; eigen opleverregel van Marketing Maatwerk.
- Bron: Instagram DhWHoVBSesM (0:02 tot 0:20), DcEJDHBTyPY (punten 16, 24 en 25).

### VIBE-62 Geen standaardpalet en geen sfeerversiering
middel · richtlijn · website | wp-thema | klantproject · tegenlezer: niet tegengelezen
- Regel: Kleur en achtergrond komen uit het onderwerp of de huisstijl. Niet als standaardkeuze: paars-blauw verloop, zwart met één neonkleur, crème met schreefletter en terracotta, regenboog- of pastelvlakken, puur wit zonder reden, gloeivlekken en bollen achter de titel, een puntenraster en matglas. Gebruikt de klant zo'n kleur in de huisstijl, dan mag het.
- Bewijs: de kleuren uit het ontwerpdocument (VIBE-60) naast een schermafbeelding van elke hoofdpagina, met per kleur waar die vandaan komt; `grep -nE 'radial-gradient|backdrop-filter|linear-gradient' <css>` met per treffer de reden. Afgevinkt met de herkomst per kleur.
- Norm: Geen externe norm; eigen opleverregel van Marketing Maatwerk.
- Bron: Instagram DhWHoVBSesM (0:04 en 0:08), DcEJDHBTyPY (punten 1, 3, 4, 8, 20, 22, 23, 29 en 30).

### VIBE-63 Geen kaartensjabloon
middel · richtlijn · website | wp-thema | klantproject · tegenlezer: niet tegengelezen
- Regel: De indeling volgt de inhoud. Niet als standaard: drie gelijke kaarten met een icoon, een kaart in een kaart, een bento-raster, een gekleurde streep links, dezelfde schaduw onder alles, drie prijskolommen met de middelste uitgelicht, en overal dezelfde grote afronding.
- Bewijs: schermafbeelding van elke hoofdpagina op 1440 px met per sectie in één zin waarom deze vorm bij deze inhoud past; `grep -nE 'box-shadow|border-left|border-radius' <css>` met per treffer de reden. Afgevinkt met schermafbeelding en reden per sectie.
- Norm: Geen externe norm; eigen opleverregel van Marketing Maatwerk.
- Bron: Instagram DhWHoVBSesM (0:13, 0:15 en 0:23), DcEJDHBTyPY (punten 5, 6, 11, 13, 17 en 19).

### VIBE-64 Het lettertype is een keuze
laag · richtlijn · website | wp-thema | klantproject · tegenlezer: niet tegengelezen
- Regel: Hooguit twee families, gekozen bij het onderwerp of uit de huisstijl. Inter, Geist en Space Grotesk alleen als de klant ze al gebruikt. Geen typemachineletter voor labels en geen smal samengeknepen koppen als versiering.
- Bewijs: `vibe_meet.py` regel VIBE-64 toont de families die op de pagina's echt gebruikt worden en meldt de drie standaardletters en mono buiten code; de reden van de keuze staat in het ontwerpdocument. Afgevinkt met de uitvoer.
- Norm: Geen externe norm; eigen opleverregel van Marketing Maatwerk.
- Bron: Instagram DhWHoVBSesM (0:25 tot 0:28), DcEJDHBTyPY (punt 10).

### VIBE-65 Tekst zonder standaardwendingen
middel · hard · website | wp-thema | klantproject · tegenlezer: niet tegengelezen
- Regel: Geen "het is niet x, het is y", geen reeks zinnen van twee woorden, geen "naadloos", "moeiteloos" of "naar een hoger niveau", en geen gedachtestreep als leesteken.
- Bewijs: `vibe_meet.py` regel VIBE-65: 0 gedachtestrepen, 0 woorden van de lijst, 0 reeksen van drie korte zinnen en 0 treffers op "niet x, maar y" in kop of eerste alinea. Een treffer die klopt in zijn zin (citaat, naam): noem hem. Afgevinkt met de uitvoer.
- Norm: Geen externe norm; eigen opleverregel van Marketing Maatwerk.
- Bron: Instagram DhWHoVBSesM (0:31 en 0:33), DcEJDHBTyPY (punten 9 en 15); schrijfregels van Marketing Maatwerk.

### VIBE-66 Beweging heeft een doel en komt niet op elk onderdeel
middel · richtlijn · website | wp-thema | klantproject · tegenlezer: niet tegengelezen
- Regel: Hooguit één moment per pagina beweegt vanzelf. Niet elke sectie vervaagt of schuift in beeld en niet elk vlak beweegt bij hover. Andere beweging is een antwoord op wat de bezoeker doet en laat zien wat er veranderde. Benoem elke beweging bij haar naam in het ontwerpdocument.
- Bewijs: lijst van alle bewegingen (`grep -nE 'animation|transition|@keyframes|requestAnimationFrame' <css en js>`) met per regel het doel; VIBE-44 tot en met VIBE-48 gaan over de uitvoering. Afgevinkt met de lijst van bewegingen en hun doel.
- Norm: Geen externe norm; eigen opleverregel van Marketing Maatwerk.
- Bron: Instagram DhWHoVBSesM (0:21), DcEJDHBTyPY (punt 28), DgYO7KYRrdQ (twintig namen), DhSHSuHOnbD.

### VIBE-67 Laat het echte aanbod zien
middel · richtlijn · website | wp-thema | klantproject · tegenlezer: niet tegengelezen
- Regel: Het eerste of tweede scherm toont het product, de plek of het werk zelf: een echte foto, een echte schermafbeelding of iets wat de bezoeker kan bedienen. Geen lege plaatshouder, verzonnen dashboard of terminalvenster als sfeer.
- Bewijs: schermafbeelding van de eerste twee schermen op 1440 en 390 px met de herkomst van elk beeld (klant, eigen werk, eigen render). Afgevinkt met schermafbeelding en herkomst.
- Norm: Geen externe norm; eigen opleverregel van Marketing Maatwerk.
- Bron: Instagram DcEJDHBTyPY (punten 14 en 18), DhVoEHivT7y.

### VIBE-68 Kop en hoofdactie staan in het eerste scherm
hoog · hard · website | wp-thema | klantproject · tegenlezer: niet tegengelezen
- Regel: Op 1440x900 en 390x844 staan de H1 en de hoofdactie van de homepage volledig in beeld zonder scrollen, en geen van beide ligt achter iets anders.
- Bewijs: `vibe_meet.py` regel VIBE-68: positie van de H1 en van de eerste knop of actielink in `main` op beide formaten. Afgevinkt met de uitvoer.
- Norm: Geen externe norm; eigen opleverregel van Marketing Maatwerk.
- Bron: Instagram DecVyjtMYa9 (punt 2).

### VIBE-69 Op mobiel blijft de actie bereikbaar op een lange verkooppagina
laag · richtlijn · website | wp-thema | klantproject · tegenlezer: niet tegengelezen
- Regel: Een dienst-, product- of boekingspagina die op 390 px langer is dan vier schermen heeft een vaste actieknop onderaan, of herhaalt de actie zo dat er nooit meer dan twee schermen zonder zit. De vaste knop ligt niet over de voet, een formulier, een cookiemelding of het element met focus (VIBE-57).
- Bewijs: schermafbeeldingen op 390 px bovenaan, halverwege en onderaan de pagina, waarbij de voet volledig leesbaar is. Afgevinkt met drie schermafbeeldingen op 390 px.
- Norm: Geen externe norm; eigen opleverregel van Marketing Maatwerk.
- Bron: Instagram DecVyjtMYa9 (punt 11), DgtLoz2p3c7 (Fitts, 0:14).

### VIBE-70 Een verzendknop laat zelf zien dat hij bezig is
middel · hard · website | wp-thema | klantproject · tegenlezer: niet tegengelezen
- Regel: Binnen 400 ms na de klik verandert de knop zichtbaar (tekst of staat, `aria-busy`), een tweede klik verstuurt niets extra, en na terugbladeren werkt de knop weer. De uitkomst krijgt de focus.
- Bewijs: Playwright met een vertraagd antwoord van 2 s: de knop na 400 ms (tekst en `aria-busy`), het aantal verzoeken na een dubbele klik (1), en `document.activeElement` op de uitkomst. De bescherming aan de serverkant staat in API-33. Afgevinkt met de Playwright-proef.
- Norm: Geen externe norm; eigen opleverregel van Marketing Maatwerk.
- Bron: Instagram DgtLoz2p3c7 (morph 0:05, Doherty 0:11), DecVyjtMYa9 (punt 12).

### VIBE-71 Beweging laat zich onderbreken
laag · richtlijn · website | wp-thema | klantproject · tegenlezer: niet tegengelezen
- Regel: Beweging die vanzelf loopt stopt of keert om zodra de bezoeker klikt, tikt, typt of scrolt. Een menu of venster dat opent is tijdens het openen al te sluiten.
- Bewijs: Playwright: klik of toets halverwege de beweging en leg vast dat de stand van de bezoeker geldt. Afgevinkt met de Playwright-proef.
- Norm: Geen externe norm; eigen opleverregel van Marketing Maatwerk.
- Bron: Instagram DgtLoz2p3c7 (interruptible motion 0:17).

### VIBE-72 Een getal in een kop klopt met wat eronder staat
middel · hard · website | wp-thema | klantproject · tegenlezer: niet tegengelezen
- Regel: Staat er "5 redenen", "3 tochten" of "20 punten", dan staan er precies zoveel onder.
- Bewijs: lijst van alle koppen, titels en beschrijvingen met een telwoord of cijfer en het nagetelde aantal. Afgevinkt met de nagetelde lijst.
- Norm: Geen externe norm; eigen opleverregel van Marketing Maatwerk.
- Bron: Instagram DecVyjtMYa9 (de kop belooft 20 punten, er staan er 19).

### VIBE-73 De breekronde: maak de site met opzet kapot
hoog · hard · website | wp-thema | klantproject · tegenlezer: niet tegengelezen
- Regel: Voor de oplevering doet iemand met de hand wat een bezoeker fout doet: verplicht veld leeg, verkeerd e-mailadres, dubbel verzenden, terugknop na verzenden, onbekend adres, telefoon gedraaid. Een melding "klaar" van een hulpmiddel telt niet als bewijs.
- Bewijs: per handeling de uitkomst en een schermafbeelding, op 390 px. Afgevinkt met de uitkomst per handeling.
- Norm: Geen externe norm; eigen opleverregel van Marketing Maatwerk.
- Bron: Instagram DecVyjtMYa9 (bijschrift), DfzL5ZESObX, Dfvvp0DtB_W, DfsWbkrB6vN.
