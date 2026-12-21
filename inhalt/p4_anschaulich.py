"""Paket 4 · Anschaulich erzählen und wörtliche Rede (K4)."""

BEN = ("Eines Tages ging Ben in die Tropfsteingrotte. Er nahm seine Leuchtkreide. Er ging die Stufen hinab. "
       "In der Grotte war es dunkel und an der Wand war ein Zeichen. Neben dem Zeichen lag eine Muschel. "
       "Die Muschel bewegte sich. Voller Schreck drehte sich Ben um und ging zum Ausgang. "
       "Er war schon fast draußen, als er ein Geräusch hörte. Er drehte sich noch einmal um. "
       "Er sah, dass das Zeichen an der Wand leuchtete. Ben bekam Angst, rannte die letzten Stufen hinauf und schlug die Tür hinter sich zu.")

UE5 = {
    "id": "4-1", "titel": "Ü5 Erzählen wie ein Profi", "paket": 4, "art": "D",
    "seiten": [[
        {"t": "kopf", "nr": "Ü5", "titel": "Erzählen wie ein Profi: Ben in der Grotte", "name": False,
         "unter": "Bens Geschichte ist noch nicht spannend. Mach sie besser! Schreibe alles in dein Heft. Bei jeder Aufgabe steht die Heftseite."},
        {"t": "kasten", "stil": "dick", "titel": "Die Geschichte von Ben", "text": BEN},
        {"t": "auf", "nr": "1", "text": "Finde einen Titel für die Geschichte."},
        {"t": "auf", "nr": "2", "text": "„Eines Tages ging Ben in die Tropfsteingrotte.“ Warum ging Ben dorthin? Schreibe einen neuen Satz mit Wunsch.", "heft": "2"},
        {"t": "auf", "nr": "3", "text": "„Er nahm seine Leuchtkreide. Er ging die Stufen hinab.“ Verbinde die Sätze mit einem Bindewort.", "heft": "10"},
        {"t": "auf", "nr": "4", "text": "„… und an der Wand war ein Zeichen.“ Finde ein passendes Adjektiv für „Zeichen“.", "heft": "8"},
        {"t": "auf", "nr": "5", "text": "„Neben dem Zeichen lag eine Muschel.“ Beschreibe die Muschel genauer.", "heft": "8"},
        {"t": "auf", "nr": "6", "text": "„Die Muschel bewegte sich.“ Setze einen passenden Satzanfang davor.", "heft": "10"},
        {"t": "auf", "nr": "7", "text": "„… und ging zum Ausgang.“ Ersetze „ging“ durch ein treffendes Verb.", "heft": "6"},
        {"t": "auf", "nr": "8", "text": "„… als er ein Geräusch hörte.“ Füge ein Adjektiv für „Geräusch“ ein. Oder schreibe, was er genau hörte.", "heft": "4, 8"},
        {"t": "auf", "nr": "9", "text": "„Er drehte sich noch einmal um. Er sah, dass …“ Verbinde die zwei Sätze.", "heft": "10"},
        {"t": "auf", "nr": "10", "text": "„Ben bekam Angst.“ Ersetze das durch eine Redewendung.", "heft": "5"},
        {"t": "auf", "nr": "11", "weiter": True, "text": "Lass Ben etwas sagen oder denken. Setze die Zeichen der wörtlichen Rede.", "heft": "11"},
        {"t": "auf", "nr": "12", "text": "Schreibe die ganze neue Geschichte in dein Heft."},
    ]],
}


