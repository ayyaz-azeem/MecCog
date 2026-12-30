"""Read Somogyi Fig. 3C and compare S2G-I points with independent SEM strokes.

Inputs are the PMC original JPEG and supplementary PDF. See README for URLs.
The numerical tests audit the labels. No reconstructed P is a published P.
"""
from pathlib import Path
from itertools import combinations
import hashlib
import json
import sys

import fitz
import numpy as np
import PIL
from PIL import Image
import scipy
from scipy.stats import t

HASHES = ["95b71c72bd7219de3a614b49d5a7254f2dd68094c53bd9e978d1ef2b6f639079",
          "719a2c72a2c56613d122d762414a87700b7faea0655bbad690d71f183e490515"]
NAMES = ["E3", "E4", "E2", "KO"]
# First index of four 8-stroke groups, origin stroke, tick group, top label.
S2 = {"G": (143,140,142,5e5), "H": (215,212,214,3), "I": (180,177,179,.005)}
# Index pairs transcribed from Results. Never used to select markers or assign
# group labels. A missing numerical comparison is not an assertion of P > .05.
PRINTED = {"G": {(1,2):.0021, (1,3):.0153}, "H": {(1,2):.0134}, "I": {}}


def center_y(rect):
    return (rect.y0+rect.y1)*.5


def read_vector(drawings, letter):
    start,axis,ticks,top = S2[letter]
    bottom = center_y(drawings[axis]["rect"])
    y = [line[1].y for line in drawings[ticks]["items"] if line[0]=="l"]
    # The final tiny segment ends on the baseline. Use the baseline centre.
    y[-1] = bottom
    fit = np.polyfit(y,np.linspace(top,0,len(y)),1)
    groups = []
    for k in range(start,start+32,8):
        block = drawings[k:k+8]
        caps = [g["rect"] for g in block[2:4]]
        mean = block[4]["rect"]
        dots = [g["rect"] for g in block[5:]]
        if not (all(g["items"][0][0]=="c" for g in block[5:])
                and all(abs(r.width-r.height)<.05 for r in dots)
                and all(r.height<.01 and 1.97<mean.width/r.width<2.03 for r in caps)):
            raise ValueError("Unexpected symbol or error-bar geometry")
        x = (mean.x0+mean.x1)*.5
        if any(abs((r.x0+r.x1)*.5-x) > mean.width/2 for r in dots):
            raise ValueError("Marker outside group")
        points = np.polyval(fit,[center_y(r) for r in dots])
        hi,lo = np.polyval(fit,sorted(center_y(r) for r in caps))
        groups.append(dict(x=x,points=points.tolist(),point_mean=points.mean(),
                           point_sem=points.std(ddof=1)/np.sqrt(len(points)),
                           bar_mean=np.polyval(fit,center_y(mean)),cap_sem=(hi-lo)/2))
    groups.sort(key=lambda g:g["x"])
    return dict(tick_rows=y,units_per_pt=-fit[0],groups=groups)


def contrasts(groups,method,multiplicity):
    # In a balanced one-way ANOVA, MSE / n equals the mean squared SEM.
    # The pairwise alternative uses only the two groups and 4 residual df.
    pts = method=="points"
    means = [g["point_mean" if pts else "bar_mean"] for g in groups]
    variances = [g["point_sem" if pts else "cap_sem"]**2 for g in groups]
    result = {}
    for i,j in combinations(range(4),2):
        pair = method=="two_groups"
        var = variances[i]+variances[j] if pair else 2*np.mean(variances)
        statistic = abs(means[i]-means[j])/np.sqrt(var)
        result[f"{i}{j}"] = min(1.0,float(2*multiplicity*t.sf(statistic,4 if pair else 8)))
    return result


def compare(panels):
    trials = []
    for method in ["two_groups","caps","points"]:
        for mult in [6,3,1]:
            all_tests = {p:contrasts(v["groups"],method,mult) for p,v in panels.items()}
            pairs = [(all_tests[p][f"{i}{j}"],value)
                     for p in PRINTED for (i,j),value in PRINTED[p].items()]
            def stars(p):
                return sum(p<limit for limit in [.05,.01,.001])
            trials.append(dict(method=method,multiplier=mult,printed_checks=pairs,
                mean_abs_p_error=float(np.mean([abs(q-r) for q,r in pairs])),
                star_matches=sum(stars(q)==stars(r) for q,r in pairs),
                hypothetical_p=all_tests))
    return trials


