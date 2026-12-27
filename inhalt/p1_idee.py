"""Paket 1 · Von den Karten zur Idee (K1)."""
import json
from pathlib import Path

KARTEN = json.loads((Path(__file__).parent / "karten.json").read_text(encoding="utf-8"))

MERKBLATT = {
    "id": "1-1", "titel": "Merkblatt: Von den Karten zur Idee", "paket": 1, "art": "D",
    "seiten": [[
        {"t": "kopf", "titel": "Von den Karten zur Idee", "name": False,
         "unter": "Ich kann aus Ort, Figur und Ereignis eine eigene Erzählidee entwickeln."},
        {"t": "h", "text": "1 · Ziehe ein Trio"},
        {"t": "raster", "spalten": 3, "felder": [
            {"titel": "A · Ort", "text": "Wo spielt es? Was weiß man? Was ist unheimlich? Was kann man sehen, hören, riechen?"},
            {"titel": "B · Figur", "text": "Wer erlebt es? Stärke, Schwäche, Geheimnis. Wie spricht die Figur?"},
            {"titel": "C · Ereignis", "text": "Was geht schief? Das ist das **Problem** deiner Geschichte."},
        ]},
        {"t": "h", "text": "2 · Lies die Karten genau"},
        {"t": "p", "text": "Schreibe auf, was du **sicher** weißt, und was **offen** ist. Die offenen Stellen füllst du mit eigenen Ideen. Die Vorgaben müssen in deiner Geschichte **zu sehen** sein."},
        {"t": "h", "text": "3 · Ideenwerkzeuge"},
        {"t": "tab", "breiten": ["30%", "70%"], "zeilen": [
            ["**Was wäre, wenn …?**", "Was wäre, wenn Ida im Flüsterarchiv das Buch öffnet, das schreit?"],
            ["**Umdrehen**", "Das Gegenteil passiert: Der Geist hat Angst vor Ida, nicht Ida vor dem Geist."],
            ["**Warum-Kette**", "Warum schreit das Buch? → Weil es eingesperrt ist. → Warum? → Weil jemand ein Geheimnis darin versteckt hat. → Wer? …"],
            ["**Würfeln**", "Würfle Wer, Wo, Was und Wann. Passt es nicht? Würfle eine Spalte neu."],
        ]},
        {"t": "h", "text": "4 · Drei Ideen, eine Wahl"},
        {"t": "p", "text": "Notiere zu deinem Trio **drei** kurze Ideen (je ein Satz). Wähle die spannendste. Sage, warum."},
        {"t": "kasten", "titel": "Beispiel", "inhalt": [
            {"t": "p", "text": "Trio: Flüsterarchiv · Noor · Ein Buch schreit, sobald man es öffnet."},
            {"t": "liste", "items": [
                "Idee 1: Noor will ein Buch über Geister ausleihen. Es schreit und weckt die ganze Schule.",
                "Idee 2: Das Buch schreit nur bei Noor, weil nur sie versteht, was es sagt: „Hilfe!“",
                "Idee 3: Noor öffnet das Buch, und ihre eigene Stimme kommt heraus."]},
            {"t": "p", "text": "**Ich wähle Idee 2, weil** man wissen will, wer im Buch gefangen ist."}]},

    ]],
}


def ortkarte(o):
    return {"titel": "", "stil": "karte", "inhalt": [
        {"t": "bild", "src": f"karten/{o['id']}.jpg", "grau": False, "h": 46, "w": "70%"},
        {"t": "p", "cls": "kname", "text": f"**{o['name']}** · ~~{o['wo']}~~"},
        {"t": "p", "text": f"**Das weiß man:** {o['weiss']}"},
        {"t": "p", "text": f"**Unheimlich:** {o['unheimlich']}"},
        {"t": "p", "text": f"**Sinne:** {o['sinne']}"},
    ]}


def figurkarte(f):
    return {"titel": "", "stil": "karte", "inhalt": [
        {"t": "bild", "src": f"karten/{f['id']}.jpg", "grau": False, "h": 46, "w": "70%"},
        {"t": "p", "cls": "kname", "text": f"**{f['name']}** · ~~{f['rolle']}~~"},
        {"t": "p", "text": f"**Stärke:** {f['staerke']} · **Schwäche:** {f['schwaeche']}"},
        {"t": "p", "text": f"**Geheimnis:** {f['geheimnis']}"},
        {"t": "p", "text": f"**Sagt:** {f['sagt']}"},
    ]}


