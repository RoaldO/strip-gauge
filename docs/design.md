# Strip gauges — design and decisions

Started 2026-12-09 in `scratch/strip-gauge/` (Roald); moved to its own repo on 2026-12-14
to publish it on Printables. The geometry did not change in the move: the STLs are
byte-identical to the printed ones.

Four small bars, one per connector. Each sticks to the blade of the scissor wire stripper
(Someline 3018WS, from the Someline crimping tool kit) with 3 magnets (3 × 2 mm). The wire
comes up along the front edge. Its end must be level with the top of the step for that
connector, so the step height above the bottom is the strip length.

The strip lengths are typical values. Check them against the datasheet of the crimp
contacts you use.

## Decisions

- **Step on the outer edge, open to the side.** The wire stands beside it. The step edges
  get **no** chamfer: they are the reference you feel with your fingernail.
- **Magnet holes Ø3.4 × 2.3.** That leaves room for thin CA glue, and the magnet sits
  0.3 mm below the bottom, so sanding never reaches it. The holes are under the high part
  only: under a 1 mm step only 0.2 mm would be left.
- **Separate bars, not one bar with 4 steps (Roald).** With the magnets on, a bar can't
  slide along the blade to bring another step next to the wire. Each bar has one step
  along its whole front edge.
- **Labels with the value.** For example "DP 2.7": bold, engraved 0.4 mm deep. The font
  size is the largest that fits (5.0 mm).
- **Steps above ~3 mm don't fit.** The magnets need the full 3.5 mm. Ferrules, screw
  terminals and Wago (6–11 mm) need a taller block.
- **Public repo + Printables (2026-12-14, [model 1956816](https://www.printables.com/model/1956816)).** Same layout as the other Printables models
  (dso138mini-case, lcr-t4-case): `cad/`, tests, a `make printables` package with renders
  from the 3D viewer via headless Chrome. License CC BY-NC-SA 4.0.

## Print

slicer-profiles, Tinmorry PETG Metallic Space Grey (#13), `mooi`, with two overrides:
- `layer_height=0.1`, so every step falls exactly on a layer (first layer 0.2);
- `ironing=1` with `ironing_type=top`, for readable labels and flat steps.

All four on one bed, as separate objects: 37 min, 2.5 g.

## After printing: BLADE_OFFSET

The bar lies against the outer face of the blade, but the stripper cuts at the cutting
edge. So the real strip length can differ from the step height by a fixed amount.

1. Glue the magnets in (thin CA), let it set, and sand the bottom flat.
2. Put the DP bar on the blade. Push a wire up until its end is level with the step,
   and strip it.
3. Measure the stripped length with a caliper.
4. Work out the difference: **measured − 2.7**. Put that in `BLADE_OFFSET` in
   `cad/strip_gauge/params.py`, run `make gauges` and slice again. All steps move by the
   same amount.

## Results

| Date | What | Result |
|---|---|---|
| 2026-12-09 | DP bar printed alone as a trial, measured with and without magnets | **Right as it is** (Roald): `BLADE_OFFSET` stays 0 |
| 2026-12-09 | PH, XH, KK on one bed (28 min, 1.8 g) | printed. All 4 bars ride on the stripper, on the front and back of both blades, and go with it into its compartment in the connector assortment box |
