"""Measure Lin Fig. S3 and audit overlaps against the independent caption counts.

Usage: python SCRIPT Lin-supp.pdf lin3.jpg tcw6.jpg results.json
See README for the original figures. Pixel coordinates are version specific.
A marker count is not a count of independent cultures or donors.
"""
from pathlib import Path
import hashlib
import io
import json
import sys

import numpy as np
from PIL import Image
import pymupdf
from scipy.ndimage import distance_transform_edt, maximum_filter

HASHES = (
    'd721db7a717d6e67636734549c4bb2ea7a0c7c8ee88e6f063a5882345ec29ac2',
    '3d41d556d168b62aab7d8ee0ff49b17e3f3dd064a6f12df7e0fd0a66d412eec5',
    '254a78eddcc77452122f2dab03ada0bccc6c5338cefe9c8324cea31d98af0b1c',
)
# X positions, bar half-width, search window, and two tick (row, value) pairs.
# C has separate scales for the two genotypes. Each starts with its own control.
PANELS = {
    'S3B': ([2834, 2986, 3139], 56, (545, 990), (1060.5, 0), (519.5, 300)),
    'S3C_E3': ([753, 984], 82, (1798, 1980), (2412.5, 0), (1773.5, 120)),
    'S3C_E4': ([1565, 1795], 82, (1765, 2010), (2411.5, 0), (1776.5, 120)),
    'S3D': ([2594, 2737, 2881], 53, (1865, 2310), (2416, 0), (1830.5, 5)),
}
# Manual windows for the main figures, excluding the tails of error bars.
# Two of the filipin axes do not start at zero.
MAIN = {
    'Lin_3E': ([(511, 310), (536, 300)], 8, (332, 70), (276, 120)),
    'Lin_3F': ([(756, 297), (780, 284)], 8, (322.5, 30000), (268, 45000)),
    'Lin_3G': ([(349, 471), (373, 491)], 8, (511, 0), (451, 150)),
    'Lin_3H': ([(651, 479), (681, 495)], 10, (511, 0), (446.5, 20)),
    'TCW_6H': ([(1243, 803), (1295, 754)], 21, (823.5, 0), (647, 40)),
}


def load_images(pdf, lin, tcw):
    with pymupdf.open(pdf) as doc:
        data = doc.extract_image(doc[4].get_images()[0][0])['image']
    blobs = [data, Path(lin).read_bytes(), Path(tcw).read_bytes()]
    if tuple(hashlib.sha256(b).hexdigest() for b in blobs) != HASHES:
        raise ValueError('Expected original supplement image and PMC JPEGs')
    return [np.asarray(Image.open(io.BytesIO(b)).convert('L'), dtype=float)
            for b in blobs]


def scale(y, a, b):
    return a[1] + (y-a[0])*(b[1]-a[1])/(b[0]-a[0])


def outline(ink, x, w, top, bottom):
    # The longest dark horizontal band also reaches both outer shoulders.
    # Restrict attention to near-full-width strokes so the SEM cap cannot win.
    body = ink[top:bottom, x-w+3:x+w-2]
    hits = np.where(body.mean(axis=1) > .84)[0]
    bands = np.split(hits, np.where(np.diff(hits) > 1)[0]+1)
    if not len(hits):
        raise ValueError(f'Unresolved bar at {x}')
    chosen = max(bands, key=lambda g: body[g].sum())
    return float(top + (chosen[0]+chosen[-1])/2)


def suppress(candidates, separation=14):
    # Observed dots are about 20 pixels wide. Suppress multiple votes
    # for one centre, allowing adjacent markers to touch.
    chosen = []
    for score, y, x in sorted(candidates, reverse=True):
        if all((x-xx)**2+(y-yy)**2 >= separation**2 for xx, yy in chosen):
            chosen.append((int(x), int(y)))
    return chosen


