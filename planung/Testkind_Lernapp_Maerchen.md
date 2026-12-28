# Testkind · Märchen-Lernapp → Folgerungen für „Spannend erzählen“

Stand: 28.12.2026 · Geprüft: https://d5ur3-maerchen.vercel.app/lernapp/ (Repo `d5ur3-maerchen`, Commit `509e898`, lokal gestartet)

**Zweck:** Grundlage für die Lern-App dieser Reihe (im Materialplan unter „Noch nicht gebaut“).
**Status:** Befunde sind geprüft. Die Abschnitte 3 bis 5 sind Vorschläge, noch keine Entscheidungen C.

**So wurde geprüft:** Ein KI-Agent spielte ein zehnjähriges Kind (liest mittelmäßig, tippt schnell, hat wenig Geduld) und kannte weder Code noch Lösungen. Bildschirm 390 × 844. Er hat alle 17 Übungen durchgespielt und alle 6 Spiele angespielt. Danach wurden die wichtigsten Befunde technisch nachgestellt. Es war kein echtes Kind beteiligt; die Kinderstimme ist gespielt.

## 1 · Ergebnis in Kürze

1. **Die App übt das Erkennen von Spannung, kaum das Erzählen.** Eigene Sätze zum Höhepunkt entstehen nur im Kopf oder auf einem Zettel. Nirgends prüft das Kind einen eigenen Satz.
2. **Der Höhepunkt wird gefunden, aber nie ausgebaut.** Genau das verlangt hier GN2 (blasse Stelle in Zeitlupe, mindestens acht Sätze).
3. **Das Beste ist das Beispiel „Der Schmied und die Nebelfrau“, Schritt 5 und 6:** blasser Satz → selbst überlegen → anschaulicher Satz → Entwurf eines Kindes verbessern. Dieses Muster trägt die neue App.
4. **Technisch ist die Vorlage solide.** Doppeltippen, Drehen, Zurück und Offline-Nutzung funktionieren, es gab keine Skriptfehler.

## 2 · Befunde

Belege: ![Bilder im Kopf, Zeitfehler-Jagd und Wörtersuche](testkind/maerchen-lernapp-belege.jpg)

### Muss in der neuen App anders sein

| Nr. | Stelle | Befund | Folgerung |
|---|---|---|---|
| 1 | Bilder im Kopf | ✓ und ✗ zeigen, ob das Kind richtig entschieden hat. Neben dem übersehenen starken Satz „Die Augen des Wolfes glühten …“ steht deshalb ✗. Das liest sich wie „schlechter Satz“. | Satz und Entscheidung getrennt beschriften: „starker Satz · hast du übersehen“ |
| 2 | Merkmal-Detektiv | Zu jeder Stelle gilt nur eine Lösung. „Haar … zu grauem Spinnweb geworden“ → „Zauber“ wird abgelehnt, obwohl es eine Verwandlung ist. | Mehrere Lösungen zulassen, denn eine Stelle hat oft mehrere Spannungsmacher |
| 3 | Wo ist der Höhepunkt? | In 5 von 5 Karten ist die richtige Antwort die längste, die anderen sind harmlos („Zu Hause gab es Pfannkuchen.“). | Antworten ähnlich lang und alle aus derselben Geschichte |
| 4 | Quiz Etappe 2 | In 13 von 16 Fragen ist die richtige Antwort die längste (auch bei Gleichstand gezählt). | dieselbe Regel, beim Bauen automatisch zählen |
| 5 | Spannungsbogen-Detektiv | „Aber …“, „Dann …“, „Also …“ am Satzanfang verraten den Schritt. Das geordnete Märchen wird am Ende nicht gezeigt. | Signalwörter weglassen, am Ende die ganze Geschichte in Reihenfolge zeigen |
| 6 | Zeitfehler-Jagd | Ein Kästchen „Ende“ hinter jedem Satz hat hier keine Aufgabe (Rest aus einer anderen Übungsart). Der Auftrag „Ist der Satz richtig, prüfst du gleich“ ist unklar. | Kästchen nur zeigen, wenn Satzzeichen geprüft werden. „Ist alles richtig? Tippe auf Prüfen.“ |
| 7 | Wörtersuche | Das Gitter ist 392 Pixel breit. Bei 390 klebt es am Rand, bei 360 und 320 ist die letzte Spalte angeschnitten oder fehlt. | Gitter an die Breite anpassen, bei 320 und 360 testen |
| 8 | Karten-Übungen | „Noch nicht“ klingt nach zweitem Versuch, es gibt aber keinen. Auch wenn alles falsch ist, steht am Ende „Geschafft!“ mit Haken. | zweiter Versuch mit Tipp wie im Detektiv; am Ende „Fertig“ und schwierige Karten gleich noch einmal |
| 9 | Ü1 und Ü2 | Langer Text, dann „auf einem Zettel“. Man kann sich bis zur Lösung durchtippen. Der Plan mit Feldern liegt weit unten unter „Zuhause“ und wird nicht erwähnt. | kurzer Text, Plan direkt in der Übung, Beispiel erst nach dem eigenen Versuch |
| 10 | Mein Weg | „Dein nächster Schritt“ sieht wie ein Knopf aus, reagiert aber nicht. Die meisten Haken sind Schulsachen („Input 2 gehört“). | Karte führt direkt zur passenden Übung; Schule und Zuhause trennen |
| 11 | Einfache Fassung | Nur über das i-Symbol zu finden. „Bilder im Kopf“ und Ü1 bleiben unverändert, sonst gibt es vor allem weniger Antworten – das macht das Raten leichter. | ★/★★/★★★ sichtbar an jeder Übung; ★ heißt mehr Hilfen, nicht weniger Antworten |