EREIGNISSE = [
    ("Bannzauber", "Mitten in der Nacht flackert das Leuchtturmlicht und geht aus."),
    ("Bannzauber", "Die Ebbe kommt nicht. Die Flut steht seit zwei Tagen still."),
    ("Bannzauber", "Alle Leuchtkreiden der Klasse sind über Nacht verschwunden. Nur ein Stück ist noch da."),
    ("Bannzauber", "Ein Bannzeichen geht schief, und eine Figur schrumpft auf Daumengröße."),
    ("Bannzauber", "Jemand schüttelt das Wetterglas. Ein Sturm zieht auf, der sich nicht stoppen lässt."),
    ("Bannzauber", "In der Tropfsteingrotte leuchtet ein Zauberzeichen, das niemand kennt."),
    ("Bannzauber", "Eine Möwe bringt einen Brief. Er ist an „die neue Wächterin“ adressiert."),
    ("Bannzauber", "Im Nebelgarten ist die Ranke über Nacht bis durch das Glasdach gewachsen."),
    ("Bannzauber", "Ein Schlüssel aus Treibholz passt in eine Tür, die gestern noch nicht da war."),
    ("Geisterkunde", "Ein Buch im Flüsterarchiv schreit, sobald jemand es öffnet."),
    ("Geisterkunde", "Im Muschelsaal ruft eine Muschel den Namen deiner Figur."),
    ("Geisterkunde", "Die zugemauerte Tür im Schlafturm steht plötzlich offen."),
    ("Geisterkunde", "Kompass, der Kater, ist verschwunden. An seinem Lieblingsplatz liegt eine fremde Feder."),
    ("Geisterkunde", "Auf einem alten Klassenfoto im Flur bewegt sich ein Kind."),
    ("Geisterkunde", "Das Licht geht aus, und jemand flüstert den Namen deiner Figur."),
    ("Geisterkunde", "Im Spiegel des Waschraums steht ein Satz, den niemand geschrieben hat."),
    ("Geisterkunde", "Der Kapitän trinkt keinen Tee mehr und starrt nur noch aufs Meer."),
    ("Geisterkunde", "Die Leuchtkreide glimmt blau, aber niemand ist zu sehen."),
]


def ereigniskarte(i, e):
    return {"stil": "karte ereignis", "inhalt": [
        {"t": "p", "cls": "etag", "text": f"C · Ereignis {i:02d} · {e[0]}"},
        {"t": "p", "cls": "etext", "text": e[1]},
    ]}


def karten_seiten():
    seiten = []
    orte, figs = KARTEN["orte"], KARTEN["figuren"]
    for titel, liste, fn in [("A · Orte", orte, ortkarte), ("B · Figuren", figs, figurkarte)]:
        for i in range(0, len(liste), 4):
            seiten.append([{"t": "p", "cls": "ktop", "text": f"**{titel}** ~~· ausschneiden, laminieren · Haus Blaugrund~~"},
                           {"t": "raster", "spalten": 2, "stil": "karten", "felder": [fn(x) for x in liste[i:i + 4]]}])
    for i in range(0, len(EREIGNISSE), 6):
        seiten.append([{"t": "p", "cls": "ktop", "text": "**C · Ereignisse** ~~· ausschneiden, laminieren · Haus Blaugrund~~"},
                       {"t": "raster", "spalten": 2, "stil": "karten", "felder": [ereigniskarte(i + j + 1, e) for j, e in enumerate(EREIGNISSE[i:i + 6])]}])
    return seiten


KARTENSATZ = {
    "id": "1-2", "titel": "Schreibkarten Ort, Figur, Ereignis", "paket": 1, "art": "L", "digital": True,
    "stueck": "gruppen", "groesse": 11, "hinweis": "ein Kartensatz pro Tischgruppe, farbig oder Graustufen, laminieren",
    "css": """.raster.karten{gap:4mm}.feld.karte{height:125mm;border-style:dashed;border-color:#777;padding:2.5mm 3mm;font-size:.95em;line-height:1.28}
.feld.karte p{margin-bottom:1.1mm}.kname{font-size:1.1em;margin-top:1mm}.ktop{margin-bottom:1mm}
.feld.ereignis{height:83mm;display:flex;flex-direction:column;justify-content:center;text-align:center}
.etag{font-size:.95em;color:#444}.etext{font-size:1.45em;line-height:1.3;padding:0 4mm}""",
    "seiten": karten_seiten(),
}

