"""All dimensions of the strip gauges (mm). Roald, 2026-12-09.

One bar per connector. It sticks to the stripper blade with 3 small magnets. The wire comes
up along the front edge; its end must be level with the top of the step, so the step height
above the bottom is the strip length. Decisions: docs/design.md.
"""

# ---- bar (Roald) -------------------------------------------------------------
L, W, T = 20.0, 10.0, 3.5          # length (x), width (y), thickness (z)

# ---- one bar per (label, strip length) ---------------------------------------
# typical strip lengths of the crimp contacts; check against your contacts' datasheets
STEPS = [("PH", 1.7),              # JST PH, 2.0 mm pitch: ~1.5-2.0
         ("XH", 2.2),              # JST XH, 2.5 mm pitch: ~2.0-2.5
         ("DP", 2.7),              # DuPont / KF2510, 2.54 mm: ~2.5-3.0
         ("KK", 3.0)]              # Molex KK / JST-SM: ~3.0
STEP_D = 4.0                       # step depth from the front edge (y), full length
BLADE_OFFSET = 0.0                 # blade face -> cutting edge; set after a test strip:
                                   # real strip length = step height + BLADE_OFFSET
LAYER = 0.1                        # print layer height; every step lands on a layer

# ---- magnets: 3 x 2 mm, glued (thin CA), never proud of the bottom -------------
MAG_D, MAG_DEPTH = 3.4, 2.3        # 0.4 / 0.3 room for glue; sits 0.3 below the bottom
MAG_X = (4.0, 10.0, 16.0)
MAG_Y = STEP_D + (W - STEP_D) / 2  # middle of the high strip

# ---- labels ------------------------------------------------------------------
TEXT_DEPTH = 0.4                   # bold, engraved in the high top face (ironed)
TEXT_MARGIN = 0.8                  # all round, inside the high strip
FONT = "DejaVu Sans"
