"""Gelingensnachweise 1 und 2 (je Fassung A und B) und Probearbeit.

Öffentlich ab Stunde 1: Die Kinder sollen wissen, worauf es hinausläuft.
Nicht im Repo: die Klassenarbeit mit ihren Karten.
Orte, Figuren und Ereignisse kommen nicht in den Schreibkarten (1-2) und Würfeltabellen vor.
"""
from inhalt.p2_planen import SCHREIBPLAN

SCHWELLE = "**Geschafft** hast du den Nachweis, wenn mindestens **4 von 5** Punkten stimmen. Fehlt noch etwas? Dann übst du genau das und machst Fassung B mit neuem Material."
SCHWELLE_B = "**Geschafft** hast du den Nachweis, wenn mindestens **4 von 5** Punkten stimmen."


def material(ort, figur, ereignis):
    """Drei Karten nebeneinander, wie in der Klassenarbeit."""
    return {"t": "raster", "spalten": 3, "felder": [
        {"titel": f"A · Ort: {ort[0]}", "text": f"{ort[1]}\n**Unheimlich:** {ort[2]}"},
        {"titel": f"B · Figur: {figur[0]}", "text": f"{figur[1]}\n**Stärke:** {figur[2]}\n**Schwäche:** {figur[3]}\n**Geheimnis:** {figur[4]}"},
        {"titel": "C · Ereignis", "text": ereignis}]}


def punkte(items):
    return {"t": "tab", "stil": "klein", "breiten": ["72%", "12%", "16%"], "kopf": ["Darauf kommt es an", "ich", "Lehrkraft"],
            "zeilen": [[f"**{i}** {x}", "○", "○"] for i, x in enumerate(items, 1)]}


PLAN_TAB = next(b for b in SCHREIBPLAN["seiten"][0] if b["t"] == "tab" and len(b["zeilen"]) == 7)

G1 = {
    "A": (("Die Uhrenstube", "Ein runder Raum voller Uhren. Jede zeigt eine andere Zeit.", "Eine Uhr läuft rückwärts."),
          ("Jonte", "10 Jahre, neu in Haus Blaugrund", "hört das leiseste Geräusch", "kann nichts für sich behalten", "Er trägt eine Taschenuhr ohne Zeiger."),
          "Alle Uhren bleiben gleichzeitig stehen. Nur eine tickt weiter, und sie wird immer lauter."),
    "B": (("Der Kartenraum", "Ein Zimmer unter dem Dach. An den Wänden hängen alte Seekarten.", "Auf einer Karte wandert eine Insel jeden Tag ein Stück."),
          ("Mila", "11 Jahre, seit einem Jahr in Haus Blaugrund", "zeichnet alles nach, was sie einmal gesehen hat", "bittet nie um Hilfe", "Auf ihrer Hand erscheint manchmal ein blauer Punkt."),
          "Auf der größten Karte taucht eine neue Insel auf. Daneben steht Milas Name."),
}


def gn1(f, id_, art):
    return {
        "id": id_, "titel": f"Gelingensnachweis 1 {f}", "paket": 2, "art": art, "digital": True, "stueck": 8,
        "hinweis": "Etappe 1" if f == "A" else "Etappe 1, Wiederholung mit neuem Material",
        "seiten": [[
            {"t": "kopf", "nr": f"GN1 {f}", "titel": "Einen Schreibplan schreiben",
             "unter": "Ich kann aus drei Karten eine Idee entwickeln und eine Geschichte planen."},
            material(*G1[f]),
            {"t": "auf", "nr": "1", "text": "Lies die Karten genau. Unterstreiche mindestens drei Informationen, die du benutzen willst."},
            {"t": "auf", "nr": "2", "text": "Schreibe deine Idee in einem Satz auf."},
            {"t": "linien", "n": 2},
            {"t": "auf", "nr": "3", "text": "Fülle den Schreibplan auf Seite 2 aus. Schreibe Stichwörter, keine ganzen Sätze. {heft:2}"},
            punkte(["Ort, Figur und Ereignis kommen in meinem Plan vor.",
                    "Ich habe mindestens eine eigene Idee dazu erfunden.",
                    "Die Einleitung sagt wer, wo und wann.",
                    "Es gibt ein Problem und mindestens zwei Versuche, es zu lösen.",
                    "Höhepunkt, Lösung und Schluss passen zusammen."]),
            {"t": "p", "text": SCHWELLE if f == "A" else SCHWELLE_B},
        ], [
            {"t": "h", "text": f"Mein Schreibplan (GN1 {f})"},
            dict(PLAN_TAB, zeilenhoehe=27),
            {"t": "kasten", "titel": "Rückmeldung", "text": "○ geschafft   ○ Das übe ich noch einmal:"},
            {"t": "linien", "n": 2},
        ]],
    }


