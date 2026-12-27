"""Paket 2 · Die Handlung planen (K2)."""

BOGEN_SVG = """<svg viewBox="0 0 700 190" style="width:100%;height:auto;margin:1mm 0 2mm" font-family="Andika" font-size="17">
<polyline points="20,170 110,150 200,128 300,98 410,62 520,22 600,96 680,150" fill="none" stroke="#111" stroke-width="3"/>
<g font-weight="700" font-size="20" text-anchor="middle">
<circle cx="20" cy="170" r="15" fill="#fff" stroke="#111" stroke-width="2"/><text x="20" y="177">J</text>
<circle cx="110" cy="150" r="15" fill="#fff" stroke="#111" stroke-width="2"/><text x="110" y="157">W</text>
<circle cx="200" cy="128" r="15" fill="#fff" stroke="#111" stroke-width="2"/><text x="200" y="135">A</text>
<circle cx="350" cy="82" r="15" fill="#fff" stroke="#111" stroke-width="2"/><text x="350" y="89">D</text>
<circle cx="520" cy="22" r="17" fill="#fff" stroke="#111" stroke-width="3"/><text x="520" y="29">D</text>
<circle cx="600" cy="96" r="15" fill="#fff" stroke="#111" stroke-width="2"/><text x="600" y="103">A</text>
<circle cx="680" cy="150" r="15" fill="#fff" stroke="#111" stroke-width="2"/><text x="680" y="157">A</text></g>
<g text-anchor="middle"><text x="40" y="140">Einleitung</text><text x="110" y="185">Wunsch</text><text x="225" y="165">Problem</text>
<text x="350" y="125">Suche</text><text x="455" y="30">Höhepunkt</text><text x="640" y="80">Lösung</text><text x="660" y="185">Schluss</text></g>
<text x="300" y="185" font-size="16">die Spannung steigt →</text></svg>"""

MERKBLATT = {
    "id": "2-1", "titel": "Merkblatt: Spannungsbogen", "paket": 2, "art": "D",
    "seiten": [[
        {"t": "kopf", "titel": "Merkblatt: Spannungsbogen", "name": False,
         "unter": "Ich kann meine Geschichte so planen, dass sie auf einen Höhepunkt zuläuft."},
        {"t": "p", "text": "Den Bogen kennst du aus dem Märchen: **J-W-A-D-D-A-A**. Er gilt auch in Haus Blaugrund."},
        {"t": "html", "html": BOGEN_SVG},
        {"t": "tab", "breiten": ["7%", "25%", "68%"], "kopf": ["", "Teil", "Frage und Beispiel"], "zeilen": [
            ["**J**", "**Einleitung** · jemand · kurz", "Wer? Wann? Wo? · Emre sitzt an einem nebligen Abend im Muschelsaal."],
            ["**W**", "**Wunsch oder Alltag** · wollte", "Was will die Figur? · Er will herausfinden, welche Tür sein Schlüssel öffnet."],
            ["**A**", "**Problem** · aber", "Was kommt dazwischen? Kündige es an! · Eine Tür, die gestern noch nicht da war. Und Regel 7 verbietet, sie zu öffnen."],
            ["**D**", "**Suche** · dann", "Wie sucht die Figur nach einer Lösung? 2 bis 3 Versuche, jedes Mal spannender. · klopfen, Kreide prüfen, aufschließen"],
            ["**D**", "**Höhepunkt** · dann · lang", "Wo wird es richtig gefährlich? In Zeitlupe, mit allen Sinnen. · Hinter der Tür steht eine blasse Gestalt."],
            ["**A**", "**Lösung** · also", "Wird das Problem gelöst, oder nicht? Durch Zauber, Mut, Klugheit oder Mitgefühl. · Emre gibt den Schlüssel zurück."],
            ["**A**", "**Schluss** · am Ende · kurz", "Wie geht es aus? Ein Gänsehaut-Satz. · Nachts hört man manchmal ein leises Klicken."],
        ]},
        {"t": "kasten", "titel": "Neu gegenüber dem Märchen", "text": "Du brauchst keine Belohnung und keine Strafe. Das Ende darf **gut, schlecht, offen oder überraschend** sein, wenn es zur Handlung passt. Die **Regeln** von Haus Blaugrund sind gute Problem-Macher: Wer gegen eine Regel verstößt, hat ein Problem."},
    ]],
}

