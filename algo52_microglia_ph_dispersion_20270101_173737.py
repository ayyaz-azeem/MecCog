"""Audit published pH means and SEM bars in Revanna et al., Figs. 3G and 7M.

Usage: python <this_script> PMC13192593.1.pdf results.json
No raw data. Fixed manual annotations are specific to this PDF. Do not use
digitized replicates for significance tests or treat fields as independent n.
"""
import hashlib
import itertools
import json
from io import BytesIO
from pathlib import Path
import sys

import fitz
import numpy as np
from PIL import Image, __version__ as pillow

SHA = "eeea59ec68eac27a5daf661b267619d7ea969edea09ef8a1deb015144b8a8118"
# Each entry contains a visual marker seed (x,y), then separate visual readings
# of the mean and two cap positions on a magnified rendering. No legible caps
# for G3 or G4B. M3D's upper and lower caps are partly hidden by markers.
G = {
    "3": ([(734,488),(740,485),(745,488)], 676, None),
    "4": ([(762,487),(762,498),(774,493)], 697, (686,710)),
    "3D": ([(790,511),(802,514),(796,535)], 799, (771,827)),
    "4D": ([(818,493),(830,498),(824,507)], 722, (707,738)),
    "3B": ([(846,434),(846,443),(857,441)], 500, (488,510)),
    "4B": ([(874,426),(879,425),(885,425)], 445, None)
}
M = {
    "3": ([(1103,752),(1109,755),(1106,763)], 618, (605,631)),
    "4": ([(1130,741),(1130,765),(1130,775)], 633, (596,670)),
    "3D": ([(1150,794),(1153,787),(1156,794)], 748, (739,758)),
    "4D": ([(1176,693),(1176,699),(1176,713)], 409, (387,431))
}
# panel, PDF page, annotations, x span of ticks, native y guesses, pH,
# magnified y readings of ticks, radius in native pixels
PANELS = [
    ("3G",19,G,(715,720),[380,431,481,532],[5.6,5.4,5.2,5.0],[278,466,658,846],3.6),
    ("7M",28,M,(1086,1090),[647,701,756,810],[5.5,5.4,5.3,5.2],[205,410,615,820],1.85)
]
COMPARISONS = [
    ("3G","3","4"), ("3G","3","3D"), ("7M","4","4D"),
    ("3G","3D","4D"), ("7M","3D","4D"), ("7M","3","4"),
    ("3G","4","4D"), ("7M","3","3D"), ("3G","3","3B"), ("3G","4","4B")
]
# Original readings of the horizontal mean bars, differenced before rounding.
PREVIOUS = [-.03,-.13,.11,.08,.17,-.01,-.02,-.06,.19,.26]


def weighted_y(ink, xspan, y):
    ys = np.arange(y-3,y+4)
    weights = np.maximum(ink[ys, slice(*xspan)] - .08, 0).sum(axis=1)
    if weights.sum() < 1:
        raise ValueError("Tick missing")
    return np.average(ys, weights=weights)


def fit(ink, seeds, radius):
    """Fit three overlapping disks by robust L1 loss on the group's ink.
    Optimize each location in a 3x3 pixel box, conditional on its neighbors.
    Cap and mean lines are not part of the template and can bias estimates.
    """
    xs, ys = np.transpose(seeds)
    yy, xx = np.mgrid[min(ys)-6:max(ys)+7, min(xs)-6:max(xs)+7]
    cut = ink[yy,xx]
    obs = np.minimum(1., cut / np.quantile(cut,.98))

    def disk(x, y):
        return np.clip(.5 + (radius - np.hypot(xx-x,yy-y))/1.8, 0, 1)

    pos = np.array(seeds,dtype=float)
    templates = [disk(x,y) for x,y in pos]
    for step in (.5,.25,.125):
        for i,(x0,y0) in enumerate(seeds):
            neighbors = np.maximum(templates[(i+1)%3],templates[(i+2)%3])
            x,y = pos[i]
            span = np.arange(-3,4)*step
            candidates = [(x+dx,y+dy) for dx,dy in itertools.product(span,repeat=2)
                          if abs(x+dx-x0)<=1.5 and abs(y+dy-y0)<=1.5]

            def loss(p):
                err = np.abs(np.maximum(neighbors,disk(*p))-obs)
                return err.sum(), np.hypot(p[0]-x0,p[1]-y0)

            pos[i] = min(candidates,key=loss)
            templates[i] = disk(*pos[i])
    return pos