def raster(image):
    # Fig 3C. Fit the full y-axis. Keep mean strokes separate from point
    # masks and measure SEM from both caps as a check on manual point windows.
    ink = 1-np.asarray(Image.open(image).convert("L"),dtype=float)/255
    def center(signal,lo,hi):
        w = np.maximum(0,signal[lo:hi]-.08)
        if not w.sum():
            raise ValueError("Blank vertical window")
        return np.average(np.arange(lo,hi),weights=w)
    ticks = [center(ink[:,581:587].mean(axis=1),k-2,k+3) for k in [39,68,96]]
    ticks.append(center(ink[:,590:598].mean(axis=1),123,128))
    fit = np.polyfit(ticks,[1.5,1,.5,0],1)
    # Marker windows (x,y), with centre and cap windows on the same axis.
    layout = [
        (603,66,54,79,[(598,53),(609,56),(603,91)]),
        (623,65,53,77,[(618,52),(628,55),(623,89)]),
        (642,70,58,81,[(637,56),(648,60),(642,93)]),
        (661,70,60,80,[(661,56),(661,63),(661,90)])]
    groups = []
    for x,m,a,b,markers in layout:
        mid = ink[:,[x+k for k in (-6,-5,-4,4,5,6)]].mean(axis=1)
        cap = ink[:,[x+k for k in (-2,-1,1,2)]].mean(axis=1)
        dots = []
        for i,j in markers:
            patch = ink[:,i-2:i+3].copy()
            # Ignore narrow vertical stems when present.
            patch[:,abs(np.arange(i-2,i+3)-x)<=.5] = 0
            dots.append(center(patch.mean(axis=1),j-2,j+3))
        values = np.polyval(fit,dots)
        caps = np.polyval(fit,[center(cap,k-1,k+2) for k in (a,b)])
        groups.append(dict(points=values.tolist(),point_mean=values.mean(),
            point_sem=values.std(ddof=1)/np.sqrt(3),
            bar_mean=np.polyval(fit,center(mid,m-2,m+3)),cap_sem=(caps[0]-caps[1])/2))
    delta = abs(fit[0])
    ratios = [(groups[1][key]+s*delta)/(groups[0][key]-s*delta)
              for key in ("point_mean","bar_mean") for s in (-1,1)]
    return dict(ticks=ticks,groups=groups,one_pixel_ratio_bounds=[min(ratios),max(ratios)])


def main(image, supplement, out):
    if [hashlib.sha256(p.read_bytes()).hexdigest() for p in [image,supplement]]!=HASHES:
        raise ValueError("Use original files")
    with fitz.open(supplement) as doc:
        v = doc[1].get_drawings()
        panels = {letter:read_vector(v,letter) for letter in S2}
    report = dict(inputs=HASHES,order=NAMES,versions=[sys.version.split()[0],fitz.VersionBind,
                  np.__version__,PIL.__version__,scipy.__version__],
                  Fig3C=raster(image),S2=panels,audit=compare(panels))
    for panel,data in {"3C":report["Fig3C"],**panels}.items():
        groups=data["groups"]
        print(panel,[[round(g[k],6) for k in ("bar_mean","point_mean","cap_sem","point_sem")]
                     for g in groups[:2]])
        print("E4/E3",*[round(groups[1][k]/groups[0][k],5) for k in ["bar_mean","point_mean"]])
    for test in report["audit"]:
        print(test["method"],test["multiplier"],test["star_matches"],
              round(test["mean_abs_p_error"],6),[round(x[0],6) for x in test["printed_checks"]])
    print("pixels",report["Fig3C"]["one_pixel_ratio_bounds"])
    out.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n",encoding="utf8")


if __name__=="__main__":
    main(*map(Path,sys.argv[1:]))