R = "__"  # Redewendung/Vergleich unterstreichen

MUSTER = {
    "id": "2-2", "titel": "Ü2 Der Schlüssel aus Treibholz", "paket": 2, "art": "D", "groesse": 13,
    "seiten": [[
        {"t": "kopf", "nr": "Ü2", "titel": "Der Schlüssel aus Treibholz", "name": False,
         "unter": "Lies die Geschichte. Links siehst du, welcher Teil des Spannungsbogens das ist. Unterstrichen: Redewendung oder Vergleich."},
        {"t": "rand", "zeilen": [
            ["**J · Einleitung**\nWer? Emre\nWann? Donnerstagabend im November\nWo? Muschelsaal",
             "An einem nebligen Donnerstagabend im November saß Emre im Muschelsaal und trank seinen dritten Becher Tee. Draußen heulte der Wind um die Türme von Haus Blaugrund."],
            ["**W · Wunsch**\nEmre will wissen, welche Tür sein Schlüssel öffnet.\nwörtliche Rede",
             "In seiner Hosentasche steckte der Schlüssel aus Treibholz, den er im Sommer am Strand gefunden hatte. Seit Monaten probierte Emre ihn an jeder Tür aus, aber keine passte. „Irgendwo musst du doch hingehören“, murmelte er. Heute wollte er es endlich herausfinden."],
            ["**A · Problem**\neine neue Tür und Regel 7\nAnkündigung: Der Schlüssel wird warm.",
             f"Als die Glocke zur Nacht schlug, lief Emre die Wendeltreppe zum Schlafturm hinauf. Auf halber Höhe blieb er stehen. In der Wand war eine schmale, graue Tür. {R}Ihm stockte der Atem.{R} Gestern war hier noch keine Tür gewesen! Emre kannte die Hausregel genau: Öffne keine Tür, die gestern noch nicht da war. Doch der Schlüssel in seiner Tasche wurde plötzlich warm."],
            ["**D · Suche**\nVersuch 1: klopfen\nVersuch 2: Leuchtkreide\nVersuch 3: aufschließen",
             "Zuerst klopfte Emre leise. Nichts. Dann hielt er seine Leuchtkreide an das Schlüsselloch. Sie glimmte bläulich. „Ein Geist“, flüsterte er. Sollte er Herrn Knarr holen? Aber der würde ihm nur den Schlüssel wegnehmen. Also steckte Emre ihn ins Schloss. Er passte."],
        ]},
    ], [
        {"t": "rand", "zeilen": [
            ["**D · Höhepunkt** · lang\nZeitlupe: Schritt für Schritt\nSinne: sehen, fühlen, riechen\nAngst am Körper: Herz, Füße",
             f"Langsam drehte Emre den Schlüssel. Klick. Die Tür schwang auf. Eisige Luft strömte heraus, und es roch nach Salz und nassem Holz. Vor ihm lag kein Zimmer, sondern ein schmaler Steg über dunklem Wasser. Am Ende des Stegs stand eine blasse Gestalt, {R}durchsichtig wie Nebel{R}. Sie hob langsam die Hand und zeigte auf Emre. {R}Sein Herz klopfte wie ein Hammer.{R} Er wollte weglaufen, doch seine Füße bewegten sich nicht. „Wer … wer bist du?“, stotterte er."],
            ["**A · Lösung**\nnicht durch Zauber, sondern durch Mitgefühl",
             "Die Gestalt antwortete nicht. Sie zeigte nur auf den Schlüssel in Emres Hand. Da begriff er: Der Schlüssel gehörte ihr. Mit zitternden Fingern legte er ihn auf den Steg. Die Gestalt lächelte, nahm den Schlüssel und löste sich im Nebel auf. Mit einem dumpfen Knall fiel die Tür ins Schloss."],
            ["**A · Schluss** · kurz\nOrt vom Anfang: die Treppe\nGänsehaut-Satz: ein Geräusch",
             "Am nächsten Morgen war die Tür verschwunden. Emre erzählte niemandem davon. Doch wenn er nachts die Wendeltreppe hinaufstieg, hörte er manchmal ein leises Klicken, als würde jemand einen Schlüssel umdrehen."],
        ]},
        {"t": "kasten", "stil": "grau", "titel": "Wörter", "text": "**Treibholz:** Holz, das das Meer an den Strand gespült hat · **Wendeltreppe:** Treppe, die sich im Kreis nach oben dreht · **Steg:** schmaler Weg aus Brettern über dem Wasser"},
    ]],
}

