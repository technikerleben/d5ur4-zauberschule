# D5 UR4 · Spannend erzählen · Haus Blaugrund

Deutsch Jahrgang 5, Reihe 4: **Erzählen (Zauberei und Grusel)** im Übungsrahmen
**Haus Blaugrund – Hohe Schule für Bannzauber und Geisterkunde**.

Die Kinder wählen ihre Richtung selbst und dürfen jederzeit wechseln:
**Bannzauber** (Zauberzeichen, Rätsel) oder **Geisterkunde** (Geister, Nebel, Gänsehaut).
Beide Richtungen nutzen denselben Lernweg, dasselbe Heft und dieselben Pläne.
Die Lernerfolgskontrolle bleibt wie geplant (Material A/B/C, andere Schule, siehe `d5-jahresplanung/04-spannend-erzaehlen`).

## Zwei Achsen: Schwierigkeit und Standard

- **★ ★★ ★★★ = Schwierigkeit:** wie viel Hilfe und Vorgabe ein Kind nutzt. Das Kind wählt pro Pflichtaufgabe.
  ★ Karten so, wie sie sind, mit vielen Hilfen · ★★ Karten ausbauen · ★★★ eigenes Material, wenig Vorgaben.
  Das Arbeitsblatt entspricht ★★; die **Stufenkarten** (digital) geben Hilfen für ★ und nehmen für ★★★ Vorgaben weg.
- **Mindest-, Regel-, Leistungsstandard = Kompetenz** (Raster K1–K5): zeigt sich im Ergebnis und ist auf jeder Stufe erreichbar.
  Sichtbar gemacht über **□ Pflicht** im Lernweg, **●** in der Checkliste und **Runde 1** der Heft-Checks.
- Zusatzaufgaben tragen keine Sterne, sondern **➜ Weiterdenken**.

## Prinzip: nicht alles für alle kopieren

Jedes Material hat eine Kennung:

| | Art | Was passiert damit |
|---|---|---|
| **K** | Kopie für alle | Nur Blätter, auf denen jedes Kind schreibt. Ein Druckauftrag pro Paket: `ausgabe/paket-N/druck/K_kopie-fuer-alle.pdf` |
| **B** | Bedarfsstapel | Kleine Auflage im Ablagefach (★-Anfänge, Schreibvorlagen, Wahlaufgaben) |
| **L** | Leihsatz | Einmal drucken und wiederverwenden: Blaugrund-Heft (Klassensatz, auch für die LEK), Kartensätze, Würfeltabellen |
| **D** | nur digital | Merkblätter, Mustertexte, Verbliste, Aufgabenkarten, Lösungen · an der Arbeitsstation |

Pro Kind sind das **13 Seiten** mit GN1 und GN2 (statt rund 30 im Gruselmaterial).

## Bauen

```bash
pip install playwright pymupdf pillow && python3 -m playwright install chromium
python3 tools/build.py                 # alles, Kopierliste für 28 Kinder
python3 tools/build.py --klasse 26     # Kopierliste für 26 Kinder
python3 tools/build.py 2-7 0-4         # nur diese Materialien (schnell prüfen)
```

Jeder Lauf prüft jede Seite auf Überlauf und die Mindestschriftgröße
(K/B ab 12 pt bei 14 pt Grundschrift, D/L ab 10,5 pt; Heft A5 ab 9,8 pt).

## Ausgabe

```
ausgabe/
  Kopierliste.pdf / .md          was wie oft gedruckt wird
  paket-0 … paket-6/
    druck/K_kopie-fuer-alle.pdf  ein Druckauftrag
    druck/B_… L_…                Bedarfsstapel, Leihsatz (Heft als Broschüre A4 quer)
    digital/…                    für die Arbeitsstation
  einzeln/                       jedes Material einzeln
stationen/index.html             Startseite der Arbeitsstationen (iPad)
lehrkraft/index.html             Materialseite für Lehrkräfte entlang des Lernwegs (Druckliste nach Klassengröße)
                                 Reihenfolge und Abzweigungen: inhalt/lehrkraft.py · Gestaltung: tools/vorlagen/lehrkraft.html
karten/index.html                Schreibkarten digital: 10 Orte, 10 Figuren, 10 Situationen, Trio würfeln
                                 (Daten aus inhalt/karten.json, Bilder in assets/bilder/karten/<id>.jpg)
```

## Drei Etappen

Der Lernweg bündelt die Pakete: **Etappe 1** (Paket 1 + 2) · **Etappe 2** (Paket 3 + 4) · **Etappe 3** (Paket 5).
Jede Etappe endet mit einem Gelingensnachweis (GN1–GN3), danach Klassenarbeit an zwei Terminen (Termin 1 nach drei GN, Termin 2 alle anderen) und Wahlzeit.
GN1, GN2 und die Probearbeit sind **ab Stunde 1 öffentlich** (Transparenz): oben auf der Arbeitsstation und auf der Lehrkräfte-Seite, Quelle `inhalt/nachweise.py`.
Nur die **Klassenarbeit** und ihre Karten liegen nicht in diesem Repo.

Zeichen: **□** Pflicht und **○** freiwillig stehen im Lernweg. Aufgaben auf den Blättern tragen nur Nummern.

## Pakete

| Paket | Kompetenz | Kern |
|---|---|---|
| 0 | Start | Lernweg, Willkommen in Haus Blaugrund, Genre-Vergleich, Blaugrund-Heft |
| 1 | K1 Material nutzen | Merkblatt Karten → Idee, Schreibkarten (Bilder), Würfeltabellen, Ü1 Einleitung, Stufenkarten |
| 2 | K2 Handlung planen | Merkblatt J-W-A-D-D-A-A, Ü2 Mustergeschichte (mit/ohne Randspalte) + Bauplan-Bogen, Schreibplan, Übungsgeschichte planen (6 Anfänge), Stufenkarten |
| 3 | K3 Spannung | Merkblatt Spannungsmacher, Ü3 Sinne (Gezeitenpfad), Ü4 Zeitlupe |
| 4 | K4 anschaulich | Ü5 Profi (Ben in der Grotte), Ü6 wörtliche Rede, Verbliste |
| 5 | K5 überarbeiten | Checkliste K1–K5 mit ●, Schreibkonferenz, Feedbackkarte, Schreibvorlagen, Schreibrahmen (★), Übungsgeschichte schreiben, Stufenkarte |
| 6 | Wahlzeit | Geisterwesen würfeln + Steckbrief, Weltsteckbrief ★★★, Labyrinth, Märchen umformen |

## Aufbau

```
inhalt/       Inhalte als Python-Daten, ein Modul pro Paket (+ heft.py, karten.json)
tools/satz.py Satz-Engine: Blöcke → HTML (Andika, Graustufen) → PDF, Prüfungen
tools/build.py Pakete, Kopierliste, Stationsseite
assets/       Schrift (Andika, OFL), Kartenbilder (KI-generiert, C. Wegemann)
planung/      Materialplan und Herkunft
```

Herkunft und Entscheidungen: [planung/Materialplan.md](planung/Materialplan.md)
