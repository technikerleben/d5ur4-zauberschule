"""Baut lehrkraft/index.html aus inhalt/lehrkraft.py und der Materialliste.

  python3 tools/lehrkraft.py     nur die Seite (PDFs müssen gebaut sein)
Läuft am Ende von tools/build.py automatisch mit. Bricht ab, wenn ein Material auf der Seite fehlt.
"""
from __future__ import annotations

import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT))

ART = {"K": "Kopie für alle", "B": "Bedarfsstapel", "L": "Leihsatz", "D": "iPad-Station"}
ANFAENGE = {"anfaenge-planen": [f"2-{i}" for i in range(7, 13)], "anfaenge-schreiben": [f"5-{i}" for i in range(6, 12)]}
SONDER = {
    "karten": {"titel": "Schreibkarten digital", "info": "Trio per Fingertipp würfeln", "href": "../karten/", "bild": "assets/bilder/karten/ort-04-fluesterarchiv.jpg"},
    "video": {"titel": "So läuft die Reihe", "info": "Video, knapp 4 Minuten", "href": "../video/Spannend-erzaehlen-So-laeuft-die-Reihe.mp4", "bild": "assets/bilder/karten/ort-01-gezeitenpfad.jpg"},
}
e = html.escape


def baue(alle: list[dict], slug) -> None:
    from PIL import Image
    import pymupdf
    from inhalt.lehrkraft import ABSCHNITTE

    m = {x["id"]: x for x in alle}
    ziel = ROOT / "lehrkraft"
    vor = ziel / "vorschau"
    vor.mkdir(parents=True, exist_ok=True)
    benutzt: set[str] = set()

    def datei(i):
        return f'{i}_{slug(m[i]["titel"])}.pdf'

    def vorschau(i):
        """Erste Seite als kleines Bild."""
        p = vor / f"{i}.webp"
        if i in m:
            seite = pymupdf.open(ROOT / "ausgabe/einzeln" / datei(i))[0]
            px = seite.get_pixmap(dpi=round(420 / (seite.rect.width / 72)))
            im = Image.frombytes("RGB", (px.width, px.height), px.samples)
        else:
            im = Image.open(ROOT / SONDER[i]["bild"]).convert("RGB")
            im.thumbnail((420, 420))
        im.save(p, "WEBP", quality=72)
        return f'vorschau/{i}.webp', im.width, im.height

    bilder = {i: vorschau(i) for i in [*m, *SONDER]}

    def regel(i):
        """Stückzahl als data-Attribut: klasse, gruppen oder feste Zahl."""
        x = m[i]
        if x["art"] == "K" or x.get("stueck") == "klasse":
            return "klasse"
        return "gruppen" if x.get("stueck") == "gruppen" else str(x.get("stueck") or 4)

    def blatt(i):
        n = len(m[i]["seiten"])
        return -(-n // 2) if m[i].get("format") == "A5" else n

    def menge(i):
        n = blatt(i)
        return f'<span class="menge" data-regel="{regel(i)}">?</span> × {n} Seite{"n" if n > 1 else ""}'

    def name(i):
        return m[i]["titel"].removesuffix(" (planen)").removesuffix(" (schreiben)")

    def material(i, klein=False):
        benutzt.add(i)
        src, w, h = bilder[i]
        if i in SONDER:
            s = SONDER[i]
            href, titel, info, art = s["href"], s["titel"], e(s["info"]), "D"
            label = "iPad-Station" if i == "karten" else "Video"
        else:
            href, titel, art = f"../ausgabe/einzeln/{datei(i)}", name(i), m[i]["art"]
            label = ART[art]
            info = "" if art == "D" else menge(i)
        nr = f'<span class="nr">{i}</span>' if i in m else ""
        return (f'<a class="mat{" klein" if klein else ""}{" quer" if w >= h else ""}" href="{href}" target="_blank" rel="noopener">'
                f'<img src="{src}" width="{w}" height="{h}" loading="lazy" alt="">'
                f'<span class="mt"><span class="art {art}">{label}</span><b>{e(titel)}</b>{f'<span class="info">{info}</span>' if info else ""}{nr}</span></a>')

    def anfaenge(key):
        zeilen = []
        for n, i in enumerate(ANFAENGE[key], 1):
            benutzt.add(i)
            zeilen.append(f'<li><a href="../ausgabe/einzeln/{datei(i)}" target="_blank" rel="noopener">{e(name(i).split(" ", 2)[2])}</a></li>')
        teil = "Lesen und planen" if key.endswith("planen") else "Weiterschreiben"
        return (f'<details class="sechs"><summary><span class="art B">Bedarfsstapel</span><b>Sechs Anfänge: {teil}</b>'
                f'<span class="info">je {menge(ANFAENGE[key][0])}</span></summary><ol>{"".join(zeilen)}</ol></details>')

    def eintrag(i, klein=False):
        return anfaenge(i) if i in ANFAENGE else material(i, klein)

    def weiter(ids):
        if not ids:
            return ""
        links = ", ".join(f'<a href="../ausgabe/einzeln/{datei(i)}" target="_blank" rel="noopener">{e(name(i))}</a>' for i in ids)
        return f'<p class="weiter">Liegt schon bereit: {links}</p>'

    def schritt(s):
        art = s.get("art", "schritt")
        zeit = f'<span class="zeit">{e(s["zeit"])}</span>' if s.get("zeit") else ""
        text = f'<p>{e(s["text"])}</p>' if s.get("text") else ""
        kopf = f'<header><h3>{e(s["titel"])}</h3>{zeit}</header>{text}'
        if art == "gn":
            if not s.get("vorhanden"):
                kopf += '<p class="hinweis">Das Material ist noch in Arbeit. Es erscheint nicht auf dieser Seite, weil auch Kinder sie öffnen können.</p>'
            return f'<article class="schritt gn"><div class="marke" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M6 22V3m0 1h12l-3.5 4.5L18 13H6"/></svg></div><div class="haupt">{kopf}</div></article>'
        if art == "termine":
            felder = "".join(f'<div class="termin"><h3>{e(a)}</h3><span class="zeit">{e(b)}</span><p>{e(c)}</p></div>' for a, b, c in s["termine"])
            return (f'<article class="schritt termine"><div class="marke" aria-hidden="true"></div><div class="haupt"><div class="ablage zwei">{felder}</div>'
                    f'<p class="hinweis">Aufgabenblätter und Bewertungsbogen sind noch in Arbeit und erscheinen nicht auf dieser Seite, weil auch Kinder sie öffnen können.</p>{weiter(s.get("weiter"))}</div></article>')
        if art == "wahl":
            felder = "".join(f'<div class="angebot"><h3>{e(t)}</h3><div class="ablage">{"".join(material(i) for i in ids)}</div></div>' for t, ids in s["wahl"])
            return f'<article class="schritt wahl"><div class="marke" aria-hidden="true"></div><div class="haupt"><div class="angebote">{felder}</div></div></article>'
        vorlesen = anfaenge(s["vorlesen"]) if s.get("vorlesen") else ""
        ablage = (f'<div class="ablage n{len(s["zusammen"])}{" vor" if vorlesen else ""}">'
                  f'{"".join(eintrag(i) for i in s["zusammen"])}{vorlesen}</div>')
        zweige = "".join(f'<div class="zweig"><h4>{e(t)}</h4>{"".join(eintrag(i, True) for i in ids)}</div>' for t, ids in s.get("zweige", []))
        aside = f'<aside aria-label="Zusatzmaterial">{zweige}</aside>' if zweige else ""
        return (f'<article class="schritt{" mit-zweig" if zweige else ""}"><div class="marke" aria-hidden="true"></div>'
                f'<div class="haupt">{kopf}{ablage}{weiter(s.get("weiter"))}</div>{aside}</article>')

    gedruckt: set[str] = set()

    def druckliste(a):
        """Alles, was vor dem Abschnitt gedruckt sein muss. Kopien je Paket als ein Auftrag."""
        ids = []
        for s in a["schritte"]:
            roh = [*s.get("zusammen", []), *[i for _, x in s.get("zweige", []) + s.get("wahl", []) for i in x]]
            for i in roh:
                ids += ANFAENGE.get(i, [i])
        ids = [i for i in dict.fromkeys(ids) if i in m and m[i]["art"] != "D" and i not in gedruckt]
        gedruckt.update(ids)
        if not ids:
            return ""
        zeilen = []

        def zeile(key, href, titel, art, reg, seiten):
            zeilen.append(f'<li><label><input type="checkbox" data-key="{key}"><span class="sr">{e(titel)} erledigt</span></label>'
                          f'<a href="{href}" target="_blank" rel="noopener">{e(titel)}</a><span class="art {art}">{ART[art]}</span>'
                          f'<span class="summe"><span class="menge" data-regel="{reg}">?</span> × {seiten}</span></li>')
        for p in dict.fromkeys(m[i]["paket"] for i in ids if m[i]["art"] == "K"):
            ks = [i for i in ids if m[i]["art"] == "K" and m[i]["paket"] == p]
            zeile(f"k{p}", f"../ausgabe/paket-{p}/druck/K_kopie-fuer-alle.pdf", " und ".join(name(i) for i in ks), "K", "klasse", sum(blatt(i) for i in ks))
        for art in "LB":
            for i in ids:
                if m[i]["art"] == art:
                    f = datei(i)
                    href = (f'../ausgabe/paket-{m[i]["paket"]}/druck/L_{f[:-4]}_Broschuere-A4-quer.pdf' if m[i].get("format") == "A5"
                            else f"../ausgabe/einzeln/{f}")
                    t = m[i]["titel"] + (" (Broschüre, über die kurze Kante wenden)" if m[i].get("format") == "A5" else "")
                    zeile(i, href, t, art, regel(i), blatt(i))
        return (f'<details class="druck"><summary>Druckliste <span class="gesamt"></span></summary>'
                f'<p>Zahl der Exemplare × Seiten. Hake ab, was fertig ist. Die Haken bleiben nur in diesem Browser gespeichert.</p><ul>{"".join(zeilen)}</ul></details>')

    teile, nav = [], []
    for a in ABSCHNITTE:
        nav.append(f'<a href="#{a["id"]}">{e(a["titel"].split(":")[0])}</a>')
        teile.append(f'<section id="{a["id"]}"><div class="tafel"><h2>{e(a["titel"])}</h2><span class="zeit">{e(a["zeit"])}</span>'
                     f'<p>{e(a["text"])}</p>{druckliste(a)}</div>{"".join(schritt(s) for s in a["schritte"])}</section>')
    fehlt = set(m) - benutzt
    if fehlt:
        raise SystemExit(f"Lehrkräfte-Seite: Material nicht eingeordnet: {sorted(fehlt)}")
    vorlage = (ROOT / "tools/vorlagen/lehrkraft.html").read_text(encoding="utf-8")
    seite = vorlage.replace("<!--NAV-->", "".join(nav)).replace("<!--WEG-->", "\n".join(teile))
    (ziel / "index.html").write_text(seite, encoding="utf-8")
    for f in vor.glob("*.webp"):
        if f.stem not in bilder:
            f.unlink()
    print(f"Lehrkräfte-Seite: {len(benutzt)} Materialien eingeordnet")


if __name__ == "__main__":
    import build
    baue(build.lade(), build.slug)