# Fassung ohne Randspalte für ★★ und ★★★
_absaetze = [z[1] for seite in MUSTER["seiten"] for b in seite if b["t"] == "rand" for z in b["zeilen"]]
MUSTER["seiten"] = [
    [dict(MUSTER["seiten"][0][0], unter="★ Fassung mit Randspalte: Links siehst du, welcher Teil des Spannungsbogens das ist. Unterstrichen: Redewendung oder Vergleich.")]
    + MUSTER["seiten"][0][1:],
    MUSTER["seiten"][1],
    [{"t": "kopf", "nr": "Ü2", "titel": "Der Schlüssel aus Treibholz", "name": False,
      "unter": "★★ und ★★★ Fassung ohne Randspalte: Finde die Teile des Spannungsbogens selbst."}]
    + [{"t": "p", "cls": "absatz", "text": t.replace("__", "")} for t in _absaetze[:4]],
    [{"t": "p", "cls": "absatz", "text": t.replace("__", "")} for t in _absaetze[4:]]
    + [MUSTER["seiten"][1][-1]],
]
MUSTER["css"] = ".absatz{line-height:1.6;margin-bottom:3.5mm}"

BAUPLAN = {
    "id": "2-3", "titel": "Ü2 Bauplan-Bogen", "paket": 2, "art": "K",
    "seiten": [[
        {"t": "kopf", "nr": "Ü2", "titel": "Bauplan-Bogen: Der Schlüssel aus Treibholz"},
        {"t": "stufe"},
        {"t": "auf", "nr": "1", "text": "Lies die Geschichte an der Station. Schreibe zu jedem Teil Stichwörter auf. Keine ganzen Sätze."},
        {"t": "tab", "breiten": ["8%", "27%", "65%"], "kopf": ["", "Teil", "Stichwörter"], "zeilenhoehe": 16, "zeilen": [
            ["**J**", "Einleitung\nWer? Wann? Wo?", ""], ["**W**", "Wunsch", ""], ["**A**", "Problem\nWie wird es angekündigt?", ""],
            ["**D**", "Suche\nWelche Versuche?", ""], ["**D**", "Höhepunkt", ""], ["**A**", "Lösung", ""], ["**A**", "Schluss", ""]]},
        {"t": "auf", "nr": "2", "text": "Schreibe zwei Redewendungen oder Vergleiche aus der Geschichte ab. {heft:5}"},
        {"t": "linien", "n": 2},
        {"t": "auf", "nr": "3", "text": "Wie wird das Problem gelöst? Kreuze an und begründe in einem Satz.\n○ mit Zauber   ○ mit Mut   ○ mit Klugheit   ○ mit Mitgefühl"},
        {"t": "linien", "n": 2},
    ]],
}

LOES_UE2 = {
    "id": "2-4", "titel": "Lösung Ü2 Bauplan-Bogen", "paket": 2, "art": "D",
    "seiten": [[
        {"t": "kopf", "titel": "Lösung Ü2 · Bauplan-Bogen", "name": False, "unter": "Andere passende Stichwörter sind richtig."},
        {"t": "tab", "breiten": ["8%", "22%", "70%"], "zeilen": [
            ["J", "Einleitung", "Emre · Donnerstagabend im November, neblig · Muschelsaal, Tee"],
            ["W", "Wunsch", "will herausfinden, welche Tür der Schlüssel aus Treibholz öffnet"],
            ["A", "Problem", "neue graue Tür an der Wendeltreppe · Regel 7 · Ankündigung: Der Schlüssel wird warm."],
            ["D", "Suche", "klopft · hält Leuchtkreide ans Schlüsselloch, sie glimmt (Geist!) · überlegt, Herrn Knarr zu holen · schließt auf"],
            ["D", "Höhepunkt", "Tür geht auf · eisige Luft, Salzgeruch · Steg über dunklem Wasser · blasse Gestalt zeigt auf Emre · Füße bewegen sich nicht"],
            ["A", "Lösung", "Emre versteht: Der Schlüssel gehört der Gestalt. Er gibt ihn zurück, sie verschwindet."],
            ["A", "Schluss", "Tür ist weg · Emre schweigt · nachts ein leises Klicken an der Treppe"]]},
        {"t": "p", "text": "**Aufgabe 2:** Ihm stockte der Atem. · durchsichtig wie Nebel · Sein Herz klopfte wie ein Hammer."},
        {"t": "p", "text": "**Aufgabe 3:** mit Mitgefühl (auch: Klugheit). Emre versteht, dass der Schlüssel der Gestalt gehört, und gibt ihn zurück. Er zaubert nicht."},
    ]],
}