WUERFEL_BANN = [
    ["Ida", "auf dem Gezeitenpfad", "Ein Bannzeichen geht schief.", "am ersten Schultag"],
    ["Ben und Emre", "im Nebelgarten", "Die Leuchtkreide ist verschwunden.", "während der Gezeitenzeit"],
    ["Noor", "in der Lichtkammer", "Das Wetterglas macht einen Sturm.", "kurz vor dem Glockenschlag zur Nacht"],
    ["ein Kind aus der ersten Klasse", "im Hafen von Sturmfels", "Ein Schlüssel öffnet eine fremde Tür.", "bei der Prüfung im Wetterzauber"],
    ["Herr Knarr", "am Vogelfelsen", "Jemand schrumpft auf Daumengröße.", "am freien Nachmittag"],
    ["Kompass, der Kater", "in der Tropfsteingrotte", "Die Ebbe kommt nicht.", "im ersten Herbststurm"],
]
WUERFEL_GEIST = [
    ["Noor", "im Flüsterarchiv", "Eine Stimme ruft den Namen der Figur.", "in der Geisterkunde-Nacht"],
    ["Ben", "im Schlafturm", "Das Nebelkind zeigt auf eine Tür.", "bei dichtem Nebel"],
    ["Emre", "im versiegelten Flügel", "Der Kapitän ist verschwunden.", "um Mitternacht"],
    ["Ida und Noor", "in der Tropfsteingrotte", "Die zugemauerte Tür steht offen.", "bei Vollmond"],
    ["Wiebke, die Bäckerin", "auf dem Gezeitenpfad", "Ein Buch seufzt.", "als das Leuchtturmlicht flackert"],
    ["ein neues Kind, das nie etwas isst", "im Muschelsaal", "Von oben kommen Schritte, wo kein Raum ist.", "in der längsten Nacht des Jahres"],
]


def wuerfeltab(zeilen):
    return {"t": "tab", "breiten": ["8%", "23%", "23%", "24%", "22%"], "kopf": ["", "**Wer?**", "**Wo?**", "**Was passiert?**", "**Wann?**"],
            "zeilen": [[f"**{'⚀⚁⚂⚃⚄⚅'[i]}**"] + z for i, z in enumerate(zeilen)], "stil": "wuerfel"}


WUERFEL = {
    "id": "1-3", "titel": "Würfle deine Geschichte", "paket": 1, "art": "L", "digital": True, "stueck": "gruppen",
    "hinweis": "ein Blatt pro Tischgruppe, laminieren", "groesse": 11,
    "css": ".wuerfel td:first-child{font-size:1.5em;text-align:center;line-height:1}.wuerfel td,.wuerfel th{padding:1mm 1.6mm}",
    "seiten": [[
        {"t": "kopf", "titel": "Würfle deine Geschichte", "name": False,
         "unter": "Würfle viermal: Wer? Wo? Was passiert? Wann? Passt etwas gar nicht, würfle diese Spalte neu. Bei ★★ darfst du ändern."},
        {"t": "h", "text": "Bannzauber"},
        wuerfeltab(WUERFEL_BANN),
        {"t": "h", "text": "Geisterkunde"},
        wuerfeltab(WUERFEL_GEIST),
        {"t": "kasten", "text": "**Danach:** Notiere drei Ideen in dein Heft und wähle die spannendste. Dann geht es mit dem Schreibplan weiter."},
    ]],
}

