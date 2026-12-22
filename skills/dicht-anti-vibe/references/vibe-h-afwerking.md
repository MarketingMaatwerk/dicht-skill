# VIBE H: Afwerking

Compacte regels van `dicht-anti-vibe`. Waarom, aanvalsvoorbeeld, fout en goed, bron en de toelichting van de tegenlezer staan per ID in `research/anti-vibe.md` (regelnummer in `regel-index.tsv`).

### VIBE-44 Beweging respecteert prefers-reduced-motion
hoog · hard · website | wp-thema | klantproject · tegenlezer: niet tegengelezen: opgenomen op besluit van Marketing Maatwerk 17-11-2026
- Regel: Met `prefers-reduced-motion: reduce` speelt geen enkele beweging die niet nodig is: geen onthulling, parallax, doorlopende animatie of vloeiend scrollen. De inhoud is direct zichtbaar. Wat blijft is hoogstens een kleur- of opacity-overgang van 200 ms of korter, zonder transform.
- Bewijs: `vibe_meet.py` regel VIBE-44: op de homepage op 1440 en 390 px in een browsercontext met `reduced_motion="reduce"`, doorgescrold met het muiswiel: 0 animaties of overgangen met transform, translate, scale of rotate, 0 elementen met parallax (verschuiving wijkt meer dan 8 procent af van de scroll, op 30 en 60 procent van de pagina), 0 elementen onder de vouw die van opacity onder 0,1 naar boven 0,9 gaan, 0 stijlwijzigingen in 2,5 s stilstand, en `scroll-behavior` is `auto`. Afgevinkt met de uitvoer.
- Norm: WCAG 2.2 SC 2.3.3 Animation from Interactions (niveau AAA; volgens bron, niet nagemeten). Eigen opleverregel van Marketing Maatwerk op niveau A voor dit punt (besluit van Marketing Maatwerk 17-11-2026). Zie ook PRIV-66 (WCAG 2.2 AA).
- Bron: Onderzoek UI-afwerking 17-11-2026, `een eigen notitie` §1 VIBE-44 (gemeten, `data/*-reduce.json`); https://github.com/darkroomengineering/lenis ("prefers-reduced-motion", bron nagemeten 17-11-2026); https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html en https://web.dev/articles/prefers-reduced-motion (volgens bron, niet nagemeten).

### VIBE-45 Beweging die langer dan 5 seconden doorloopt is te pauzeren
hoog · hard · website | wp-thema | klantproject · tegenlezer: niet tegengelezen: opgenomen op besluit van Marketing Maatwerk 17-11-2026
- Regel: Een marquee, automatische carrousel, achtergrondvideo of oneindige animatie die langer dan 5 s loopt naast andere inhoud heeft een zichtbare pauzeknop die met het toetsenbord werkt, of stopt binnen 5 s vanzelf.
- Bewijs: `vibe_meet.py` regel VIBE-45: op de homepage op 1440 en 390 px, zonder reduced-motion: voor elk zichtbaar element met een oneindige animatie in `document.getAnimations()`, elke spelende `video[autoplay]` en elk element dat in 2,5 s stilstand blijft veranderen staat in dezelfde sectie een `button` (of `role=button`) met toegankelijke naam pauze, pauzeer, pause of stop die met Tab bereikbaar is. Of een site met een pauzeknop die aan dit criterium voldoet de beweging ook echt stopt: na te lopen met de hand (niet gemeten door het script). Afgevinkt met de uitvoer.
- Norm: WCAG 2.2 SC 2.2.2 Pause, Stop, Hide, niveau A ("more than five seconds", bron nagemeten 17-11-2026). Zie ook PRIV-66 (WCAG 2.2 AA).
- Bron: Onderzoek UI-afwerking 17-11-2026, rapport §1 VIBE-45 (oneindige animaties bij 7 van de 19 sites gemeten; of die sites een pauzeknop hebben: niet gemeten); https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html.

