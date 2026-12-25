# V3.2 · Verliersicherung für das JC3248W535

Beide Druckteile sind weiß. Die Wandplatte dient als Anzeichenschablone. In der montierten Frontansicht liegt die Zarge links und USB-C rechts unten relativ zur Mitte. Prüfe, ob Anzeige und Touch-Koordinaten gegenüber V3 um 180° gedreht werden müssen.

[Zurück zur Dateiauswahl](README.md) · [Schablone als PDF](Schablone.pdf) · [Schablone als SVG](Schablone.svg)

## Wandplatte ausrichten

![Die linke Kante der weißen Wandplatte liegt direkt an der Zarge](Platte.png)

1. Die flache Rückseite an die Wand halten. Die vier Stützen zeigen zu dir, die Kabelöffnung liegt rechts. Die 55 mm lange Anschlagkante links bündig an die Zarge schieben.
2. Nach oben oder unten schieben, bis das Kabelloch im Fenster liegt. Die Platte muss flach an der Wand sitzen und oben und unten an der Zarge anliegen. Kabel und Stecker vorab mit dem Display prüfen. Die Platte übernimmt auch eine etwaige Schieflage der Zarge.
3. Beide Schraubenmitten mit einem spitzen Bleistift durch die kleinen Löcher markieren. Platte abnehmen. Leitungsverlauf prüfen und erst dann an den Markierungen bohren. Die Platte richtet die Punkte aus, den Bohrwinkel führst du selbst.
4. Mit zwei passenden Schrauben und Dübeln befestigen. Die Tasten oben und unten müssen frei bleiben. Die [Papierschablone](Schablone.pdf) ist optional.

Die Schraubenachsen liegen 22,225 mm rechts der Zarge und 30 mm senkrecht auseinander. Durchgang 4,2 mm, Kopfauflage 8,6 mm. Unter dem Kopf liegen 2,2 mm Kunststoff. Bei 30 mm Länge ab Kopfunterseite bleiben 27,8 mm für die Wand.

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

Bambu Studio 02.09.02.65 hat alle drei 3MF-Projekte ohne Plattenwarnung geslicet. [Beide Teile zusammen](P2S/Wandhalter-V3.2.3mf) benötigen rechnerisch 38,60 g weißes PETG und rund 87 Minuten. Es gibt keinen Filamentwechsel. Die CLI meldete fehlende Preset- und Farbangaben sowie einen Parserfehler bei T65535. Im erzeugten G-Code stehen P2S, weißes PETG und 0,20 mm. Start- und Endcode im Projekt stimmen mit den installierten P2S-Vorlagen überein, einschließlich T65535 im Endcode. Die zwei Hilfsstege begrenzen die freien Abschnitte des Federschlitzes auf etwa 16 mm. Vor dem Einbau auf Durchhang prüfen.

Die feste Leiste ist 29 mm lang und übergreift nominell 1,20 mm, die federnde Nase 0,95 mm. An den geraden Seiten bleiben je 0,40 mm, an den Halteschrägen rechnerisch 0,30 bzw. 0,35 mm. Der STEP-Körper ließ sich um jeweils 0,29 mm seitlich verschieben. Zwischen Wandplatte und Träger bleiben an der engsten Stelle 0,20 mm. Beide Halter überlappen beim simulierten axialen Herausziehen den Rand. Der schräge Einsetzweg wurde in 71 Positionen am STEP-Körper geprüft. Dabei wurde die Nase idealisiert um 1,30 mm nach außen versetzt. Der Federweg, der Sitz am konkreten Display und die Haltekraft sind nicht physisch getestet. Bei Widerstand nicht weiterdrücken.

Der Träger bleibt für die 20-mm-Zarge ausgeklinkt. Wand bis Displayrückseite 25 mm, bis Vorderkante 38,6 mm. Die Platte liegt mit 0 mm Abstand seitlich an der Zarge an. Die abnehmbare Hülle hat 0,5 mm Luft zur 20 mm vorstehenden Zarge. Das 19 × 25 mm große Fenster ist auf eine aus dem Foto geschätzte Kabelmitte von 47,5 mm rechts der Zarge ausgelegt. Ein 9-mm-Loch passt rechnerisch bei 43 bis 48 mm Abstand hinein. Ob der Stecker durch die Wand passt und das Kabel spannungsfrei sitzt, hängt vom realen Loch und Stecker ab.

Display.step basiert auf dem [Displayprojekt](https://github.com/StasonJatham/JC3248W535-Blender) und dem Beitrag von zhangfan3765 unter GPL 3.0. Halter.py läuft mit FreeCAD-Python im Projektordner. Die druckbaren Dateien enthalten die Hilfsstege, Halter.blend zeigt den montierten Zustand.
