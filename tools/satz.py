"""Satz-Engine der Reihe D5 UR4 · Haus Blaugrund.

Ein Material besteht aus Seiten, jede Seite aus Blöcken (siehe BLOCKTYPEN unten).
Aus den Blöcken wird HTML (A4, Andika eingebettet, Graustufen) und daraus mit
Chromium (Playwright) ein PDF. Jede Seite wird auf Überlauf geprüft, jedes PDF
auf Mindestschriftgröße.

Inline-Auszeichnung in Texten:
  **fett**   __unterstrichen__ (Redewendungen, Vergleiche)   ~~klein~~ (Randnotiz)
  {heft:4}   → Verweis-Plakette „Heft S. 4“
"""
from __future__ import annotations

import base64
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "assets" / "fonts"
BILDER = ROOT / "assets" / "bilder"

ART = {
    "K": "Kopie für alle",
    "B": "Bedarfsstapel",
    "L": "Leihsatz (einmal drucken, wiederverwenden)",
    "D": "nur digital (Arbeitsstation)",
}


# ------------------------------------------------------------------ Hilfen
def b64(p: Path) -> str:
    return base64.b64encode(p.read_bytes()).decode()


def font_css() -> str:
    out = []
    for w, s in [(400, "normal"), (700, "normal"), (400, "italic"), (700, "italic")]:
        f = FONTS / f"andika-latin-{w}-{s}.woff2"
        out.append("@font-face{font-family:'Andika';font-weight:%d;font-style:%s;"
                   "src:url(data:font/woff2;base64,%s) format('woff2');}" % (w, s, b64(f)))
    for w in (400, 700):
        f = FONTS / f"andika-latin-ext-{w}-normal.woff2"
        out.append("@font-face{font-family:'Andika';font-weight:%d;"
                   "unicode-range:U+0100-024F,U+1E00-1EFF;"
                   "src:url(data:font/woff2;base64,%s) format('woff2');}" % (w, b64(f)))
    return "\n".join(out)


_BILDCACHE: dict[str, str] = {}


def bild(src: str, grau: bool = True) -> str:
    """Bild aus assets/bilder als data-URI. Für den Druck in Graustufen."""
    key = f"{src}|{grau}"
    if key not in _BILDCACHE:
        from io import BytesIO
        from PIL import Image
        im = Image.open(BILDER / src).convert("RGB")
        if grau:
            im = im.convert("L")
        im.thumbnail((900, 900))
        buf = BytesIO()
        im.save(buf, "JPEG", quality=82)
        _BILDCACHE[key] = "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()
    return _BILDCACHE[key]


def inl(s: str) -> str:
    s = html.escape(s, quote=False)
    s = re.sub(r"_{3,}", lambda m: "\x00%d\x00" % len(m.group()), s)  # Schreiblücken schützen
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"__(.+?)__", r"<u>\1</u>", s)
    s = re.sub(r"~~(.+?)~~", r"<small>\1</small>", s)
    s = re.sub(r"\{heft:([\d–\-, ]+)\}", r"<span class=heft>Heft S. \1</span>", s)
    s = re.sub("\x00(\\d+)\x00", lambda m: '<span class=blank style="width:%.1fmm"></span>' % (int(m.group(1)) * 1.7), s)
    return s.replace("\n", "<br>")


