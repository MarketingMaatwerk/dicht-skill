"""Test van de metingen voor thema H (VIBE-44 tot en met VIBE-58) in vibe_meet.py, op vaste pagina's van een lokale server (127.0.0.1).

Per harde regel een goede pagina (goed) en een kapotte pagina (FOUT); de foto-meting in chromium, webkit en firefox op 1440, 768 en 390 px.
Aanroep: /usr/bin/python3 test_vibe_afwerking.py   (Playwright uit de gebruikers-site; niet via een pijp met head draaien)
Exitcode 0 alles goed, 1 een fout.
"""
import http.server
import importlib.util
import tempfile
import threading
from pathlib import Path

spec = importlib.util.spec_from_file_location("vibe_meet", Path(__file__).with_name("vibe_meet.py"))
vm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(vm)
fouten = 0


def toets(naam, ok, detail=""):
    global fouten
    fouten += 0 if ok else 1
    print(f"{'goed' if ok else 'FOUT'}  {naam}" + ("" if ok else f": {detail}"))


def foto(b, h, kleur="#7a8b6c"):
    return f"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='{b}' height='{h}'%3E%3Crect width='{b}' height='{h}' fill='{kleur.replace('#', '%23')}'/%3E%3C/svg%3E"


TEKST = ("Het huis staat aan de rand van het dorp, met uitzicht over de weilanden en de bomenrij langs de beek. "
         "Je wordt wakker van de vogels en ontbijt met eieren van de buren en brood van de bakker om de hoek. ") * 3
BASIS_CSS = """
html { scroll-behavior: smooth } body { margin: 0; font: 17px/1.6 Georgia, serif; color: #222; background: #fbf8f2 }
header { display: flex; gap: 24px; padding: 16px 24px } header a { color: #222; text-decoration: none }
section { padding: 120px 24px; min-height: 500px } h1 { font-size: 52px; line-height: 1.05; margin: 0 } h2 { font-size: 32px; line-height: 1.15 }
p { max-width: 60ch } .knop { display: inline-block; background: #9a4a33; color: #fff; padding: 12px 20px; text-decoration: none }
.kaart { display: block; width: 320px; color: inherit; text-decoration: none } .kozijn { position: relative; overflow: hidden; aspect-ratio: 4/3 }
.kozijn img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover }
.product { width: 300px; height: 300px; background: #eee } .product img { width: 100%; height: 100%; object-fit: contain }
"""
GOED_CSS = BASIS_CSS + """
header a, p a { transition: color .2s ease } header a:hover, p a:hover { color: #9a4a33 }
.knop { transition: background-color .2s ease } .knop:hover { background-color: #7a3a28 } .knop:active, button:active { transform: scale(.97) }
.kozijn img { transition: transform .5s ease } .kaart:hover img { transform: scale(1.04) }
:focus-visible { outline: 2px solid #9a4a33; outline-offset: 3px }
.onthul { opacity: 0; transform: translateY(24px); transition: opacity .6s ease, transform .6s ease } .onthul.zicht { opacity: 1; transform: none }
.band { display: flex; gap: 40px; animation: band 12s linear infinite } @keyframes band { to { transform: translateX(-50%) } }
.band.stil { animation-play-state: paused }
@media (prefers-reduced-motion: reduce) { html { scroll-behavior: auto } .onthul { opacity: 1; transform: none; transition: none } .band { animation: none } }
"""
ONTHUL_JS = """<script>if (!matchMedia('(prefers-reduced-motion: reduce)').matches) { const io = new IntersectionObserver(es => es.forEach(e => {
  if (e.isIntersecting) { e.target.classList.add('zicht'); io.unobserve(e.target); } })); document.querySelectorAll('.onthul').forEach(x => io.observe(x)); }</script>"""


def pagina(css, lijf, script=ONTHUL_JS):
    return f"<!doctype html><html lang=nl><head><meta charset=utf-8><title>t</title><style>{css}</style></head><body>{lijf}{script}</body></html>"


KOP = '<header><a href="/">Huis</a><a href="/verblijf">Het verblijf</a><a href="/zakelijk">Zakelijk</a><a href="/contact">Contact</a></header>'


