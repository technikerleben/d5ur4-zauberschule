"""Paket 0 · Start: Vom Märchen nach Haus Blaugrund."""

P = {"pflicht": True}


def gn(text):
    """Gelingensnachweis: Abschluss einer Etappe, hervorgehobene Pflichtzeile."""
    return {"t": "kasten", "stil": "gn", "inhalt": [dict(P, t="auf", stufen=False, text=text)]}


LERNWEG = {
    "id": "0-1", "titel": "Lernweg", "paket": 0, "art": "K",
    "seiten": [[
        {"t": "kopf", "titel": "Mein Lernweg · Spannend erzählen", "unter": "Dein **Blaugrund-Heft** hilft dir bei jeder Übung."},
        {"t": "kasten", "inhalt": [
            {"t": "p", "text": "**□ Das machen alle.** Kreise ein, auf welcher Stufe du gearbeitet hast:\n**★** mit vielen Hilfen · **★★** mit einigen Hilfen · **★★★** mit wenig Vorgaben. Die Stufenkarten und Merkblätter findest du an der Station."},
            {"t": "p", "text": "**○ Übung oder Wahl.** Mach das, wenn du mehr üben willst oder Zeit hast."},
            {"t": "p", "text": "**Deine Richtung:** Bannzauber oder Geisterkunde. Du darfst jederzeit wechseln."}]},
        {"t": "h", "text": "Start"},
        dict(P, t="auf", stufen=False, text="Lies „Willkommen in Haus Blaugrund“ an der Station."),
        dict(P, t="auf", stufen=False, text="Schreibe deinen Überarbeitungstipp aus der Märchenarbeit als Startziel in deinen Lernbuddy."),
        dict(P, t="auf", stufen=False, text="Sieh dir an, worauf du hinarbeitest: Gelingensnachweise und Probearbeit liegen von Anfang an offen an der Station."),
        {"t": "auf", "text": "Vom Märchen zur Blaugrund-Geschichte: drei Unterschiede ins Heft"},
        {"t": "h", "text": "Etappe 1 · Idee und Plan"},
        dict(P, t="auf", text="**Ü1** Die Einleitung", heft="2"),
        dict(P, t="auf", text="Ziehe ein Trio (Ort, Figur, Ereignis) oder würfle. Notiere drei Ideen, wähle eine."),
        dict(P, t="auf", text="**Ü2** Der Schlüssel aus Treibholz: Bauplan-Bogen"),
        dict(P, t="auf", text="Plane **deine Geschichte** aus deinem Trio mit dem Schreibplan."),
        {"t": "auf", "text": "Übungsgeschichte: Plane einen Geschichtenanfang (Teil 1 und 2)."},
        gn("**Gelingensnachweis 1:** Schreibplan zu neuen Karten"),
    ], [
        {"t": "h", "text": "Etappe 2 · Spannend und anschaulich erzählen"},
        dict(P, t="auf", text="**Ü3** Mit allen Sinnen: auf dem Gezeitenpfad", heft="4"),
        dict(P, t="auf", text="**Ü4** Erzähle in Zeitlupe", heft="4"),
        dict(P, t="auf", text="**Ü6** Wörtliche Rede", heft="11"),
        {"t": "auf", "text": "**Ü5** Erzählen wie ein Profi: Ben in der Grotte", "heft": "5–10"},
        {"t": "auf", "text": "Suche in der Verbliste fünf Verben für deine Geschichte.", "heft": "7"},
        gn("**Gelingensnachweis 2:** eine blasse Stelle spannend erzählen"),
        {"t": "h", "text": "Etappe 3 · Schreiben und überarbeiten"},
        dict(P, t="auf", text="Schreibe **deine Geschichte** nach deinem Plan."),
        dict(P, t="auf", text="Prüfe sie mit der Checkliste. Die Punkte mit ● müssen stimmen."),
        dict(P, t="auf", stufen=False, text="Schreibkonferenz zu dritt mit der Feedbackkarte"),
        {"t": "auf", "text": "Übungsgeschichte: Schreibe deinen Geschichtenanfang zu Ende (Teil 3 und 4)."},
        gn("**Gelingensnachweis 3:** deine überarbeitete Geschichte"),
        {"t": "kasten", "stil": "strich", "text": "**★★★ mit eigener Welt?** Schreibe vor der Arbeit einmal eine Geschichte mit fremden Karten. Solche Karten bekommst du auch in der Arbeit."},
        {"t": "h", "text": "Klassenarbeit"},
        {"t": "auf", "text": "Probearbeit: gleiche Aufgabe wie in der Arbeit, andere Karten"},
        dict(P, t="auf", stufen=False, text="Schreibe die Arbeit an einem der zwei Termine. Das Blaugrund-Heft darfst du benutzen.\n**Termin 1:** wenn du alle drei Gelingensnachweise geschafft hast\n**Termin 2:** alle anderen"),
        {"t": "h", "text": "Wahlzeit · Suche dir etwas aus"},
        {"t": "check", "items": [
            "Geisterwesen würfeln: Steckbrief oder Ich-Text",
            "Labyrinthgeschichte: Finde deinen Weg durch Haus Blaugrund.",
            "Erfinde deine eigene Zauberschule mit einem Weltsteckbrief.",
            "Ein Märchen wird zur Blaugrund-Geschichte.",
            "eine zweite Geschichte · ein Comic · Vorlesen oder Hörspiel",
        ]},
    ]],
}

