"""Blaugrund-Heft · Hilfe für alle Übungen und die Lernerfolgskontrolle.

Seitenzahlen wie im Gruselheft (unterrichtmitspass), damit die Heftverweise gleich bleiben.
Leihsatz: einmal drucken (Klassensatz), wiederverwenden; zusätzlich digital.
"""


def k(titel, unter):
    return {"t": "kopf", "titel": titel, "unter": unter, "name": False}


S1 = [
    k("Blaugrund-Heft", "Hilfe zum Erzählen. Such dir die Seite, die du brauchst, und leg sie neben dein Heft."),
    {"t": "tab", "breiten": ["10%", "62%", "28%"], "kopf": ["S.", "Thema", "Check"], "zeilen": [
        ["2", "**Erzählformeln** · J-W-A-D-D-A-A", "Runde 1"],
        ["3", "**Checks** · Welcher Check passt zu dir?", ""],
        ["4", "**Sinnecheck** · sehen, hören, fühlen, riechen", "Runde 3"],
        ["5", "**Redewendungen und Vergleiche**", "Runde 3"],
        ["6", "**Verben: Wortfelder** · statt „ging“ und „sagte“", "Runde 2"],
        ["7", "**Verben im Präteritum**", "Runde 1"],
        ["8", "**Adjektive** · Stimmung zeigen", "Runde 2"],
        ["9", "**Nomen mit Artikel** · Figuren, Orte, Dinge", ""],
        ["10", "**Satzanfänge und Bindewörter**", "Runde 2"],
        ["11", "**Wörtliche Rede** · Zeichen setzen", "Runde 1"],
        ["12", "**Rechtschreib-Tipps** · schwierige Wörter", "Runde 1"],
    ]},
    {"t": "p", "text": "Die Checks prüfst du in drei Runden (Seite 3). Runde 1 machen alle."},
    {"t": "kasten", "text": "Für Bannzauber und Geisterkunde. Du darfst das Heft auch in der Arbeit benutzen."},
]

S2 = [
    k("Erzählformeln", "Jemand wollte etwas, aber es gab ein Problem. Dann suchte die Figur eine Lösung, dann wurde es gefährlich. Also …, und am Ende …"),
    {"t": "tab", "breiten": ["11%", "34%", "55%"], "kopf": ["", "Teil", "So kannst du anfangen"], "zeilen": [
        ["**J**", "**Einleitung** · jemand\nWer? Wann? Wo?", "„An einem nebligen Abend im Oktober …“\n„Kurz vor dem Glockenschlag zur Nacht …“"],
        ["**W**", "**Wunsch oder Alltag** · wollte", "„Ida wollte unbedingt wissen, …“\n„Wie jeden Morgen saß Ben im Muschelsaal, …“"],
        ["**A**", "**Problem** · aber\nKündige es an!", "„Plötzlich hörte sie …“\n„Doch dann flackerte das Licht.“"],
        ["**D**", "**Suche** · dann\n2 bis 3 Versuche", "„Vorsichtig schlich er …“\n„Zuerst versuchte sie …, dann …“"],
        ["**D**", "**Höhepunkt** · dann\nin Zeitlupe", "„In diesem Augenblick …“\n„Langsam, ganz langsam …“"],
        ["**A**", "**Lösung** · also\nGelöst oder nicht?", "„Mit letzter Kraft zeichnete sie …“\n„Da begriff er endlich, …“"],
        ["**A**", "**Schluss** · am Ende\nGänsehaut-Satz", "„Seit jener Nacht …“\n„Nur Kompass, der Kater, wusste, …“"],
    ]},
    {"t": "kasten", "text": "Einleitung und Schluss sind **kurz**. Der Hauptteil (A, D, D) ist **lang**. Am längsten ist der Höhepunkt."},
]