BLASS = {
    "A": "Jonte ging in die Uhrenstube. Es war dunkel. Hinter der großen Uhr war etwas. Jonte erschrak und ging schnell weg.",
    "B": "Mila ging zum Kartenraum hinauf. Die Tür war offen. Jemand stand vor der größten Karte. Mila bekam Angst und ging zurück.",
}


def gn2(f, id_, art):
    name = "Jonte" if f == "A" else "Mila"
    return {
        "id": id_, "titel": f"Gelingensnachweis 2 {f}", "paket": 4, "art": art, "digital": True, "stueck": 8,
        "hinweis": "Etappe 2" if f == "A" else "Etappe 2, Wiederholung mit neuem Material",
        "seiten": [[
            {"t": "kopf", "nr": f"GN2 {f}", "titel": "Eine Stelle spannend erzählen",
             "unter": "Ich kann eine blasse Stelle spannend und anschaulich erzählen."},
            {"t": "p", "text": "Diese Stelle ist blass:"},
            {"t": "kasten", "stil": "dick", "inhalt": [{"t": "p", "cls": "zitat", "text": BLASS[f]}]},
            {"t": "auf", "nr": "1", "text": "Sammle Stichwörter. {heft:4}"},
            {"t": "tab", "breiten": ["25%"] * 4, "kopf": [f"{name} sieht", "hört", "fühlt, riecht", "denkt"], "leer": 1, "leerhoehe": 34},
            {"t": "auf", "nr": "2", "text": "Schreibe die Stelle auf Seite 2 neu. Schreibe mindestens acht Sätze. Das Blaugrund-Heft darfst du benutzen."},
            punkte(["Ich benutze mindestens drei Sinne.",
                    "Der spannendste Moment ist in Zeitlupe erzählt, Schritt für Schritt.",
                    f"Man merkt, was {name} denkt oder fühlt.",
                    "Es gibt mindestens eine wörtliche Rede mit richtigen Zeichen. {heft:11}",
                    "Ich benutze mindestens zwei treffende Verben, zum Beispiel statt „ging“. {heft:6}"]),
            {"t": "p", "text": SCHWELLE if f == "A" else SCHWELLE_B},
        ], [
            {"t": "h", "text": f"Meine spannende Stelle (GN2 {f})"},
            {"t": "linien", "n": 21, "abstand": 10},
            {"t": "kasten", "titel": "Rückmeldung", "text": "○ geschafft   ○ Das übe ich noch einmal:"},
            {"t": "linien", "n": 1},
        ]],
    }


