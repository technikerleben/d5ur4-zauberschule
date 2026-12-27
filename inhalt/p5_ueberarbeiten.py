"""Paket 5 · Schreiben und überarbeiten (K5)."""

CHECKLISTE = {
    "id": "5-1", "titel": "Checkliste", "paket": 5, "art": "K", "digital": True, "groesse": 13.5,
    "hinweis": "eine pro Kind; für die zweite Geschichte im Bedarfsstapel (5-2)",
    "seiten": [[
        {"t": "kopf", "titel": "Checkliste: Meine Geschichte", "unter": "Prüfe zuerst selbst, dann prüft ein Kind aus deiner Schreibkonferenz. **●** = Das muss in jeder Geschichte stimmen. Alles andere macht sie besser."},
        {"t": "stufe", "text": "Die Stufenkarte zeigt dir, wie du prüfst."},
        {"t": "tab", "stil": "klein", "breiten": ["74%", "11%", "15%"], "kopf": ["", "ich", "Partnerkind"], "zeilen": [
            ["**K1 · Karten nutzen**", "", ""],
            ["**●** Ort, Figur und Ereignis kommen sichtbar in meiner Geschichte vor.", "○", "○"],
            ["Ich habe mindestens eine eigene Idee dazu erfunden.", "○", "○"],
            ["**K2 · Handlung**", "", ""],
            ["**●** Die Einleitung sagt wer, wo und wann. {heft:2}", "○", "○"],
            ["**●** Es gibt ein klares Problem und einen Höhepunkt.", "○", "○"],
            ["**●** Der Schluss passt zur Geschichte.", "○", "○"],
            ["**K3 · Spannung**", "", ""],
            ["Das Problem wird angekündigt.", "○", "○"],
            ["Der Höhepunkt ist in Zeitlupe erzählt und ist der längste Teil.", "○", "○"],
            ["Am Höhepunkt kommen mindestens drei Sinne vor. {heft:4}", "○", "○"],
            ["**K4 · Anschaulich**", "", ""],
            ["Ich benutze treffende Verben statt „ging“ und „sagte“. {heft:6}", "○", "○"],
            ["Meine Sätze beginnen unterschiedlich. {heft:10}", "○", "○"],
            ["**●** Es gibt wörtliche Rede mit richtigen Zeichen. {heft:11}", "○", "○"],
            ["Ich habe eine Redewendung oder einen Vergleich. {heft:5}", "○", "○"],
            ["**K5 · Prüfen**", "", ""],
            ["**●** Alle Verben stehen im Präteritum. {heft:7}", "○", "○"],
            ["**●** Satzanfänge und Nomen sind groß, jeder Satz hat ein Schlusszeichen. {heft:12}", "○", "○"],
            ["Ich habe meine Geschichte einmal leise und einmal halblaut gelesen.", "○", "○"],
        ]},
        {"t": "p", "text": "**Das verbessere ich als Erstes:** ____________________________________________"},
    ]],
}

CHECKLISTE_B = dict(CHECKLISTE, id="5-2", titel="Checkliste (Nachschub)", art="B", stueck=10, hinweis="für die zweite Geschichte")

KONFERENZ = {
    "id": "5-3", "titel": "So läuft die Schreibkonferenz", "paket": 5, "art": "D",
    "seiten": [[
        {"t": "kopf", "titel": "So läuft die Schreibkonferenz", "name": False, "unter": "Zu dritt, wie in der Märchenreihe. Neu: Wir achten besonders auf die Spannung."},
        {"t": "raster", "spalten": 3, "felder": [
            {"titel": "Autorenkind", "text": "liest seine Geschichte langsam und deutlich vor, hört zu und notiert die Tipps"},
            {"titel": "Zuhörkind Inhalt", "text": "achtet auf Karten, Handlung und Spannung (K1–K3)"},
            {"titel": "Zuhörkind Sprache", "text": "achtet auf Verben, Satzanfänge, wörtliche Rede und Fehler (K4–K5)"}]},
        {"t": "h", "text": "Ablauf"},
        {"t": "auf", "nr": "1", "text": "**Vorlesen.** Das Autorenkind liest die ganze Geschichte vor."},
        {"t": "auf", "nr": "2", "text": "**Loben.** Beide Zuhörkinder sagen, was ihnen gefallen hat. Wo war es am spannendsten?"},
        {"t": "auf", "nr": "3", "text": "**Fragen.** Was habt ihr nicht verstanden? Wo hat etwas gefehlt?"},
        {"t": "auf", "nr": "4", "text": "**Tipps.** Jedes Zuhörkind schreibt **einen** Tipp auf die Feedbackkarte. Nutzt dafür die Checkliste."},
        {"t": "auf", "nr": "5", "text": "**Wechseln.** Das nächste Kind liest vor."},
        {"t": "auf", "nr": "6", "text": "**Überarbeiten.** Jedes Kind überarbeitet seine Geschichte in einer neuen Fassung."},
        {"t": "h", "text": "Überarbeiten: vier Werkzeuge"},
        {"t": "tab", "breiten": ["24%", "76%"], "zeilen": [
            ["**Ersetzen**", "ein blasses Wort durch ein treffendes: ging → schlich"],
            ["**Ergänzen**", "Sinne, Gedanken oder wörtliche Rede am Höhepunkt"],
            ["**Umstellen**", "Satzanfänge verändern: Dann sah er … → Im Nebel sah er …"],
            ["**Streichen**", "Wiederholungen und Sätze, die die Spannung bremsen"]]},
        {"t": "kasten", "text": "**Regeln:** Wir sprechen freundlich. Wir sagen zuerst, was gut ist. Ein Tipp ist ein Geschenk: Das Autorenkind entscheidet, was es davon nutzt."},
    ]],
}


