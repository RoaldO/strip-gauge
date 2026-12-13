---
# Printables listing for the strip gauges. `make printables` copies this file, the STL/STEP
# files, the photos and renders to build/printables/strip-gauge/. Text below the front matter is the description,
# in English (Printables audience).
name: Magnetic strip-length gauges for a scissor wire stripper (JST PH/XH, DuPont, Molex KK)
license: Creative Commons — Attribution — Noncommercial — Share Alike (CC BY-NC-SA 4.0)
category: Tools > Other Tools
tags: [wire stripper, strip length, crimp, JST, JST PH, JST XH, DuPont, Molex KK, gauge, magnet, electronics, workbench]
---

Crimp contacts want the wire stripped to an exact length, and with small connectors that
length is only 2–3 mm. These little bars make it repeatable. One bar clicks onto the blade of
a scissor-type wire stripper with three small magnets. Push the wire up along the bar until
its end is level with the top of the step, close the stripper, and pull. The stripped length
is the step height.

There is one bar per connector, with the value engraved on top:

| Bar | Connector | Strip length |
|---|---|---|
| PH 1.7 | JST PH (2.0 mm pitch) | 1.7 mm |
| XH 2.2 | JST XH (2.5 mm pitch) | 2.2 mm |
| DP 2.7 | DuPont / KF2510 (2.54 mm pitch) | 2.7 mm |
| KK 3.0 | Molex KK / JST-SM | 3.0 mm |

These are typical values. Check them against the datasheet of the crimp contacts you use.

Each bar is 20 × 10 × 3.5 mm. The step runs along the whole front edge and is open to the
side, so the wire stands right next to it. The step edge has no chamfer on purpose: it is the
reference you feel with your fingernail.

I made separate bars instead of one bar with four steps. With the magnets on, you can't slide
a bar along the blade to bring another step next to the wire, so you swap bars instead. All
four ride along on the stripper (front and back of both blades) and go into the box with it.

Made for and tested on the Someline 3018WS (30–18 AWG), the wire stripper that comes in the
Someline crimping tool kit. Any scissor stripper with a flat steel blade should work.

## Parts

| File | Qty | Notes |
|---|---|---|
| `strip-gauge-PH.stl` | 1 | step 1.7 mm |
| `strip-gauge-XH.stl` | 1 | step 2.2 mm |
| `strip-gauge-DP.stl` | 1 | step 2.7 mm |
| `strip-gauge-KK.stl` | 1 | step 3.0 mm |

STEP files are included too.

## Hardware

- 3 × magnet 3 × 2 mm per bar (12 for the set)
- Thin CA glue

## Printing

- PETG (mine: Tinmorry PETG Metallic, Space Grey). PLA works too.
- Bottom on the bed, no support.
- **0.1 mm layers.** Every step height is a multiple of 0.1 mm, so each step lands exactly on
  a layer. Keep the first layer at 0.2 mm.
- **Ironing on the top surfaces** makes the labels readable and the steps flat.
- All four on one bed: about 37 min and 2.5 g.

## Assembly

1. Put a drop of thin CA in each magnet hole and press a magnet in. The holes are 2.3 mm deep,
   so the magnet sits 0.3 mm below the bottom.
2. Let the glue set, then sand the bottom flat on sandpaper on a flat surface. The magnets
   stay clear of the sandpaper.

## Use

1. Put the bar on the blade, with the step towards the cutting notches.
2. Push the wire up through the notch until its end is level with the top of the step.
3. Close the stripper and pull the insulation off.

## Check your stripper first

The bar lies on the face of the blade, but the stripper cuts at its cutting edge. On my
stripper the two are at the same height, so the strip length matches the step height
exactly. On another stripper there may be a fixed offset. Strip one wire with the DP bar and
measure it with a caliper. If it is not 2.7 mm, the source has a `BLADE_OFFSET` setting that
shifts all four steps by the same amount.

## Source

The model is parametric (build123d, Python). Bar size, the list of steps, magnet size and
`BLADE_OFFSET` are in `cad/strip_gauge/params.py`: https://github.com/RoaldO/strip-gauge.