def trial(doc, scale):
    groups, contrasts, ticks = {}, {}, {}
    for name,page,points,span,labels,ph,zoom,radius in PANELS:
        raw = doc.extract_image(doc[page-1].get_images()[0][0])["image"]
        rgb = np.asarray(Image.open(BytesIO(raw)).convert("RGB"),float)
        ink = 1-rgb.mean(axis=2)/255
        ys = [weighted_y(ink,span,y) for y in labels]
        axis = np.poly1d(np.polyfit(ys,ph,1))
        ref = np.poly1d(np.polyfit(zoom,ph,1))
        ticks[name] = dict(native_y=ys,ph=ph,max_abs=float(max(abs(axis(ys)-ph))))
        for key,(seeds,mean,caps) in points.items():
            pos = fit(ink,seeds,radius*scale)
            values = axis(pos[:,1])
            seed_ph = axis(np.transpose(seeds)[1])
            groups[name+key] = dict(
                markers_xy=pos.tolist(),wells=values.tolist(),
                manual_mean=ref(mean),manual_sem=None if not caps else abs(ref(caps[0])-ref(caps[1]))/2,
                fitted_mean=values.mean(),fitted_sem=values.std(ddof=1)/np.sqrt(3),
                seed_mean=seed_ph.mean(),seed_sem=seed_ph.std(ddof=1)/np.sqrt(3),
                fitted_sd=values.std(ddof=1))
    for idx,(panel,left,right) in enumerate(COMPARISONS,1):
        a,b = [np.array(groups[panel+k]["wells"]) for k in (left,right)]
        changes = [np.delete(b,j).mean()-np.delete(a,i).mean()
                   for i,j in itertools.product(range(3),repeat=2)]
        # Worst case: all markers on each side shift 0.5 px oppositely.
        tick = ticks[panel]
        allowance = abs(np.polyfit(tick["native_y"],tick["ph"],1)[0])
        contrasts[f"P3.F{idx}"] = dict(panel=panel,from_group=left,to_group=right,
            dpH=b.mean()-a.mean(),drop_one_per_arm=[min(changes),max(changes)],
            drop_plus_half_pixel=[min(changes)-allowance,max(changes)+allowance])
    metrics={}
    for key in ("mean","sem"):
        rows=[g for g in groups.values() if g["manual_"+key] is not None]
        modes=["seed_"+key,"fitted_"+key]
        if key=="sem":
            modes.append("fitted_sd")
        metrics[key]={"n":len(rows)}
        for mode in modes:
            err=np.array([abs(g[mode]-g["manual_"+key]) for g in rows])
            metrics[key][mode]={"mae":err.mean(),"max":err.max(),"within_0.005":int(sum(err<=.005))}
    return dict(radius_scale=scale,ticks=ticks,metrics=metrics,groups=groups,contrasts=contrasts)


def reconcile(out):
    """Expose rounding sensitivity and compare prior mean bars to marker estimates."""
    runs = [out["main"], *out["sensitivity"]]
    result = {}
    for i, previous in enumerate(PREVIOUS, 1):
        key = f"P3.F{i}"
        vals = [r["contrasts"][key] for r in runs]
        rounded = {round(v["dpH"],2) for v in vals}
        if max(abs(x-previous) for x in rounded) > .010001:
            raise ValueError("Recheck large disagreement at "+key)
        interval = [min(v["drop_plus_half_pixel"][0] for v in vals),
                    max(v["drop_plus_half_pixel"][1] for v in vals)]
        result[key] = dict(previous=previous, rounded_estimates=sorted(rounded),
                           retained=previous if len(rounded)>1 else next(iter(rounded)),
                           sensitivity_envelope=interval)
    return result


def main(pdf, target):
    if hashlib.sha256(pdf.read_bytes()).hexdigest()!=SHA:
        raise ValueError("Expected the PMC13192593.1 PDF. Do not reuse coordinates on a different layout.")
    with fitz.open(pdf) as doc:
        out=dict(version=2,sha256=SHA,python=sys.version.split()[0],pymupdf=fitz.VersionBind,
                 numpy=np.__version__,pillow=pillow,main=trial(doc,1.),
                 sensitivity=[trial(doc,s) for s in (.90,1.10)])
    out["rounded_changes"] = reconcile(out)
    target.write_text(json.dumps(out,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print(json.dumps(out["main"]["metrics"]))


if __name__=="__main__":
    main(*map(Path,sys.argv[1:]))