def fkarte():
    return {"stil": "karte fk", "inhalt": [
        {"t": "p", "text": "**Feedbackkarte** · für: ______________________   von: ______________________"},
        {"t": "p", "text": "**Zuhörkind Inhalt** · Das war am spannendsten:"},
        {"t": "linien", "n": 2, "abstand": 8.5},
        {"t": "p", "text": "Mein Tipp (Karten, Handlung, Spannung):"},
        {"t": "linien", "n": 2, "abstand": 8.5},
        {"t": "p", "text": "**Zuhörkind Sprache** · Das ist dir gut gelungen:"},
        {"t": "linien", "n": 1, "abstand": 8.5},
        {"t": "p", "text": "Mein Tipp (Verben, Satzanfänge, wörtliche Rede, Fehler):"},
        {"t": "linien", "n": 2, "abstand": 8.5},
    ]}


FEEDBACK = {
    "id": "5-4", "titel": "Feedbackkarte", "paket": 5, "art": "B", "stueck": 15, "hinweis": "2 Karten pro Blatt, halbieren",
    "css": ".feld.fk{height:128mm;border-style:dashed}.feld.fk p{margin:1.5mm 0 0}",
    "seiten": [[{"t": "raster", "spalten": 1, "felder": [fkarte(), fkarte()]}]],
}

RAHMEN_1 = """<svg class=rahmen viewBox="0 0 180 271" preserveAspectRatio="none"><g fill="none" stroke="#333" stroke-width=".45">
<rect x="1" y="1" width="178" height="269" rx="3"/>
<path d="M1,258 q6,-4 12,0 t12,0 t12,0 t12,0 t12,0 t12,0 t12,0 t12,0 t12,0 t12,0 t12,0 t12,0 t12,0 t12,0 t12,0"/>
<path d="M1,264 q6,-4 12,0 t12,0 t12,0 t12,0 t12,0 t12,0 t12,0 t12,0 t12,0 t12,0 t12,0 t12,0 t12,0 t12,0 t12,0"/>
<path d="M160,258 l3,-34 h6 l3,34 M161.5,236 h9 M162.5,230 h7 M163,224 v-5 h6 v5 M166,219 v-3"/>
<path d="M169,221 l9,-3 M169,221 l9,3 M163,221 l-8,-3 M163,221 l-8,3" stroke-dasharray="1 1"/>
</g></svg>"""
RAHMEN_2 = """<svg class=rahmen viewBox="0 0 180 271" preserveAspectRatio="none"><g fill="none" stroke="#333" stroke-width=".45">
<rect x="1" y="1" width="178" height="269" rx="3"/>
<path d="M1,264 q6,-4 12,0 t12,0 t12,0 t12,0 t12,0 t12,0 t12,0 t12,0 t12,0 t12,0 t12,0 t12,0 t12,0 t12,0 t12,0"/></g></svg>"""

VORLAGE_CSS = """.rahmen{position:absolute;left:15mm;top:12mm;width:180mm;height:271mm}
.vor{position:relative;padding:7mm 9mm 0}.vor .titel{font-size:1.1em;margin:2mm 0 4mm}
.vor .titel span{display:inline-block;width:120mm;border-bottom:1pt solid #111}"""

SCHREIBVORLAGE = {
    "id": "5-5", "titel": "Schreibvorlage Haus Blaugrund", "paket": 5, "art": "B", "stueck": 20,
    "hinweis": "Seite 1 für den Anfang, Seite 2 für die Fortsetzung", "css": VORLAGE_CSS,
    "seiten": [
        [{"t": "html", "html": RAHMEN_1 + "<div class=vor><div class=titel>Titel: <span></span></div>"
                                          "<div style='font-size:.9em'>Name: ____________________   ○ Bannzauber   ○ Geisterkunde</div>"
                                          "<div class=linien style='--h:10mm;margin-top:3mm;margin-right:12mm'>" + "<div></div>" * 21 + "</div></div>"}],
        [{"t": "html", "html": RAHMEN_2 + "<div class=vor><div class=linien style='--h:10mm;margin-top:4mm'>" + "<div></div>" * 24 + "</div></div>"}],
    ],
}

from inhalt.p2_planen import ANFANG_SCHREIBEN, SCHREIBRAHMEN  # noqa: E402

MATERIAL = [CHECKLISTE, CHECKLISTE_B, KONFERENZ, FEEDBACK, SCHREIBVORLAGE, SCHREIBRAHMEN] + ANFANG_SCHREIBEN