### VIBE-46 Beweging hindert lezen en klikken niet
middel · richtlijn · website | wp-thema | klantproject · tegenlezer: niet tegengelezen: opgenomen op besluit van Marketing Maatwerk 17-11-2026
- Regel: Animaties gebruiken alleen opacity, transform, filter of clip-path, geen layout-eigenschappen. Een element dat in beeld komt is binnen 1 s volledig leesbaar en klikbaar; hover verschuift de layout niet.
- Bewijs: `vibe_meet.py` regel VIBE-46: (a) op de homepage op 1440 en 390 px geen eigenschap uit width, height, min-height, max-height, top, left, right, bottom, margin of padding in `getAnimations()` tijdens het doorscrollen; anders `na te lopen`. (b) leesbaar binnen 1 s en (c) geen layoutverschuiving bij hover: niet gemeten door het script (in het onderzoek ook niet gemeten); na te lopen in de schermfoto's. Afwijken met reden. Afgevinkt met de uitvoer.
- Norm: Geen externe norm; eigen opleverregel van Marketing Maatwerk. Werking: web.dev, animaties ("opacity and transform", bron nagemeten 17-11-2026). Richtlijn en geen harde regel op besluit van Marketing Maatwerk 17-11-2026 (het onderzoek stelde hard voor).
- Bron: Onderzoek UI-afwerking 17-11-2026, rapport §1 VIBE-46 (gemeten: bij 15 van de 19 sites geen layout-eigenschap); https://web.dev/articles/animations-guide.

### VIBE-47 Duur van overgangen
laag · richtlijn · website | wp-thema | klantproject · tegenlezer: niet tegengelezen: opgenomen op besluit van Marketing Maatwerk 17-11-2026
- Regel: Feedback op hover, focus en klikken duurt 100 tot 300 ms, binnenkomen en onthullen 300 tot 700 ms, en niets in de interface duurt langer dan 1000 ms (doorlopende achtergrond en video uitgezonderd).
- Bewijs: `vibe_meet.py` regel VIBE-47: op de homepage op 1440 px de mediaan van de langste `transition-duration` per element met een overgang ligt tussen 100 en 400 ms, en elke eindige animatie tijdens het doorscrollen duurt hoogstens 1000 ms; anders `na te lopen`. Afwijken met reden. Afgevinkt met de uitvoer.
- Norm: Geen externe norm; eigen opleverregel van Marketing Maatwerk. Gemeten bij 15 van de 19 premiumsites tussen 100 en 400 ms (mediaan van de medianen 200 ms); eindige animaties boven 1000 ms bij 6 sites, daarom richtlijn.
- Bron: Onderzoek UI-afwerking 17-11-2026, rapport §1 VIBE-47; https://www.nngroup.com/articles/animation-duration/ ("100-500 ms", bron nagemeten 17-11-2026); https://emilkowal.ski/ui/7-practical-animation-tips ("under 300ms", bron nagemeten 17-11-2026); https://m3.material.io/styles/motion/easing-and-duration/tokens-specs (50 tot 1000 ms; volgens bron, niet nagemeten).

### VIBE-48 Beweging uit een kleine set tokens
laag · richtlijn · website | wp-thema | klantproject · tegenlezer: niet tegengelezen: opgenomen op besluit van Marketing Maatwerk 17-11-2026
- Regel: Leg 2 of 3 duren en 1 of 2 curves vast als tokens (bijvoorbeeld de M3-curve `cubic-bezier(0.2, 0, 0, 1)` voor alles wat binnenkomt) en gebruik alleen die.
- Bewijs: `vibe_meet.py` regel VIBE-48: op de homepage op 1440 px dekken de twee meest gebruikte `transition-timing-function`-waarden minstens 80 procent van de elementen met een overgang; anders `na te lopen`. Afwijken met reden. Afgevinkt met de uitvoer.
- Norm: Geen externe norm; eigen opleverregel van Marketing Maatwerk (mijn inschatting: het onderscheidt premium niet, 16 van de 19 premiumsites halen het al).
- Bron: Onderzoek UI-afwerking 17-11-2026, rapport §1 VIBE-48 (gemeten); https://m3.material.io/styles/motion/easing-and-duration/tokens-specs (volgens bron, niet nagemeten).