def lijf(band=True, pauze=True):
    b = ('<section><div class="band"><span>Rust</span><span>Ruimte</span><span>Natuur</span><span>Rust</span><span>Ruimte</span></div>'
         + ('<button type="button" onclick="document.querySelector(\'.band\').classList.toggle(\'stil\')">Pauzeer</button>' if pauze else '') + '</section>') if band else ''
    return (KOP + f'<main><section><h1>Slapen aan de rand van het dorp</h1><p>{TEKST}</p><a class="knop" href="/boeken">Bekijk beschikbaarheid</a></section>'
            + b
            + f'<section class="onthul"><h2>Het verblijf</h2><p>{TEKST} Lees <a href="/meer">meer over het huis</a>.</p></section>'
            + f'<section class="onthul"><h2>Kamers</h2><a class="kaart" href="/kamer"><div class="kozijn"><img alt="kamer" src="{foto(800, 600)}"></div>Kamer</a>'
            + f'<div class="product" data-vak="contain"><img alt="boek" src="{foto(400, 800)}"></div></section>'
            + f'<section class="onthul"><h2>Omgeving</h2><p>{TEKST}</p></section></main>'
            + '<footer><a href="/privacy">Privacy</a></footer>')


PAGINAS = {
    "/goed": pagina(GOED_CSS, lijf()),
    # VIBE-44: onthulling en vloeiend scrollen zonder uitzondering voor reduce
    "/kapot-reduce": pagina(GOED_CSS.split("@media (prefers-reduced-motion")[0], lijf(band=False),
                            ONTHUL_JS.replace("if (!matchMedia('(prefers-reduced-motion: reduce)').matches)", "if (true)")),
    # VIBE-45: een band die oneindig draait zonder pauzeknop
    "/kapot-pauze": pagina(GOED_CSS, lijf(pauze=False)),
    # VIBE-49: kleur, achtergrond en beeld springen
    "/kapot-hover": pagina(BASIS_CSS + "header a:hover, p a:hover { color: #9a4a33; text-decoration: underline } .knop:hover { background: #7a3a28 }"
                           " .kaart:hover img { transform: scale(1.04) } .knop { transition: all .3s } .knop:hover { transition: none }", lijf(band=False), ""),
    # VIBE-51: alinea's zonder maximale breedte
    "/kapot-regel": pagina(GOED_CSS + " p { max-width: none }", lijf(band=False)),
    # VIBE-56: een foto die lager is dan zijn vak, en contain zonder data-vak
    "/kapot-foto": pagina(GOED_CSS, KOP + f'<main><section><div style="height:500px;background:#333"><img alt="laag" style="width:100%;height:auto;display:block" src="{foto(800, 300)}"></div>'
                          f'<div style="width:300px;height:300px;background:#eee"><img alt="smal" style="width:100%;height:100%;object-fit:contain" src="{foto(400, 800)}"></div></section></main>'),
    # VIBE-57: geen zichtbare focus
    "/kapot-focus": pagina(GOED_CSS + " *:focus, *:focus-visible { outline: none }", lijf(band=False)),
    # VIBE-57: focus achter een vaste balk onderaan
    "/kapot-bedekt": pagina(GOED_CSS + " .balk { position: fixed; left: 0; right: 0; top: 0; height: 120px; background: #222; z-index: 9 } header { margin-top: 0 }",
                            '<div class="balk"></div>' + lijf(band=False)),
    # VIBE-61, 64, 65: label boven de kop, sterretje, pijl in de knop, mono, gedachtestreep, wending en korte zinnen
    "/kapot-sjabloon": pagina(GOED_CSS + " .label { font: 12px monospace; text-transform: uppercase }",
                              KOP + '<main><section><p class="label">Ons aanbod</p><h1>Slapen aan de rand van het dorp</h1><p>\u2728 Nieuw</p><a class="knop" href="/boeken">Boek nu \u2192</a>'
                              + '<p>Naadloos geregeld \u2014 voor iedereen.</p><p>Snel. Slim. Simpel.</p><p>Dit is geen hotel, het is een beleving.</p></section></main>'),
    # VIBE-68: de hoofdactie staat onder de vouw
    "/kapot-vouw": pagina(GOED_CSS, KOP + '<main><section><h1>Slapen aan de rand van het dorp</h1><div style="height:1200px"></div><a class="knop" href="/boeken">Boek een nacht</a></section></main>'),
    # VIBE-68: de kop ligt achter een balk
    "/kapot-kopbedekt": pagina(GOED_CSS + " .balk { position: fixed; inset: 0 0 auto 0; height: 420px; background: #222; z-index: 9 }", '<div class="balk"></div>' + lijf(band=False)),
}


