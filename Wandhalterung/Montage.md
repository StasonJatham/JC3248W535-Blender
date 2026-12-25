# V3 · Verliersicherung für das JC3248W535

Die schwarze Wandplatte ist mit der zweifarbigen Vorgängerversion identisch. Wer sie bereits gedruckt hat, braucht nur den neuen weißen Träger. Die Wandplatte hat weiterhin zwei flache Schraubensitze. Das Display selbst benötigt keine Schrauben. Alle Richtungen in der Bildanleitung gelten für die Rückansicht mit USB-C rechts.

[Zurück zur Dateiauswahl](README.md) · [Schablone als PDF](Schablone.pdf) · [Schablone als SVG](Schablone.svg)

## Wandplatte ausrichten

1. Die A4-Schablone mit 100 % drucken. Die Kontrolllinie muss 50 mm lang sein. Bei einer Zarge links das Blatt und später die gesamte Baugruppe um 180° drehen.
2. Den kleinen Kreis ausschneiden und das Blatt an der orangefarbenen Linie trennen. Den Kreis über das vorhandene Kabelloch legen. Die Schnittkante muss vor der Zarge enden. Das Fenster im Kunststoff misst 19 × 25 mm. Kabel und Stecker zuerst probeweise durchführen.
3. Die Schraubenmitten liegen 30 mm senkrecht auseinander. Vor dem Bohren die Leitungsführung prüfen. Die Wandplatte hat zwei Durchgänge Ø 4,2 mm und flache Kopfauflagen Ø 8,6 mm. Unter dem Kopf liegen 2,2 mm Kunststoff. Schrauben und Dübel passend zur Wand wählen.
4. Die Wandplatte mit den vier Stützen zum Raum montieren. Die Tasten oben und unten müssen frei beweglich bleiben.

## Vorbereitung und Einbau

![Hilfsstege entfernen, Display schräg unter die Leiste schieben und Feder einrasten lassen](Anleitung.png)

1. Im seitlichen Schlitz des weißen Trägers die beiden 0,5 mm dünnen Hilfsstege bündig entfernen. Sie sind im Bild orange markiert und im Druck weiß. Den durchgehenden Federbügel und die Haltenase stehen lassen. Vor dem Einsetzen den Schlitz auf Fäden prüfen.
2. Träger auf eine weiche Unterlage legen, Vorderseite nach unten. Display mit Glas nach unten schräg durch die breite Zargenaussparung einsetzen. Dabei die USB-Seite zuerst zum Frontrand führen. Die gegenüberliegende Kante bleibt hoch.
3. Das Display mit etwa 14° Neigung in Richtung der USB-Buchse unter die lange Leiste schieben. Die Feder auf der anderen Seite vorsichtig nach außen ziehen, die zweite Displaykante absenken und die Feder freigeben. Die Nase muss über dem schwarzen Rand liegen. Keine Kraft auf Glas oder Platine ausüben.
4. Über einer weichen Unterlage prüfen, ob beide Kanten gehalten werden. Erst danach das Kabel anschließen und den Träger an der Wandplatte einrasten.
5. Zum Abnehmen von der Wand oben und unten die schwarzen Drucklaschen zusammendrücken und den Träger festhalten. Das Display bleibt im Träger. Für einen Displaywechsel das Kabel abziehen, die weiße Seitenfeder nach außen bewegen, die Displaykante dort anheben und aus der festen Leiste schieben.

[Hilfsstege im Detail](Stege.png) · [Einschieben](Einschieben.png) · [Einhaken](Einhaken.png) · [Eingerastet](Eingerastet.png) · [Haltenase](Sicherung.png) · [Seitenansicht](Profil.png)

## Druck und Prüfung

[P2S/Wandhalter-V3.3mf](P2S/Wandhalter-V3.3mf) ist der gemeinsame Auftrag. P2S, 0,4 mm, Textured PEI, PETG Basic, vier Wände, 0,20 mm. Die zwei Filamente vor dem Druck den passenden AMS-Fächern zuordnen. Schwarz zuerst, Weiß danach, 82,6 mm Abstand. Keine automatische Stütze, kein Brim. Zwei konstruktive Hilfsstege begrenzen die freien Abschnitte des Federschlitzes auf etwa 16 mm. Bambu Studio 02.09.02.65 hat das Projekt wieder geöffnet und in einem Auftrag mit einem Wechsel ohne Plattenwarnung geslicet. Die Meldung zu T65535 betrifft den originalen AMS-Endcode. Erwartet werden 12,61 g Schwarz, 22,53 g Weiß und 1 h 37 min 33 s. Der Ordner Traeger enthält zusätzlich den Einzelauftrag, falls die schwarze Platte schon vorhanden ist. Dessen ursprüngliches PETG-Farbprofil vor dem Druck auf Weiß stellen.

Die feste Leiste ist 29 mm lang und übergreift nominell 1,20 mm, die federnde Nase 0,95 mm. Das Modell hat beidseitig 0,40 mm Einbauspiel. Beide Halter überlappen beim simulierten axialen Herausziehen den Rand. Der schräge Einsetzweg wurde in 71 Positionen am STEP-Körper geprüft. Dabei wurde die Nase idealisiert um 1,30 mm nach außen versetzt. Der Federweg, der Sitz am konkreten Display und die Haltekraft sind nicht physisch getestet. Bei Widerstand nicht weiterdrücken.

Der Träger bleibt für die 20-mm-Zarge ausgeklinkt. Wand bis Displayrückseite 25 mm, bis Vorderkante 38,6 mm. Die Schablone aus V2 bleibt gültig. Display.step basiert auf dem [Displayprojekt](https://github.com/StasonJatham/JC3248W535-Blender) und dem Beitrag von zhangfan3765 unter GPL 3.0. Halter.py läuft mit FreeCAD-Python im Projektordner. Die druckbaren Dateien enthalten die Hilfsstege, Halter.blend zeigt den montierten Zustand.