UE6 = {
    "id": "4-2", "titel": "Ü6 Wörtliche Rede", "paket": 4, "art": "K",
    "css": ".rede p{font-size:1.06em;line-height:1.85;margin-bottom:0}.rede{margin-left:6mm}",
    "seiten": [[
        {"t": "kopf", "nr": "Ü6", "titel": "Wörtliche Rede"},
        {"t": "stufe"},
        {"t": "kasten", "titel": "Merke {heft:11}", "text": "vorn: Herr Knarr brummte: „Ihr seid spät.“\nhinten: „Wer ist da?“, flüsterte Noor.\nMitte: „Das ist“, murmelte Ben, „bestimmt nur der Wind.“"},
        {"t": "auf", "nr": "1", "text": "Setze die fehlenden Zeichen ein: „ “ : , ? !"},
        {"t": "html", "html": "<div class=rede>" + "".join(f"<p>{x}</p>" for x in [
            "a&nbsp; Emre rief&nbsp;&nbsp;&nbsp; Die Flut kommt&nbsp;&nbsp;&nbsp;",
            "b&nbsp;&nbsp;&nbsp; Wo ist mein Tee&nbsp;&nbsp;&nbsp;&nbsp; fragte der Kapitän.",
            "c&nbsp;&nbsp;&nbsp; Moin&nbsp;&nbsp;&nbsp;&nbsp; sagte die Schulleiterin&nbsp;&nbsp;&nbsp;&nbsp; und nun seht richtig hin.&nbsp;&nbsp;",
            "d&nbsp; Noor flüsterte&nbsp;&nbsp;&nbsp; Hörst du das auch&nbsp;&nbsp;&nbsp;",
            "e&nbsp;&nbsp;&nbsp; Ich habe Angst&nbsp;&nbsp;&nbsp;&nbsp; hauchte Ida.",
            "f&nbsp;&nbsp;&nbsp; Das war&nbsp;&nbsp;&nbsp;&nbsp; keuchte Ben&nbsp;&nbsp;&nbsp;&nbsp; ziemlich knapp.&nbsp;&nbsp;"]) + "</div>"},
        {"t": "auf", "nr": "2", "text": "Stelle den Begleitsatz nach hinten. Schreibe den Satz neu.\nHerr Knarr brummte: „Ihr seid zu spät.“"},
        {"t": "linien", "n": 2},
        {"t": "auf", "nr": "3", "text": "Ersetze „sagte“ durch ein besseres Verb. {heft:6}\n„Lauf!“, sagte Emre. → „Lauf!“, ____________ Emre.\n„Psst, da ist jemand“, sagte Noor. → ____________\n„Mrrrau“, sagte Kompass. → ____________"},
        {"t": "auf", "nr": "4", "text": "Ida trifft nachts Herrn Knarr im Flur. Schreibe ein kurzes Gespräch mit drei Sätzen wörtlicher Rede. Benutze mindestens zwei Stellungen des Begleitsatzes."},
        {"t": "linien", "n": 4},
    ]],
}

LOES = {
    "id": "4-3", "titel": "Lösungen Ü5 und Ü6", "paket": 4, "art": "D",
    "seiten": [[
        {"t": "kopf", "titel": "Lösungen Ü5 und Ü6", "name": False, "unter": "Das sind Beispiele. Andere passende Lösungen sind richtig, wenn sie zur Heftseite passen."},
        {"t": "h", "text": "Ü5 · Ben in der Grotte"},
        {"t": "tab", "stil": "klein", "breiten": ["6%", "94%"], "zeilen": [
            ["1", "Das leuchtende Zeichen · Die Muschel in der Grotte"],
            ["2", "Eines Tages ging Ben in die Tropfsteingrotte, weil er dort das alte Zauberzeichen abzeichnen wollte."],
            ["3", "Er nahm seine Leuchtkreide und ging die Stufen hinab."],
            ["4", "ein uraltes, seltsames, verblasstes Zeichen"],
            ["5", "eine große, weiße Muschel mit einem schwarzen Rand"],
            ["6", "Plötzlich bewegte sich die Muschel. (Nach „Plötzlich“ steht kein Komma.)"],
            ["7", "stolperte, rannte, hetzte, floh zum Ausgang"],
            ["8", "ein leises, schabendes Geräusch · ein dumpfes Klopfen"],
            ["9", "Als er sich noch einmal umdrehte, sah er, dass das Zeichen an der Wand leuchtete."],
            ["10", "Ihm gefror das Blut in den Adern. · Sein Herz rutschte in die Hose."],
            ["11", "„Was ist das?“, flüsterte Ben."]]},
        {"t": "h", "text": "Ü6 · Wörtliche Rede"},
        {"t": "tab", "stil": "klein", "breiten": ["6%", "94%"], "zeilen": [
            ["a", "Emre rief: „Die Flut kommt!“"], ["b", "„Wo ist mein Tee?“, fragte der Kapitän."],
            ["c", "„Moin“, sagte die Schulleiterin, „und nun seht richtig hin.“"], ["d", "Noor flüsterte: „Hörst du das auch?“"],
            ["e", "„Ich habe Angst“, hauchte Ida."], ["f", "„Das war“, keuchte Ben, „ziemlich knapp.“"],
            ["2", "„Ihr seid zu spät“, brummte Herr Knarr."],
            ["3", "rief / schrie · flüsterte / hauchte · maunzte / murrte"]]},
    ]],
}

