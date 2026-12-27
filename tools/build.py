"""Baut alle Materialien der Reihe in Etappenpaketen.

  python3 tools/build.py              alles bauen
  python3 tools/build.py 2-3 0-4      nur diese Materialien (schnell zum Prüfen)
  python3 tools/build.py --klasse 27  Kopierliste für 27 Kinder

Ausgabe:
  ausgabe/paket-N/druck/K_kopie-fuer-alle.pdf   ein Druckauftrag: alles, was jedes Kind bekommt
  ausgabe/paket-N/druck/B_<id>_<name>.pdf       Bedarfsstapel (Stückzahl laut Kopierliste)
  ausgabe/paket-N/druck/L_<id>_<name>.pdf       Leihsatz (einmal drucken, laminieren/wiederverwenden)
  ausgabe/paket-N/digital/<id>_<name>.pdf       Arbeitsstation (iPad), nicht drucken
  ausgabe/einzeln/<id>_<name>.pdf               jedes Material einzeln
  ausgabe/Kopierliste.pdf / Kopierliste.md      was wie oft gedruckt wird
  stationen/index.html                          Startseite der Arbeitsstationen
  lehrkraft/index.html                          Materialseite für Lehrkräfte (Reihenfolge: inhalt/lehrkraft.py)
"""
from __future__ import annotations

import importlib
import json
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT))
import satz  # noqa: E402

MODULE = ["p0_start", "heft", "p1_idee", "p2_planen", "p3_spannung", "p4_anschaulich", "p5_ueberarbeiten", "p6_wahl", "stufenkarten", "nachweise"]
PAKETE = {
    0: "Start · Vom Märchen nach Haus Blaugrund",
    1: "Etappe 1 · Von den Karten zur Idee (K1)",
    2: "Etappe 1 · Die Handlung planen (K2)",
    3: "Etappe 2 · Spannung erzeugen (K3)",
    4: "Etappe 2 · Anschaulich erzählen und wörtliche Rede (K4)",
    5: "Etappe 3 · Schreiben und überarbeiten (K5)",
    6: "Wahlzeit",
}
ZIELE = ["2-14", "2-15", "4-6", "4-7", "5-1", "5-14"]  # offen ab Stunde 1, oben auf der Arbeitsstation
MIN_PT = {"K": 12.0, "B": 12.0, "L": 9.8, "D": 10.5}  # A4-Druck; Grundschrift K/B 14 pt, D/L 12,5 pt


def slug(s: str) -> str:
    s = s.replace("ä", "ae").replace("ö", "oe").replace("ü", "ue").replace("ß", "ss").replace("Ä", "Ae").replace("Ö", "Oe").replace("Ü", "Ue")
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^A-Za-z0-9]+", "-", s).strip("-")


def lade() -> list[dict]:
    alle = []
    for name in MODULE:
        try:
            mod = importlib.import_module(f"inhalt.{name}")
        except ModuleNotFoundError:
            continue
        alle.extend(mod.MATERIAL)
    ids = [m["id"] for m in alle]
    doppelt = {i for i in ids if ids.count(i) > 1}
    if doppelt:
        raise SystemExit(f"doppelte IDs: {doppelt}")
    return sorted(alle, key=lambda m: [int(x) for x in m["id"].split("-")])


