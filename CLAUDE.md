# Deutsch 5 · Reihe 4 · Spannend erzählen · Haus Blaugrund

Material, Arbeitsstation und Lehrkraft-Seite, statische Seite auf Vercel (https://d5ur4-zauberschule.vercel.app). Vor inhaltlicher Arbeit `README.md` lesen, für Entscheidungen `planung/Materialplan.md`. „Entscheidungen C“ sind verbindlich, die jüngste gilt. Kompetenzraster und Zielaufgabe stehen in `d5-jahresplanung/04-spannend-erzaehlen`.

## Regeln, die leicht verloren gehen

- ★/★★/★★★ ist die Schwierigkeit (Hilfen, Vorgaben), nicht der Standard. Jeder Standard ist auf jeder Stufe erreichbar
- □ Pflicht und ○ freiwillig stehen nur im Lernweg; Aufgaben auf Blättern tragen Nummern, Zusatzaufgaben „➜ Weiterdenken“
- Spannungsbogen: J-W-A-D-D-A-A, wie in der Märchenreihe
- Bannzauber und Geisterkunde sind gleichwertige Richtungen; Material muss für beide funktionieren
- Kennung K, B, L oder D entscheidet über den Druck. K sparsam vergeben
- Druck für Kinder: Graustufen, Schrift Andika, einfache Du-Form

## Quelle und Erzeugtes

`ausgabe/`, `stationen/index.html`, `lehrkraft/index.html` nicht von Hand ändern. Inhalte stehen in `inhalt/` (ein Modul je Paket, dazu `heft.py`, `nachweise.py`, `stufenkarten.py`, `lehrkraft.py`, `karten.json`), Vorlagen in `tools/vorlagen/`.

```bash
pip install playwright pymupdf pillow && python3 -m playwright install chromium
python3 tools/build.py            # alles, Kopierliste für 28 Kinder
python3 tools/build.py 2-7 0-4    # nur diese Materialien
```

Das Erklärvideo hat einen eigenen Ablauf: `video/README.md`. Ändert sich der Lernweg, prüfen, ob das Video noch stimmt.

## Prüfen

Der Bau prüft Überlauf und Mindestschrift: Ausgabe lesen. Danach geänderte Seiten als Bild ansehen und Stations- und Lehrkraft-Seite im Browser öffnen. Blatt, Stufenkarte, Lösung, Lernweg und Checkliste zueinander passend halten.

## Vorsicht

- **Öffentliches Repo:** keine Namen, Noten oder Förderangaben zu Kindern
- **Klassenarbeit und ihre Karten gehören nicht hierher.** GN1, GN2 und Probearbeit sind dagegen absichtlich öffentlich
- Keine Texte oder Grafiken aus dem gekauften Gruselmaterial übernehmen
- Keine Vercel-Einstellungen ändern