class Server(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        inhoud = PAGINAS.get(self.path.split("?")[0])
        self.send_response(200 if inhoud else 404)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write((inhoud or "<!doctype html><title>404</title>").encode())

    def log_message(self, *a):
        pass


def status(uit, vid):
    return uit.get(vid, ("ontbreekt", ""))


def main():
    from playwright.sync_api import sync_playwright
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Server)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{srv.server_address[1]}"
    with sync_playwright() as p, tempfile.TemporaryDirectory() as tmp:
        map_ = Path(tmp)
        browser = p.chromium.launch()
        try:
            # VIBE-44, 45, 46, 47, 48: beweging
            g = vm.beweging(browser, url + "/goed")
            for vid in ("VIBE-44", "VIBE-45"):
                toets(f"{vid} goede pagina", status(g, vid)[0] == "goed", status(g, vid))
            toets("VIBE-46 goede pagina zonder layout-eigenschap", status(g, "VIBE-46")[0] in ("goed", "na te lopen") and "layout" not in status(g, "VIBE-46")[1], status(g, "VIBE-46"))
            toets("VIBE-47 goede pagina", status(g, "VIBE-47")[0] == "goed", status(g, "VIBE-47"))
            toets("VIBE-48 goede pagina", status(g, "VIBE-48")[0] == "goed", status(g, "VIBE-48"))
            k = vm.beweging(browser, url + "/kapot-reduce")
            toets("VIBE-44 kapot: onthulling en smooth scroll met reduce", status(k, "VIBE-44")[0] == "FOUT" and "onthul" in status(k, "VIBE-44")[1] and "scroll-behavior" in status(k, "VIBE-44")[1], status(k, "VIBE-44"))
            k = vm.beweging(browser, url + "/kapot-pauze")
            toets("VIBE-45 kapot: band zonder pauzeknop", status(k, "VIBE-45")[0] == "FOUT", status(k, "VIBE-45"))
            # VIBE-49, 50, 58: hover
            g = vm.hover_afwerking(browser, url + "/goed")
            toets("VIBE-49 goede pagina", status(g, "VIBE-49")[0] == "goed", status(g, "VIBE-49"))
            toets("VIBE-50 goede pagina (knop verkleint)", status(g, "VIBE-50")[0] == "goed", status(g, "VIBE-50"))
            toets("VIBE-58 goede pagina", status(g, "VIBE-58")[0] == "goed", status(g, "VIBE-58"))
            k = vm.hover_afwerking(browser, url + "/kapot-hover")
            toets("VIBE-49 kapot: effecten springen", status(k, "VIBE-49")[0] == "FOUT", status(k, "VIBE-49"))
            toets("VIBE-58 kapot: transition all", status(k, "VIBE-58")[0] == "na te lopen", status(k, "VIBE-58"))
            toets("VIBE-50 kapot: geen :active", status(k, "VIBE-50")[0] == "na te lopen", status(k, "VIBE-50"))
            # VIBE-51 tot en met 55: typografie en ritme
            g = vm.typografie(browser, [url + "/goed"])
            toets("VIBE-51 goede pagina", status(g, "VIBE-51")[0] == "goed", status(g, "VIBE-51"))
            toets("VIBE-52 goede pagina", status(g, "VIBE-52")[0] == "goed", status(g, "VIBE-52"))
            toets("VIBE-53 goede pagina", status(g, "VIBE-53")[0] == "goed", status(g, "VIBE-53"))
            toets("VIBE-54 goede pagina", status(g, "VIBE-54")[0] == "goed", status(g, "VIBE-54"))
            toets("VIBE-55 meet de ruimte tussen secties", status(g, "VIBE-55")[0] in ("goed", "na te lopen") and "px" in status(g, "VIBE-55")[1], status(g, "VIBE-55"))
            k = vm.typografie(browser, [url + "/kapot-regel"])
            toets("VIBE-51 kapot: regels te lang", status(k, "VIBE-51")[0] == "FOUT" and "1440" in status(k, "VIBE-51")[1], status(k, "VIBE-51"))
            # VIBE-57: focus
            g = vm.focus_afwerking(browser, url + "/goed", map_)
            toets("VIBE-57 goede pagina", status(g, "VIBE-57")[0] == "goed", status(g, "VIBE-57"))
            for pad, woord in (("/kapot-focus", "niet zichtbaar"), ("/kapot-bedekt", "bedekt")):
                k = vm.focus_afwerking(browser, url + pad, map_)
                toets(f"VIBE-57 kapot: {woord}", status(k, "VIBE-57")[0] == "FOUT" and woord in status(k, "VIBE-57")[1], status(k, "VIBE-57"))
            # VIBE-61, 64, 65, 68: sjabloonsporen en het eerste scherm
            g = vm.sjabloon(browser, [url + "/goed"])
            for vid in ("VIBE-61", "VIBE-64", "VIBE-65", "VIBE-68"):
                toets(f"{vid} goede pagina", status(g, vid)[0] == "goed", status(g, vid))
            k = vm.sjabloon(browser, [url + "/kapot-sjabloon"])
            d = status(k, "VIBE-61")
            toets("VIBE-61 kapot: pijl, sterretje en label", d[0] == "na te lopen" and all(w in d[1] for w in ("pijl in knop", "sterretje", "label boven kop")), d)
            toets("VIBE-64 kapot: monoletter", status(k, "VIBE-64")[0] == "na te lopen" and "mono '" in status(k, "VIBE-64")[1], status(k, "VIBE-64"))
            d = status(k, "VIBE-65")
            toets("VIBE-65 kapot: streep, wendingen en korte zinnen", d[0] == "FOUT" and all(w in d[1] for w in ("gedachtestreep", "Naadloos", "Dit is geen", "korte zinnen")), d)
            k = vm.sjabloon(browser, [url + "/kapot-vouw"])
            toets("VIBE-68 kapot: hoofdactie onder de vouw", status(k, "VIBE-68")[0] == "FOUT" and "1440 px: knop" in status(k, "VIBE-68")[1], status(k, "VIBE-68"))
            k = vm.sjabloon(browser, [url + "/kapot-kopbedekt"])
            toets("VIBE-68 kapot: kop bedekt", status(k, "VIBE-68")[0] == "FOUT" and "bedekt" in status(k, "VIBE-68")[1], status(k, "VIBE-68"))
        finally:
            browser.close()
        # VIBE-56: foto's in drie browsers op drie breedtes
        g = vm.foto_vult(p, [url + "/goed"], map_)
        toets("VIBE-56 goede pagina (contain met data-vak overgeslagen)", status(g, "VIBE-56")[0] == "goed" and "9 combinaties" in status(g, "VIBE-56")[1], status(g, "VIBE-56"))
        k = vm.foto_vult(p, [url + "/kapot-foto"], map_)
        d = status(k, "VIBE-56")[1]
        toets("VIBE-56 kapot: gat in elke browser en breedte", status(k, "VIBE-56")[0] == "FOUT"
              and all(f"{e} {b}" in d for e in ("chromium", "webkit", "firefox") for b in (1440, 768, 390)), d)
        toets("VIBE-56 kapot: schermfoto van het vak", any(map_.glob("foto-*.png")), str(list(map_.iterdir())[:3]))
    srv.shutdown()
    print("alles goed" if not fouten else f"{fouten} fout(en)")
    return 1 if fouten else 0


if __name__ == "__main__":
    raise SystemExit(main())