S3 = [
    k("Checks", "Prüfe deine Geschichte in Runden. Runde 1 machen alle: Das muss in jeder Geschichte stimmen. Danach machst du sie mit Runde 2 und 3 noch besser."),
    {"t": "raster", "spalten": 1, "felder": [
        {"titel": "Runde 1 · ● Das muss stimmen", "inhalt": [{"t": "check", "items": [
            "Kommen Ort, Figur und Ereignis von den Karten vor?",
            "Sagt die Einleitung wer, wo und wann? {heft:2}",
            "Gibt es ein klares Problem und einen Höhepunkt? {heft:2}",
            "Passt der Schluss zur Geschichte? {heft:2}",
            "Gibt es mindestens eine wörtliche Rede mit richtigen Zeichen? {heft:11}",
            "Stehen alle Verben im Präteritum? {heft:7}",
            "Satzanfänge und Nomen groß, am Satzende ein Zeichen? {heft:12}"]}]},
        {"titel": "Runde 2 · besser erzählen", "inhalt": [{"t": "check", "items": [
            "Treffende Verben statt „ging“ und „sagte“ {heft:6}",
            "Adjektive zeigen die Stimmung. {heft:8}",
            "Die Sätze beginnen verschieden. {heft:10}"]}]},
        {"titel": "Runde 3 · wie ein Profi", "inhalt": [{"t": "check", "items": [
            "Am Höhepunkt mindestens drei Sinne {heft:4}",
            "eine Redewendung oder ein Vergleich {heft:5}",
            "Der Höhepunkt ist in Zeitlupe erzählt und der längste Teil.",
            "Alles passt zusammen und zu den Regeln der Welt."]}]},
    ]},
]

S4 = [
    k("Sinnecheck", "Was sieht, hört, fühlt und riecht die Figur? Am Höhepunkt wirkt deine Geschichte stärker, wenn du mehrere Sinne benutzt."),
    {"t": "raster", "spalten": 2, "felder": [
        {"titel": "sehen", "text": "der blaue Nebel · ein Schatten huschte vorbei · die Kreide glimmte bläulich · das flackernde Leuchtturmlicht"},
        {"titel": "hören", "text": "das Knarren der Dielen · das Flüstern der Bücher · das Heulen des Windes · das Gluckern im Watt"},
        {"titel": "fühlen", "text": "eiskalte Luft im Nacken · zitternde Hände · nasser Sand unter den Füßen · ein Kribbeln im Bauch"},
        {"titel": "riechen", "text": "Salz und Tang · ein modriger Geruch · altes Papier · Kerzenwachs und Tee"},
    ]},
    {"t": "kasten", "titel": "Beispiel", "text": "Die Stufen knarrten. Eiskalte Luft strich über Idas Gesicht. Es roch nach Tang und nassem Stein. Irgendwo tropfte Wasser."},
]

S5 = [
    k("Redewendungen und Vergleiche", "Eine Redewendung ist eine feste Wortgruppe mit besonderer Bedeutung. Sie macht deine Geschichte bildhaft."),
    {"t": "tab", "breiten": ["33%", "27%", "40%"], "kopf": ["Redewendung", "Bedeutung", "Beispiel"], "zeilen": [
        ["das Blut gefriert in den Adern", "man erschrickt furchtbar", "Ihm gefror das Blut in den Adern."],
        ["die Haare stehen zu Berge", "man hat große Angst", "Ihr standen die Haare zu Berge."],
        ["ein Schauer läuft über den Rücken", "man gruselt sich", "Ein Schauer lief ihm über den Rücken."],
        ["zu Stein erstarren", "man kann sich vor Angst nicht bewegen", "Noor erstarrte zu Stein."],
        ["der Atem stockt", "man hält vor Schreck die Luft an", "Ida stockte der Atem."],
        ["das Herz rutscht in die Hose", "plötzlich hat man keinen Mut mehr", "Bens Herz rutschte in die Hose."],
        ["wie vom Erdboden verschluckt", "spurlos verschwunden", "Der Kater war wie vom Erdboden verschluckt."],
    ]},
    {"t": "kasten", "titel": "Vergleiche mit „wie“", "text": "kalt wie Eis · blass wie der Nebel · still wie ein Grab · dunkel wie die Nacht · das Herz klopfte wie ein Hammer · leise wie eine Katze"},
]

