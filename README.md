# strip-gauge

Small magnetic bars that set the strip length on a scissor wire stripper, one per crimp
connector (JST PH, JST XH, DuPont, Molex KK). Each bar sticks to the stripper blade with
3 magnets. Push the wire up until its end is level with the step, then strip: the step height
is the strip length. Modelled in [build123d](https://github.com/gumyr/build123d) (Python),
parametric.

> **Tracking:** [GitHub Issues](https://github.com/RoaldO/strip-gauge/issues)

Printables: [model 1956816](https://www.printables.com/model/1956816)

![The DP bar on the stripper](docs/photos/wire-against-step.jpg)

| Bar (label) | Connector | Step height (strip length) |
|---|---|---|
| PH 1.7 | JST PH (2.0 mm) | 1.7 mm |
| XH 2.2 | JST XH (2.5 mm) | 2.2 mm |
| DP 2.7 | DuPont / KF2510 (2.54 mm) | 2.7 mm |
| KK 3.0 | Molex KK / JST-SM | 3.0 mm |

## Setup

You need [uv](https://docs.astral.sh/uv/). It installs build123d into a local `.venv`.

```sh
make test         # checks: outline, step heights on a 0.1 layer, walls around the magnets
make gauges       # build/strip-gauge-<label>.stl/.step, in print orientation
make viewer       # build/strip-gauge-viewer.html: 3D preview, open it in a browser
make printables   # upload package with photos and renders (headless Google Chrome)
```

All dimensions are in [`cad/strip_gauge/params.py`](cad/strip_gauge/params.py). Design
decisions, print settings and results: [`docs/design.md`](docs/design.md). Printables
listing: [`docs/printables/strip-gauge.md`](docs/printables/strip-gauge.md).

## License

[CC BY-NC-SA 4.0](LICENSE).
