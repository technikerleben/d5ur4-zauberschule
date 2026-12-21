"""Paket 6 · Wahlzeit."""
import random

WESEN = [
    ["ein Hausgeist", "12 Jahre", "im Leuchtturm", "kann durch Wände gehen", "Socken verstecken", "Nebelsuppe", "hat Angst vor Möwen"],
    ["ein Nebelgeist", "77 Jahre", "im Flüsterarchiv", "kann sich unsichtbar machen", "Kerzen ausblasen", "Rosinenbrötchen", "muss niesen, wenn jemand lacht"],
    ["ein Klabautermann", "150 Jahre", "in der Tropfsteingrotte", "kann Stimmen nachmachen", "Schiffe zählen", "Algensalat", "vergisst ständig, wo er wohnt"],
    ["ein Strandgeist", "300 Jahre", "im Muschelsaal", "kann Nebel machen", "Gedichte flüstern", "Kerzenwachs-Kekse", "wird in der Sonne durchsichtig"],
    ["ein Kellerkobold", "999 Jahre", "auf dem Gezeitenpfad", "kann Dinge schweben lassen", "Treppen knarren lassen", "Krabbenbrot", "kann nicht leise sein"],
    ["ein Bibliotheksgespenst", "Das weiß niemand.", "im versiegelten Flügel", "kann Gedanken hören", "Tee trinken (geht aber nicht)", "Mondscheinpudding", "verträgt keinen Pfefferminztee"],
]

WUERFEL_WESEN = {
    "id": "6-1", "titel": "Würfle ein Geisterwesen", "paket": 6, "art": "L", "digital": True, "stueck": "gruppen", "groesse": 12.5,
    "hinweis": "ein Blatt pro Tischgruppe",
    "css": ".ww td:first-child{font-size:1.5em;text-align:center;line-height:1}",
    "seiten": [[
        {"t": "kopf", "titel": "Würfle ein Geisterwesen", "name": False,
         "unter": "Würfle für jede Spalte einmal. Gestalte dann einen Steckbrief. Oder schreibe als dein Wesen einen Text in der Ich-Form."},
        {"t": "tab", "stil": "ww", "breiten": ["8%", "23%", "15%", "25%", "29%"],
         "kopf": ["", "Wesen", "Alter", "Spukort", "Fähigkeit"],
         "zeilen": [[f"**{'⚀⚁⚂⚃⚄⚅'[i]}**"] + z[:4] for i, z in enumerate(WESEN)]},
        {"t": "tab", "stil": "ww", "breiten": ["8%", "30%", "28%", "34%"],
         "kopf": ["", "Hobby", "Lieblingsessen", "Schwäche"],
         "zeilen": [[f"**{'⚀⚁⚂⚃⚄⚅'[i]}**"] + z[4:] for i, z in enumerate(WESEN)]},
        {"t": "kasten", "titel": "Ich-Text: So kannst du anfangen", "text": "Ich bin ein Nebelgeist und wohne seit 77 Jahren im Flüsterarchiv. Die Kinder denken, ich sei gefährlich. Dabei habe ich nur ein Problem: …"},
    ]],
}

STECKBRIEF = {
    "id": "6-2", "titel": "Steckbrief Geisterwesen", "paket": 6, "art": "B", "stueck": 8,
    "seiten": [[
        {"t": "kopf", "titel": "Steckbrief: Geisterwesen von Haus Blaugrund"},
        {"t": "spalten", "verhaeltnis": "1fr 1fr", "spalten": [
            [{"t": "raster", "spalten": 1, "felder": [{"titel": "So sieht es aus", "h": 92}]}],
            [{"t": "tab", "breiten": ["42%", "58%"], "zeilenhoehe": 13, "zeilen": [
                ["Name", ""], ["Wesen", ""], ["Alter", ""], ["Spukort", ""], ["Fähigkeit", ""], ["Hobby", ""], ["Lieblingsessen", ""]]}]]},
        {"t": "tab", "breiten": ["30%", "70%"], "zeilenhoehe": 15, "zeilen": [
            ["Schwäche", ""], ["Daran erkennt man es", ""], ["Das sagt es oft", ""], ["Sein Geheimnis", ""]]},
        {"t": "p", "text": "**Und jetzt:** Was passiert, wenn Ida, Noor, Ben oder Emre deinem Wesen begegnen? Schreibe eine kurze Geschichte."},
    ]],
}