PROBE = {
    "id": "5-14", "titel": "Probearbeit", "paket": 5, "art": "B", "digital": True, "stueck": "klasse",
    "hinweis": "gleiche Aufgabe wie in der Klassenarbeit, andere Karten",
    "seiten": [[
        {"t": "kopf", "titel": "Probearbeit: Spannend erzählen",
         "unter": "So ist auch die Klassenarbeit aufgebaut. Dort bekommst du neue Karten."},
        {"t": "p", "text": "In einer Zauberschule geschieht etwas Unerwartetes. Du bekommst drei Karten:"},
        material(("Das Bootshaus", "Hier liegen die Ruderboote der Schule. An den Wänden hängen Netze und Laternen.", "Ein Platz ist leer. Trotzdem knarrt dort nachts ein Boot."),
                 ("Oskar", "11 Jahre, kümmert sich um die Boote", "bleibt ruhig, wenn andere Angst haben", "schläft überall ein", "Er redet im Schlaf in einer Sprache, die niemand kennt."),
                 "Am Morgen liegt ein fremdes Boot im Bootshaus. Darin brennt eine Laterne, und auf der Bank steht ein gepackter Koffer."),
        {"t": "h", "text": "Schreibe aus den Karten eine spannende Geschichte."},
        *[{"t": "auf", "nr": str(i), "text": x} for i, x in enumerate([
            "Sieh dir die Karten genau an.",
            "Schreibe einen kurzen Schreibplan (Seite 2).",
            "Schreibe eine zusammenhängende, spannende Geschichte (Seite 3 und eigenes Papier).",
            "Nutze die Informationen von den Karten sichtbar.",
            "Baue einen erkennbaren Höhepunkt ein.",
            "Nutze passende wörtliche Rede.",
            "Prüfe und verbessere deinen Text am Ende."], 1)],
        {"t": "kasten", "text": "Das **Blaugrund-Heft** darfst du benutzen, genau wie in der Klassenarbeit."},
    ], [
        {"t": "h", "text": "Mein Schreibplan"},
        dict(PLAN_TAB, zeilenhoehe=21),
        {"t": "h", "text": "Prüfe am Ende"},
        {"t": "check", "items": [
            "Ort, Figur und Ereignis kommen vor.", "Die Einleitung sagt wer, wo und wann.", "Es gibt ein klares Problem und einen Höhepunkt.",
            "Der Schluss passt zur Geschichte.", "Es gibt wörtliche Rede mit richtigen Zeichen.", "Alle Verben stehen im Präteritum.",
            "Satzanfänge und Nomen sind groß, jeder Satz hat ein Schlusszeichen."]},
    ], [
        {"t": "p", "text": "**Titel:** ____________________________________________________"},
        {"t": "linien", "n": 25, "abstand": 10},
    ], [
        {"t": "kopf", "titel": "Rückmeldung zur Probearbeit", "unter": "Kreuze zuerst selbst mit Bleistift an. Danach bekommst du eine Rückmeldung."},
        {"t": "tab", "stil": "klein", "breiten": ["19%", "27%", "27%", "27%"], "kopf": ["", "Das muss stimmen", "gut", "sehr gut"], "zeilen": [
            ["**K1** Karten nutzen", "○ Ort, Figur und Ereignis kommen richtig vor.", "○ Ich nutze mehrere Informationen und verbinde sie mit eigenen Ideen.", "○ Aus den Karten entsteht eine ganz eigene, stimmige Idee."],
            ["**K2** Handlung", "○ Anfang, Entwicklung und Ende sind verständlich.", "○ Ein Ereignis führt zum nächsten, bis zum Höhepunkt.", "○ Alles hängt überzeugend zusammen, ohne Sprünge."],
            ["**K3** Spannung", "○ Es gibt ein Problem und einen spannenden Höhepunkt.", "○ Die Spannung steigt, zum Beispiel durch Andeutungen oder Verzögern.", "○ Ich steuere das Tempo gezielt und löse den Höhepunkt wirkungsvoll auf."],
            ["**K4** Anschaulich", "○ Passende Verben und Adjektive, mindestens eine wörtliche Rede", "○ Treffende Verben, verschiedene Satzanfänge, Beschreibungen", "○ Sprache und Gespräche zeigen Figuren und Stimmung."],
            ["**K5** Prüfen", "○ Ich habe Satzanfänge, Nomen, Satzzeichen und wörtliche Rede geprüft.", "○ Ich habe auch unklare Stellen und Wiederholungen verbessert.", "○ Ich kann erklären, warum mein Text jetzt besser ist."]]},
        {"t": "p", "text": "**Das kann ich schon gut:**"}, {"t": "linien", "n": 2},
        {"t": "p", "text": "**Das übe ich vor der Klassenarbeit:**"}, {"t": "linien", "n": 2},
    ]],
}

MATERIAL = [gn1("A", "2-14", "K"), gn1("B", "2-15", "B"), gn2("A", "4-6", "K"), gn2("B", "4-7", "B"), PROBE]