def planteil(b, name, frage, checks, linien):
    return {"buchstabe": b, "name": name, "frage": frage, "checks": checks, "linien": linien}


SCHREIBPLAN = {
    "id": "2-5", "titel": "Schreibplan", "paket": 2, "art": "K",
    "hinweis": "eine Kopie pro Kind; weitere im Bedarfsstapel (2-6)",
    "seiten": [[
        {"t": "kopf", "titel": "Mein Schreibplan · Ideen sammeln", "unter": "Titel: ______________________________   ○ ★   ○ ★★   ○ ★★★"},
        {"t": "p", "text": "Schreibe **Stichwörter**, keine ganzen Sätze."},
        {"t": "raster", "spalten": 3, "h": 26, "felder": [
            {"titel": "A · Ort", "text": "Was weiß ich? Was ist unheimlich?"},
            {"titel": "B · Figur", "text": "Stärke, Schwäche, Geheimnis"},
            {"titel": "C · Ereignis", "text": "Das ist mein Problem."}]},
        {"t": "tab", "breiten": ["7%", "28%", "65%"], "zeilenhoehe": 15, "zeilen": [
            ["**J**", "Einleitung\nWer? Wann? Wo?", ""], ["**W**", "Wunsch: Was will die Figur?", ""],
            ["**A**", "Problem: Was kommt dazwischen? Wie kündigt es sich an?", ""],
            ["**D**", "Suche: 2 bis 3 Versuche", ""], ["**D**", "Höhepunkt: Was sieht, hört, fühlt die Figur?", ""],
            ["**A**", "Lösung: gelöst oder nicht? Wie?", ""], ["**A**", "Schluss: Gänsehaut-Satz", ""]]},
        {"t": "p", "text": "**Meine Wörter** · Ergänze sie in Etappe 2."},
        {"t": "tab", "breiten": ["25%", "25%", "25%", "25%"], "kopf": ["Sinne {heft:4}", "Redewendungen {heft:5}", "Verben {heft:6}", "Adjektive {heft:8}"], "leer": 1, "leerhoehe": 18},
    ]],
}

# Schreibrahmen: gehört in Etappe 3, weil Zeitlupe, Sinne und wörtliche Rede erst in Etappe 2 geübt werden.
SCHREIBRAHMEN = {
    "id": "5-13", "titel": "Schreibrahmen", "paket": 5, "art": "B", "stueck": 10,
    "hinweis": "Schreibhilfe für ★: ein Feld für jeden Teil des Schreibplans",
    "seiten": [[
        {"t": "kopf", "titel": "Mein Schreibrahmen · Teil 1", "unter": "Lege deinen Schreibplan daneben. Nutze mindestens eine Redewendung oder einen Vergleich mit „wie“."},
        {"t": "plan", "teile": [
            planteil("J", "Einleitung · kurz", "Wer? Wann? Wo?", ["2 bis 4 Sätze", "Figur, Ort, Zeit", "Adjektiv zeigt Stimmung {heft:8}"], 6),
            planteil("W", "Wunsch · kurz", "Was will die Figur?", ["1 bis 2 Sätze", "Wunsch durch Handlung oder wörtliche Rede", "Präteritum {heft:7}"], 5),
            planteil("A", "Problem", "Was kommt dazwischen?", ["genau ein Problem", "ankündigen: Geräusch, Kälte, Licht", "Sinnecheck {heft:4}"], 11),
        ]},
    ], [
        {"t": "kopf", "titel": "Mein Schreibrahmen · Teil 2", "name": False},
        {"t": "plan", "teile": [
            planteil("D", "Suche", "Wie sucht die Figur eine Lösung?", ["2 bis 3 Versuche, jedes Mal spannender", "wörtliche Rede {heft:11}", "Gruselverben, Zauberverben {heft:6}"], 7),
            planteil("D", "Höhepunkt · lang", "Wo wird es gefährlich?", ["Zeitlupe: kurze Sätze", "Angst am Körper", "mindestens 3 Sinne {heft:4}"], 9),
            planteil("A", "Lösung", "Gelöst oder nicht?", ["Zauber, Mut, Klugheit oder Mitgefühl", "passt zu den Regeln"], 4),
            planteil("A", "Schluss · kurz", "Wie endet es?", ["Gänsehaut-Satz", "Ort oder Figur vom Anfang"], 4),
        ]},
    ]],
}

