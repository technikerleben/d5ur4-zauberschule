"""Stufenkarten · nur digital an der Station.

Die Sterne zeigen die Schwierigkeit (wie viel Hilfe, wie viel Vorgabe), nicht den Standard.
Jede Stufe führt zu denselben Kompetenzen; der Mindeststandard ist auf jeder Stufe erreichbar.
★★ entspricht dem Arbeitsblatt, ★ gibt Hilfen dazu, ★★★ nimmt Vorgaben weg.
"""


def karte(id_, paket, nr, titel, stern1, stern2, stern3, unter=None):
    felder = [
        {"titel": "★ · mit vielen Hilfen", "inhalt": stern1},
        {"titel": "★★ · mit einigen Hilfen", "inhalt": stern2},
        {"titel": "★★★ · mit wenig Vorgaben", "inhalt": stern3},
    ]
    return [
        {"t": "kopf", "nr": nr, "titel": f"Stufenkarte: {titel}", "name": False,
         "unter": unter or "Wähle deine Stufe und kreise sie im Lernweg ein. Auf jeder Stufe kannst du alles schaffen, was zählt."},
        {"t": "raster", "spalten": 1, "felder": felder},
    ]


P = lambda t: {"t": "p", "text": t}  # noqa: E731
L = lambda *xs: {"t": "liste", "items": list(xs)}  # noqa: E731

# ----------------------------------------------------------------- Paket 1
UE1 = karte("1-6", 1, "Ü1", "Die Einleitung", [
    P("Baue deine Einleitung aus Bausteinen. Nimm aus jeder Spalte einen und schreibe dann, was die Figur will."),
    {"t": "tab", "stil": "klein", "breiten": ["36%", "30%", "34%"], "kopf": ["Wann?", "Wer?", "Wo?"], "zeilen": [
        ["An einem stürmischen Abend", "Ida", "im Muschelsaal"],
        ["Am ersten Schultag", "Ben und Emre", "auf dem Gezeitenpfad"],
        ["Kurz vor dem Glockenschlag zur Nacht", "Noor", "im Flüsterarchiv"],
        ["Bei Ebbe am Nachmittag", "deine Figur von der Karte", "an deinem Ort von der Karte"]]},
    P("**Satzmuster:** Wann + saß/lief/stand + wer + wo. Dann: Wer wollte …\n"
      "**Beispiel:** Kurz vor dem Glockenschlag zur Nacht saß Noor im Flüsterarchiv. Sie wollte ein Buch über Geister finden."),
], [
    P("Bearbeite das Arbeitsblatt so, wie es ist. Schreibe deine Einleitung zu deinem eigenen Trio."),
], [
    P("Schreibe deine Einleitung ohne Bausteine in 3 bis 4 Sätzen:"),
    L("Ort, Zeit und Figur sind klar.", "Ein Adjektiv zeigt die Stimmung.",
      "Am Ende kündigt sich etwas Seltsames an (eine Andeutung).", "Beginne nicht mit „Eines Tages“ oder „Es war einmal“."),
])

IDEEN = karte("1-6", 1, "", "Vom Trio zur Idee", [
    P("Nimm die drei Karten so, wie sie sind. Ergänze die Ideenstarter:"),
    L("Was wäre, wenn **[Figur]** im **[Ort]** merkt, dass **[Ereignis]**?",
      "Was will **[Figur]** dann tun?", "Was könnte dabei schiefgehen?"),
    P("Schreibe so drei Ideen in dein Heft (je ein Satz). Wähle eine: „Ich wähle Idee …, weil …“"),
    P("**Tipp:** Nimm von jeder Karte mindestens eine Sache aus „Das weiß man“ oder „Stärke“ in deine Idee."),
], [
    P("Nimm die Karten als Rahmen und verändere eine Sache: einen neuen Raum, eine neue Figur oder ein Geheimnis. Finde drei Ideen mit den Werkzeugen vom Merkblatt (Was wäre, wenn … · Umdrehen · Warum-Kette)."),
], [
    P("Erfinde deine eigene Welt mit dem **Weltsteckbrief** (Bedarfsstapel). Dein Steckbrief ist dein Material: Entwickle daraus drei Ideen."),
    P("**Wichtig:** In der Arbeit bekommst du fremde Karten. Übe deshalb vorher mindestens einmal mit den Blaugrund-Karten."),
])