UE1 = {
    "id": "1-4", "titel": "Ü1 Die Einleitung", "paket": 1, "art": "K",
    "seiten": [[
        {"t": "kopf", "nr": "Ü1", "titel": "Die Einleitung"},
        {"t": "stufe"},
        {"t": "p", "text": "Die Einleitung ist der Anfang einer Geschichte. Sie ist **kurz** (2 bis 4 Sätze) und beantwortet drei Fragen: **Wer?** **Wo?** **Wann?** {heft:2}"},
        {"t": "auf", "nr": "1", "text": "Lies die Einleitungen. Unterstreiche wer, wo und wann. Schreibe die Antworten auf."},
        {"t": "kasten", "stil": "grau", "inhalt": [
            {"t": "p", "text": "**a** An einem stürmischen Abend im Oktober saß Ida allein im Muschelsaal. Die Kerzen flackerten, und draußen heulte der Wind. Ida wollte nur noch schnell ihren Tee austrinken, als die Muscheln an der Wand zu flüstern begannen."},
            {"t": "tab", "breiten": ["33%", "34%", "33%"], "zeilen": [["Wer:", "Wo:", "Wann:"]], "zeilenhoehe": 12}]},
        {"t": "kasten", "stil": "grau", "inhalt": [
            {"t": "p", "text": "**b** Am ersten freien Nachmittag liefen Ben und Emre bei Ebbe über den Gezeitenpfad nach Sturmfels. Sie wollten bei Wiebke Rosinenbrötchen kaufen. Auf dem Rückweg zog plötzlich dichter, blauer Nebel auf."},
            {"t": "tab", "breiten": ["33%", "34%", "33%"], "zeilen": [["Wer:", "Wo:", "Wann:"]], "zeilenhoehe": 12}]},
        {"t": "kasten", "stil": "grau", "inhalt": [
            {"t": "p", "text": "**c** Kurz vor dem Glockenschlag zur Nacht schlich Noor in das Flüsterarchiv. Sie suchte ein Buch über Geister. Hinter der abgesperrten Regalreihe hörte sie ein leises Seufzen."},
            {"t": "tab", "breiten": ["33%", "34%", "33%"], "zeilen": [["Wer:", "Wo:", "Wann:"]], "zeilenhoehe": 12}]},
    ], [
        {"t": "auf", "nr": "2", "text": "Schreibe deine eigene Einleitung. Nimm dein Trio oder deinen Würfelwurf. Beantworte wer, wo und wann. {heft:2}"},
        {"t": "linien", "n": 8},
        {"t": "auf", "nr": "3", "text": "Unterstreiche in deiner Einleitung wer, wo und wann. Fehlt etwas? Ergänze es."},
        {"t": "auf", "nr": "4", "weiter": True, "text": "Zeige schon in der Einleitung die Stimmung: Ist es gemütlich oder unheimlich? Nutze ein Adjektiv. {heft:8}"},
        {"t": "kasten", "titel": "Prüfe", "inhalt": [{"t": "check", "items": [
            "Meine Einleitung hat 2 bis 4 Sätze.", "Sie beantwortet wer, wo und wann.", "Sie steht im Präteritum."]}]},
    ]],
}

LOES_UE1 = {
    "id": "1-5", "titel": "Lösung Ü1 Die Einleitung", "paket": 1, "art": "D",
    "seiten": [[
        {"t": "kopf", "titel": "Lösung Ü1 · Die Einleitung", "name": False},
        {"t": "tab", "breiten": ["8%", "24%", "34%", "34%"], "kopf": ["", "Wer?", "Wo?", "Wann?"], "zeilen": [
            ["a", "Ida", "im Muschelsaal", "an einem stürmischen Abend im Oktober"],
            ["b", "Ben und Emre", "auf dem Gezeitenpfad nach Sturmfels", "am ersten freien Nachmittag, bei Ebbe"],
            ["c", "Noor", "im Flüsterarchiv", "kurz vor dem Glockenschlag zur Nacht"]]},
        {"t": "h", "text": "Aufgabe 2 und 3 · Beispiel (andere Lösungen sind richtig)"},
        {"t": "kasten", "text": "An einem __nebligen Morgen im November__ stand __Emre__ allein __am Hafen von Sturmfels__. Die Boote schaukelten, und die Möwen kreischten. Emre wartete auf die Ebbe, aber das Wasser wollte einfach nicht sinken."},
        {"t": "h", "text": "So prüfst du"},
        {"t": "check", "items": ["Die Einleitung hat 2 bis 4 Sätze.", "Wer, wo und wann sind unterstrichen.", "Sie steht im Präteritum.",
                                 "Weiterdenken: Ein Adjektiv zeigt die Stimmung (neblig, stürmisch, gemütlich …)."]},
    ]],
}

MATERIAL = [MERKBLATT, KARTENSATZ, WUERFEL, UE1, LOES_UE1]