WELT = {
    "id": "6-3", "titel": "Weltsteckbrief", "paket": 6, "art": "B", "stueck": 6, "hinweis": "für ★★★",
    "seiten": [[
        {"t": "kopf", "titel": "Weltsteckbrief: meine eigene Welt", "sterne": "★★★",
         "unter": "Erfinde deine eigene Zauberschule oder Gruselwelt. Wer deine Geschichte liest, muss sie ohne Erklärung verstehen."},
        {"t": "tab", "breiten": ["32%", "68%"], "zeilenhoehe": 19, "zeilen": [
            ["**Name** der Schule oder Welt", ""], ["**Ort**: Wo liegt sie? Wie sieht sie aus?", ""],
            ["Wie kommt man hin?", ""], ["**Figur 1**: Stärke, Schwäche, Geheimnis", ""], ["**Figur 2**: Stärke, Schwäche, Geheimnis", ""],
            ["**Eine Regel**: Was darf man auf keinen Fall?", ""], ["**Ein Problem**: Was geht schief?", ""]]},
        {"t": "raster", "spalten": 1, "felder": [{"titel": "Karte oder Bild meiner Welt", "h": 52}]},
    ]],
}


def labyrinth_svg(seed=7, sp=12, ze=7, z=14):
    rnd = random.Random(seed)
    wand = {(x, y, d) for x in range(sp) for y in range(ze) for d in "rb"}
    besucht, stapel = {(0, 0)}, [(0, 0)]
    while stapel:
        x, y = stapel[-1]
        nb = [(x + dx, y + dy) for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]
              if 0 <= x + dx < sp and 0 <= y + dy < ze and (x + dx, y + dy) not in besucht]
        if not nb:
            stapel.pop()
            continue
        nx, ny = rnd.choice(nb)
        if nx != x:
            wand.discard((min(x, nx), y, "r"))
        else:
            wand.discard((x, min(y, ny), "b"))
        besucht.add((nx, ny))
        stapel.append((nx, ny))
    innen = [w for w in wand if not (w[2] == "r" and w[0] == sp - 1) and not (w[2] == "b" and w[1] == ze - 1)]
    for w in rnd.sample(sorted(innen), 8):  # Schleifen: mehrere Wege möglich
        wand.discard(w)
    o = 4
    linien = [f'<rect x="{o}" y="{o}" width="{sp * z}" height="{ze * z}" fill="none" stroke="#111" stroke-width="1.6"/>']
    for x, y, d in wand:
        if d == "r" and x < sp - 1:
            linien.append(f'<line x1="{o + (x + 1) * z}" y1="{o + y * z}" x2="{o + (x + 1) * z}" y2="{o + (y + 1) * z}"/>')
        if d == "b" and y < ze - 1:
            linien.append(f'<line x1="{o + x * z}" y1="{o + (y + 1) * z}" x2="{o + (x + 1) * z}" y2="{o + (y + 1) * z}"/>')
    # Eingang links oben, Ausgang rechts unten
    linien.append(f'<line x1="{o}" y1="{o + 1}" x2="{o}" y2="{o + z - 1}" stroke="#fff" stroke-width="3"/>')
    linien.append(f'<line x1="{o + sp * z}" y1="{o + (ze - 1) * z + 1}" x2="{o + sp * z}" y2="{o + ze * z - 1}" stroke="#fff" stroke-width="3"/>')
    felder = [(x, y) for x in range(sp) for y in range(ze) if (x, y) not in {(0, 0), (sp - 1, ze - 1)}]
    stationen = rnd.sample(felder, 6)
    for i, (x, y) in enumerate(stationen, 1):
        cx, cy = o + x * z + z / 2, o + y * z + z / 2
        linien.append(f'<circle cx="{cx}" cy="{cy}" r="5" fill="#fff" stroke="#111" stroke-width="1"/>'
                      f'<text x="{cx}" y="{cy + 2.3}" font-size="6" text-anchor="middle" font-weight="700" stroke="none">{i}</text>')
    o2 = 15
    w, h = sp * z + 2 * o + 2 * o2, ze * z + 2 * o
    return (f'<svg viewBox="{-o2} 0 {w} {h}" style="width:88%;height:auto;margin:0 6%" font-family="Andika">'
            f'<g stroke="#111" stroke-width="1.1" stroke-linecap="round">{"".join(linien)}</g>'
            f'<text x="{-o2 + 1}" y="{o + z / 2 + 2}" font-size="5.8" font-weight="700">START</text>'
            f'<text x="{o + sp * z + 2}" y="{o + ze * z - z / 2 + 2}" font-size="5.8" font-weight="700">ZIEL</text></svg>')


