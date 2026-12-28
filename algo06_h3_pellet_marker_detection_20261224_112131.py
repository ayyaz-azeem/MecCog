"""Measure the Guo et al. Figure 5P pellet plot. Run with the original JPEG.
Python 3.14.0, Pillow 11.3.0. No model downloads or training.
Source: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ba5d/11724755/d0d5713eac07/nihms-2034721-f0005.jpg
Usage: python algo06_h3_pellet_marker_detection_20261224_112131.py Guo-Fig5.jpg
The reference is another reader's scale-based estimate, not raw author data.
"""
from pathlib import Path
import hashlib
import json
import statistics
import sys

import PIL
from PIL import Image

SHA = "f32b5517d41890a68a7c77aef13609702ad60bebf751b0262a0e1fe2035fc38e"
# Two batches. Origin, upper tick, then centers of six groups from left to right.
AXES = [(1674.9, 1501.4, [575, 606, 637, 690, 721, 752]),
        (1675.3, 1501.8, [890, 921, 952, 1003, 1035, 1066])]
# Approximate mean-line heights from a separate reader. Never used to predict.
REFERENCE = [[1659, 1669, 1664, 1593.5, 1611, 1592],
             [1649, 1669, 1661, 1542.1, 1605.1, 1566.2]]
VISUAL = [[10, 3, 6, 48, 36, 49], [15, 4, 8, 77, 40, 63]]


def color_center(im, x, top, zero):
    """Accumulate chromatic ink, discarding gray axes, bars and error lines."""
    mass = moment = 0
    for y in range(int(top) + 1, int(zero) + 4):
        for dx in range(-12, 13):
            rgb = im.getpixel((x + dx, y))
            weight = max(0, max(rgb) - min(rgb) - 45)
            mass += weight
            moment += weight * y
    if not mass:
        raise ValueError(f"No markers around x={x}")
    return moment / mass


def measure(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != SHA:
        raise ValueError("Expected the original Fig 5 JPEG. See the URL in the docstring.")
    im = Image.open(path).convert("RGB")
    observations = []
    for batch, (zero, top, xs) in enumerate(AXES):
        def percent(y):
            return 100 * (zero - y) / (zero - top)
        for j, x in enumerate(xs):
            center = color_center(im, x, top, zero)
            # For an upright triangle the area centroid is 2/3 down the height.
            # Approximate the plotted center by the bounding-box midpoint.
            shift = 9.0 / 6 if j < 3 else 0
            observations.append(dict(batch=batch+1, pH=7.4 if j < 3 else 4.5,
                isoform=2+j%3, reference=percent(REFERENCE[batch][j]),
                visual=VISUAL[batch][j], centroid=percent(center),
                shape_adjusted=percent(center - shift)))
    return observations


def score(rows):
    out = {}
    for method in ("visual", "centroid", "shape_adjusted"):
        errors = [abs(r[method] - r["reference"]) for r in rows]
        out[method] = dict(n=len(rows), mae_pp=statistics.mean(errors),
                           max_pp=max(errors), within_one_pp=sum(x <= 1 for x in errors))
    return out


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python algo06_h3_pellet_marker_detection_20261224_112131.py Guo-Fig5.jpg")
    rows = measure(Path(sys.argv[1]))
    print(json.dumps(dict(trial="20261224-01", doi="10.1016/j.cell.2024.10.027",
        source_sha256=SHA, script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        python=sys.version.split()[0], pillow=PIL.__version__,
        algorithm="RGB centroid with triangle offset v1, no weights",
        scope="Retrospective. One panel. Reader estimates, not author labels. Overlap can bias mass.",
        parameters=dict(radius=12, chroma_floor=45, triangle_height=9, axes=AXES),
        scores={key:score(group) for key,group in [
            ("all",rows),("triangle",[r for r in rows if r["pH"]==7.4]),
            ("circle",[r for r in rows if r["pH"]==4.5])]},
        observations=rows), indent=2))
