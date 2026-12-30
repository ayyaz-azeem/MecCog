"""Cross-check Fig. 9 of PMID 32457076 using bar edges and SEM cap symmetry.

Pass SN-JNSJ200192F009.jpg and the desired output JSON path. See README.
No test statistic is used by the pixel detector. C, D and F are calibration
checks on other endpoints, not evidence about isoform binding.
"""
from pathlib import Path
import hashlib
import json
import sys

import numpy as np
from PIL import Image


SHA = "4af0f66e519a2bbea8609bc31a42ca572d6eb83b3b59cdfddfb43d69913f7b21"
# Manual x and approximate y of each bar top. For H, left to right
# is ApoE3, ApoE2, ApoE4. Do not sort by isoform number.
WINDOWS = {
    "C": [(664, 72), (695, 117)],
    "D": [(789, 72), (819, 104)],
    "F": [(297, 420), (327, 389)],
    "H": [(713, 358), (750, 365), (787, 423)],
}
# H has df (2,6). Equal n=3 is only a sensitivity assumption.
SIZES = {"C": (8, 6), "D": (4, 4), "F": (8, 8), "H": (3, 3, 3)}
LABELS = {"C": 3.212, "D": 8.869, "F": 5.887, "H": 16.84}


def read(rgb, x, y, width, inside):
    rows = np.arange(y - 15, y + 16)

    def stripes(r):
        a = rgb[rows, x-r-1:x-r+1]
        b = rgb[rows, x+r:x+r+2]
        return (a+b).mean(axis=1)/2

    outer = stripes(width)
    # Measure the white to filled transition on flanks beyond the cap.
    drop = np.maximum(0, -np.diff(outer.mean(axis=1)))
    offsets = rows[:-1] + .5
    keep = np.abs(offsets-y) <= 2.5
    edge = float(np.average(offsets[keep], weights=drop[keep]))

    # Compare inner and outer bands in RGB. A cap can be lighter than
    # the bar in a single channel. A bracket spanning the bar cancels.
    residual = np.abs(stripes(inside)-outer).mean(axis=1)

    def centroid(side):
        valid = np.where((rows-edge)*side > 1)[0]
        peak = valid[residual[valid].argmax()]
        if residual[peak] < 12:
            raise ValueError(f"Indistinct cap at {x},{y}")
        near = valid[np.abs(valid-peak) <= 1]
        w = np.maximum(0, residual[near]-4)
        return float(np.average(rows[near], weights=w))

    upper, lower = centroid(-1), centroid(1)
    center = (upper+lower)/2
    if abs(center-edge) > 1.25 or not upper < edge < lower:
        raise ValueError(f"Ambiguous pair at {x},{y}")
    return dict(edge=edge, upper=upper, lower=lower, center=center,
                single_sem=edge-upper, paired_sem=(lower-upper)/2)


def implied(panel, means, errors):
    # Coordinates are in pixels. Offset and a common change of scale
    # cancel in the absolute t and one-way F statistics.
    sizes = SIZES[panel]
    n = sum(sizes)
    k = len(sizes)
    pooled = sum((m-1)*m*e**2 for m, e in zip(sizes, errors))/(n-k)
    if k == 2:
        return abs(means[1]-means[0])/(pooled*sum(1/m for m in sizes))**.5
    grand = sum(m*u for m, u in zip(sizes, means))/n
    between = sum(m*(u-grand)**2 for m, u in zip(sizes, means))
    return between/((k-1)*pooled)


def measure(rgb, inside):
    report = {}
    for key, windows in WINDOWS.items():
        entries = [read(rgb, x, y, 9 if key == "H" else 7, inside)
                   for x, y in windows]
        report[key] = {"bars": entries}
        for method, pos, spread in [("baseline", "edge", "single_sem"),
                                    ("paired", "center", "paired_sem")]:
            means = [b[pos] for b in entries]
            sems = [b[spread] for b in entries]
            test = implied(key, means, sems)
            result = dict(statistic=test, printed=LABELS[key],
                          abs_relative_error=abs(test/LABELS[key]-1))
            if key == "H":
                # Linear scale from the 0 and 1 ticks in H.
                result["relative_intensities"] = [(523-y)/165 for y in means]
                result["sem"] = [v/165 for v in sems]
                result["e4_over_e3"] = (523-means[2])/(523-means[0])
            report[key][method] = result
    return dict(panels=report, mean_abs_relative_error={
        m: sum(v[m]["abs_relative_error"] for v in report.values())/len(report)
        for m in ("baseline", "paired")})


def run(file):
    if hashlib.sha256(Path(file).read_bytes()).hexdigest() != SHA:
        raise ValueError("Use the PMC Fig. 9 JPEG specified in the README")
    rgb = np.asarray(Image.open(file).convert("RGB"), dtype=float)
    result = {"sha256": SHA, "main": measure(rgb, 3)}
    result["sensitivity"] = {}
    for width in (2, 4):
        try:
            result["sensitivity"][str(width)] = measure(rgb, width)
        except ValueError as exc:
            result["sensitivity"][str(width)] = {"abstain": str(exc)}
    # With numerator df=2 the survival function has a closed form.
    result["omnibus_p_from_printed_f"] = (1+LABELS["H"]/3)**-3
    return result


if __name__ == "__main__":
    result = run(sys.argv[1])
    Path(sys.argv[2]).write_text(json.dumps(result, indent=2)+"\n", encoding="utf8")
    print(result["main"]["mean_abs_relative_error"])
    print(result["main"]["panels"]["H"])