S6 = [
    k("Verben: Wortfelder", "Ein Wortfeld sind Wörter mit ähnlicher Bedeutung. Damit wird deine Sprache abwechslungsreich."),
    {"t": "raster", "spalten": 2, "felder": [
        {"titel": "statt sagen", "text": "flüstern, hauchen, murmeln, wispern\nrufen, schreien, kreischen, brüllen\nfragen, antworten, stottern"},
        {"titel": "statt gehen", "text": "schleichen, tappen, kriechen, waten\nrennen, fliehen, stürmen, hetzen\nstolpern, taumeln, klettern"},
        {"titel": "statt sehen", "text": "starren, spähen, beobachten, blinzeln\nentdecken, erkennen, bemerken"},
        {"titel": "Zauberverben", "text": "bannen, zeichnen, beschwören, versiegeln\nleuchten, glimmen, flackern, funkeln\nverwandeln, schrumpfen, verschwinden"},
        {"titel": "Geisterverben", "text": "spuken, schweben, lauern, wandern\nseufzen, wimmern, rascheln, knarren\nzittern, sich verstecken, erstarren"},
        {"titel": "Beispiel", "text": "statt „Er ging in die Grotte.“\n→ „Er **schlich** in die Grotte.“"},
    ]},
]

S7 = [
    k("Verben im Präteritum", "Geschichten schreibst du im Präteritum, der schriftlichen Vergangenheit. Die ganze Liste findest du an der Station (Verbliste)."),
    {"t": "h", "text": "regelmäßig: Endung -te"},
    {"t": "tab", "breiten": ["30%", "35%", "35%"], "kopf": ["Grundform", "Präsens", "Präteritum"], "zeilen": [
        ["spuken", "es spukt", "es spukte"], ["flüstern", "sie flüstert", "sie flüsterte"],
        ["bannen", "er bannt", "er bannte"], ["leuchten", "es leuchtet", "es leuchtete"]]},
    {"t": "h", "text": "unregelmäßig: Der Wortstamm ändert sich"},
    {"t": "tab", "breiten": ["30%", "35%", "35%"], "kopf": ["Grundform", "Präsens", "Präteritum"], "zeilen": [
        ["schleichen", "er schleicht", "er schlich"], ["kriechen", "sie kriecht", "sie kroch"],
        ["verschwinden", "es verschwindet", "es verschwand"], ["erscheinen", "er erscheint", "er erschien"],
        ["sehen", "sie sieht", "sie sah"]]},
    {"t": "kasten", "text": "**Tipp:** Lies deinen Text leise. Klingt ein Satz nach „jetzt“? Dann steht das Verb noch im Präsens."},
]

S8 = [
    k("Adjektive", "Adjektive (Wiewörter) zeigen, wie etwas ist. Sie machen Stimmung. Du schreibst sie klein."),
    {"t": "raster", "spalten": 2, "felder": [
        {"titel": "Figuren", "text": "blass, durchscheinend, brummig, mutig, neugierig, ängstlich"},
        {"titel": "Orte", "text": "düster, neblig, verlassen, modrig, eisig, verwinkelt"},
        {"titel": "Dinge", "text": "rostig, uralt, verstaubt, glitzernd, verzaubert, versiegelt"},
        {"titel": "Gefühle", "text": "ängstlich, entsetzt, erleichtert, aufgeregt, verwirrt"},
    ]},
    {"t": "kasten", "titel": "Endung vor dem Nomen", "text": "der **düstere** Gang · eine **rostige** Tür · das **flackernde** Licht · die **uralten** Bücher"},
]

S9 = [
    k("Nomen mit Artikel", "Nomen schreibst du groß. Der Artikel (der, die, das) steht davor. Dahinter steht die Mehrzahl."),
    {"t": "raster", "spalten": 2, "felder": [
        {"titel": "Figuren", "text": "der Geist – die Geister\ndie Wächterin – die Wächterinnen\nder Kater – die Kater"},
        {"titel": "Orte", "text": "der Turm – die Türme\ndie Grotte – die Grotten\ndas Gewächshaus – die Gewächshäuser"},
        {"titel": "Dinge", "text": "die Kreide – die Kreiden\nder Schlüssel – die Schlüssel\ndas Zeichen – die Zeichen"},
        {"titel": "Natur", "text": "die Möwe – die Möwen\ndie Welle – die Wellen\nder Nebel (keine Mehrzahl)"},
    ]},
    {"t": "kasten", "text": "**Probe:** Kannst du „der“, „die“ oder „das“ davorsetzen? Dann ist es ein Nomen und wird großgeschrieben: das Flüstern, die Angst, das Dunkel."},
]