# ----------------------------------------------------------------- Verbliste
REG = [("beobachten", "beobachtete"), ("bannen", "bannte"), ("flackern", "flackerte"), ("flüstern", "flüsterte"), ("fürchten", "fürchtete"),
       ("funkeln", "funkelte"), ("heulen", "heulte"), ("kreischen", "kreischte"), ("lauern", "lauerte"), ("leuchten", "leuchtete"),
       ("schrumpfen", "schrumpfte"), ("schweben", "schwebte"), ("spuken", "spukte"), ("verstecken", "versteckte"),
       ("versiegeln", "versiegelte"), ("zaubern", "zauberte"), ("zeichnen", "zeichnete"), ("zittern", "zitterte")]
UNREG = [("beschwören", "beschwor"), ("bleiben", "blieb"), ("erscheinen", "erschien"), ("erschrecken", "erschrak"), ("fallen", "fiel"),
         ("finden", "fand"), ("fliegen", "flog"), ("fliehen", "floh"), ("gehen", "ging"), ("kommen", "kam"), ("kriechen", "kroch"),
         ("laufen", "lief"), ("liegen", "lag"), ("rufen", "rief"), ("schlafen", "schlief"), ("schleichen", "schlich"),
         ("schreien", "schrie"), ("schweigen", "schwieg"), ("sehen", "sah"), ("sitzen", "saß"), ("stehen", "stand"),
         ("tragen", "trug"), ("verschwinden", "verschwand"), ("ziehen", "zog")]
GEMISCHT = [("brennen", "brannte"), ("bringen", "brachte"), ("denken", "dachte"), ("kennen", "kannte"), ("rennen", "rannte"), ("wissen", "wusste")]
WICHTIG = [("sein", ["war", "warst", "war", "waren", "wart", "waren"]), ("haben", ["hatte", "hattest", "hatte", "hatten", "hattet", "hatten"]),
           ("werden", ["wurde", "wurdest", "wurde", "wurden", "wurdet", "wurden"])]


def formen_te(x):
    return [x, x + "st", x, x + "n", x + "t", x + "n"]


def formen_stark(x):
    du = x + ("est" if x[-1] in "sßtdz" else "st")
    wir = x + ("n" if x.endswith("ie") else "en")
    ihr = x + ("et" if x[-1] in "td" else "t")
    return [x, du, x, wir, ihr, wir]


def vtab(liste, fn):
    zeilen = [[f"**{g}**"] + (fn(p) if fn else p) for g, p in liste]
    return {"t": "tab", "stil": "klein", "breiten": ["19%"] + ["13.5%"] * 6,
            "kopf": ["Verb", "ich", "du", "er/sie/es", "wir", "ihr", "sie"], "zeilen": zeilen}


VERBLISTE = {
    "id": "4-4", "titel": "Verbliste: Zauber- und Gruselverben im Präteritum", "paket": 4, "art": "D", "groesse": 12.5,
    "seiten": [[
        {"t": "kopf", "titel": "Zauber- und Gruselverben im Präteritum", "name": False,
         "unter": "Geschichten schreibt man im Präteritum. Es gibt regelmäßige, unregelmäßige und gemischte Verben."},
        {"t": "raster", "spalten": 3, "felder": [
            {"titel": "regelmäßig", "text": "Der Wortstamm bleibt gleich. Es kommt **-te** dazu.\nspuken → es spukte"},
            {"titel": "unregelmäßig", "text": "Der Wortstamm ändert sich. Kein -te.\nschleichen → er schlich"},
            {"titel": "gemischt", "text": "Der Stamm ändert sich, und **-te** kommt dazu.\nrennen → sie rannte"}]},
        {"t": "h", "text": "Regelmäßige Verben"},
        vtab(REG, lambda p: formen_te(p)),
        {"t": "p", "text": "~~Bei beobachten, fürchten, leuchten und zeichnen kommt -ete dazu.~~"},
    ], [
        {"t": "h", "text": "Unregelmäßige Verben · Lerne sie auswendig."},
        vtab(UNREG, formen_stark),
    ], [
        {"t": "h", "text": "Gemischte Verben"},
        vtab(GEMISCHT, formen_te),
        {"t": "h", "text": "sein, haben, werden · kommen in jeder Geschichte vor"},
        vtab(WICHTIG, None),
        {"t": "kasten", "titel": "Übung", "text": "Suche dir fünf Verben für deine Geschichte aus. Schreibe zu jedem einen Satz im Präteritum in dein Heft."},
    ]],
}

MATERIAL = [UE5, UE6, LOES, VERBLISTE]