# ----------------------------------------------------------------- Paket 2
UE2 = karte("2-13", 2, "Ü2", "Bauplan-Bogen", [
    P("Lies die Fassung **mit Randspalte** (Seite 1 und 2). Die Randspalte verrät dir die Teile des Spannungsbogens."),
    L("Aufgabe 1: Übernimm die Stichwörter aus der Randspalte. Ergänze bei jedem Teil ein Wort aus dem Text.",
      "Aufgabe 2: Die Redewendungen sind im Text unterstrichen.",
      "Aufgabe 3: Tipp: Emre benutzt keinen Zauber."),
], [
    P("Lies die Fassung **ohne Randspalte** (Seite 3 und 4). Finde die Teile selbst."),
    P("**Hilfe:** Die Geschichte hat sieben Absätze. Jeder Absatz ist ein Teil: J, W, A, D, D, A, A."),
], [
    P("Lies die Fassung ohne Randspalte. Bearbeite alle Aufgaben ohne die Absatz-Hilfe."),
    P("**Dazu:** Zähle die Sätze in jedem Teil. Welcher Teil ist am längsten? Erkläre in zwei Sätzen, warum das für die Spannung wichtig ist."),
])

PLAN = karte("2-13", 2, "", "Deine Geschichte planen", [
    P("Nimm deine Karten so, wie sie sind. Fülle den Schreibplan mit diesen Fragen und Satzanfängen:"),
    {"t": "tab", "stil": "klein", "breiten": ["7%", "48%", "45%"], "kopf": ["", "Frage", "So kannst du anfangen"], "zeilen": [
        ["J", "Wer (Figurenkarte)? Wo (Ortskarte)? Wann?", "An einem … Abend war … im …"],
        ["W", "Was will die Figur?", "… wollte unbedingt …"],
        ["A", "Was steht auf der Ereigniskarte?", "Plötzlich … · Doch dann …"],
        ["D", "Was probiert die Figur zuerst, was danach?", "Zuerst … Dann …"],
        ["D", "Was ist der gefährlichste Moment?", "In diesem Augenblick …"],
        ["A", "Wie wird das Problem gelöst?", "Da hatte … eine Idee: …"],
        ["A", "Wie endet es?", "Seit diesem Tag …"]]},
], [
    P("Nimm die Karten als Rahmen und baue sie aus. Fülle den Schreibplan selbstständig. Nutze die Fragen auf dem Plan."),
], [
    P("Plane mit deinem Weltsteckbrief. Fülle den Schreibplan in Stichwörtern."),
    {"t": "p", "text": "**➜ Weiterdenken:** Baue eine Wendung ein: Die Lesenden erwarten etwas anderes, als dann passiert."},
])

# ----------------------------------------------------------------- Paket 3
UE3 = karte("3-5", 3, "Ü3", "Mit allen Sinnen", [
    P("**Aufgabe 1:** Nimm nur Wörter aus der Wörterbox. Schreibe in jede Spalte mindestens zwei."),
    P("**Aufgabe 2:** Schreibe mindestens vier Sätze. Nutze diese Satzanfänge, dann einen Satz mit „Plötzlich …“:"),
    L("Ich sah …", "Ich hörte …", "Ich spürte …", "Es roch nach …"),
], [
    P("**Aufgabe 1:** Wörter aus der Wörterbox und in jeder Spalte mindestens zwei eigene Wörter."),
    P("**Aufgabe 2:** Mindestens sechs Sätze, die Satzanfänge sind verschieden."),
], [
    P("**Aufgabe 1:** ohne Wörterbox, nur eigene Wörter"),
    P("**Aufgabe 2:** Mindestens acht Sätze. Die Stimmung kippt: Erst ist es ruhig, dann wird es unheimlich. Nutze einen Vergleich mit „wie“."),
])

