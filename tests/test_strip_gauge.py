import pytest

from cad.strip_gauge import model as m
from cad.strip_gauge import params as p

BARS = m.bars()


@pytest.mark.parametrize("label,h", p.STEPS)
def test_outline(label, h):
    bb = BARS[label].bounding_box()
    assert bb.size.X == pytest.approx(p.L)
    assert bb.size.Y == pytest.approx(p.W)
    assert bb.size.Z == pytest.approx(p.T)


@pytest.mark.parametrize("label,h", p.STEPS)
def test_step_height_is_strip_length(label, h):
    """Material just below the step top, none just above, along the whole front edge."""
    z = m.step_z(h)
    for x in (1.0, p.L / 2, p.L - 1.0):
        assert BARS[label].is_inside((x, p.STEP_D / 2, z - 0.05))
        assert not BARS[label].is_inside((x, p.STEP_D / 2, z + 0.05))


@pytest.mark.parametrize("label,h", p.STEPS)
def test_step_on_a_layer(label, h):
    assert round(m.step_z(h) / p.LAYER, 6).is_integer()


@pytest.mark.parametrize("label,h", p.STEPS)
def test_magnet_below_bottom(label, h):
    """The magnet hole is open at the bottom and closed above MAG_DEPTH."""
    part = BARS[label]
    assert not part.is_inside((p.MAG_X[0], p.MAG_Y, p.MAG_DEPTH - 0.05))
    assert part.is_inside((p.MAG_X[0], p.MAG_Y, p.MAG_DEPTH + 0.3))


def test_walls():
    assert p.MAG_Y - p.MAG_D / 2 - p.STEP_D >= 1.0              # hole -> step face
    assert p.T - p.MAG_DEPTH - p.TEXT_DEPTH >= 0.8              # above a magnet, under a label
    assert min(p.MAG_X) - p.MAG_D / 2 >= 1.0                    # hole -> end faces
    assert max(p.MAG_X) + p.MAG_D / 2 <= p.L - 1.0
    assert all(m.step_z(h) < p.T for _, h in p.STEPS)           # a step, not the full height


def test_label_readable():
    assert m.text_size() >= 4.0
