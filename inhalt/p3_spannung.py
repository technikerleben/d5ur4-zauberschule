"""Paket 3 · Spannung erzeugen (K3)."""

MERKBLATT = {
    "id": "3-1", "titel": "Merkblatt: Spannungsmacher", "paket": 3, "art": "D",
    "seiten": [[
        {"t": "kopf", "titel": "Merkblatt: Spannungsmacher", "name": False,
         "unter": "Ich kann Spannung aufbauen, steigern und am Höhepunkt auflösen."},
        {"t": "p", "text": "Spannung heißt: Die Lesenden wollen unbedingt wissen, wie es weitergeht. Diese Werkzeuge helfen dir. Du kennst einige schon aus dem Märchen („Bilder im Kopf“)."},
        {"t": "tab", "breiten": ["27%", "73%"], "kopf": ["Spannungsmacher", "Beispiel aus Haus Blaugrund"], "zeilen": [
            ["**Andeuten**\nEtwas kündigt sich an.", "Die Leuchtkreide in Idas Tasche begann zu flackern."],
            ["**Geräusche und Sinne**", "Irgendwo tropfte Wasser. Dann knarrte eine Diele, direkt über ihnen."],
            ["**Gedanken und Gefühle**", "Was, wenn die Flut jetzt kommt?, dachte Noor. Ihre Hände wurden feucht."],
            ["**Verzögern (Zeitlupe)**\nden wichtigsten Moment dehnen", "Langsam drehte Emre den Schlüssel. Klick. Die Tür bewegte sich. Einen Spalt. Noch einen."],
            ["**Kurze Sätze**\nam Höhepunkt", "Ein Schatten. Ein Flüstern. Dann Stille."],
            ["**Fragen im Kopf**\nNicht alles sofort verraten!", "Hinter der Tür stand jemand. Ben konnte nur die Umrisse sehen."],
            ["**Zeitdruck**", "In zehn Minuten kam die Flut. Und der Gezeitenpfad war im Nebel verschwunden."],
        ]},
        {"t": "kasten", "titel": "Der Höhepunkt ist der längste Teil", "text": "Erzähle ihn Schritt für Schritt, als würdest du einen Film in Zeitlupe abspielen. Was sieht, hört, fühlt und riecht die Figur? Was denkt sie? Was tut ihr Körper? {heft:4}"},
        {"t": "kasten", "stil": "strich", "titel": "Spannungsdetektive (zu zweit)", "text": "Lest euch eure Höhepunkte vor. Die andere Person rät: Welche Spannungsmacher hast du benutzt?"},
    ]],
}

WOERTERBOX = ("der blaue Nebel · die nassen Fußspuren · das flackernde Leuchtturmlicht · die dunklen Priele · die Möwe · "
              "das Gluckern des Wassers · das Kreischen der Möwen · das Heulen des Windes · das Schmatzen der Stiefel · ein leises Flüstern · "
              "der kalte Wind im Gesicht · der nasse Sand unter den Füßen · das Kribbeln im Bauch · die klammen Finger · "
              "der Geruch von Salz · der Tang · die feuchte Luft · der Fisch vom Hafen")

UE3 = {
    "id": "3-2", "titel": "Ü3 Mit allen Sinnen", "paket": 3, "art": "K",
    "seiten": [[
        {"t": "kopf", "nr": "Ü3", "titel": "Mit allen Sinnen: auf dem Gezeitenpfad", "sterne": "★★"},
        {"t": "spalten", "verhaeltnis": "42mm 1fr", "spalten": [
            [{"t": "bild", "src": "karten/ort-01-gezeitenpfad.jpg", "grau": True, "w": "100%"}],
            [{"t": "auf", "nr": "1", "text": "Sieh dir das Bild an der Station an. Stell dir vor: Du gehst bei Ebbe allein über den Gezeitenpfad. Der Nebel kommt. Schreibe in die Tabelle, was du siehst, hörst, fühlst und riechst. {heft:4}"}]]},
        {"t": "tab", "breiten": ["25%", "25%", "25%", "25%"], "kopf": ["sehen", "hören", "fühlen", "riechen"], "leer": 1, "leerhoehe": 48},
        {"t": "kasten", "stil": "grau", "titel": "Wörterbox · Du darfst auch eigene Ideen aufschreiben.", "text": WOERTERBOX},
        {"t": "auf", "nr": "2", "text": "Beschreibe in deinem Heft, was du auf dem Gezeitenpfad erlebst. Verwende Wörter aus deiner Tabelle. Schreibe in der **Ich-Form** im **Präteritum**. So kannst du anfangen:"},
        {"t": "p", "cls": "zitat", "text": "Es war ein später Nachmittag im Herbst. Ich lief allein über den Gezeitenpfad und …"},
        {"t": "kasten", "titel": "Prüfe", "inhalt": [{"t": "check", "items": [
            "Ich habe mindestens drei Sinne benutzt.", "Ich schreibe in der Ich-Form und im Präteritum.", "Meine Sätze beginnen unterschiedlich. {heft:10}"]}]},
    ]],
}