UE4 = karte("3-5", 3, "Ü4", "Erzähle in Zeitlupe", [
    P("**Aufgabe 1:** Beantworte vier Fragen: Was hört Ida? Was sieht sie? Was fühlt ihr Körper? Was macht der Geist?"),
    P("**Aufgabe 2:** Schreibe mindestens fünf Sätze. Nutze diese Satzanfänge:"),
    L("Langsam drückte Ida …", "Die Tür …", "Zuerst sah sie nur …", "Dann …", "Ihr Herz …"),
], [
    P("Bearbeite Aufgabe 1 und 2 so, wie sie dort stehen: alle Fragen und mindestens acht Sätze."),
], [
    P("**Aufgabe 1:** Notiere nur Stichwörter zu den Sinnen und Gedanken, die du wirklich brauchst."),
    P("**Aufgabe 2:** Schreibe mindestens zehn Sätze ohne den vorgegebenen Anfang. Benutze mindestens vier Spannungsmacher vom Merkblatt."),
    P("Bearbeite dazu Aufgabe 3 oder 4."),
])

# ----------------------------------------------------------------- Paket 4
UE6 = karte("4-5", 4, "Ü6", "Wörtliche Rede", [
    P("**So sind die Sätze gebaut:**\nBegleitsatz vorn:  Herr Knarr brummte **:  „** Ihr seid spät. **“**\nBegleitsatz hinten:  **„** Wer ist da? **“ ,** flüsterte Noor."),
    L("Aufgabe 1: Löse a, b, d und e. Die Sätze c und f sind freiwillig.",
      "Aufgabe 3: Die Verben findest du im Heft auf Seite 6.",
      "Aufgabe 4: Schreibe zwei Sätze: einen mit Begleitsatz vorn, einen mit Begleitsatz hinten."),
    P("**Satzbausteine:** Ida flüsterte: „…“ · „…“, brummte Herr Knarr."),
], [
    P("Bearbeite das Arbeitsblatt so, wie es ist: alle Sätze, ein Gespräch mit drei Sätzen und mindestens zwei Stellungen."),
], [
    P("Bearbeite alle Aufgaben. In Aufgabe 4 schreibst du ein Gespräch mit vier bis sechs Sätzen:"),
    L("alle drei Stellungen des Begleitsatzes",
      "Begleitsätze, die Gefühle zeigen: „stotterte Ida ängstlich“",
      "eine Überraschung im Gespräch"),
])

# ----------------------------------------------------------------- Paket 5
SCHREIBEN = karte("5-12", 5, "", "Geschichte schreiben und überarbeiten", [
    P("Lege deinen Schreibplan neben den **Schreibrahmen** (Bedarfsstapel). Er hat für jeden Teil ein eigenes Feld. Schreibe zu jedem Teil mindestens zwei bis drei Sätze, zum Höhepunkt mehr."),
    P("**Prüfen:** Runde 1 im Heft auf Seite 3, das sind die ●-Punkte der Checkliste."),
    P("**Überarbeiten:** Verbessere alles, was bei den ●-Punkten noch nicht stimmt."),
], [
    P("Schreibe nach deinem Plan."),
    P("**Prüfen:** Runde 1 und 2 im Heft auf Seite 3"),
    P("**Überarbeiten:** Nutze die Werkzeuge Ersetzen und Ergänzen von der Schreibkonferenz-Seite."),
], [
    P("Schreibe nach deinem Plan."),
    P("**Prüfen:** alle drei Runden im Heft auf Seite 3"),
    P("**Überarbeiten:** Überarbeite selbstständig mit allen vier Werkzeugen. Schreibe unter deine Geschichte zwei Änderungen: „Ich habe … geändert, weil …“"),
], unter="Für alle: Schreibkonferenz zu dritt. Auf jeder Stufe kannst du alles schaffen, was zählt.")


def mat(id_, paket, titel, seiten):
    return {"id": id_, "titel": titel, "paket": paket, "art": "D", "groesse": 12.5,
            "css": ".feld{margin-bottom:1mm}.feld .ftitel{font-size:1.1em;border-bottom:1pt solid #111;padding-bottom:.8mm;margin-bottom:1.6mm}",
            "seiten": seiten}


MATERIAL = [
    mat("1-6", 1, "Stufenkarten Ü1 und Ideen", [UE1, IDEEN]),
    mat("2-13", 2, "Stufenkarten Ü2 und Schreibplan", [UE2, PLAN]),
    mat("3-5", 3, "Stufenkarten Ü3 und Ü4", [UE3, UE4]),
    mat("4-5", 4, "Stufenkarte Ü6", [UE6]),
    mat("5-12", 5, "Stufenkarte Schreiben und Überarbeiten", [SCHREIBEN]),
]