S10 = [
    k("Satzanfänge und Bindewörter", "Beginne nicht jeden Satz mit „Dann“ oder „Er“."),
    {"t": "raster", "spalten": 1, "felder": [
        {"titel": "Satzanfänge", "text": "Einleitung: An einem … Abend · Kurz vor … · Am ersten Tag …\nHauptteil: Plötzlich · Auf einmal · Kurz darauf · Im selben Moment · Vorsichtig\nSchluss: Am Ende · Seit jener Nacht · Zuletzt"},
    ]},
    {"t": "h", "text": "Bindewörter (Konjunktionen)"},
    {"t": "p", "text": "Ein Bindewort verbindet zwei Sätze. Vor dem Bindewort steht ein **Komma**."},
    {"t": "tab", "breiten": ["62%", "38%"], "kopf": ["Beispiel", "Frage"], "zeilen": [
        ["Ida zitterte, **weil** es so kalt war.", "warum?"],
        ["Er rannte los, **als** er das Seufzen hörte.", "wann?"],
        ["Sie ging weiter, **obwohl** sie Angst hatte.", "trotzdem?"],
        ["Er versteckte sich, **damit** niemand ihn sah.", "wozu?"],
        ["Noor las, **während** Ben Wache hielt.", "gleichzeitig?"],
    ]},
    {"t": "kasten", "text": "Mit **und** kannst du zwei Sätze ohne Komma verbinden: Er öffnete die Tür und stieg die Treppe hinab."},
]

S11 = [
    k("Wörtliche Rede", "Wenn jemand in deiner Geschichte spricht, setzt du seine Worte in Anführungszeichen."),
    {"t": "kasten", "titel": "Anführungszeichen", "text": "unten wie eine 99, oben wie eine 66:  „ … “"},
    {"t": "tab", "breiten": ["32%", "68%"], "zeilen": [
        ["**Begleitsatz vorn**", "Herr Knarr brummte: „Ihr seid spät.“\nNach dem Doppelpunkt schreibst du groß."],
        ["**Begleitsatz hinten**", "„Wer ist da?“, flüsterte Noor.\nNach der Rede: Komma, dann klein weiter."],
        ["**Begleitsatz in der Mitte**", "„Das ist“, murmelte Ben, „bestimmt nur der Wind.“"],
    ]},
    {"t": "kasten", "titel": "Abwechslungsreich statt „sagte“", "text": "flüsterte · rief · hauchte · murmelte · brummte · stotterte · keuchte · fragte {heft:6}"},
    {"t": "kasten", "text": "**Tipp:** Wörtliche Rede macht Figuren lebendig. Ein Satz pro Figur reicht oft schon."},
]

S12 = [
    k("Rechtschreib-Tipps", "Diese Wörter kommen oft in Blaugrund-Geschichten vor. Achte auf die schwierigen Stellen."),
    {"t": "raster", "spalten": 1, "felder": [
        {"titel": "doppelte Konsonanten", "text": "das **Schloss** · der **Kessel** · die **Stimme** · die **Treppe** · **plötzlich** · **schnell**"},
        {"titel": "lang gesprochen (ie, ee, h)", "text": "die **Wiese** · **schien** · das **Meer** · der **Seevogel** · **ziehen** · die **Uhr**"},
        {"titel": "Verlängern: Wie endet es?", "text": "der Wind – die Winde (**d**) · der Weg – die Wege (**g**) · der Strand – die Strände (**d**) · gelb – die gelbe Kreide (**b**)"},
        {"titel": "ä oder e? Verwandtes Wort", "text": "die Gänsehaut – die Gans · kälter – kalt · die Wächterin – wachen"},
        {"titel": "Merkwörter", "text": "das Gespenst · der Leuchtturm · die Sturmflut · die Bibliothek · das Ungeheuer · ziemlich · vielleicht"},
    ]},
]

HEFT = {
    "id": "0-4", "titel": "Blaugrund-Heft", "paket": 0, "art": "L", "digital": True, "stueck": "klasse",
    "format": "A5", "groesse": 11.5, "hinweis": "Broschüre: A4 quer, beidseitig über die kurze Kante, falten, heften; Klassensatz, auch für die LEK",
    "seiten": [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12],
}

MATERIAL = [HEFT]
