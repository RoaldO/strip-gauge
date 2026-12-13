.PHONY: test gauges viewer printables clean

test:
	uv run pytest

# One bar per connector, print orientation -> build/strip-gauge-<label>.step/.stl
gauges:
	uv run python -m cad.strip_gauge.build

# 3D preview -> build/strip-gauge-viewer.html, open it in a browser
viewer:
	uv run python -m cad.strip_gauge.build --viewer

# Printables upload package (STL/STEP, listing text, photos, renders via headless Chrome)
# -> build/printables/strip-gauge/
printables:
	uv run python -m cad.strip_gauge.build --printables

clean:
	rm -rf build .pytest_cache
