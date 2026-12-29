"""Read Chan et al. 2015, Fig. 4 and audit the comparison annotations.

python <script> DIRECTORY results.json
DIRECTORY contains the original srep13842-f4.jpg, srep13842-s1.pdf and
PMC4561911.1.pdf from https://pmc-oa-opendata.s3.amazonaws.com/PMC4561911.1/
No data from the competition are required.
"""
from pathlib import Path
import hashlib
import io
import json
import re
import sys

import numpy as np
import PIL
from PIL import Image
import pymupdf
import scipy
from scipy.stats import t

FILES = {
    "srep13842-f4.jpg": "8eb0795b470acba025c8a3a21473cc98819f5b21bdd976b3b598d75973cdc13b",
    "srep13842-s1.pdf": "b97cc2a6ff45637a116fa7cb5027dbf9c079a2a395c6da5f3e308382d5d9bef0",
    "PMC4561911.1.pdf": "e56e0c819582909a37d5074b5ed1993041e917d31e80b87871f1055a8dc5d9c2",
}
# Author's horizontal labels are categorical. Coordinates refer to pixel centres.
DOSE = [0, 10, 30, 150, 500, 1000]
STARS = {"A": [2, 2, 1, 1, 1, 1], "B": [0, 0, 0, 1, 2, 1], "C": [2, 2, 2, 2, 2, 1]}
X = {"A": [95, 139, 182, 226, 270, 314], "C": [93, 137, 181, 225, 270, 314]}
# Ordinate from 0 upwards by 0.2. Independent tick readings in both files.
TICKS = {
    "A": ([222, 196, 170, 144, 118, 93, 66, 41],
          [698, 617, 536, 454.5, 373, 292, 210.5, 129.5]),
    "C": ([501, 466, 431, 395.5, 360, 325, 290],
          [1576, 1465.5, 1355, 1244.5, 1134.5, 1024.5, 914]),
}


def calibration(ticks):
    y = np.asarray(ticks, dtype=float)
    value = 0.2 * np.arange(len(y))
    slope = np.sum((y-y.mean()) * (value-value.mean())) / np.sum((y-y.mean())**2)
    return float(slope), float(value.mean()-slope*y.mean())


def hue(image, channel):
    # A green square and a blue diamond share x. Grayscale error bars cancel.
    return image[:, :, channel] - np.maximum(image[:, :, 0], image[:, :, 3-channel])


def centroid(weight):
    if weight.sum() <= 0:
        raise ValueError("Unresolved marker")
    return float(np.sum(np.arange(weight.shape[0]) * weight.sum(axis=1)) / weight.sum())


def estimate(crop, channel):
    chroma = hue(crop, channel)
    # Baseline adapts the chromatic weighting from algo06 to separate hues.
    baseline = centroid(np.maximum(0, chroma - 45))
    # In a JPEG colour is often subsampled. Use colour for membership,
    # then use the red-channel deficit for the fine vertical position.
    # Both marker colours have low red. Drop the error-bar column.
    y = np.arange(len(crop))[:, None]
    core = (chroma > 45) & (abs(y - baseline) <= 7)
    x = np.arange(crop.shape[1])
    center = (core.sum(axis=0) * x).sum() / core.sum()
    windows = (abs(x-center) > 1.2) & (abs(x-center) <= 4.5)
    weights = np.maximum(0, 255 - crop[:, :, 0] - 24)
    weights *= windows & (abs(y-baseline) <= 7) & (chroma > 12)
    return baseline, centroid(weights)