def stueck(m: dict, klasse: int) -> int:
    s = m.get("stueck")
    if m["art"] == "K":
        return klasse
    if m["art"] == "D":
        return 0
    if s == "klasse":
        return klasse
    if s == "gruppen":
        return -(-klasse // 4)
    return int(s or (1 if m["art"] == "L" else 4))


def main():
    args = sys.argv[1:]
    klasse = 28
    if "--klasse" in args:
        i = args.index("--klasse")
        klasse = int(args[i + 1])
        del args[i:i + 2]
    alle = lade()
    auswahl = [m for m in alle if not args or m["id"] in args]
    aus = ROOT / "ausgabe"
    d = satz.Drucker()
    probleme = []
    try:
        for m in auswahl:
            name = f'{m["id"]}_{slug(m["titel"])}.pdf'
            ziel = aus / "einzeln" / name
            warn = d.pdf(satz.material_html(m), ziel)
            klein = satz.min_schrift(ziel)
            if klein < MIN_PT[m["art"]]:
                warn.append(f"Schrift {klein} pt < {MIN_PT[m['art']]} pt")
            m["_pdf"] = ziel
            status = "  ".join(warn) if warn else "ok"
            print(f'{m["id"]:>5} {m["art"]} {len(m["seiten"]):>2} S.  {m["titel"][:44]:<44} {klein:>5} pt  {status}')
            if warn:
                probleme.append((m["id"], warn))
        if not args:
            pakete_bauen(alle, aus, klasse, d)
            stationen(alle)
            import lehrkraft
            lehrkraft.baue(alle, slug)
    finally:
        d.close()
    if probleme:
        print("\nPROBLEME:")
        for i, w in probleme:
            print(" ", i, w)
        sys.exit(1)


def pakete_bauen(alle: list[dict], aus: Path, klasse: int, d):
    import shutil
    import pymupdf
    for p in PAKETE:
        pdir = aus / f"paket-{p}"
        if pdir.exists():
            shutil.rmtree(pdir)
        ms = [m for m in alle if m["paket"] == p]
        k = [m for m in ms if m["art"] == "K"]
        if k:
            doc = pymupdf.open()
            for m in k:
                doc.insert_pdf(pymupdf.open(m["_pdf"]))
            (pdir / "druck").mkdir(parents=True, exist_ok=True)
            doc.save(pdir / "druck" / "K_kopie-fuer-alle.pdf")
        for m in ms:
            ziele = []
            if m["art"] in "BL":
                ziele.append(pdir / "druck" / f'{m["art"]}_{m["_pdf"].name}')
            if m["art"] == "D" or m.get("digital"):
                ziele.append(pdir / "digital" / m["_pdf"].name)
            for z in ziele:
                z.parent.mkdir(parents=True, exist_ok=True)
                if m.get("format") == "A5" and z.parent.name == "druck":
                    satz.broschuere(m["_pdf"], z.with_name(z.stem + "_Broschuere-A4-quer.pdf"))
                else:
                    shutil.copy(m["_pdf"], z)
    kopierliste(alle, aus, klasse, d)


def kopierliste(alle: list[dict], aus: Path, klasse: int, d):
    zeilen = []
    md = [f"# Kopierliste · D5 UR4 Haus Blaugrund\n\nKlassengröße: {klasse} · erzeugt mit `python3 tools/build.py --klasse {klasse}`\n",
          "| Paket | Material | Art | Seiten | Stück | Seiten gesamt |", "|---|---|---|---|---|---|"]
    summe = {"K": 0, "B": 0, "L": 0}
    for m in alle:
        if m["art"] == "D":
            continue
        n = stueck(m, klasse)
        s = len(m["seiten"])
        if m.get("format") == "A5":
            s = -(-s // 2)  # zwei A5-Seiten pro A4-Blatt
        summe[m["art"]] += n * s
        hinweis = m.get("hinweis", "")
        md.append(f'| {m["paket"]} | {m["id"]} {m["titel"]} | {m["art"]} | {s} | {n} | {n * s} |')
        zeilen.append([str(m["paket"]), f'**{m["id"]}** {m["titel"]}' + (f"\n~~{hinweis}~~" if hinweis else ""),
                       m["art"], str(s), str(n), str(n * s)])
    digital = [f'{m["id"]} {m["titel"]}' for m in alle if m["art"] == "D" or m.get("digital")]
    md.append(f'\nSeiten gesamt: Kopie für alle {summe["K"]} · Bedarfsstapel {summe["B"]} · Leihsatz {summe["L"]}\n')
    md.append("Digital an den Arbeitsstationen: " + " · ".join(digital))
    (aus / "Kopierliste.md").write_text("\n".join(md), encoding="utf-8")
    pro_kind = sum(len(m["seiten"]) for m in alle if m["art"] == "K")
    kopf = {"t": "kopf", "titel": "Kopierliste", "name": False,
            "unter": f"Klassengröße {klasse} · K = Kopie für alle · B = Bedarfsstapel · L = Leihsatz (einmal) · digitale Materialien auf der letzten Seite"}
    seiten = []
    for i in range(0, len(zeilen), 15):
        seiten.append(([kopf] if not seiten else []) + [
            {"t": "tab", "stil": "klein", "breiten": ["9%", "55%", "8%", "9%", "9%", "10%"],
             "kopf": ["Paket", "Material", "Art", "Seiten", "Stück", "gesamt"], "zeilen": zeilen[i:i + 15]}])
    seiten[-1] += [
        {"t": "p", "text": f'**Summe:** Kopie für alle {summe["K"]} Seiten ({pro_kind} pro Kind) · Bedarfsstapel {summe["B"]} · Leihsatz {summe["L"]}'},
        {"t": "p", "text": "~~Kopie für alle: je Paket eine Sammeldatei druck/K_kopie-fuer-alle.pdf, ein Druckauftrag pro Paket. Bedarfsstapel ins Ablagefach, bei Bedarf nachdrucken.~~"}]
    seiten.append([{"t": "kopf", "titel": "Nur digital (Arbeitsstationen)", "name": False, "unter": "Diese Materialien werden nicht kopiert."},
                   {"t": "liste", "items": digital}])
    m = {"id": "0-0", "titel": "Kopierliste", "paket": "alle", "art": "D", "groesse": 11.5, "seiten": seiten}
    warn = d.pdf(satz.material_html(m), aus / "Kopierliste.pdf")
    if warn:
        print("Kopierliste:", warn)
    print(f"\nKopierliste: K {summe['K']} · B {summe['B']} · L {summe['L']} Seiten ({pro_kind} Seiten pro Kind)")


def stationen(alle: list[dict]):
    """Startseite für die Arbeitsstationen: alle digitalen Materialien nach Paket."""
    teile = []
    ziel = [m for m in alle if m["id"] in ZIELE]
    links = "".join(f'<a href="../ausgabe/paket-{m["paket"]}/digital/{m["_pdf"].name}"><b>{m["id"]}</b> {m["titel"]}</a>' for m in ziel)
    teile.append(f'<section><h2>Darauf arbeitest du hin <small>· von Anfang an zum Anschauen</small></h2><div class=grid>{links}</div></section>')
    for p, titel in PAKETE.items():
        ms = [m for m in alle if m["paket"] == p and (m["art"] == "D" or m.get("digital"))
              and (m["id"] not in ZIELE or m["id"] == "5-1")]
        if not ms:
            continue
        links = "".join(f'<a href="../ausgabe/paket-{p}/digital/{m["_pdf"].name}"><b>{m["id"]}</b> {m["titel"]}</a>' for m in ms)
        teile.append(f'<section><h2>{titel} <small>· Paket {p}</small></h2><div class=grid>{links}</div></section>')
    html = f"""<!doctype html><html lang=de><head><meta charset=utf-8>
<meta name=viewport content="width=device-width,initial-scale=1"><title>Haus Blaugrund · Arbeitsstation</title>
<style>{satz.font_css()}
body{{font-family:Andika,sans-serif;margin:0;background:#eef2f5;color:#1d2b36}}
header{{background:#2f4858;color:#fff;padding:18px 28px}}h1{{margin:0;font-size:28px}}header p{{margin:4px 0 0;opacity:.85}}
main{{padding:18px 28px 40px;max-width:1200px}}h2{{font-size:20px;margin:22px 0 10px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:10px}}
a{{display:block;background:#fff;border-radius:10px;padding:14px 16px;text-decoration:none;color:inherit;
box-shadow:0 1px 3px #0002;font-size:18px;min-height:56px}}a b{{color:#b5562d;margin-right:6px}}
</style></head><body><header><h1>Haus Blaugrund · Arbeitsstation</h1>
<p>Spannend erzählen · Deutsch 5 · Tippe auf ein Material. Du musst nichts ausdrucken.</p></header>
<main><section><h2>Digital</h2><div class=grid><a href="../karten/"><b>✦</b> Schreibkarten · Ort, Figur, Situation · Trio würfeln</a></div></section>{''.join(teile)}</main></body></html>"""
    (ROOT / "stationen").mkdir(exist_ok=True)
    (ROOT / "stationen" / "index.html").write_text(html, encoding="utf-8")


if __name__ == "__main__":
    main()