### VIBE-49 Hover-feedback verloopt vloeiend
middel · hard · website | wp-thema | klantproject · tegenlezer: niet tegengelezen: opgenomen op besluit van Marketing Maatwerk 17-11-2026
- Regel: Elke knop, navigatielink, kaart en tekstlink geeft op apparaten met een muis (`@media (hover: hover)`) een zichtbaar verschil met een overgang van 100 tot 300 ms; een beeld in een kaart mag langzamer (400 tot 700 ms). Elke eigenschap die bij hover verandert, verloopt: geen kleur, rand of onderstreping die springt.
- Bewijs: `vibe_meet.py` regel VIBE-49: op de homepage op 1440 px de hover-doelen (navigatie hoogstens 3, knoppen hoogstens 4, kaarten met beeld hoogstens 3, tekstlinks hoogstens 2; zonder uitgeschakelde en visueel verborgen elementen): van de doelen heeft minstens 80 procent 800 ms na de hover een zichtbaar verschil (kleur, achtergrond, rand, schaduw, transform, onderstreping, `::before`, `::after` of het beeld), en van die effecten heeft minstens 80 procent voor elke gewijzigde eigenschap een lopende CSS-overgang 50 ms na de hover. Hover via JavaScript met inline style is met deze methode niet te meten (niet gemeten; na te lopen met de hand). Afgevinkt met de uitvoer.
- Norm: Geen externe norm; eigen opleverregel van Marketing Maatwerk. Hard op besluit van Marketing Maatwerk 17-11-2026 (het onderzoek stelde richtlijn voor).
- Bron: Onderzoek UI-afwerking 17-11-2026, rapport §1 VIBE-49 (gemeten: bij één site 6 van de 8 effecten zonder overgang); https://www.nngroup.com/articles/microinteractions/ ("roughly 100 ms", bron nagemeten 17-11-2026); https://www.joshwcomeau.com/animation/css-transitions/ (125 ms in en 450 ms uit; volgens bron, niet nagemeten); https://developer.mozilla.org/en-US/docs/Web/CSS/@media/hover.

### VIBE-50 Klikken voelt aan
laag · richtlijn · website | wp-thema | klantproject · tegenlezer: niet tegengelezen: opgenomen op besluit van Marketing Maatwerk 17-11-2026
- Regel: Een knop reageert op indrukken met een kleine verkleining (scale 0,96 tot 0,98, hoogstens 150 ms); een element dat verschijnt schaalt niet vanaf 0 maar vanaf 0,9 of meer.
- Bewijs: `vibe_meet.py` regel VIBE-50: op de homepage op 1440 px per knop-doel (hoogstens 4) de computed `transform` met `:active` geforceerd via het DevTools-protocol (geen klik, geen gebeurtenis); geen enkele knop die afwijkt van de rusttoestand geeft `na te lopen`. Scale-waarden in keyframes: niet gemeten door het script. Afwijken met reden. Afgevinkt met de uitvoer.
- Norm: Geen externe norm; eigen opleverregel van Marketing Maatwerk. In het onderzoek bij de sites niet gemeten; alleen uit de bron.
- Bron: Onderzoek UI-afwerking 17-11-2026, rapport §1 VIBE-50; https://emilkowal.ski/ui/7-practical-animation-tips (`:active` scale 0,97, niet vanaf scale 0; volgens bron, niet nagemeten).

### VIBE-51 Regellengte van lopende tekst
middel · hard · website | wp-thema | klantproject · tegenlezer: niet tegengelezen: opgenomen op besluit van Marketing Maatwerk 17-11-2026
- Regel: Lopende tekst heeft op elke breedte een regellengte waarbij de mediaan hoogstens 80 en het 90e percentiel hoogstens 90 tekens per regel is. Streef naar een mediaan van 45 tot 75 (richtlijn).
- Bewijs: `vibe_meet.py` regel VIBE-51: op de homepage en hoogstens vier andere pagina's op 1440, 768 en 390 px, per alinea (`p`) van minstens 120 tekens buiten nav en footer: tekens per regel geteld per teken met `Range.getClientRects()`, laatste regel van elke alinea weggelaten; over alle regels per breedte mediaan hoogstens 80 en p90 hoogstens 90. Een mediaan buiten 45 tot 75 staat als opmerking in de uitvoer. Afgevinkt met de uitvoer.
- Norm: WCAG 2.2 SC 1.4.8 Visual Presentation, niveau AAA ("80 characters", bron nagemeten 17-11-2026); eigen opleverregel van Marketing Maatwerk op de grenzen hierboven (besluit van Marketing Maatwerk 17-11-2026).
- Bron: Onderzoek UI-afwerking 17-11-2026, rapport §2 VIBE-51 (gemeten); https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html; https://practicaltypography.com/line-length.html ("45-90 characters", bron nagemeten 17-11-2026); https://baymard.com/blog/line-length-readability ("50-75" en "70ch", bron nagemeten 17-11-2026); Bringhurst 45 tot 75 (volgens bron, niet nagemeten).

