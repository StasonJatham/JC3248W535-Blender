# Wandhalterung V3.2 · JC3248W535

Die weiße Wandplatte wird mit zwei Schrauben befestigt. Der weiße Träger rastet oben und unten ein. Eine feste Leiste und eine seitliche Feder halten das Display auch beim Abnehmen im Träger. Das USB-C-Kabel läuft durch die Wand hinter dem Anschluss. Die Türzarge liegt von vorne gesehen links, die USB-C-Buchse rechts.

**[Bambu Studio · 3MF](https://github.com/StasonJatham/JC3248W535-Blender/releases/download/v3.2.0/Wandhalter-V3.2.3mf)** · [Komplettpaket als ZIP](https://github.com/StasonJatham/JC3248W535-Blender/releases/download/v3.2.0/Wandhalterung-V3.2.zip) · [Montageanleitung](Montage.md) · [A4-Schablone](Schablone.pdf) · [V3 in Schwarz und Weiß](https://github.com/StasonJatham/JC3248W535-Blender/releases/tag/v3.0.0)

**Ohne Abmessen anzeichnen.** Die 55 mm lange linke Kante der Wandplatte direkt an die Zarge legen. Platte in der Höhe am Kabelloch ausrichten, beide Schraubenlöcher mit Bleistift markieren und die Platte abnehmen. Die Zarge gibt die Ausrichtung vor.

| Anschlag direkt am Holz, 0 mm Abstand | Montierter Träger |
|---|---|
| ![Anschlag links](Platte.png) | ![Träger an der Zarge](Montiert.png) |

> **Stand des Entwurfs** — Geometrie und Slicing sind digital geprüft. Ein Testdruck und die Passprobe am echten Display stehen aus. Prüfe vor dem Bohren die Position von Zarge, Kabel und Befestigungspunkten.

## Welche Datei brauche ich?

| Vorhaben | Dateien |
|---|---|
| Beide Teile auf einer Platte drucken | [P2S-Projekt mit weißem PETG](P2S/Wandhalter-V3.2.3mf) |
| Nur den neuen Träger drucken | [3MF](Traeger/Traeger_p2s_petg.3mf) · [STL](Traeger.stl) · [STEP](Traeger.step) |
| Nur die Wandplatte drucken | [3MF](Wandplatte/Wandplatte_p2s_petg.3mf) · [STL](Wandplatte.stl) · [STEP](Wandplatte.step) |
| Die Verriegelung zwischen Wand und Träger ausprobieren | [Feder](Probe/Feder/Feder_p2s_petg.3mf) · [Raste](Probe/Raste/Raste_p2s_petg.3mf) · [STL und STEP](Probe/) |
| Die Baugruppe bearbeiten | [Blender](Halter.blend) · [STEP in Einbaulage](Montage.step) · [FreeCAD-Skript](Halter.py) |

Die beiden Probestücke sind optional. Sie testen die Wandverriegelung. Für die seitliche Displaysicherung brauchst du den ganzen Träger.

## Drucken

Öffne die 3MF in Bambu Studio als Projekt. Wähle weißes PETG für Filament 1, prüfe Drucker und Platte und slice neu. Die Sichtfläche des Trägers liegt auf dem Bett. Entferne beide dünnen Hilfsstege vor dem Einsetzen des Displays.

| Einstellung | Gemeinsames Projekt |
|---|---|
| Drucker und Material | Bambu Lab P2S · 0,4-mm-Düse · Bambu PETG Basic · Textured PEI |
| Schichten | 0,20 mm · 4 Wände · 15 % Füllung |
| Reihenfolge | Beide Teile gemeinsam, Schicht für Schicht |
| Material | Eine Rolle Weiß, kein Wechsel |
| Stützen | Keine automatischen Stützen, kein Brim. Zwei eingebaute Hilfsstege nach dem Druck entfernen. |
| Schätzung | 1 h 26 min 36 s · 38,60 g |

![Beide Teile auf der gemeinsamen Druckplatte](P2S/Druckplatte.png)

[Ergebnis des Slicers](P2S/Pruefung.json) · [Prüfung und Grenzen](Montage.md#druck-und-prüfung). Die 3MF-Projekte enthalten die Einstellungen. Generierter G-Code ist ab V3.1 nicht mehr im Download enthalten.

## Einbau und Mechanik

![Schritte zur Montage von der Rückseite, mit den beiden zu entfernenden Hilfsstegen in Orange](Anleitung.png)

Die [Montageanleitung](Montage.md) beschreibt den Einsatz der Schablone, die Wandbefestigung und das Entriegeln. Bei einer 20 mm vorstehenden Zarge hat die abnehmbare Hülle 0,5 mm Spiel zur Zarge. Zwischen Displayrückseite und Wand bleiben 25 mm.

| Wandplatte mit Kabelweg | Baugruppe | Innenansicht |
|---|---|---|
| ![Wandplatte mit USB-Kabel und vier Auflagen](Platte.png) | ![Träger, Display und Wandplatte auseinandergezogen](Explosionsansicht.png) | ![Blick in den leeren Displayträger](Innenseite.png) |

## Modell anpassen

Für Änderungen in einer Kopie arbeiten. Die Skripte überschreiben generierte Dateien. Im Ordner `Wandhalterung` zuerst `Halter.py` mit einem Python-Interpreter ausführen, der FreeCAD, Part und MeshPart laden kann. Das Skript liest [Display.step](Display.step), prüft die Geometrie und schreibt STEP und STL. Die 3MF-Projekte müssen nach Geometrieänderungen neu erstellt werden.

Die Blender-Szene und die Einzelansichten lassen sich anschließend mit folgendem Befehl erzeugen.

```sh
blender -b ../models/JC3248W535.blend --python-exit-code 1 -P Vorschau.py
```

Die bebilderte Anleitung ist separat erstellt. Die [Quellen und die Lizenz](https://github.com/StasonJatham/JC3248W535-Blender#source-and-licence) des Displaymodells gelten auch für die hier verwendete Referenz.