WILLKOMMEN = {
    "id": "0-2", "titel": "Willkommen in Haus Blaugrund", "paket": 0, "art": "D",
    "seiten": [[
        {"t": "kopf", "titel": "Willkommen in Haus Blaugrund", "name": False,
         "unter": "Hohe Schule für Bannzauber und Geisterkunde"},
        {"t": "bild", "src": "karten/ort-01-gezeitenpfad.jpg", "grau": False, "h": 78, "w": "78%",
         "bu": "Der Gezeitenpfad: Nur bei Ebbe kommt man nach Blaugrund."},
        {"t": "h", "text": "Die Inseln"},
        {"t": "p", "text": "Weit draußen in der Nordsee liegt die rote Felseninsel **Sturmfels** mit ihrem kleinen Dorf, dem Hafen und der Bäckerei. Gleich daneben liegt die kleine Insel **Blaugrund**. Über ihr hängt immer ein blauer Nebel. Im Nebel versteckt steht **Haus Blaugrund**, eine alte Zauberschule mit einem Leuchtturm. Sein Licht brennt seit 300 Jahren und darf nie erlöschen."},
        {"t": "p", "text": "Nach Blaugrund kommt man nur bei **Ebbe**, über eine Sandbank: den **Gezeitenpfad**. Bei Flut ist die Schule abgeschnitten."},
        {"t": "h", "text": "Die Schule"},
        {"t": "p", "text": "Von außen sieht Haus Blaugrund klein und schief aus. Innen ist es ein riesiges Gemäuer mit Türmen, Treppen, Kellern und Gängen unter den Dünen. Manche Treppen enden im Nichts. Manche Türen sind nicht jeden Tag da."},
        {"t": "raster", "spalten": 2, "felder": [
            {"titel": "Bannzauber", "text": "Mit **Leuchtkreide** zeichnet man Bannzeichen. Sie verschließen Türen, schützen und halten etwas fest. Ein falscher Strich verändert den Zauber."},
            {"titel": "Geisterkunde", "text": "Hier lernt man, Geister zu verstehen und mit ihnen zu sprechen. Die meisten sind harmlos, manche launisch, wenige gefährlich."},
        ]},
    ], [
        {"t": "h", "text": "Die Regeln von Haus Blaugrund"},
        {"t": "p", "text": "Wer gegen eine Regel verstößt, bekommt ein Problem. Und aus einem Problem wird eine Geschichte."},
        {"t": "tab", "breiten": ["50%", "50%"], "kopf": ["Regeln der Magie", "Hausregeln"], "zeilen": [
            ["1 · Zaubern heißt zeichnen und sprechen.", "5 · Nach dem Glockenschlag zur Nacht zaubert niemand außerhalb des Schlafturms."],
            ["2 · Jeder Zauber kostet etwas: Man ist müde, hungrig oder hat kalte Hände.", "6 · Bei Flut kommt niemand nach Blaugrund und niemand weg."],
            ["3 · Leuchtkreide ist knapp: ein Stück pro Woche.", "7 · Öffne keine Tür, die gestern noch nicht da war."],
            ["4 · Das Leuchtturmlicht darf nie erlöschen.", "8 · Nenne einen Geist niemals bei seinem vollen Namen."],
        ]},
        {"t": "h", "text": "Ein Geheimnis"},
        {"t": "p", "text": "Seit einiger Zeit **flackert** das Leuchtturmlicht manchmal. Dann wird der Nebel dünner, und man hört Stimmen darin. Und es gibt einen **versiegelten Flügel**, über den niemand spricht. Deine Geschichte darf dieses Geheimnis streifen. Sie muss es aber nicht."},
        {"t": "h", "text": "So nutzt du die Welt"},
        {"t": "p", "text": "Die Sterne zeigen, wie viel dir vorgegeben ist. Auf jeder Stufe kannst du eine sehr gute Geschichte schreiben."},
        {"t": "tab", "breiten": ["12%", "88%"], "zeilen": [
            ["★", "Nimm eine **Ortskarte**, eine **Figurenkarte** und eine **Ereigniskarte** so, wie sie sind. Erfinde, was dazwischen passiert. Viele Hilfen begleiten dich."],
            ["★★", "Nimm die Karten als Rahmen. Verändere und ergänze sie: neue Räume, neue Figuren, neue Geheimnisse. Die Regeln gelten."],
            ["★★★", "Erfinde deine eigene Zauberschule oder Gruselwelt. Lege einen **Weltsteckbrief** an: Ort, zwei Figuren, eine Regel, ein Problem."],
        ]},
        {"t": "kasten", "stil": "dick", "text": "**Wichtig für alle:** Wer deine Geschichte liest, muss ohne Erklärung verstehen, wo sie spielt, wer mitspielt und was das Problem ist."},
        {"t": "p", "cls": "mitte", "text": "~~Gemütlich und unheimlich zugleich: drinnen Kaminfeuer und Tee, draußen Nebel, Wind und Flüstern. Geheimnisvoll, aber nie brutal.~~"},
    ]],
}