### VIBE-52 Leesbare lopende tekst
laag · richtlijn · website | wp-thema | klantproject · tegenlezer: niet tegengelezen: opgenomen op besluit van Marketing Maatwerk 17-11-2026
- Regel: Lopende tekst is op 390 px minstens 16 px en heeft een regelhoogte van 1,4 tot 1,7.
- Bewijs: `vibe_meet.py` regel VIBE-52: op de homepage en hoogstens vier andere pagina's op 390 px de computed `font-size` en `line-height` van alinea's van minstens 120 tekens; kleiner dan 16 px of een regelhoogte buiten 1,4 tot 1,7 geeft `na te lopen`. Afwijken met reden. Afgevinkt met de uitvoer.
- Norm: Geen externe norm; eigen opleverregel van Marketing Maatwerk. Richtlijn omdat aman en pulitzer 14 px gebruiken en vier premiumsites regelhoogte 1,3 tot 1,33 (gemeten 17-11-2026).
- Bron: Onderzoek UI-afwerking 17-11-2026, rapport §2 VIBE-52; https://practicaltypography.com/point-size.html ("15-25 pixels", bron nagemeten 17-11-2026); https://practicaltypography.com/line-spacing.html (120 tot 145 procent, bron nagemeten 17-11-2026); ui-ux-pro-max: minimaal 16 px op mobiel (volgens bron, niet nagemeten).

### VIBE-53 Kopschaal zonder gat in de middenlaag
laag · richtlijn · website | wp-thema | klantproject · tegenlezer: niet tegengelezen: opgenomen op besluit van Marketing Maatwerk 17-11-2026
- Regel: De verhouding tussen opeenvolgende kopniveaus (h1 tot h2, h2 tot h3 als die als kop dient) is hoogstens 2; een sectiekop heeft genoeg gewicht om een sectie te openen (h2 minstens 1,5 keer de lopende tekst). Een h3 die kleiner is dan de lopende tekst als klein label is geen fout.
- Bewijs: `vibe_meet.py` regel VIBE-53: op de homepage op 1440 px `font-size` van de eerste zichtbare h1 gedeeld door die van de eerste zichtbare h2 is hoogstens 2, en h2 gedeeld door de lopende tekst minstens 1,5; anders `na te lopen`. Afwijken met reden. Afgevinkt met de uitvoer.
- Norm: Geen externe norm; eigen opleverregel van Marketing Maatwerk. Gemeten: 7 van de 9 vergelijkbare premiumsites hebben h1/h2 hoogstens 2.
- Bron: Onderzoek UI-afwerking 17-11-2026, rapport §2 VIBE-53; https://every-layout.dev/rudiments/modular-scale/ (volgens bron, niet nagemeten).

### VIBE-54 Displaykoppen strak gezet
laag · richtlijn · website | wp-thema | klantproject · tegenlezer: niet tegengelezen: opgenomen op besluit van Marketing Maatwerk 17-11-2026
- Regel: Koppen vanaf ongeveer 40 px hebben een regelhoogte van 0,9 tot 1,2. VIBE-42 (balanceren) blijft gelden.
- Bewijs: `vibe_meet.py` regel VIBE-54: op de homepage op 1440 px `line-height` gedeeld door `font-size` van de h1 en van de grootste tekst in de eerste twee schermen, als die minstens 40 px is; buiten 0,9 tot 1,2 geeft `na te lopen`. Afwijken met reden. Afgevinkt met de uitvoer.
- Norm: Geen externe norm; eigen opleverregel van Marketing Maatwerk. Gemeten: 0,88 tot 1,3 bij de premiumsites met een display-h1.
- Bron: Onderzoek UI-afwerking 17-11-2026, rapport §2 VIBE-54 (gemeten).