UE4 = {
    "id": "3-3", "titel": "Ü4 Erzähle in Zeitlupe", "paket": 3, "art": "D",
    "seiten": [[
        {"t": "kopf", "nr": "Ü4", "titel": "Erzähle in Zeitlupe", "name": False, "unter": "Du schreibst in dein Heft. Du brauchst kein Arbeitsblatt."},
        {"t": "p", "text": "Diese Stelle ist **blass**. Der wichtigste Moment ist schon nach drei Sätzen vorbei:"},
        {"t": "kasten", "stil": "dick", "inhalt": [{"t": "p", "cls": "zitat",
                                                    "text": "Ida öffnete die Tür zum versiegelten Flügel. Dahinter stand ein Geist. Sie rannte weg."}]},
        {"t": "auf", "nr": "1", "text": "Stelle dir die Szene wie einen Film vor. Beantworte die Fragen in Stichwörtern in deinem Heft."},
        {"t": "liste", "items": ["Wie öffnet Ida die Tür? Was hört sie dabei?", "Was sieht sie zuerst? Was danach?", "Was fühlt ihr Körper? (Herz, Hände, Knie)",
                                 "Was denkt sie?", "Was riecht sie?", "Was macht der Geist? Langsam oder schnell?"]},
        {"t": "auf", "nr": "2", "text": "Schreibe die Stelle neu, in **Zeitlupe**. Nutze deine Stichwörter. Mindestens 8 Sätze. Am Höhepunkt: kurze Sätze! {heft:4}"},
        {"t": "kasten", "titel": "So kannst du anfangen", "text": "Ida legte ihre Hand auf die eiskalte Klinke. Langsam, ganz langsam drückte sie sie hinunter …"},
        {"t": "auf", "nr": "3", "text": "★★ Schreibe den Höhepunkt zweimal: einmal schnell (3 Sätze) und einmal gedehnt. Lies beide zu zweit vor. Welche Fassung ist spannender? Warum?"},
        {"t": "auf", "nr": "4", "text": "★★★ Lege eine **falsche Fährte**: Die Lesenden denken, es ist ein Geist. Am Ende ist es etwas ganz anderes."},
        {"t": "kasten", "titel": "Prüfe mit dem Merkblatt Spannungsmacher", "inhalt": [{"t": "check", "items": [
            "Ich habe mindestens drei Spannungsmacher benutzt.", "Ich verrate nicht sofort, was hinter der Tür ist.", "Meine Fassung ist mindestens dreimal so lang wie die blasse Stelle."]}]},
    ]],
}

LOES = {
    "id": "3-4", "titel": "Lösungen Ü3 und Ü4", "paket": 3, "art": "D",
    "seiten": [[
        {"t": "kopf", "titel": "Lösungen Ü3 und Ü4", "name": False, "unter": "Das sind Beispiele. Andere passende Lösungen sind richtig."},
        {"t": "h", "text": "Ü3 · Tabelle"},
        {"t": "tab", "breiten": ["25%", "25%", "25%", "25%"], "kopf": ["sehen", "hören", "fühlen", "riechen"], "stil": "klein", "zeilen": [[
            "der blaue Nebel, die nassen Fußspuren, das flackernde Leuchtturmlicht, die dunklen Priele, eine Möwe",
            "das Gluckern des Wassers, das Kreischen der Möwen, das Heulen des Windes, das Schmatzen der Stiefel, ein Flüstern",
            "der kalte Wind, der nasse Sand, das Kribbeln im Bauch, die klammen Finger",
            "Salz, Tang, feuchte Luft, Fisch vom Hafen"]]},
        {"t": "h", "text": "Ü3 · Beispieltext"},
        {"t": "kasten", "text": "Es war ein später Nachmittag im Herbst. Ich lief allein über den Gezeitenpfad und hörte nur das Schmatzen meiner Stiefel. Der Wind blies mir kalt ins Gesicht, und es roch nach Salz und Tang. Plötzlich kroch blauer Nebel über den Sand. Das Leuchtturmlicht flackerte. Irgendwo gluckerte Wasser in einem Priel. Ein Kribbeln lief durch meinen Bauch. Dann hörte ich ein leises Flüstern, direkt hinter mir."},
        {"t": "h", "text": "Ü4 · Beispiel in Zeitlupe"},
        {"t": "kasten", "text": "Ida legte ihre Hand auf die eiskalte Klinke. Langsam, ganz langsam drückte sie sie hinunter. Die Tür knarrte. Ein Schwall kalter Luft schlug ihr entgegen, und es roch nach Staub und altem Wachs. Was, wenn Herr Knarr recht hatte?, dachte sie. Ihr Herz klopfte wie ein Hammer. Zuerst sah sie nur Dunkelheit. Dann ein blasses Licht. Es kam näher. Eine Gestalt. Durchsichtig. Lautlos. Sie hob den Arm. Ida stockte der Atem. Ihre Knie zitterten. Dann drehte sie sich um und rannte, so schnell sie konnte."},
        {"t": "p", "text": "**Spannungsmacher im Beispiel:** Geräusch (knarrte) · Sinne (kalt, Staub) · Gedanken (Was, wenn …?) · Zeitlupe (langsam, ganz langsam) · kurze Sätze · Körper (Herz, Knie) · nicht sofort verraten (erst Dunkelheit, dann Licht, dann Gestalt)"},
    ]],
}

MATERIAL = [MERKBLATT, UE3, UE4, LOES]