# ------------------------------------------------------------------ Blöcke
def blk(b: dict) -> str:
    t = b["t"]
    if t == "kopf":  # Titelzeile eines Blatts
        name = '<div class=name>Name: <span></span></div>' if b.get("name", True) else ""
        nr = f'<span class=nr>{inl(b["nr"])}</span>' if b.get("nr") else ""
        st = f'<span class=sterne>{inl(b["sterne"])}</span>' if b.get("sterne") else ""
        unter = f'<div class=unter>{inl(b["unter"])}</div>' if b.get("unter") else ""
        return f'<div class=kopf><div><h1>{nr}{inl(b["titel"])}{st}</h1>{unter}</div>{name}</div>'
    if t == "h":
        return f'<h2>{inl(b["text"])}</h2>'
    if t == "h3":
        return f'<h3>{inl(b["text"])}</h3>'
    if t == "p":
        cls = f' class="{b["cls"]}"' if b.get("cls") else ""
        return f'<p{cls}>{inl(b["text"])}</p>'
    if t == "auf":  # Aufgabe: mit nr nur die Nummer, sonst ○; pflicht: Kästchen + Stufenwahl; weiter: Weiterdenken-Aufgabe
        heft = f' <span class=heft>Heft S. {b["heft"]}</span>' if b.get("heft") else ""
        nr = f'<b class=anr>{b["nr"]}</b>' if b.get("nr") else ""
        # Nummerierte Aufgaben tragen kein Zeichen: ○ heißt im Lernweg „freiwillig“, □ „Pflicht“.
        zeichen = "□" if b.get("pflicht") else "" if b.get("nr") else "○"
        kreis = f"<span class=kreis>{zeichen}</span>" if zeichen else ""
        weiter = '<span class=weiter>➜ Weiterdenken</span> ' if b.get("weiter") else ""
        stufen = '<span class=stufen>★ · ★★ · ★★★</span>' if b.get("pflicht") and b.get("stufen", True) else ""
        cls = "auf pflicht" if b.get("pflicht") else "auf"
        return f'<div class="{cls}">{kreis}{nr}<div class=atext>{weiter}{inl(b["text"])}{heft}</div>{stufen}</div>'
    if t == "stufe":  # Stufenwahl oben auf einem Arbeitsblatt
        hinweis = inl(b.get("text", "Hilfen für ★ und Aufträge für ★★★ findest du an der Station."))
        return f'<div class=stufenwahl><b>Ich arbeite auf:</b> ○ ★ &nbsp; ○ ★★ &nbsp; ○ ★★★<span>{hinweis}</span></div>'
    if t == "liste":
        return "<ul>" + "".join(f"<li>{inl(x)}</li>" for x in b["items"]) + "</ul>"
    if t == "check":
        return '<div class=check>' + "".join(
            f'<div><span class=kreis>○</span><span>{inl(x)}</span></div>' for x in b["items"]) + "</div>"
    if t == "linien":
        h = b.get("abstand", 9.5)
        return f'<div class=linien style="--h:{h}mm">' + "<div></div>" * b["n"] + "</div>"
    if t == "luecke":
        return f'<div style="height:{b.get("h", 4)}mm"></div>'
    if t == "kasten":
        cls = "kasten " + b.get("stil", "")
        titel = f'<div class=ktitel>{inl(b["titel"])}</div>' if b.get("titel") else ""
        inhalt = "".join(blk(x) for x in b.get("inhalt", []))
        if b.get("text"):
            inhalt = f"<p>{inl(b['text'])}</p>" + inhalt
        return f'<div class="{cls}">{titel}{inhalt}</div>'
    if t == "tab":
        breite = b.get("breiten")
        cols = "".join(f'<col style="width:{w}">' for w in breite) if breite else ""
        kopf = "".join(f"<th>{inl(k)}</th>" for k in b.get("kopf", []))
        hz = b.get("zeilenhoehe")
        st = f' style="height:{hz}mm"' if hz else ""
        zeilen = "".join("<tr%s>" % st + "".join(f"<td>{inl(z)}</td>" for z in r) + "</tr>" for r in b.get("zeilen", []))
        leer = "".join("<tr style='height:%smm'>" % b.get("leerhoehe", 12) + "<td></td>" * len(b.get("kopf", [1])) + "</tr>"
                       for _ in range(b.get("leer", 0)))
        cls = "tab " + b.get("stil", "")
        return f'<table class="{cls}"><colgroup>{cols}</colgroup>' + (f"<thead><tr>{kopf}</tr></thead>" if kopf else "") + f"<tbody>{zeilen}{leer}</tbody></table>"
    if t == "rand":  # Mustertext mit Randspalte
        out = ['<div class=rand>']
        for r in b["zeilen"]:
            out.append(f'<div class=rz><div class=rl>{inl(r[0])}</div><div class=rt>{inl(r[1])}</div></div>')
        return "".join(out) + "</div>"
    if t == "raster":  # Felder im Gitter
        sp = b.get("spalten", 2)
        felder = []
        for f in b["felder"]:
            h = f.get("h", b.get("h"))
            st = f' style="min-height:{h}mm"' if h else ""
            ti = f'<div class=ftitel>{inl(f["titel"])}</div>' if f.get("titel") else ""
            tx = f'<div class=ftext>{inl(f["text"])}</div>' if f.get("text") else ""
            inner = "".join(blk(x) for x in f.get("inhalt", []))
            felder.append(f'<div class="feld {f.get("stil", "")}"{st}>{ti}{tx}{inner}</div>')
        return f'<div class="raster {b.get("stil", "")}" style="grid-template-columns:repeat({sp},1fr)">' + "".join(felder) + "</div>"
    if t == "plan":  # Schreibrahmen: links Abhakpunkte, rechts Linien
        out = []
        for teil in b["teile"]:
            checks = "".join(f'<div><span class=kreis>○</span><span>{inl(c)}</span></div>' for c in teil["checks"])
            lin = "<div></div>" * teil.get("linien", 6)
            out.append(f'<div class=planteil><div class=planlinks><div class=pbuch>{inl(teil["buchstabe"])}</div>'
                       f'<div class=pname>{inl(teil["name"])}</div><div class=pfrage>{inl(teil["frage"])}</div>'
                       f'<div class=pchecks>{checks}</div></div><div class="linien planrechts" style="--h:9.5mm">{lin}</div></div>')
        return "".join(out)
    if t == "bild":
        w = b.get("w", "100%")
        h = f'max-height:{b["h"]}mm;' if b.get("h") else ""
        cap = f'<div class=bu>{inl(b["bu"])}</div>' if b.get("bu") else ""
        al = b.get("align", "center")
        return (f'<div class=bild style="text-align:{al}"><img src="{bild(b["src"], b.get("grau", True))}" '
                f'style="width:{w};{h}object-fit:contain">{cap}</div>')
    if t == "spalten":  # zwei frei befüllbare Spalten
        cols = "".join(f'<div>{"".join(blk(x) for x in c)}</div>' for c in b["spalten"])
        tpl = b.get("verhaeltnis", " ".join(["1fr"] * len(b["spalten"])))
        return f'<div class=spalten style="grid-template-columns:{tpl}">{cols}</div>'
    if t == "html":
        return b["html"]
    raise ValueError(f"unbekannter Block: {t}")