GENRE = {
    "id": "0-3", "titel": "Vom Märchen zur Blaugrund-Geschichte", "paket": 0, "art": "D",
    "seiten": [[
        {"t": "kopf", "titel": "Vom Märchen zur Blaugrund-Geschichte", "name": False,
         "unter": "Den Spannungsbogen kennst du schon. Was ist jetzt anders?"},
        {"t": "tab", "breiten": ["24%", "38%", "38%"], "kopf": ["", "im Märchen", "in Haus Blaugrund"], "zeilen": [
            ["Anfang", "„Es war einmal …“: irgendwann, irgendwo", "Ort und Zeit sind genau: „Am ersten Abend im Muschelsaal …“"],
            ["Figuren", "gut oder böse, arm oder reich", "Figuren haben eine Stärke, eine Schwäche und ein Geheimnis."],
            ["Zauber", "einfach da, niemand wundert sich", "Zauber hat Regeln, kostet etwas und kann schiefgehen."],
            ["Spannung", "Prüfungen, meistens drei", "Andeutungen, Geräusche, Nebel. Die Lesenden sollen mitzittern."],
            ["Ende", "Belohnung und Strafe, „glücklich bis an ihr Ende“", "gut, schlecht, offen oder überraschend. Es muss zur Geschichte passen."],
            ["Erzählzeit", "Präteritum", "Präteritum, genau wie im Märchen"],
        ]},
        {"t": "kasten", "titel": "Das bleibt gleich: J-W-A-D-D-A-A", "text": "Jemand wollte etwas, aber es gab ein Problem. Dann suchte die Figur eine Lösung, dann wurde es gefährlich. Also wurde es gelöst oder nicht, und am Ende …"},
        {"t": "kasten", "titel": "Neu: Was im Märchen nicht ging, darf jetzt vorkommen", "text": "Ein Ende ohne Belohnung · ein Geist, der freundlich ist · eine Heldin, die Angst hat · ein Zauber, der schiefgeht · ein Rätsel, das offen bleibt"},
        {"t": "h", "text": "Deine Aufgabe"},
        {"t": "auf", "nr": "1", "text": "Lies die Tabelle. Schreibe drei Unterschiede in dein Heft."},
        {"t": "auf", "nr": "2", "text": "Denke an dein Märchen aus der Klassenarbeit. Was würde passieren, wenn es in Haus Blaugrund spielt? Schreibe zwei Sätze."},
    ]],
}

MATERIAL = [LERNWEG, WILLKOMMEN, GENRE]