### Kleinere Punkte

- Neu laden mitten in einer Karten-Übung führt zurück zu Karte 1.
- Im Merkmal-Detektiv verschwindet die Rückmeldung zur letzten Stelle sofort.
- „Passt das ins Märchen?“ empfiehlt „Die Hexe war böse und voller Zorn“; „Bilder im Kopf“ nennt „Die Hexe war böse“ blass.
- *schlich, befahl, erschrak* kommen vor, fehlen aber in der Verbliste der App.
- Mein Weg, Klassenarbeit: „13.01..“ (doppelter Punkt).

### Unbedingt behalten

- Begründung zu jeder Antwort, ohne Punkte und Zeitdruck
- erst Tipp, dann noch ein Versuch (Merkmal-Detektiv)
- Beispiel in Schritten mit Entwurf eines Kindes; „Dein Plan darf anders sein“
- Würfel in drei Stufen (★★★ mit J-W-A-D-D-A-A)
- Eingaben im Plan bleiben gespeichert, Leeren nur nach Nachfrage

## 3 · Vorschlag: Übungen für „Spannend erzählen“

Was das Kind selbst tut, steht vorn. Reine Auswahl-Übungen dienen nur zum Aufwärmen.

| Vorrang | Übung | So geht es | Übt für |
|---|---|---|---|
| 1 | **Zeitlupe** | Ein blasser Satz. Das Kind beantwortet nacheinander: Was siehst, hörst, fühlst, denkst du? Aus den Antworten entstehen 3 bis 5 eigene Sätze. Danach erst Beispiel zeigen und selbst abhaken. | K3, GN2 (Ü4, Heft S. 4) |
| 1 | **Blass → spannend** | Einen Satz selbst umschreiben, dann mit zwei Beispielen vergleichen: Was habe ich auch? Was leihe ich mir? | K3/K4, GN2 |
| 1 | **Schluss mit „Dann“** | Kurzer Text mit „Dann … Dann … Dann“. Satzanfänge und Reihenfolge der Wörter selbst ändern. In der Märchen-App fehlt eine eigene Übung dazu. | K4 (Heft S. 10) |
| 2 | **Welche Fassung?** | Zwei ähnlich lange Fassungen derselben Szene. Auswählen und den Grund im Text antippen. | K3 |
| 2 | **Spannungsmacher-Detektiv** | Stellen im Text antippen und benennen; mehrere Antworten gelten. | K3 (Merkblatt 3-1) |
| 2 | **Zeichen setzen** | Zeichen der wörtlichen Rede selbst einsetzen, auch mit Begleitsatz in der Mitte. | K4 (Ü6, Heft S. 11) |
| 3 | **Bogen legen** | Sieben Sätze ohne Signalwörter ordnen, am Ende die ganze Geschichte lesen. | K2, GN1 |
| 3 | **Kartenwürfel** | Trio würfeln (gibt es unter `karten/`), Idee in einem Satz, dann Schreibplan. | K1, K2 |

**Rückmeldung auf eigene Sätze ohne KI und ohne Datenversand:** drei Prüffragen zum Abhaken („Hört man etwas?“, „Merkt man, was die Figur fühlt oder denkt?“, „Ist nicht sofort alles verraten?“). Dazu eine einfache Zählung im Gerät, etwa „3 von 5 Sätzen beginnen mit Dann“.

## 4 · Bauregeln für die Lern-App

- [ ] Je Etappe mindestens eine Übung, in der das Kind selbst schreibt; Beispiel erst nach dem Versuch
- [ ] Richtige Antwort höchstens in jeder zweiten Karte die längste (Bauskript zählt)
- [ ] Mehrdeutige Stellen haben mehrere Lösungen; Tipp nennt alle möglichen Merkmale
- [ ] Bannzauber und Geisterkunde kommen gleich oft vor
- [ ] ★/★★/★★★ steuert die Hilfen, jeder Standard bleibt auf jeder Stufe erreichbar
- [ ] Sperrliste im Bauskript: Texte aus GN1, GN2 und Probearbeit nicht als Übung; Material der Klassenarbeit gar nicht
- [ ] Verben aus den Übungen stehen auch in der Verbliste (4-4)
- [ ] Fortschritt bleibt beim Neuladen erhalten
- [ ] Test bei 320, 360 und 390 Pixeln sowie im iPad-Querformat
- [ ] Vor der Ausgabe noch einmal ein Testkind durchschicken

## 5 · Offene Entscheidungen für C

1. **Eigene Sätze in der App?** Die Märchen-App hat bewusst kein Schreibfeld für ganze Texte. Vorschlag: kurze Felder für 1 bis 5 Sätze, gespeichert nur auf dem Gerät, mit dem Hinweis: Der Text der Klassenarbeit entsteht nur in der Schule.
2. **Handy oder iPad zuerst?** Die Märchen-App ist fürs Handy zu Hause gedacht, die Arbeitsstation fürs iPad.
3. **Märchen-App noch verbessern?** Nr. 1, 2, 6 und 7 wären kleine Korrekturen und kämen vor der Abgabe am 13.01.2027 noch an. Dort wurde nichts geändert.

## 6 · Nicht geprüft

Vorlesestimme, echte Geräte mit Tastatur, Safari, Elterntexte in anderen Sprachen, vier der fünf Lesemärchen, „Alles löschen“. Die einfache Fassung wurde nur in Stichproben gespielt.