# ------------------------------------------------------------------ Seiten
CSS = r"""
*{box-sizing:border-box;margin:0;padding:0}
@page{size:A4;margin:0}
html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font-family:'Andika',sans-serif;color:#111;background:#fff;font-size:var(--gs);line-height:1.38}
.seite{width:210mm;height:297mm;padding:12mm 15mm 0 15mm;position:relative;overflow:hidden;break-after:page}
.inhalt{height:268mm;overflow:hidden}
.fuss{position:absolute;left:15mm;right:15mm;bottom:7mm;font-size:9.5pt;color:#555;display:flex;justify-content:space-between;border-top:.6pt solid #999;padding-top:1.2mm}
.kopf{display:flex;justify-content:space-between;align-items:flex-start;gap:6mm;border-bottom:1.6pt solid #111;padding-bottom:2mm;margin-bottom:3.5mm}
.kopf h1{font-size:calc(var(--gs) * 1.45);line-height:1.15}
.kopf .nr{display:inline-block;border:1.4pt solid #111;border-radius:2mm;padding:0 2mm;margin-right:2.5mm;font-size:.8em;vertical-align:.12em}
.kopf .sterne{margin-left:2mm;font-size:.8em}
.kopf .unter{font-size:calc(var(--gs) * .95);margin-top:1mm}
.kopf .name{white-space:nowrap;padding-top:2mm}.kopf .name span{display:inline-block;width:48mm;border-bottom:1pt solid #111}
h2{font-size:calc(var(--gs) * 1.15);margin:3mm 0 1.5mm}
h3{font-size:var(--gs);margin:2.5mm 0 1mm}
p{margin:0 0 2mm}
small{font-size:.9em}
ul{margin:0 0 2mm 6mm}li{margin-bottom:.8mm}
.heft{display:inline-block;border:1pt solid #111;border-radius:3mm;padding:0 1.6mm;font-size:.86em;white-space:nowrap;line-height:1.25;vertical-align:.05em}
.auf{display:flex;gap:2mm;margin:2.2mm 0 1.4mm}.auf .anr{min-width:5mm}
.kreis{font-size:1.1em;line-height:1;margin-top:.1em}
.check>div{display:flex;gap:2.2mm;margin-bottom:1.4mm}
.linien>div{height:var(--h);border-bottom:.7pt solid #444}
.kasten{border:1.2pt solid #111;border-radius:2.5mm;padding:2.5mm 3.5mm;margin:2.5mm 0}
.kasten.grau{border-color:#777}.kasten.dick{border-width:2pt}.kasten.strich{border-style:dashed}.kasten.gn{border-width:2pt;padding:.8mm 2.5mm;margin:1.8mm 0}.kasten.gn .auf{margin:.6mm 0}
.ktitel{font-weight:700;margin-bottom:1mm}
.kasten p:last-child{margin-bottom:0}
table.tab{width:100%;border-collapse:collapse;margin:2mm 0;table-layout:fixed}
.tab th,.tab td{hyphens:auto;border:1pt solid #111;padding:1.4mm 2mm;vertical-align:top;text-align:left}
.tab th{font-weight:700;border-bottom:1.8pt solid #111}
.tab.klein{font-size:.9em}.tab.klein td,.tab.klein th{padding:1mm 1.6mm}
.rand{margin-top:1mm}
.rz{display:grid;grid-template-columns:46mm 1fr;gap:4mm;margin-bottom:2.2mm}
.rl{font-size:.86em;line-height:1.3;border-right:1.4pt solid #111;padding-right:3mm}
.rt{line-height:1.6}
.raster{display:grid;gap:2.5mm;margin:2mm 0}
.feld{border:1.2pt solid #111;border-radius:2mm;padding:2mm 2.8mm}
.feld.grau{border-color:#888}.feld.ohne{border:none;padding:0}
.ftitel{font-weight:700;margin-bottom:.8mm}.ftext{font-size:.92em}
.planteil{display:grid;grid-template-columns:58mm 1fr;gap:4mm;border-top:1.4pt solid #111;padding-top:1.6mm;margin-bottom:2mm}
.pbuch{font-size:1.6em;font-weight:700;line-height:1;float:left;border:1.4pt solid #111;border-radius:50%;width:10mm;height:10mm;text-align:center;line-height:9.6mm;margin:0 2mm 1mm 0}
.pname{font-weight:700}.pfrage{font-size:.88em;margin-bottom:1mm;clear:both}
.pchecks{font-size:.86em}.pchecks div{display:flex;gap:1.5mm;margin-bottom:.8mm}
.pchecks .heft,.rl .heft,.pfrage .heft,small .heft,.tab.klein .heft{font-size:1em}
.blank{display:inline-block;border-bottom:1pt solid #111;height:1em;vertical-align:-.15em}
.auf .atext{flex:1}.stufen{white-space:nowrap;font-size:.9em;padding-left:2mm;color:#333}
.pflicht .kreis{font-size:1.25em;line-height:.9}
.weiter{display:inline-block;border:1pt dashed #111;border-radius:3mm;padding:0 1.6mm;font-size:.88em;white-space:nowrap;line-height:1.25}
.stufenwahl{border:1.2pt solid #111;border-radius:2mm;padding:1.4mm 3mm;margin:0 0 2.5mm;display:flex;gap:4mm;align-items:baseline;flex-wrap:wrap}
.stufenwahl span{font-size:.9em;color:#333}
.bild img{display:inline-block;border-radius:1.5mm}
.bu{font-size:.86em;color:#444;margin-top:.8mm}
.spalten{display:grid;gap:5mm}
.mitte{text-align:center}
.zitat{font-style:italic}
"""