### VIBE-55 Sectieritme
laag · richtlijn · website | wp-thema | klantproject · tegenlezer: niet tegengelezen: opgenomen op besluit van Marketing Maatwerk 17-11-2026
- Regel: De ruimte tussen secties komt uit 2 tot 4 vaste stappen, ligt op desktop meestal tussen 96 en 200 px en is op 390 px 0,5 tot 0,8 keer de desktopwaarde. Een rustige site met veel ruimte heeft beweging of beeld nodig om de lange scroll te dragen.
- Bewijs: `vibe_meet.py` regel VIBE-55: op de homepage op 1440 en 390 px de witruimte tussen de onderkant van de inhoud van een sectie en de bovenkant van de volgende; mediaan op 1440 px buiten 96 tot 200 px of een verhouding 390/1440 buiten 0,5 tot 0,8 geeft `na te lopen`. Een tegelsite zonder ruimte tussen secties is een ander patroon: afwijken met reden. Afgevinkt met de uitvoer.
- Norm: Geen externe norm; eigen opleverregel van Marketing Maatwerk. Gemeten: mediaan 60 tot 266 px bij 14 premiumsites (mediaan 142,5).
- Bron: Onderzoek UI-afwerking 17-11-2026, rapport §3 VIBE-55; https://every-layout.dev/layouts/stack/ (volgens bron, niet nagemeten); https://spec.fm/specifics/8-pt-grid ("multiples of 8", bron nagemeten 17-11-2026).

