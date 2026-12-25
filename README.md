# JC3248W535 · ESP32-S3 3.5″ touch display

An editable Blender model of the black, enclosed GUITION / diymore display. Use it to plan a panel cutout, check where cables need space or show the display in a product rendering.

**[Download the project ZIP](https://github.com/StasonJatham/JC3248W535-Blender/archive/refs/heads/main.zip)** · [Wall mount V3.2](Wandhalterung/) · [Dimensions and accuracy](Dimensions.md) · [Deutsch](#deutsch)

![Rear view rendered in Blender with the USB-C socket, connectors, buttons and four corner bosses](images/Rueckseite.png)

## Choose a file

| Download | What you get |
|---|---|
| [Blender](https://raw.githubusercontent.com/StasonJatham/JC3248W535-Blender/main/models/JC3248W535.blend) | Editable scene with 205 mesh objects, materials, studio lighting and a camera. Tested with Blender 5.3.1. |
| [STEP](https://raw.githubusercontent.com/StasonJatham/JC3248W535-Blender/main/models/JC3248W535.step) | Simplified solid for CAD with the outer profile, display area, mounting bosses and blind holes. Connector and button details are in the Blender and GLB versions. |
| [GLB](https://raw.githubusercontent.com/StasonJatham/JC3248W535-Blender/main/models/JC3248W535.glb) | Detailed model with materials for other 3D applications. Scale verified by reimporting into Blender. |

**Nominal size 94.50 × 62.00 × 12.00 mm** · Active area 73.40 × 49.00 mm · Mounting pitch 84.30 × 52.30 mm

The dimensions come from a community STEP model. Connector locations, switch openings, internal parts and flush screw heads are reconstructed. Measure your own revision before machining a panel or printing a tight enclosure.

## Wall mount V3.2

The [two-piece wall mount](Wandhalterung/) holds the display beside a projecting door frame. Press the 55 mm straight left edge of the wall plate against the trim and mark both holes with a pencil. Remove the plate before drilling. Two screws secure the wall plate. Squeeze the top and bottom tabs to remove the carrier. A separate side clip retains the display.

[White PETG · P2S project](https://github.com/StasonJatham/JC3248W535-Blender/releases/download/v3.2.0/Wandhalter-V3.2.3mf) · [Complete mount ZIP](https://github.com/StasonJatham/JC3248W535-Blender/releases/download/v3.2.0/Wandhalterung-V3.2.zip) · [Assembly guide](Wandhalterung/Montage.md) · [1:1 template](Wandhalterung/Schablone.pdf)

| Installed beside the door frame | Wall plate touching the trim |
|---|---|
| ![White carrier overlapping the wooden door frame](Wandhalterung/Montiert.png) | ![Left edge flush against the trim](Wandhalterung/Platte.png) |

Both parts print together from one spool of white PETG (38.60 g, about 87 minutes). The template assumes a door frame on the left. Rotate the screen and touch mapping by 180° relative to V3 if needed. Remove the two thin webs marked in orange in the guide before inserting the display. The geometry and slicer output have been checked digitally. Physical fit and retention still need testing.

## Application ideas

| Meeting room | Desktop |
|---|---|
| ![Room availability display fixed to the wall beside a glass door](images/meeting-room.png) | ![CPU and GPU dashboard clipped to the lower front edge of a monitor](images/monitor.png) |
| Route power through the fixed wall behind the screen, clear of the moving door. | Keep system statistics in view below the main screen. |

These are AI-generated illustrations. The printable wall mount is shown in the renders above. The monitor clip, screen graphics and firmware in these illustrations are not included.

## Open, edit and export

1. Unzip the project and open `models/JC3248W535.blend` in Blender. No add-ons or external textures are needed.
2. In the Outliner, toggle the eye beside **03 Rückdeckel** to see under the rear cover. Hide **04 Deckelschrauben** to remove the screws. **06 Anschlüsse und Taster** contains the sockets and buttons.
3. For a single part, select it and use **File → Export → STL** with **Selection Only** enabled. For a slicer that reads coordinates in millimetres, use scale **1** and leave **Scene Unit** off. Check the dimensions after import.
4. For a complete scene in another application, use the supplied GLB. The Blender scene uses one unit per millimetre. The included export script converts to metres for glTF.

| Front | Rear connections | microSD slot |
|---|---|---|
| ![Front glass and inactive display](images/Front.png) | ![Straight rear view showing all connectors](images/Anschluesse.png) | ![Top edge and recessed microSD opening](images/Oben.png) |

## Deutsch

[Projekt als ZIP herunterladen](https://github.com/StasonJatham/JC3248W535-Blender/archive/refs/heads/main.zip), entpacken und **models/JC3248W535.blend** in Blender öffnen. Über das Augensymbol im Outliner lassen sich Deckel, Schrauben und Anschlüsse getrennt ausblenden. Für einzelne Teile beim STL-Export **Nur Auswahl** aktivieren. Bei einem Slicer mit Millimetern den Maßstab auf **1** setzen und die Umrechnung über die Szeneneinheit ausschalten.

Die STEP-Datei enthält die vereinfachte Gehäuseform. Blender und GLB enthalten zusätzlich die rekonstruierten Details. Die Bilder an der Wand neben der Tür und am Monitor zeigen mögliche Anwendungen. Halte die linke Anschlagkante der Wandplatte direkt an die Zarge und markiere beide Löcher mit einem Bleistift. Die [Wandhalterung V3.2](Wandhalterung/) für eine links liegende Zarge ([weiße 3MF](https://github.com/StasonJatham/JC3248W535-Blender/releases/download/v3.2.0/Wandhalter-V3.2.3mf) · [ZIP](https://github.com/StasonJatham/JC3248W535-Blender/releases/download/v3.2.0/Wandhalterung-V3.2.zip)) ist mit [Montageanleitung](Wandhalterung/Montage.md) und [Bohrschablone](Wandhalterung/Schablone.pdf) enthalten. Monitorclip und Software sind nicht enthalten. Vor einer passgenauen Fertigung die [Maße](Dimensions.md) am eigenen Gerät prüfen.

## Rebuild from source

Work in a copy. These commands overwrite generated files. Run them from the repository root in separate processes.

```sh
blender -b --factory-startup --python-exit-code 1 -P source/Modell.py
blender -b models/JC3248W535.blend --python-exit-code 1 -P source/export_glb.py
```

The first command builds the scene from the included JSON meshes, checks closed meshes, dimensions and opening centre lines, then renders the four views. The second scales the meshes in memory for GLB export. It leaves the saved Blender file unchanged.

To regenerate the two JSON meshes after editing the STEP geometry, run `python source/Geometrie.py` first using a Python environment that can import FreeCAD and Part. Tested with FreeCAD 26.3.0. The regular Blender build needs no FreeCAD installation.

## Source and licence

Derived from [zhangfan3765’s OSHWHub project](https://oshwhub.com/zhangfan3765/xiao-zhi-zhuan-jie-ban), attachment `JC3248W535盒子.STEP`, listed under GPL 3.0. The first solid was extracted and re-exported as STEP. The Blender version adds a hollow rear shell, removable cover, ports, switches, fasteners, simplified electronics and materials. Changes published by [StasonJatham](https://github.com/StasonJatham) on 2026-12-25 under [GPL-3.0-only](LICENSE).

The upstream project title uses JC3548W535. Its attachment name and geometry match the JC3248W535 reference used here. See [GUITION product information](https://www.guition.com/esp32-display-module/esp32-module-screen) and the [rear photograph](https://done.land/assets/img/jc3248w535_connectors.png) used for layout. This is an independent community model.