def digitize(jpeg, pdf):
    with pymupdf.open(pdf) as doc:
        xref, = [img[0] for img in doc[5].get_images() if img[2:4] == (2475, 1729)]
        data = doc.extract_image(xref)["image"]
    big = np.asarray(Image.open(io.BytesIO(data)).convert("RGB"), dtype=float)
    small = np.asarray(Image.open(jpeg).convert("RGB"), dtype=float)
    if small.shape[:2] != (550, 787):
        raise ValueError("Unexpected JPEG dimensions")
    out = []
    for panel, centers in X.items():
        small_ticks, big_ticks = TICKS[panel]
        m, b = calibration(small_ticks)
        m2, b2 = calibration(big_ticks)
        for dose, x in zip(DOSE, centers, strict=True):
            u = round((x+0.5) * big.shape[1] / small.shape[1] - 0.5)
            y0, y1 = int(small_ticks[-1]-9), int(small_ticks[0])
            v0, v1 = int(big_ticks[-1]-28), int(big_ticks[0])
            for label, channel in (("E3", 2), ("E4", 1)):
                lo = small[y0:y1, x-11:x+12]
                hi = big[v0:v1, u-34:u+35]
                simple, refined = estimate(lo, channel)
                # Independent rendering, same experiment. High-resolution
                # reference uses extreme rows of the solid marker interior.
                idx = np.where((hue(hi, channel) > 70).sum(axis=1) >= 3)[0]
                if not 22 <= len(idx) <= 40 or np.max(np.diff(idx)) > 2:
                    raise ValueError((panel, dose, label, "ambiguous reference"))
                ref = v0 + (int(idx[0])+int(idx[-1])) / 2
                out.append(dict(panel=panel, dose=dose, isoform=label,
                                baseline=b+m*(y0+simple), candidate=b+m*(y0+refined),
                                reference=b2+m2*ref, unit_per_pixel=abs(m)))
    metrics = {}
    for method in ("baseline", "candidate"):
        errors = np.array([abs(r[method]-r["reference"]) for r in out])
        metrics[method] = dict(mae=float(errors.mean()), maximum=float(errors.max()),
                               within_one_pixel=sum(bool(e <= r["unit_per_pixel"])
                                                    for r, e in zip(out, errors)))
    ratios = []
    for e3, e4 in zip(out[::2], out[1::2], strict=True):
        ratios.append(dict(panel=e3["panel"], dose=e3["dose"],
                           **{key: e4[key]/e3[key] for key in ("baseline", "candidate", "reference")}))
    return dict(points=out, errors=metrics, e4_over_e3=ratios)


def check_table(path):
    with pymupdf.open(path) as doc:
        page = doc[2].get_text()
    values = re.findall(r"(?m)^\s*(0|10|30|150|500|1000)\s+(\d+\.\d+)\s*$", page)
    if [int(x) for x, _ in values] != DOSE * 3:
        raise ValueError("Table S1 order or extraction changed")
    result = []
    for n, (dose, token) in enumerate(values):
        panel = "ABC"[n//6]
        mark = STARS[panel][n % 6]
        # The legend uses ** for P<.001. Only check the stated bound.
        # No lower bound inferred from stars, no P assigned to unmarked dots.
        bound = {0: None, 1: 0.05, 2: 0.001}[mark]
        half = 0.5 * 10**-len(token.partition(".")[2])
        # Conditional on independent samples of four per genotype, equal
        # variance and two tails. Calculated P never replaces an annotation.
        low, high = [float(2*t.sf(v, df=6)) for v in (float(token)+half, float(token)-half)]
        result.append(dict(panel=panel, dose=int(dose), t=token, stars=mark, bound=bound,
                           conditional_p=[low, high],
                           status=("unmarked" if not mark else "conflict" if low >= bound
                                   else "compatible" if high < bound else "uncertain")))
    return result


def main(folder, target):
    for name, digest in FILES.items():
        if hashlib.sha256((folder/name).read_bytes()).hexdigest() != digest:
            raise ValueError(f"Input changed: {name}")
    report = digitize(folder/"srep13842-f4.jpg", folder/"PMC4561911.1.pdf")
    report.update(table=check_table(folder/"srep13842-s1.pdf"), files=FILES,
                  version=1, doi="10.1038/srep13842",
                  script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  versions=[sys.version.split()[0], np.__version__, PIL.__version__,
                            pymupdf.VersionBind, scipy.__version__],
                  limitations="Same-publication proxy benchmark. Manual ticks and stars. "
                              "No author raw data, independent biological labels or binding kinetics.")
    target.write_text(json.dumps(report, indent=2, allow_nan=False)+"\n", encoding="utf8")
    print(report["errors"])
    print("Conflicts", [(r["panel"], r["dose"]) for r in report["table"] if r["status"] == "conflict"])


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("Supply a directory of original files and a JSON output path.")
    main(Path(sys.argv[1]), Path(sys.argv[2]))
