"""CLI: export the strip gauges, a 3D preview, or the Printables upload package.

    uv run python -m cad.strip_gauge.build              -> build/strip-gauge-<label>.step + .stl
    uv run python -m cad.strip_gauge.build --viewer     -> build/strip-gauge-viewer.html
    uv run python -m cad.strip_gauge.build --printables -> build/printables/strip-gauge/
"""
import base64
import json
import shutil
import subprocess
import sys
from pathlib import Path

from build123d import Align, Cylinder, Pos, export_step, export_stl

from cad.strip_gauge import model as m
from cad.strip_gauge import params as p

OUT = Path("build")
GAP = 6.0                          # between bars in the preview / renders (y)


def _export(part, path, step=True):
    path.parent.mkdir(parents=True, exist_ok=True)
    if step:
        export_step(part, str(path.with_suffix(".step")))
    export_stl(part, str(path.with_suffix(".stl")))
    print(f"wrote {path.with_suffix('.stl')}")


def parts(out=OUT):
    for label, part in m.bars().items():
        _export(part, out / f"strip-gauge-{label}")
    print(f"label font {m.text_size():.1f} mm")


def _b64(shape):
    OUT.mkdir(exist_ok=True)
    tmp = OUT / "_viewer.stl"
    export_stl(shape, str(tmp))
    data = base64.b64encode(tmp.read_bytes()).decode()
    tmp.unlink()
    return data


TEMPLATE = Path("docs/viewer/part-viewer.html")
COLORS = ["--c-front", "--c-back", "--c-bed", "--c-tool"]


def viewer():
    """The four bars in a row (front edge = step towards the viewer), magnets in place."""
    layers, magnets = [], None
    for i, (label, part) in enumerate(m.bars().items()):
        at = Pos(0, -i * (p.W + GAP), 0)
        layers.append(dict(key=label, label=label, color=COLORS[i % len(COLORS)], on=True,
                           b64=_b64(at * part)))
        for x in p.MAG_X:
            mag = at * Pos(x, p.MAG_Y, p.MAG_DEPTH - 2.0) * Cylinder(
                1.5, 2.0, align=(Align.CENTER, Align.CENTER, Align.MIN))
            magnets = mag if magnets is None else magnets + mag
    layers.append(dict(key="magnets", label="Magnets 3 × 2", color="--c-base", on=True,
                       b64=_b64(magnets)))
    specs = [["Bar", f"{p.L:g} × {p.W:g} × {p.T:g} mm"],
             ["Steps", ", ".join(m.label_text(lb, h) for lb, h in p.STEPS)],
             ["Magnets", f"3 × (3 × 2 mm) per bar, holes Ø{p.MAG_D} × {p.MAG_DEPTH}"],
             ["Print", f"{p.LAYER} mm layers, ironing on top"]]
    data = {"title": "Strip gauges", "sub": "scissor wire stripper · build123d",
            "layers": layers, "specs": specs}
    page = OUT / "strip-gauge-viewer.html"
    page.write_text(TEMPLATE.read_text().replace('"__DATA__"', json.dumps(data)))
    print(f"wrote {page}")
    return page


LISTING = Path("docs/printables/strip-gauge.md")
PHOTOS = Path("docs/photos")
SHOTS = {"render-1-labels": "&theta=-70&phi=50",
         "render-2-steps": "&theta=-110&phi=70",
         "render-3-magnets": "&theta=-60&phi=135&hide=grid"}


def printables():
    """Upload package: STL + STEP per bar, listing text, photos and renders
    -> build/printables/strip-gauge/ (docs/printables/strip-gauge.md)."""
    out = OUT / "printables" / "strip-gauge"
    if out.exists():
        shutil.rmtree(out)
    parts(out)
    (out / "listing.md").write_text(LISTING.read_text())
    for photo in sorted(PHOTOS.glob("*.jpg")):
        shutil.copy(photo, out / photo.name)
    page = viewer().resolve().as_uri() + "?shot&hide=grid&zoom=1.05"
    for name, view in SHOTS.items():
        png = (out / f"{name}.png").resolve()
        subprocess.run(["google-chrome", "--headless=new", "--use-angle=swiftshader",
                        "--enable-unsafe-swiftshader", "--hide-scrollbars", "--window-size=1600,1200",
                        "--virtual-time-budget=4000", f"--screenshot={png}", page + view],
                       check=True, capture_output=True)
        print(f"wrote {png.relative_to(Path.cwd())}")


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    {(): parts, ("--viewer",): viewer, ("--printables",): printables}.get(
        tuple(argv), lambda: (_ for _ in ()).throw(SystemExit(f"unknown args: {argv}")))()


if __name__ == "__main__":
    main()
