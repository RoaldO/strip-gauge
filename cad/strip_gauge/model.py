"""Strip-gauge bars for a scissor wire stripper, in print orientation (bottom on the bed)."""
from functools import cache

from build123d import Align, Box, Cylinder, FontStyle, Pos, Text, extrude

from cad.strip_gauge import params as p


def label_text(label, h):
    return f"{label} {h:.1f}"


def step_z(h):
    """Top of the step above the bottom for a strip length h."""
    return h - p.BLADE_OFFSET


def _text(txt, size):
    return extrude(Text(txt, font_size=size, font=p.FONT, font_style=FontStyle.BOLD,
                        align=(Align.CENTER, Align.CENTER)), amount=p.TEXT_DEPTH)


@cache
def text_size():
    """Largest font size (0.1 steps) at which every label fits the high strip of its bar."""
    room_x, room_y = p.L - 2 * p.TEXT_MARGIN, p.W - p.STEP_D - 2 * p.TEXT_MARGIN
    size = 8.0
    while size > 1.0:
        boxes = [_text(label_text(lb, h), size).bounding_box().size for lb, h in p.STEPS]
        if all(b.X <= room_x and b.Y <= room_y for b in boxes):
            return round(size, 1)
        size -= 0.1
    raise ValueError("labels don't fit")


def bar(label, h):
    """One bar: a step of strip length h along the whole front edge (y = 0)."""
    part = Box(p.L, p.W, p.T, align=(Align.MIN,) * 3)
    z = step_z(h)
    part -= Pos(0, 0, z) * Box(p.L, p.STEP_D, p.T - z + 1, align=(Align.MIN,) * 3)
    for x in p.MAG_X:
        part -= Pos(x, p.MAG_Y, 0) * Cylinder(p.MAG_D / 2, p.MAG_DEPTH,
                                              align=(Align.CENTER, Align.CENTER, Align.MIN))
    part -= Pos(p.L / 2, p.MAG_Y, p.T - p.TEXT_DEPTH) * _text(label_text(label, h), text_size())
    return part


def bars():
    """{label: bar} for every connector in params.STEPS."""
    return {label: bar(label, h) for label, h in p.STEPS}