A5_CSS = """@page{size:A5;margin:0}
.seite{width:148mm;height:210mm;padding:9mm 10mm 0 10mm}.inhalt{height:187mm}
.fuss{left:10mm;right:10mm;bottom:5mm;font-size:8.5pt}"""


def broschuere(quelle: Path, ziel: Path):
    """A5-Seiten als Broschüre auf A4 quer ausschießen (12|1, 2|11, 10|3 …).
    Beidseitig über die kurze Kante drucken, Stapel in der Mitte falten und heften."""
    import pymupdf
    src = pymupdf.open(quelle)
    n = len(src)
    n4 = -(-n // 4) * 4
    seiten = list(range(n)) + [None] * (n4 - n)
    out = pymupdf.open()
    w, h = pymupdf.paper_size("a4-l")
    for i in range(n4 // 2):
        links, rechts = (seiten[n4 - 1 - i], seiten[i]) if i % 2 == 0 else (seiten[i], seiten[n4 - 1 - i])
        pg = out.new_page(width=w, height=h)
        for nr, rect in [(links, pymupdf.Rect(0, 0, w / 2, h)), (rechts, pymupdf.Rect(w / 2, 0, w, h))]:
            if nr is not None:
                pg.show_pdf_page(rect, src, nr)
    ziel.parent.mkdir(parents=True, exist_ok=True)
    out.save(ziel)


def seite_html(blocks: list[dict], fuss_l: str, fuss_r: str) -> str:
    return (f'<section class=seite><div class=inhalt>{"".join(blk(b) for b in blocks)}</div>'
            f'<div class=fuss><span>{inl(fuss_l)}</span><span>{inl(fuss_r)}</span></div></section>')


def material_html(m: dict) -> str:
    gs = m.get("groesse", 14 if m["art"] in "KB" else 12.5)
    seiten = m["seiten"]
    n = len(seiten)
    teile = []
    for i, s in enumerate(seiten, 1):
        fl = f'Deutsch 5 · Haus Blaugrund · Paket {m["paket"]}'
        fr = f'{m["id"]} · {ART[m["art"]].split(" (")[0]}' + (f" · Seite {i}/{n}" if n > 1 else "")
        teile.append(seite_html(s, fl, fr))
    return (f"<!doctype html><html lang=de><head><meta charset=utf-8><style>{font_css()}{CSS}"
            f"body{{--gs:{gs}pt}}{A5_CSS if m.get('format') == 'A5' else ''}{m.get('css', '')}</style></head><body>{''.join(teile)}</body></html>")


# ------------------------------------------------------------------ PDF + Prüfung
class Drucker:
    def __init__(self):
        from playwright.sync_api import sync_playwright
        self._pw = sync_playwright().start()
        self.browser = self._pw.chromium.launch()
        self.page = self.browser.new_page()

    def pdf(self, html_text: str, ziel: Path) -> list[str]:
        """Rendert HTML nach PDF und liefert Warnungen (Überlauf)."""
        self.page.set_content(html_text, wait_until="load")
        self.page.evaluate("document.fonts.ready")
        warn = self.page.evaluate("""() => [...document.querySelectorAll('.inhalt')]
            .map((e,i)=> e.scrollHeight > e.clientHeight+1 ? `Seite ${i+1} läuft über (${e.scrollHeight-e.clientHeight}px)` : null)
            .filter(Boolean)""")
        ziel.parent.mkdir(parents=True, exist_ok=True)
        self.page.pdf(path=str(ziel), format="A4", print_background=True, prefer_css_page_size=True)
        return warn

    def close(self):
        self.browser.close()
        self._pw.stop()


def min_schrift(pdf: Path) -> float:
    """Kleinste Schriftgröße im Inhaltsbereich (Fußzeile ausgenommen)."""
    import pymupdf
    doc = pymupdf.open(pdf)
    klein = 99.0
    for page in doc:
        grenze = page.rect.height - 14 * 72 / 25.4
        for b in page.get_text("dict")["blocks"]:
            for line in b.get("lines", []):
                for sp in line["spans"]:
                    if sp["text"].strip() and sp["bbox"][1] < grenze:
                        klein = min(klein, sp["size"])
    return round(klein, 1)
