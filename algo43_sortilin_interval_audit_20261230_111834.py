"""Measure the mean lines and SEM caps in Asaro et al. (2020), DOI 10.1002/alz.12121.

Use the open institutional versions 18922oa.pdf and 18922suppl.pdf.
python <script> 18922oa.pdf 18922suppl.pdf results.json
Source and figure links, limitations and package versions are in the README.
"""
from pathlib import Path
import hashlib
import io
import json
import sys

import numpy as np
import PIL
from PIL import Image
import pymupdf


# Some PDF downloads change metadata. Match the embedded figure bytes.
FIGURES = {
    "5": (8, "45a7b867f46aa0ec77ef74ed94c2c8efe77edbe2eeb7ebb2ecdb5f90a5b3bb57"),
    "6": (9, "bb51d649f2071c87909527c0e81f73ccb4946f301b9680c2eff4ea5fdf655269"),
    "S5": (14, "be833b3b4eeeb973c21f7b11054a299d73d6d74f90d419a225f40af511654521"),
}

# Origin of the crop, x positions of E3 and E4, half-length of the mean,
# y positions of ticks, first tick value and decrement per tick.
PANELS = {
    "5C": ("5", (1160, 0), (257, 532), 92, (44, 227.5, 411.5), .4, .2),
    "5D": ("5", (1160, 0), (262, 537), 92, (554.5, 677, 799.5, 923), .6, .2),
    "6E": ("6", (1450, 548), (319, 477), 53, (53.5, 102.5, 151.5, 200.5, 249.5, 299), 200, 50),
    "S5B": ("S5", (1350, 281), (352, 605), 84, (69.5, 200.5, 331.5, 462), 150, 50),
    "S5D": ("S5", (1350, 281), (346, 598), 84, (679.5, 758.5, 836.5, 915.5, 993.5, 1072.5), 250, 50)
}


def figure(pdf, key):
    page, digest = FIGURES[key]
    with pymupdf.open(pdf) as doc:
        for ref in doc[page-1].get_images():
            data = doc.extract_image(ref[0])["image"]
            if hashlib.sha256(data).hexdigest() == digest:
                return 1 - np.asarray(Image.open(io.BytesIO(data)).convert("L"), dtype=float) / 255
    raise ValueError(f"Figure {key} was not found in the specified version")


def axis(ticks, start, step):
    y = np.asarray(ticks)
    v = start - step * np.arange(len(y))
    m = float(np.sum((y-y.mean())*(v-v.mean())) / np.sum((y-y.mean())**2))
    return m, float(v.mean() - m*y.mean())


def bands(profile, level):
    # Midpoint weighted by the darkness of each qualifying horizontal row.
    hits = np.where(profile >= level)[0]
    groups = np.split(hits, np.where(np.diff(hits) > 1)[0] + 1)
    return [float((g * profile[g]).sum() / profile[g].sum()) for g in groups if len(g) >= 2]


def support(zone, radius, inner, outer):
    # Short SEM caps cannot reach both ends of a longer mean line.
    lo, hi = round(radius*inner), round(radius*outer)
    left = zone[:, radius-hi:radius-lo].mean(axis=1)
    right = zone[:, radius+lo+1:radius+hi+1].mean(axis=1)
    return np.minimum(left, right)


def read(ink, spec, index, threshold):
    _, (dx, dy), xs, radius, ticks, first, step = spec
    x = dx + xs[index]
    top, bottom = round(ticks[0])+4, round(ticks[-1])-4
    zone = ink[dy+top:dy+bottom, x-radius:x+radius+1]
    density = zone.mean(axis=1)
    peak = int(density.argmax())
    # Baseline uses the full central peak at half height.
    lo = hi = peak
    while lo and density[lo-1] >= density[peak]/2:
        lo -= 1
    while hi+1 < len(density) and density[hi+1] >= density[peak]/2:
        hi += 1
    base = float(np.average(np.arange(lo, hi+1), weights=density[lo:hi+1]))
    line = bands(support(zone, radius, .72, .95), threshold)
    if len(line) != 1:
        return dict(baseline=base+top, candidate=None, sem_px=None)
    middle = line[0]
    # Detect two short, symmetric cap bands. Abstain on merged marks,
    # ambiguous pairs and asymmetric caps.
    short = support(zone, radius, .17, .46)
    caps = bands(short, threshold)
    pairs = [(a, b) for a in caps for b in caps
             if a < middle-.08*radius and b > middle+.08*radius
             and abs((a+b)/2-middle) <= 1.5]
    sem = (pairs[0][1]-pairs[0][0])/2 if len(pairs) == 1 else None
    return dict(baseline=base+top, candidate=middle+top, sem_px=sem)


def run(main, supplement):
    images = {k: figure(supplement if k == "S5" else main, k) for k in FIGURES}
    readings = {}
    for panel, spec in PANELS.items():
        m, b = axis(*spec[4:])
        for i, group in enumerate(("E3", "E4")):
            runs = [read(images[spec[0]], spec, i, t) for t in (.60, .70, .80)]
            r = runs[1]
            means = [b+m*z["candidate"] for z in runs if z["candidate"] is not None]
            errors = [abs(m)*z["sem_px"] for z in runs if z["sem_px"] is not None]
            mean_ok = len(means) == 3 and max(means)-min(means) <= abs(m)
            sem_ok = len(errors) == 3 and max(errors)-min(errors) <= abs(m)
            readings[f"{panel}_{group}"] = dict(
                baseline=b+m*r["baseline"], candidate=means[1] if mean_ok else None,
                sem=errors[1] if mean_ok and sem_ok else None,
                per_pixel=abs(m), threshold_runs=runs)
    # Printed means from Fig. 6E and the S5B,D reference levels.
    # S5B and S5D are normalization anchors only.
    targets = {"6E_E3": 100., "6E_E4": 49.56, "S5B_E3": 100., "S5D_E3": 100.}
    metric = {}
    for name in ("baseline", "candidate"):
        diffs = {k: abs(readings[k][name]-v) for k, v in targets.items()
                 if readings[k][name] is not None}
        metric[name] = dict(n=len(diffs), mean_abs_percentage_points=sum(diffs.values())/len(diffs)
                            if diffs else None, absolute_errors=diffs)
    sem_targets = {"6E_E3": 13.84, "6E_E4": 16.92}
    sem_errors = {k: abs(readings[k]["sem"]-v) if readings[k]["sem"] is not None else None
                  for k, v in sem_targets.items()}
    return dict(readings=readings, metrics=metric, sem_errors=sem_errors,
                version=1, doi="10.1002/alz.12121", figure_hashes=FIGURES,
                thresholds=[.60, .70, .80], source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                versions=[sys.version.split()[0], np.__version__, PIL.__version__, pymupdf.VersionBind],
                limitations="Retrospective measurements of plots from one article, manual axis calibration. "
                            "Only one non-reference mean. No raw replicates or new P values.")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        raise SystemExit("Specify article, supplement and output JSON paths.")
    result = run(Path(sys.argv[1]), Path(sys.argv[2]))
    Path(sys.argv[3]).write_text(json.dumps(result, indent=2, allow_nan=False)+"\n", encoding="utf8")
    print(result["metrics"], result["sem_errors"])
    for k, d in result["readings"].items():
        print(k, d["baseline"], d["candidate"], d["sem"])