### VIBE-56 Een foto vult altijd zijn vak
middel · hard · website | wp-thema | klantproject · tegenlezer: niet tegengelezen: opgenomen op besluit van Marketing Maatwerk 17-11-2026
- Regel: Een foto vult zijn oudervak volledig (`object-fit: cover`); er is geen lege balk of kaal vlak onder, boven of naast een foto. Uitzondering: een foto die niet bijgesneden mag worden (productfoto, boekomslag, logo, vrijstaand beeld) staat met `object-fit: contain` op een vlak in de kleur van het vak en heeft `data-vak="contain"` (op de foto of het vak); de meting slaat die over.
- Bewijs: `vibe_meet.py` regel VIBE-56: op de homepage en hoogstens vier andere pagina's in chromium, webkit en firefox op 1440, 768 en 390 px, na doorscrollen zodat lazy beelden geladen zijn: voor elke `img` van minstens 120 bij 120 px die alleen in zijn vak staat (`picture` overgeslagen) is de lege ruimte tussen het geschilderde beeld (bij contain, scale-down en none berekend uit de natuurlijke maat en `object-position`) en de inhoudsbox van het vak 0 px aan elke kant (tolerantie 0,5 px), behalve met `data-vak="contain"`. Bij een gat een schermfoto van het vak. Een bijsnijding die belangrijke inhoud wegsnijdt staat met de uitzondering en de reden in het bewijsbestand. Afgevinkt met de uitvoer en de bekeken schermfoto's.
- Norm: Geen externe norm; eigen opleverregel van Marketing Maatwerk (besluit van Marketing Maatwerk 17-11-2026, na schermfoto's van een klantsite). Het attribuut `data-vak="contain"` is een eigen afspraak.
- Bron: Onderzoek UI-afwerking 17-11-2026, rapport §3 VIBE-56 (gemeten in 3 browsers op 3 breedtes; de faalwijze met `height: 100%` niet zelf gereproduceerd: die komt uit de commit en de opdracht van Marketing Maatwerk); eigen ervaring.

### VIBE-57 Focus altijd zichtbaar en niet bedekt
hoog · hard · website | wp-thema | klantproject · tegenlezer: niet tegengelezen: opgenomen op besluit van Marketing Maatwerk 17-11-2026
- Regel: Elk element dat focus krijgt, toont een duidelijk zichtbare focusstijl (outline of ring van minstens 2 px, of een andere rand) die niet achter een sticky header, cookiebanner of chatknop valt.
- Bewijs: `vibe_meet.py` regel VIBE-57: op de homepage op 1440 en 390 px, 10 keer Tab vanaf de bovenkant: bij elke stap verschilt de computed outline (stijl niet none, minstens 2 px), box-shadow of rand van de stijl zonder focus, het element staat in beeld en `elementFromPoint` op het midden geeft het element zelf, een kind of een ouder. Contrast van de focusstijl (3:1): niet gemeten door het script; na te lopen in de schermfoto. Afgevinkt met de uitvoer.
- Norm: WCAG 2.2 SC 2.4.11 Focus Not Obscured (Minimum), niveau AA ("entirely hidden", bron nagemeten 17-11-2026); SC 2.4.7 Focus Visible, niveau AA, en SC 2.4.13 Focus Appearance, niveau AAA (2 px en 3:1; volgens bron, niet nagemeten). Zie ook PRIV-66 (WCAG 2.2 AA).
- Bron: Onderzoek UI-afwerking 17-11-2026, rapport §4 VIBE-57 (gemeten); https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html; https://www.w3.org/WAI/WCAG22/Understanding/focus-visible.html; https://www.w3.org/WAI/WCAG22/Understanding/focus-appearance.html.

### VIBE-58 Overgangen noemen hun eigenschappen
laag · richtlijn · website | wp-thema | klantproject · tegenlezer: niet tegengelezen: opgenomen op besluit van Marketing Maatwerk 17-11-2026
- Regel: Een `transition` noemt de eigenschappen die veranderen (bijvoorbeeld `color, background-color, transform`), niet `all`.
- Bewijs: `vibe_meet.py` regel VIBE-58: op de homepage op 1440 px heeft geen enkel hover-doel `transition-property: all` met een duur boven 0; anders `na te lopen`. Afwijken met reden. Afgevinkt met de uitvoer.
- Norm: Geen externe norm; eigen opleverregel van Marketing Maatwerk. Gemeten: 6 van de 19 premiumsites gebruiken het wel; geen onderscheid voor premium.
- Bron: Onderzoek UI-afwerking 17-11-2026, rapport §4 VIBE-58; https://www.joshwcomeau.com/animation/css-transitions/ (niet teruggevonden bij de nameting 17-11-2026).

## Beslisschema dosering van beweging
Hoeveel beweging een site krijgt, schat je per bedrijf of persoon in uit de context (besluit van Marketing Maatwerk 17-11-2026: geen vaste drie niveaus per sector, wel dit schema als hulp). Een boek- of bestelpad (kalender, boeken, bestellen, formulier) blijft altijd op niveau 1. Het schema is een inschatting op basis van de metingen per sector in het onderzoek van 17-11-2026 (rapport §1): onthullingen bij scrollen hebben alle 4 gemeten horeca- en verblijfsites, 3 van de 4 zorgsites, 2 van de 3 B2B-sites, 0 van de 4 bouw- en techniekssites en 1 van de 4 retailsites. Bibliotheken (GSAP, Lenis en dergelijke) zijn vrij toegestaan; de snelheidsregels (VIBE-18 tot en met VIBE-22) en VIBE-44 blijven gelden.

| Stap | Vraag | Ja | Nee |
|---|---|---|---|
| 1 | Elke site | **Niveau 1, basis (verplicht):** hover, focus en klikfeedback 100 tot 300 ms (VIBE-47, VIBE-49, VIBE-50), reduced-motion (VIBE-44) | |
| 2 | Draagt eigen fotografie of product het verhaal (horeca, verblijf, retail met beeld, zorg met persoonlijke beelden)? | **Niveau 2:** per sectie één onthulling (opacity plus translate van hoogstens 24 px, 300 tot 700 ms, één keer) en een zachte beeldzoom op kaarten (hoogstens 1,05, 400 tot 700 ms) | blijf op niveau 1 (bouw en techniek, juridisch, gereedschap) |
| 3 | Wil het merk beleving en is er eigen video of beeldmateriaal en tijd om in 3 browsers te testen? | **Niveau 3:** gestaffelde onthulling, doorlopende beweging met pauzeknop (VIBE-45), hoogstens 1 laag parallax | blijf op niveau 2 |
| 4 | Gaat het om een taakpad (kalender, boeken, bestellen, formulier)? | dat pad blijft op niveau 1, ongeacht de rest | |
| 5 | Mobiel (390 px) | één niveau lager dan desktop | |
| 6 | `prefers-reduced-motion: reduce` | niveau 1 zonder transform: alleen kleur en opacity van hoogstens 200 ms | |

Leg het gekozen niveau en de reden vast in het bewijsbestand (bij VIBE-44) en in de projectnotitie.