SCHREIBPLAN_B = dict(SCHREIBPLAN, id="2-6", titel="Schreibplan (Nachschub)", art="B", stueck=10,
                     hinweis="für die zweite Geschichte und für Probeläufe")

# ----------------------------------------------------------------- sechs Anfänge (★-Weg)
ANFAENGE = [
    {"nr": 1, "kurz": "Kreide", "titel": "Die verschwundene Kreide", "richtung": "Bannzauber",
     "text": "Am Montagmorgen griff Ida in ihre Tasche und erschrak. Ihre Leuchtkreide war noch da, aber alle anderen in der Klasse hatten ihre verloren. Über Nacht waren sämtliche Kreiden aus dem Schlafturm verschwunden. Heute war die erste Prüfung in Bannzeichen. „Ohne Kreide kann niemand zaubern“, sagte Noor leise. Ida wollte ihrer Klasse unbedingt helfen. Da entdeckte sie auf dem Fensterbrett eine Spur aus bläulichem Staub. Sie führte hinaus in den Nebel …",
     "w": "Was wollte Ida tun?", "fragen": ["Wer hat die Kreiden genommen? Warum? Wohin führt die Spur?",
                                          "Was tut Ida? 2 bis 3 Versuche: der Spur folgen, Noor fragen, ein Bannzeichen zeichnen …",
                                          "Wo wird es gefährlich? Was sieht, hört und fühlt Ida?",
                                          "Bekommt die Klasse ihre Kreiden zurück? Wie?", "Wie endet es? Was ist mit Idas Kreide?"]},
    {"nr": 2, "kurz": "Wetterglas", "titel": "Das Wetterglas", "richtung": "Bannzauber",
     "text": "Am freien Nachmittag sollte Ben im Unterrichtsraum für Wetterzauber nur schnell die Fenster schließen. Auf dem Pult stand das Wetterglas. Darin schwebten kleine Wolken. Ben wusste, dass man es nicht schütteln durfte. Aber er wollte so gern einmal Schnee sehen, mitten im September. Er nahm das Glas und schüttelte es ein kleines bisschen. Draußen wurde es sofort dunkel, und am Horizont türmte sich eine schwarze Wolkenwand auf …",
     "w": "Was wollte Ben?", "fragen": ["Was macht der Sturm? Wer ist gerade draußen im Watt?",
                                       "Wie versucht Ben, den Sturm zu stoppen? Wen fragt er um Hilfe?",
                                       "Wo wird es richtig gefährlich? Was hört und fühlt Ben im Sturm?",
                                       "Wird der Sturm gestoppt? Wie?", "Wie endet es? Was passiert mit dem Wetterglas?"]},
    {"nr": 3, "kurz": "Tür", "titel": "Die Tür im Schlafturm", "richtung": "Bannzauber oder Geisterkunde",
     "text": "Im obersten Flur des Schlafturms gab es eine zugemauerte Tür. Jede Nacht hörte Noor dahinter leise Schritte. Heute wollte sie herausfinden, wer dort herumlief. Als alle schliefen, schlich sie im Schlafanzug zum Ende des Flurs. Ihre Taschenlampe zitterte in ihrer Hand. Doch als sie ankam, war die Mauer verschwunden. Die Tür stand einen Spalt breit offen, und dahinter flackerte ein bläuliches Licht …",
     "w": "Was wollte Noor herausfinden?", "fragen": ["Was ist hinter der Tür? Wer läuft dort nachts herum?",
                                                     "Was tut Noor? Geht sie hinein, holt sie Ida, liest sie in einem Buch nach?",
                                                     "Wo wird es gefährlich? Was sieht und hört Noor?",
                                                     "Wird das Rätsel gelöst? Wie?", "Wie endet es? Ist die Tür am Morgen noch da?"]},
    {"nr": 4, "kurz": "Nebelkind", "titel": "Das Nebelkind", "richtung": "Geisterkunde",
     "text": "Bei Ebbe lief Emre über den Gezeitenpfad zurück nach Blaugrund. Er hatte bei Wiebke zu lange Rosinenbrötchen gegessen, und die Flut kam bald. Plötzlich zog dichter, blauer Nebel auf. Emre konnte seine eigenen Stiefel kaum noch sehen. Da stand vor ihm auf dem Pfad ein blasses Kind. Es war durchsichtig wie Nebel. Es sagte nichts. Es hob nur die Hand und zeigte nach links, weg vom Pfad, hinaus ins Watt …",
     "w": "Was wollte Emre?", "fragen": ["Was will das Nebelkind? Ist es eine Falle oder eine Warnung?",
                                        "Was tut Emre? Folgt er dem Kind, läuft er weiter, ruft er um Hilfe?",
                                        "Wo wird es gefährlich? Was hört und fühlt Emre, als das Wasser kommt?",
                                        "Kommt Emre rechtzeitig an? Was findet er?", "Wie endet es? Sieht er das Nebelkind wieder?"]},
    {"nr": 5, "kurz": "Muschel", "titel": "Die Stimme in der Muschel", "richtung": "Geisterkunde",
     "text": "Beim Abendessen im Muschelsaal war es laut wie immer. Ben erzählte einen Witz, und alle lachten. Da hörte er ganz leise seinen Namen. Er drehte sich um, aber hinter ihm war niemand. „Ben“, flüsterte es wieder. Die Stimme kam aus der Wand. Eine große, weiße Muschel leuchtete schwach. Ben wollte wissen, wer da rief. Er legte sein Ohr an die Muschel. Was er hörte, ließ ihn zu Stein erstarren …",
     "w": "Was wollte Ben?", "fragen": ["Was hört Ben in der Muschel? Wer ruft ihn und warum?",
                                       "Was tut Ben? Fragt er den Kapitän, erzählt er es Ida, geht er der Stimme nach?",
                                       "Wo wird es gefährlich? Was sieht, hört und fühlt Ben?",
                                       "Wird das Rätsel gelöst?", "Wie endet es? Ruft die Muschel noch einmal?"]},
    {"nr": 6, "kurz": "Kapitän", "titel": "Der Kapitän ohne Tee", "richtung": "Geisterkunde",
     "text": "Jeden Morgen saß der Kapitän, der freundliche Seemannsgeist, am Ende der langen Tafel im Muschelsaal und wollte Tee trinken. Heute war sein Platz leer. Auf dem Boden glänzten nasse Fußspuren. Sie führten aus dem Saal hinaus und die Kellertreppe hinunter, in Richtung Tropfsteingrotte. Ida und Noor sahen sich an. Sie wollten wissen, was mit ihrem Freund passiert war. Doch in einer Stunde kam die Flut …",
     "w": "Was wollten Ida und Noor?", "fragen": ["Warum ist der Kapitän verschwunden? Wer oder was hat ihn gerufen?",
                                                 "Was tun Ida und Noor? Spuren folgen, Herrn Knarr fragen, Kreide benutzen …",
                                                 "Wo wird es gefährlich? Was hören und fühlen die beiden in der Grotte?",
                                                 "Finden sie den Kapitän? Schaffen sie es vor der Flut?", "Wie endet es? Trinkt der Kapitän wieder Tee?"]},
]


