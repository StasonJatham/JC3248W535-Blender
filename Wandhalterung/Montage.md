# V3.1 · Verliersicherung für das JC3248W535

Beide Druckteile sind weiß. Die Wandplatte hat dieselbe Geometrie wie in V3. In der montierten Frontansicht liegt die Zarge links und USB-C rechts unten relativ zur Mitte. Prüfe, ob Anzeige und Touch-Koordinaten gegenüber V3 um 180° gedreht werden müssen.

[Zurück zur Dateiauswahl](README.md) · [Schablone als PDF](Schablone.pdf) · [Schablone als SVG](Schablone.svg)

## Wandplatte ausrichten

1. Die A4-Schablone mit 100 % drucken. Die Kontrolllinie muss 50 mm lang sein. Die Schrift bleibt aufrecht, die orange Schnittlinie links. Diese Schablone ist bereits gedreht.
2. Den kleinen Kreis ausschneiden und das Blatt an der orangefarbenen Linie trennen. Den Kreis über das vorhandene Kabelloch legen. Die Schnittkante muss vor der Zarge enden. Das Fenster im Kunststoff misst 19 × 25 mm. Kabel und Stecker zuerst probeweise durchführen.
3. Die Schraubenmitten liegen 30 mm senkrecht auseinander. Vor dem Bohren die Leitungsführung prüfen. Die Wandplatte hat zwei Durchgänge Ø 4,2 mm und flache Kopfauflagen Ø 8,6 mm. Unter dem Kopf liegen 2,2 mm Kunststoff. Schrauben und Dübel passend zur Wand wählen. Die Schrauben liegen 25,275 mm links der Kabelmitte und jeweils 15 mm darüber und darunter. Bei 30 mm Länge ab Kopfunterseite bleiben 27,8 mm für die Wand.
4. Die Wandplatte mit den vier Stützen zum Raum montieren. Die Tasten oben und unten müssen frei beweglich bleiben.

## Vorbereitung und Einbau


Für diese Bilder liegt der Träger mit USB-C rechts in der Rückansicht auf dem Tisch. Drehe ihn nach dem Einsetzen in der Tischebene um 180°, sodass USB-C in der Rückansicht links liegt. Die Aussparung muss beim Ansetzen zur Zarge zeigen.
![Hilfsstege entfernen, Display schräg unter die Leiste schieben und Feder einrasten lassen](Anleitung.png)

1. Im seitlichen Schlitz des weißen Trägers die beiden 0,5 mm dünnen Hilfsstege bündig entfernen. Sie sind im Bild orange markiert und im Druck weiß. Den durchgehenden Federbügel und die Haltenase stehen lassen. Vor dem Einsetzen den Schlitz auf Fäden prüfen.
2. Träger auf eine weiche Unterlage legen, Vorderseite nach unten. Display mit Glas nach unten schräg durch die breite Zargenaussparung einsetzen. Dabei die USB-Seite zuerst zum Frontrand führen. Die gegenüberliegende Kante bleibt hoch.
3. Das Display mit etwa 14° Neigung in Richtung der USB-Buchse unter die lange Leiste schieben. Die Feder auf der anderen Seite vorsichtig nach außen ziehen, die zweite Displaykante absenken und die Feder freigeben. Die Nase muss über dem schwarzen Rand liegen. Keine Kraft auf Glas oder Platine ausüben.
4. Über einer weichen Unterlage prüfen, ob beide Kanten gehalten werden. Erst danach das Kabel anschließen und den Träger an der Wandplatte einrasten.
5. Zum Abnehmen von der Wand oben und unten die weißen Drucklaschen zusammendrücken und den Träger festhalten. Das Display bleibt im Träger. Für einen Displaywechsel das Kabel abziehen, die weiße Seitenfeder nach außen bewegen, die Displaykante dort anheben und aus der festen Leiste schieben.

[Hilfsstege im Detail](Stege.png) · [Einschieben](Einschieben.png) · [Einhaken](Einhaken.png) · [Eingerastet](Eingerastet.png) · [Haltenase](Sicherung.png) · [Seitenansicht](Profil.png)

## Druck und Prüfung

Bambu Studio 02.09.02.65 hat alle fünf 3MF-Projekte ohne Plattenwarnung geslicet. [Beide Teile zusammen](P2S/Wandhalter-V3.1.3mf) benötigen rechnerisch 34,13 g weißes PETG und rund 81 Minuten. Es gibt keinen Filamentwechsel. Die CLI meldete fehlende Preset- und Farbangaben sowie einen Parserfehler bei T65535. Im erzeugten G-Code stehen P2S, weißes PETG und 0,20 mm. Start- und Endcode im Projekt stimmen mit den installierten P2S-Vorlagen überein, einschließlich T65535 im Endcode. Die zwei Hilfsstege begrenzen die freien Abschnitte des Federschlitzes auf etwa 16 mm. Vor dem Einbau auf Durchhang prüfen.

Die feste Leiste ist 29 mm lang und übergreift nominell 1,20 mm, die federnde Nase 0,95 mm. An den geraden Seiten bleiben je 0,40 mm, an den Halteschrägen rechnerisch 0,30 bzw. 0,35 mm. Der STEP-Körper ließ sich um jeweils 0,29 mm seitlich verschieben. Zwischen Wandplatte und Träger bleiben an der engsten Stelle 0,20 mm. Beide Halter überlappen beim simulierten axialen Herausziehen den Rand. Der schräge Einsetzweg wurde in 71 Positionen am STEP-Körper geprüft. Dabei wurde die Nase idealisiert um 1,30 mm nach außen versetzt. Der Federweg, der Sitz am konkreten Display und die Haltekraft sind nicht physisch getestet. Bei Widerstand nicht weiterdrücken.

Der Träger bleibt für die 20-mm-Zarge ausgeklinkt. Wand bis Displayrückseite 25 mm, bis Vorderkante 38,6 mm. Die Aussparung ist 22 mm tief. Der Abstand von der Kabelmitte zur Zarge muss mehr als 40,5 mm betragen. Prüfe die aus Fotos geschätzte Position mit der Schablone und dem echten Stecker. Display.step basiert auf dem [Displayprojekt](https://github.com/StasonJatham/JC3248W535-Blender) und dem Beitrag von zhangfan3765 unter GPL 3.0. Halter.py läuft mit FreeCAD-Python im Projektordner. Die druckbaren Dateien enthalten die Hilfsstege, Halter.blend zeigt den montierten Zustand.
