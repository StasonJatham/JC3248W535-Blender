# JC3248W535 · Mechanical reference

All dimensions in mm. Viewed from the back with microSD at the top, X points right, Y up, Z from the front towards the rear. The origin is at the centre of the front plane. In Blender, 1 scene unit represents 1 mm.

## From the [STEP reference](models/JC3248W535.step)

| Feature | Nominal geometry |
|---|---|
| Overall envelope | 94.50 × 62.00 × 12.00 |
| Front | 5.00 thick, corner radius 4.00 |
| Display area | 73.40 × 49.00, recessed 0.10 |
| Rear body | 82.94 × 58.36 × 7.00 |
| Mounting centres | X ±42.15, Y ±26.15 (84.30 × 52.30 pitch) |
| Corner bosses | Ø 6.10, top at Z 10.00 |
| Blind holes | Ø 2.50, cylindrical depth 4.00 plus a conical tip of about 0.75 |

The neutral STEP file retains its original CAD coordinates. To align it with Blender, rotate 180° around Y at the origin and then translate +5 mm along Z. The STEP is a community reference. Thread type, production tolerances and fit on actual hardware are unverified.

## Reconstructed features in Blender

Approximate centres based on the [rear photograph](https://done.land/assets/img/jc3248w535_connectors.png) and the [GUITION product information](https://www.guition.com/esp32-display-module/esp32-module-screen). Coordinates describe this model only.

| Feature | X | Y |
|---|---:|---:|
| USB-C | 34.45 | 4.80 |
| P1 power, 4 pins | 34.45 | −5.50 |
| P2 I/O, 8 pins | 4.00 | −23.90 |
| P3, 4 pins | −18.40 | −23.90 |
| P4, 4 pins | −29.65 | −24.00 |
| Speaker | 21.80 | −23.60 |
| Battery | 22.55 | 23.30 |
| Battery switch | 30.40 | 24.20 |
| Reset / Boot | −36.10 / −33.00 | −17.90 |
| microSD opening | −8.50 | 29.18 |
| Four cover screws | −25.30 / 29.45 | −20.80 / 20.20 |

The model assumes flush screw heads at Z 12.00, a 1.20 cover, a 1.05 wall and a 0.23 cover gap. The brass rings, connector depths, screw dimensions and internal components are illustrative. Check cable clearance, fasteners and enclosure fit against your own board.
