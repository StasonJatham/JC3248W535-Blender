# Wandhalterung V3 · JC3248W535

Die schwarze Wandplatte wird mit zwei Schrauben befestigt. Der weiße Träger rastet oben und unten ein. Eine feste Leiste und eine seitliche Feder halten das Display auch beim Abnehmen im Träger. Das USB-C-Kabel läuft durch die Wand hinter dem Anschluss.

**[Gemeinsames Bambu-Studio-Projekt herunterladen](https://raw.githubusercontent.com/StasonJatham/JC3248W535-Blender/main/Wandhalterung/P2S/Wandhalter-V3.3mf)** · [Montageanleitung](Montage.md) · [A4-Schablone](Schablone.pdf) · [English overview](../README.md#wall-mount-v3)

![Weißer Displayträger an der Wand mit Aussparung für die vorstehende Türzarge](Montiert.png)

> **Stand des Entwurfs** — Geometrie und Slicing sind digital geprüft. Ein Testdruck und die Passprobe am echten Display stehen aus. Prüfe vor dem Bohren die Position von Zarge, Kabel und Befestigungspunkten.

## Welche Datei brauche ich?

| Vorhaben | Dateien |
|---|---|
| Beide Teile auf einer Platte drucken | [P2S-Projekt mit Schwarz und Weiß](P2S/Wandhalter-V3.3mf) |
| Nur den neuen Träger drucken | [3MF](Traeger/Traeger_p2s_petg.3mf) · [STL](Traeger.stl) · [STEP](Traeger.step) |
| Nur die Wandplatte drucken | [3MF](Wandplatte/Wandplatte_p2s_petg.3mf) · [STL](Wandplatte.stl) · [STEP](Wandplatte.step) |
| Die Verriegelung zwischen Wand und Träger ausprobieren | [Feder](Probe/Feder/Feder_p2s_petg.3mf) · [Raste](Probe/Raste/Raste_p2s_petg.3mf) · [STL und STEP](Probe/) |
| Die Baugruppe bearbeiten | [Blender](Halter.blend) · [STEP in Einbaulage](Montage.step) · [FreeCAD-Skript](Halter.py) |

Die beiden Probestücke sind optional. Sie testen die Wandverriegelung. Für die seitliche Displaysicherung brauchst du den ganzen Träger.

## Drucken

Öffne die 3MF in Bambu Studio als Projekt. Ordne im gemeinsamen Auftrag **Filament 1 Schwarz** und **Filament 2 Weiß** den passenden AMS-Fächern zu. Bei den Einzelprojekten die Farbe selbst wählen. Die STL-Dateien liegen bereits in Druckrichtung, die Sichtfläche des Trägers liegt auf dem Bett.

| Einstellung | Gemeinsames Projekt |
|---|---|
| Drucker und Material | Bambu Lab P2S · 0,4-mm-Düse · Bambu PETG Basic · Textured PEI |
| Schichten | 0,20 mm · 4 Wände · 15 % Füllung |
| Reihenfolge | Nach Objekt, zuerst die niedrigere Wandplatte, dann der Träger |
| Abstand und Farbwechsel | 82,6 mm zwischen den Teilen · ein Wechsel |
| Stützen | Keine automatischen Stützen, kein Brim. Zwei eingebaute Hilfsstege nach dem Druck entfernen. |
| Schätzung | 1 h 37 min 33 s · 12,61 g Schwarz und 22,53 g Weiß |

Die Unterordner `sliced/` enthalten den G-Code der geprüften P2S-Konfiguration. Für einen eigenen Druck die 3MF öffnen, Drucker, Düse, Druckplatte und Filament prüfen und neu slicen. Bei verändertem Aufbau die Freiräume für den Druck nach Objekt erneut prüfen. [Schichtansicht](P2S/Schichten.png) · [Prüfbericht](P2S/Pruefung.json)

## Einbau und Mechanik

![Schritte zur Montage von der Rückseite, mit den beiden zu entfernenden Hilfsstegen in Orange](Anleitung.png)

Die [Montageanleitung](Montage.md) beschreibt den Einsatz der Schablone, die Wandbefestigung und das Entriegeln. Die Aussparung ist 22 mm tief und für eine 20 mm vorstehende Zarge ausgelegt. Zwischen Displayrückseite und Wand bleiben 25 mm.

| Wandplatte mit Kabelweg | Baugruppe | Innenansicht |
|---|---|---|
| ![Wandplatte mit USB-Kabel und vier Auflagen](Platte.png) | ![Träger, Display und Wandplatte auseinandergezogen](Explosionsansicht.png) | ![Blick in den leeren Displayträger](Innenseite.png) |

## Modell anpassen

Für Änderungen in einer Kopie arbeiten. Die Skripte überschreiben generierte Dateien. Im Ordner `Wandhalterung` zuerst `Halter.py` mit einem Python-Interpreter ausführen, der FreeCAD, Part und MeshPart laden kann. Das Skript liest [Display.step](Display.step), prüft die Geometrie und schreibt STEP und STL. Die 3MF-Projekte und der G-Code müssen nach Geometrieänderungen neu erstellt werden.

Die Blender-Szene und die Einzelansichten lassen sich anschließend mit folgendem Befehl erzeugen.

```sh
blender -b ../models/JC3248W535.blend --python-exit-code 1 -P Vorschau.py
```

Die bebilderte Anleitung ist separat erstellt. Die [Quellen und die Lizenz](../README.md#source-and-licence) des Displaymodells gelten auch für die hier verwendete Referenz.
