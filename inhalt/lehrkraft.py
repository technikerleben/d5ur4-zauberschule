"""Lehrkräfte-Seite: Reihenfolge der Materialien entlang des Lernwegs.

abschnitt: id, titel, zeit, text, schritte
schritt:   titel, zeit, text
  zusammen  Materialien, die gleichzeitig auf dem Tisch liegen (nebeneinander)
  ansehen   Materialien zum Vorzeigen (Links, zählen hier nicht zur Druckliste)
  vorlesen  Anfänge, die nur vorgelesen werden (zählen hier nicht zur Druckliste)
  weiter    Materialien, die schon ausgeteilt sind und weiter gebraucht werden (kleine Links)
  zweige    [(Anlass, [Materialien])] Abzweigungen
  art       "schritt" (Standard) · "gn" · "termine" · "wahl"
Material: ID aus dem Build ("1-4") · "karten" · "video" · "anfaenge-planen" · "anfaenge-schreiben"
"""

ABSCHNITTE = [
    {"id": "start", "titel": "Start", "zeit": "Doppelstunde 1", "text": "Die Kinder lernen den Lernweg und Haus Blaugrund kennen.", "schritte": [
        {"titel": "Die Reihe vorstellen",
         "text": "Jedes Kind bekommt den Lernweg. Das Heft liegt ab jetzt bei jeder Übung daneben. Der Überarbeitungstipp aus der Märchenarbeit kommt als Startziel in den Lernbuddy.",
         "zusammen": ["0-1", "0-4"],
         "zweige": [("Erklärvideo, noch nicht zeigen: Es nennt die alte Regel zur Anmeldung.", ["video"])]},
        {"titel": "In Haus Blaugrund ankommen",
         "text": "Die Kinder lesen den Text an der Station. Danach setzt ihr gemeinsam einen Anfang mündlich fort, etwa 10 Minuten. So knüpft ihr an das Weiterschreiben beim Märchen an.",
         "zusammen": ["0-2"], "vorlesen": "anfaenge-planen",
         "zweige": [("Wer vergleichen möchte", ["0-3"])]},
        {"titel": "Zeigen, worauf es hinausläuft",
         "text": "Gelingensnachweise und Probearbeit sind ab der ersten Stunde für alle offen. Die Kinder finden sie an der Arbeitsstation unter „Darauf arbeitest du hin“ und sehen dort auch, wann ein Nachweis geschafft ist.",
         "ansehen": ["2-14", "4-6", "5-1", "5-14"]},
    ]},
    {"id": "etappe-1", "titel": "Etappe 1: Idee und Plan", "zeit": "Doppelstunde 1 bis 3", "text": "Aus Ort, Figur und Ereignis wird eine Idee und daraus ein Schreibplan.", "schritte": [
        {"titel": "Ü1 Die Einleitung", "zeit": "Doppelstunde 1", "text": "Wer, wo und wann? Dazu Heft S. 2.",
         "zusammen": ["1-4", "1-6"], "zweige": [("Zum Vergleichen", ["1-5"])]},
        {"titel": "Trio ziehen, drei Ideen finden", "zeit": "Doppelstunde 1", "text": "Jedes Kind zieht Ort, Figur und Ereignis, notiert drei Ideen und wählt eine. Die Karten gibt es laminiert am Tisch oder digital am iPad.",
         "zusammen": ["1-1", "1-2", "karten"], "weiter": ["1-6"],
         "zweige": [("Wer lieber würfelt", ["1-3"]), ("Für ★★★: eigene Welt", ["6-3"])]},
        {"titel": "Ü2 Der Schlüssel aus Treibholz", "zeit": "Doppelstunde 2", "text": "Die Geschichte wird am iPad gelesen, der Bauplan-Bogen auf Papier ausgefüllt. Für ★ gibt es die Fassung mit Randspalte.",
         "zusammen": ["2-2", "2-3", "2-13"], "zweige": [("Zum Vergleichen", ["2-4"])]},
        {"titel": "Die eigene Geschichte planen", "zeit": "Doppelstunde 2", "text": "Der Schreibplan hat eine Seite und wird in Stichwörtern ausgefüllt.",
         "zusammen": ["2-1", "2-5"], "weiter": ["2-13"],
         "zweige": [("Wer einen Anfang als Übung braucht", ["anfaenge-planen"]), ("Für eine zweite Geschichte", ["2-6"])]},
        {"art": "gn", "titel": "Gelingensnachweis 1", "zeit": "Doppelstunde 3", "text": "Die Kinder schreiben einen Schreibplan zu neuen Karten. Geschafft ist er ab 4 von 5 Punkten.",
         "zusammen": ["2-14"], "zweige": [("Zum Wiederholen mit neuem Material", ["2-15"])]},
    ]},
    {"id": "etappe-2", "titel": "Etappe 2: Spannend und anschaulich erzählen", "zeit": "Doppelstunde 3 bis 5", "text": "Sinne, Zeitlupe und wörtliche Rede machen die Geschichte lebendig.", "schritte": [
        {"titel": "Ü3 Mit allen Sinnen", "zeit": "Doppelstunde 3", "text": "Das farbige Bild vom Gezeitenpfad sehen die Kinder an der Station. Dazu Heft S. 4.",
         "zusammen": ["3-1", "3-2", "3-5"], "zweige": [("Zum Vergleichen", ["3-4"])]},
        {"titel": "Ü4 Erzähle in Zeitlupe", "zeit": "Doppelstunde 4", "text": "Aus drei blassen Sätzen wird eine spannende Szene. Geschrieben wird ins eigene Heft.",
         "zusammen": ["3-3"], "weiter": ["3-1", "3-5", "3-4"]},
        {"titel": "Ü6 Wörtliche Rede", "zeit": "Doppelstunde 4", "text": "Zeichen setzen und ein kurzes Gespräch schreiben. Dazu Heft S. 11.",
         "zusammen": ["4-2", "4-5"],
         "zweige": [("Wer mehr üben will", ["4-1", "4-4"]), ("Zum Vergleichen", ["4-3"])]},
        {"art": "gn", "titel": "Gelingensnachweis 2", "zeit": "Doppelstunde 5", "text": "Die Kinder erzählen eine blasse Stelle spannend und nutzen dabei wörtliche Rede. Geschafft ist er ab 4 von 5 Punkten.",
         "zusammen": ["4-6"], "zweige": [("Zum Wiederholen mit neuem Material", ["4-7"])]},
    ]},
    {"id": "etappe-3", "titel": "Etappe 3: Schreiben und überarbeiten", "zeit": "Doppelstunde 5 bis 6", "text": "Aus dem Plan wird eine ganze Geschichte.", "schritte": [
        {"titel": "Die Geschichte schreiben", "zeit": "Doppelstunde 5", "text": "Der eigene Schreibplan liegt daneben.",
         "zusammen": ["5-12", "5-5"], "weiter": ["2-5"],
         "zweige": [("Für ★: ein Feld für jeden Teil", ["5-13"]), ("Wer einen Anfang geplant hat", ["anfaenge-schreiben"])]},
        {"titel": "Prüfen und Schreibkonferenz", "zeit": "Doppelstunde 6", "text": "Erst prüft jedes Kind selbst, dann beraten sich drei Kinder. Plant etwa 15 Minuten pro Text ein. Wenn die Zeit knapp wird, dann hier.",
         "zusammen": ["5-1", "5-3", "5-4"], "weiter": ["5-12"], "zweige": [("Für eine zweite Geschichte", ["5-2"])]},
        {"art": "gn", "titel": "Gelingensnachweis 3", "zeit": "Doppelstunde 6", "text": "Die überarbeitete Geschichte ist der Nachweis. Ihr prüft nur die Punkte mit ● auf der Checkliste.", "weiter": ["5-1"]},
    ]},
    {"id": "klassenarbeit", "titel": "Klassenarbeit", "zeit": "Doppelstunde 7 und 8", "text": "Die Kinder bekommen drei neue Karten und schreiben daraus eine Geschichte. Das Blaugrund-Heft dürfen sie benutzen.", "schritte": [
        {"titel": "Probearbeit", "zeit": "wenn Zeit ist, vor Termin 1", "text": "Die Aufgabe ist dieselbe wie in der Klassenarbeit, nur mit anderen Karten. Der Rückmeldebogen folgt dem Kompetenzraster.",
         "zusammen": ["5-14"], "weiter": ["0-4"]},
        {"art": "termine", "titel": "Zwei Termine", "text": "",
         "termine": [("Termin 1", "Doppelstunde 7", "Es schreiben alle, die drei Gelingensnachweise geschafft haben. Die anderen üben weiter."),
                     ("Termin 2", "Doppelstunde 8", "Es schreiben alle anderen, auch ohne alle Nachweise. Wer fertig ist, beginnt mit der Wahlzeit.")],
         "weiter": ["0-4"]},
    ]},
    {"id": "wahlzeit", "titel": "Wahlzeit", "zeit": "ab Doppelstunde 8", "text": "Jedes Kind sucht sich etwas aus. Auch eine zweite Geschichte, ein Comic oder ein Hörspiel ist möglich.", "schritte": [
        {"art": "wahl", "titel": "Vier Angebote", "text": "",
         "wahl": [("Ein Geisterwesen erfinden", ["6-1", "6-2"]), ("Den Weg durchs Labyrinth erzählen", ["6-4"]),
                  ("Eine eigene Zauberschule bauen", ["6-3"]), ("Ein Märchen umschreiben", ["6-5"])]},
    ]},
]