def centers(tile, coverage):
    # Baseline finds local maxima of the Euclidean distance to the background.
    dist = distance_transform_edt(tile)
    yy, xx = np.where((dist >= 9) & (dist == maximum_filter(dist, size=7)))
    base = suppress(zip(dist[yy, xx], yy, xx))
    # A dark junction of two straight strokes can have a large inradius.
    # Look for a dark interior and a transition to background along the
    # same rays, allowing partial occlusion from bars and adjacent dots.
    yy, xx = np.where(dist >= 7.5)
    angles = np.arange(48)*np.pi/24

    def ring(r):
        dx = np.rint(r*np.cos(angles)).astype(int)
        dy = np.rint(r*np.sin(angles)).astype(int)
        return tile[yy[:, None]+dy, xx[:, None]+dx]

    inner, outer = ring(8.5), ring(11.8)
    support = (inner & ~outer).mean(axis=1)
    keep = (inner.mean(axis=1) >= .94) & (support >= coverage)
    score = support + .04*np.minimum(dist[yy, xx], 10)
    votes = list(zip(score[keep], yy[keep], xx[keep]))
    # Exploratory geometry check after seeing false doubles on cap junctions.
    # Require 90% of a marker diameter between candidate centres.
    return base, suppress(votes), suppress(votes, 18)


def supplement(gray, coverage):
    ink = gray < 58
    results = {}
    for key, (xs, w, (top, bot), low, high) in PANELS.items():
        bars = []
        for x in xs:
            y = outline(ink, x, w, top, bot)
            # Remove sides of bar. Pad for sampling the outer ring.
            left = x-w+11
            tile = np.pad(ink[top:bot, left:x+w-10], 16)
            row = dict(bar_y=y, value=scale(y, low, high))
            for method, points in zip(('distance', 'radial', 'spaced'), centers(tile, coverage)):
                coords = [(i+left-16, j+top-16) for i, j in points]
                marker_mean = sum(j for i, j in coords)/len(coords) if points else None
                row[method] = dict(count=len(coords), xy=coords,
                                   mean_y=marker_mean,
                                   mean_value=scale(marker_mean, low, high) if coords else None)
            bars.append(row)
        results[key] = bars
    return results


def evaluate(results):
    # The labels are read only after detection. The caption does not
    # reveal individual values or marker positions.
    n_by_panel = {'S3B': 12, 'S3C_E3': 12, 'S3C_E4': 12, 'S3D': 5}
    metrics = {}
    for method in ('distance', 'radial', 'spaced'):
        errors = []
        gaps = []
        for key, rows in results.items():
            for row in rows:
                errors.append(abs(row[method]['count']-n_by_panel[key]))
                if not errors[-1]:
                    gaps.append(abs(row[method]['mean_y']-row['bar_y']))
        metrics[method] = dict(n=len(errors), exact=errors.count(0),
                               mean_absolute_count_error=sum(errors)/len(errors),
                               marker_vs_bar_mae_px_on_exact_counts=(
                                   sum(gaps)/len(gaps) if gaps else None))
    return metrics


def main_figures(lin, tcw):
    out = {}
    for name, (bars, w, low, high) in MAIN.items():
        im = tcw if name.startswith('TCW') else lin
        values = []
        for x, y in bars:
            zone = im[y-4:y+5, x-w+1:x+w]
            profile = 255 - (zone[:, :3]+zone[:, -3:]).mean(axis=1)/2
            peak = profile.argmax()
            use = (np.abs(np.arange(9)-peak) <= 1) & (profile > .52*profile[peak])
            center = y-4+np.average(np.arange(9)[use], weights=profile[use])
            values.append(float(scale(center, low, high)))
        out[name] = dict(values=values, ratio=values[1]/values[0],
                         units_per_pixel=abs((high[1]-low[1])/(high[0]-low[0])))
    return out


def run(pdf, lin, tcw):
    gray, main, other = load_images(pdf, lin, tcw)
    primary = supplement(gray, .25)
    return dict(sha256=HASHES, scores=evaluate(primary), bars=primary,
                sensitivities={str(t): evaluate(supplement(gray, t)) for t in (.20, .30)},
                main=main_figures(main, other))


if __name__ == '__main__':
    report = run(*sys.argv[1:4])
    Path(sys.argv[4]).write_text(json.dumps(report, indent=2)+'\n', encoding='utf8')
    print(report['scores'], report['sensitivities'])
    for key, bars in report['bars'].items():
        print(key, [(round(t['value'], 3), t['distance']['count'], t['radial']['count'],
                     t['radial']['mean_value']) for t in bars])
    print(report['main'])