def anfang_seiten(a):
    kopf = lambda teil: {"t": "kopf", "titel": f"Anfang {a['nr']}: {a['titel']}", "unter": f"Übungsgeschichte · {a['richtung']} · {teil}"}
    f = a["fragen"]
    return [[
        kopf("1/4 · Lies den Anfang"),
        {"t": "auf", "nr": "1", "text": "Lies den Anfang. Kreise **J** (jemand), **W** (wollte) und **A** (aber) im Text ein."},
        {"t": "kasten", "stil": "grau", "inhalt": [{"t": "p", "cls": "anfang", "text": a["text"]}]},
        {"t": "auf", "nr": "2", "text": "Schreibe Stichwörter in die Kästen."},
        {"t": "tab", "breiten": ["8%", "30%", "62%"], "zeilenhoehe": 19, "zeilen": [
            ["**J**", "Einleitung\nWer? Wann? Wo?", ""], ["**W**", f"Wunsch\n{a['w']}", ""],
            ["**A**", "Problem\nWas geschieht am Ende des Anfangs?", ""]]},
    ], [
        kopf("2/4 · Plane, wie es weitergeht"),
        {"t": "p", "text": "Schreibe **Stichwörter**, keine ganzen Sätze."},
        {"t": "tab", "breiten": ["8%", "30%", "62%"], "zeilenhoehe": 25, "zeilen": [
            ["**A**", f"Problem\n{f[0]}", ""], ["**D**", f"Suche\n{f[1]}", ""], ["**D**", f"Höhepunkt\n{f[2]}", ""],
            ["**A**", f"Lösung\n{f[3]}", ""], ["**A**", f"Schluss\n{f[4]}", ""]]},
        {"t": "tab", "breiten": ["25%", "25%", "25%", "25%"], "kopf": ["Sinne {heft:4}", "Redewendungen {heft:5}", "Verben {heft:6}", "Adjektive {heft:8}"], "leer": 1, "leerhoehe": 16},
    ], [
        kopf("3/4 · Schreibe weiter"),
        {"t": "p", "text": "Schreibe direkt weiter. Nutze mindestens eine Redewendung oder einen Vergleich mit „wie“."},
        {"t": "plan", "teile": [
            planteil("A", "Problem", f[0].split("?")[0] + "?", ["genau ein Problem, kündige es an", "Sinnecheck {heft:4}", "Präteritum {heft:7}"], 10),
            planteil("D", "Suche", "2 bis 3 Versuche", ["jedes Mal spannender", "wörtliche Rede {heft:11}", "treffende Verben {heft:6}"], 11),
        ]},
    ], [
        kopf("4/4 · Schreibe zu Ende"),
        {"t": "plan", "teile": [
            planteil("D", "Höhepunkt · lang", "Wo wird es gefährlich?", ["Zeitlupe: kurze Sätze", "Angst am Körper", "mindestens 3 Sinne {heft:4}", "Redewendung {heft:5}"], 11),
            planteil("A", "Lösung", "Gelöst oder nicht?", ["Zauber, Mut, Klugheit oder Mitgefühl"], 5),
            planteil("A", "Schluss · kurz", "Wie endet es?", ["Gänsehaut-Satz", "Ort oder Figur vom Anfang", "Titel ausdenken"], 5),
        ]},
        {"t": "p", "text": "Mein Titel: ________________________________________   Check: Satzanfänge {heft:10} · Rechtschreibung {heft:12}"},
    ]]


ANFANG_MATERIAL = [
    {"id": f"2-{6 + a['nr']}", "titel": f"Anfang {a['nr']} {a['titel']} (planen)", "paket": 2, "art": "B", "stueck": 4,
     "hinweis": "Übungsgeschichte Teil 1 und 2", "css": ".anfang{font-size:1.04em;line-height:1.55}", "seiten": anfang_seiten(a)[:2]}
    for a in ANFAENGE
]
# Teil 3 und 4 (schreiben) liegen in Paket 5, siehe p5_ueberarbeiten.py
ANFANG_SCHREIBEN = [
    {"id": f"5-{5 + a['nr']}", "titel": f"Anfang {a['nr']} {a['titel']} (schreiben)", "paket": 5, "art": "B", "stueck": 4,
     "hinweis": "Übungsgeschichte Teil 3 und 4", "seiten": anfang_seiten(a)[2:]}
    for a in ANFAENGE
]

MATERIAL = [MERKBLATT, MUSTER, BAUPLAN, LOES_UE2, SCHREIBPLAN, SCHREIBPLAN_B] + ANFANG_MATERIAL
