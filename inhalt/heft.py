"""Blaugrund-Heft · Hilfe für alle Übungen und die Lernerfolgskontrolle.

Seitenzahlen wie im Gruselheft (unterrichtmitspass), damit die Heftverweise gleich bleiben.
Leihsatz: einmal drucken (Klassensatz), wiederverwenden; zusätzlich digital.
"""


def k(titel, unter):
    return {"t": "kopf", "titel": titel, "unter": unter, "name": False}


S1 = [
    k("Blaugrund-Heft", "Hilfe zum Erzählen. Such dir die Seite, die du brauchst, und leg sie neben dein Heft."),
    {"t": "tab", "breiten": ["10%", "62%", "28%"], "kopf": ["S.", "Thema", "Stufe"], "zeilen": [
        ["2", "**Erzählformeln** · J-W-A-D-D-A-A", ""],
        ["3", "**Checks** · Welcher Check passt zu dir?", ""],
        ["4", "**Sinnecheck** · sehen, hören, fühlen, riechen", "Stufe 3"],
        ["5", "**Redewendungen und Vergleiche**", "Stufe 3"],
        ["6", "**Verben: Wortfelder** · statt „ging“ und „sagte“", "Stufe 2"],
        ["7", "**Verben im Präteritum**", "Stufe 1"],
        ["8", "**Adjektive** · Stimmung zeigen", "Stufe 2"],
        ["9", "**Nomen mit Artikel** · Figuren, Orte, Dinge", ""],
        ["10", "**Satzanfänge und Bindewörter**", "Stufe 2"],
        ["11", "**Wörtliche Rede** · Zeichen setzen", "Stufe 2"],
        ["12", "**Rechtschreib-Tipps** · schwierige Wörter", "Stufe 1"],
    ]},
    {"t": "p", "text": "Stufe 1 = Einsteiger · Stufe 2 = Fortgeschrittene · Stufe 3 = Profis (Seite 3)"},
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
    k("Checks", "Mit den Checks machst du deine Geschichte besser. Starte mit Stufe 1. Wenn du fertig bist, nimm Stufe 2 und dann Stufe 3."),
    {"t": "raster", "spalten": 1, "felder": [
        {"titel": "Stufe 1 · Einsteiger", "inhalt": [{"t": "check", "items": [
            "Präteritum-Check: Stehen alle Verben in der Vergangenheit? {heft:7}",
            "Rechtschreib-Check: Sind Nomen groß? Stimmen die schwierigen Wörter? {heft:12}"]}]},
        {"titel": "Stufe 2 · Fortgeschrittene", "inhalt": [{"t": "check", "items": [
            "Verben-Check: Statt „ging“ und „sagte“ ein treffendes Verb {heft:6}",
            "Adjektiv-Check: Zeigen Adjektive die Stimmung? {heft:8}",
            "Satzanfang-Check: Beginnen die Sätze verschieden? {heft:10}",
            "Check wörtliche Rede: Stimmen die Zeichen? {heft:11}"]}]},
        {"titel": "Stufe 3 · Profis", "inhalt": [{"t": "check", "items": [
            "Sinnecheck: Am Höhepunkt mindestens drei Sinne {heft:4}",
            "Redewendungs-Check: mindestens eine Redewendung oder ein Vergleich {heft:5}",
            "Zeitlupen-Check: Ist der Höhepunkt der längste Teil?",
            "Logik-Check: Versteht man ohne Erklärung, wo, wer und was das Problem ist? Passt alles zu den Regeln der Welt?"]}]},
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