LABYRINTH = {
    "id": "6-4", "titel": "Labyrinthgeschichte", "paket": 6, "art": "B", "stueck": 8,
    "seiten": [[
        {"t": "kopf", "titel": "Labyrinthgeschichte: Verlaufen in Haus Blaugrund"},
        {"t": "p", "text": "Finde einen Weg von **START** zum **ZIEL**. Jede Station auf deinem Weg wird ein Erlebnis in deiner Geschichte. So bestimmst du selbst, wie lang dein Hauptteil wird."},
        {"t": "kasten", "stil": "grau", "titel": "Einleitung", "text": "Es war mein erster Abend in Haus Blaugrund. Nach dem Abendessen wollte ich nur schnell zurück in den Schlafturm. Doch die Gänge sahen alle gleich aus, und plötzlich wusste ich nicht mehr, wo ich war. Hinter mir knarrte eine Treppe …"},
        {"t": "html", "html": labyrinth_svg()},
        {"t": "tab", "stil": "klein", "breiten": ["5%", "45%", "5%", "45%"], "zeilen": [
            ["**1**", "eine Tür, die gestern noch nicht da war", "**4**", "Das Leuchtturmlicht flackert, alles wird dunkel."],
            ["**2**", "ein Flüstern aus der Wand", "**5**", "eine Muschel, die deinen Namen ruft"],
            ["**3**", "Kompass, der Kater, sitzt da und starrt", "**6**", "Herr Knarr mit seiner Laterne"]]},
        {"t": "kasten", "stil": "grau", "titel": "Schluss", "text": "Endlich sah ich die Tür zum Schlafturm. Ich stürmte hinein, zog mir die Decke über den Kopf und lauschte. Draußen auf dem Flur hörte ich noch lange leise Schritte."},
        {"t": "p", "text": "Zeichne deinen Weg ein. Schreibe Einleitung, Weg und Schluss auf eine Schreibvorlage oder in dein Heft."},
    ]],
}

UMFORMEN = {
    "id": "6-5", "titel": "Ein Märchen wird zur Blaugrund-Geschichte", "paket": 6, "art": "D",
    "seiten": [[
        {"t": "kopf", "titel": "Ein Märchen wird zur Blaugrund-Geschichte", "name": False, "unter": "Wahlaufgabe · Du brauchst dein Märchen aus der Klassenarbeit oder ein Märchen, das du gut kennst."},
        {"t": "auf", "nr": "1", "text": "Schreibe den Spannungsbogen deines Märchens in sieben Stichwörtern auf: J-W-A-D-D-A-A."},
        {"t": "auf", "nr": "2", "text": "Verlege die Geschichte nach Haus Blaugrund. Tausche aus:"},
        {"t": "tab", "breiten": ["30%", "35%", "35%"], "kopf": ["", "im Märchen", "in Haus Blaugrund"], "zeilen": [
            ["Figur", "der arme Müllerssohn", "Ben, neu in Haus Blaugrund"], ["Ort", "ein finsterer Wald", "der Gezeitenpfad im Nebel"],
            ["Zauber", "ein sprechender Fisch", "eine Muschel, die Wünsche flüstert"], ["Gegenspieler", "die böse Hexe", "ein launischer Geist im versiegelten Flügel"],
            ["Ende", "Belohnung und Strafe", "gut, offen oder überraschend"]]},
        {"t": "auf", "nr": "3", "text": "Schreibe die neue Geschichte. Nutze den Schreibplan und dein Heft."},
        {"t": "auf", "nr": "4", "weiter": True, "text": "Lies beide Fassungen einem anderen Kind vor. Erkennt es das Märchen wieder?"},
    ]],
}

MATERIAL = [WUERFEL_WESEN, STECKBRIEF, WELT, LABYRINTH, UMFORMEN]
