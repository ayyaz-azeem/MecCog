"""Check genotype contrasts from human organoid and cortex immunoblots.

Provide the Zhao 2021 PDF, Tamboli Fig 8 TIFF and Table S1 PDF, Zhao 2021
and 2020 supplements in that order, then the output JSON path.
All image coordinates are specific to those versions.
Use the estimated probabilities as checks, never as the authors' P values.
"""
from collections import Counter
import hashlib
import io
import itertools
import json
from pathlib import Path
import re
import sys

import fitz
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view
import PIL
from PIL import Image

HASHES = ["65d5d2d936a32448a86f4ae54abfd9889d3c9fc91af46b81f06e779e40dabc5f",
          "e7d54812baed54fea2bb3284943c10e693073df1c85ae559dc8fc0f03c146006",
          "1e7c783fa0dc46294c551d4a22f6eccc76594a4d2db0e438469485b0fed4eaee",
          "f623270f172726d8667f974dd0186e15fb8b9449d641dea4e6722550da590cd6",
          "ab085ed2e07e76af4ddec24b6c7ac167985a6553e2de24c30d0766a63c6b8ce9"]
# Fig 5, columns relative to crop. Left axis, E3 centre, E4 centre,
# upper and lower search bounds shared within each row, number of ticks.
PANEL = {"b": (252,316,424,75,330,5), "c": (699,762,870,75,330,4),
         "d": (1154,1217,1325,75,330,4), "f": (274,337,445,660,933,5),
         "g": (707,770,878,660,933,5), "h": (1158,1221,1329,660,933,5)}
# Only used for evaluation. Manual reading of stars and approximate y
# positions, before fitting. No independent donor-level ground truth.
LABELS = dict(zip("bcdfgh", ["*", "ns", "ns", "**", "*", "*"]))
READINGS = {
    "b": [[184,202,213,214,218],[103,161,169,179,184]],
    "c": [[126,130,158,165,172],[109,145,150,176,188]],
    "d": [[108,113,123,196,203],[147,187,199,205,224]],
    "f": [[805,807,808,815,822],[678,689,696,705,715]],
    "g": [[788,790,820,836,838],[747,760,766,773,789]],
    "h": [[807,807,814,815,833],[728,770,776,798,811]]}

def centers(rows):
    return [float(group.mean()) for group in np.split(
        rows, np.where(np.diff(rows)>1)[0]+1) if len(group)]

def calibration(a, x, start, stop, n):
    ticks = centers(np.where(a[start:stop,x-13:x-3].mean(axis=(1,2)) < 125)[0]+start)
    if len(ticks) != n:
        raise ValueError("Axis check failed")
    return np.polyfit(ticks[::-1],np.arange(n)*0.5,1).tolist()

def locate(a, col, top, bottom, channel, radius, mode):
    # All candidates see the same search area and five-line caption count.
    patch = a[top-9:bottom+9,col-44:col+45]
    # Chromatic contrast ignores black error bars. The red and blue
    # circles lie partly on similarly coloured filled bars.
    chroma = patch[:,:,channel] - np.maximum(patch[:,:,1],patch[:,:,2-channel])
    yy,xx = np.ogrid[-9:10,-9:10]
    r = np.sqrt(xx*xx+yy*yy)
    ring = (abs(r-radius) <= 1.15).astype(float)
    weights = ring/ring.sum()
    if mode != "ring":
        surround = ((r <= radius-2) | ((r >= radius+2) & (r <= 9)))
        weights -= surround/surround.sum()
    if mode in {"luminance","rays"}:
        # Green is low on both marker hues. Suppress neutral black.
        field = (255-patch[:,:,1]) * np.clip(chroma/65,0,1)
    else:
        field = chroma
    windows = sliding_window_view(field, (19,19))
    if mode == "rays":
        # Adapt algo45's paired rays to a hollow symbol. Both inner and
        # outer neighbours should be brighter than the ring itself.
        theta = np.arange(48)*np.pi/24
        def sample(r):
            dy = np.rint(r*np.sin(theta)).astype(int)
            dx = np.rint(r*np.cos(theta)).astype(int)
            return windows[:,:,9+dy,9+dx]
        score = (sample(radius)-np.maximum(sample(radius-3),sample(radius+3))).mean(axis=2)
    else:
        score = np.einsum("ijkl,kl->ij",windows,weights)
    y,x = np.ogrid[:score.shape[0],:score.shape[1]]
    chosen = []
    for _ in range(5):
        v,u = np.unravel_index(score.argmax(), score.shape)
        chosen.append((int(u+col-35),int(v+top),round(float(score[v,u]),3)))
        score[(x-u)**2+(y-v)**2 < 10**2] = -np.inf
    return sorted(chosen,key=lambda p:p[1])

# Every allocation of 10 distinct ranks to two equal groups.
NULL = Counter(sum(group)-15 for group in itertools.combinations(range(1,11),5))

def probabilities(left, right, uncertainty):
    # Bound the number of E4 observations above E3 observations, allowing
    # both y coordinates to move. The bounds include all rank orders
    # consistent with the pixel allowance. Ties can break in either direction.
    d = np.subtract.outer(left,right)
    lo = int((d > 2*uncertainty).sum())
    hi = int((d >= -2*uncertainty).sum())
    def exact(u):
        return sum(n for k,n in NULL.items() if abs(2*k-25)>=abs(2*u-25))/252
    values = [exact(u) for u in range(lo,hi+1)]
    return {"U_range":[lo,hi],"exact_P_range":[min(values),max(values)]}

def audit(a,mode,radius):
    panels, errors, controls = {}, [], []
    matched = 0
    for p,(axis,c3,c4,top,bottom,n) in PANEL.items():
        coeff = calibration(a,axis,0 if top<100 else 610,bottom+70,n)
        dots = [locate(a,col,top,bottom,chan,radius,mode)
                for col,chan in [(c3,2),(c4,0)]]
        y = np.array([[pt[1] for pt in group] for group in dots])
        errors.extend(abs(y-READINGS[p]).flatten().tolist())
        values = np.polyval(coeff,y)
        m3,m4 = values.mean(axis=1)
        controls.append(abs(m3-1))
        # Unpaired donors. Remove one line from each genotype, all 25 choices.
        sensitivity = [(5*m4-v4)/(5*m3-v3) for v4 in values[1] for v3 in values[0]]
        checks = [probabilities(*y,s) for s in (0,1,2)]
        lo,hi = checks[0]["exact_P_range"]
        def label(v):
            return "**" if v<.01 else "*" if v<.05 else "ns"
        matched += int(label(lo)==label(hi)==LABELS[p])
        panels[p] = dict(dots=dots,calibration=coeff,means=[m3,m4],
                         SEM=(values.std(axis=1,ddof=1)/np.sqrt(5)).tolist(),
                         ratio=m4/m3,checks_0_1_2_pixels=checks,label=LABELS[p],
                         drop_one_each=[min(sensitivity),max(sensitivity)])
    return dict(mode=mode,radius=radius,y_mae_px=float(np.mean(errors)),
                within_2px=sum(e<=2 for e in errors),
                E3_mean_absolute_error=float(np.mean(controls)),
                exact_star_matches=matched,panels=panels)

def cortex(tiff,table):
    a = np.asarray(Image.open(tiff).convert("L"))
    out = {}
    for p,x,marks in [("B",483,[559,713,866]),("C",1438,[1515,1669,1824])]:
        tick = centers(np.where(a[1080:1740,x-17:x-9].mean(axis=1)<90)[0]+1080)
        if len(tick)!=5:
            raise ValueError("Tick count")
        slope,b = np.polyfit(tick,[200,150,100,50,0],1)
        readings = []
        for offset in [-15,15]:
            values = []
            for m in marks:
                v = a[1080:1716,m+offset-5:m+offset+6].mean(axis=1)
                lines = centers(np.where(v<47)[0]+1080)
                if len(lines)!=3:
                    raise ValueError("Unresolved box")
                values.append([slope*r+b for r in lines])
            readings.append(values)
        out[p] = dict(ticks=tick,boxes=readings,ratios=[v[2][1]/v[0][1] for v in readings])
    with fitz.open(table) as pdf:
        out["Table_S1_counts"] = Counter(re.findall(r"e[234]/e[234]",pdf[0].get_text()))
    out["Fig8_caption"] = {"e3/e3":7,"e3/e4":11,"e4/e4":6}
    return out

def control_lines(path, page):
    # Count overlap by line ID, not by study-specific row labels.
    with fitz.open(path) as pdf:
        text = " ".join(pdf[page-1].get_text().split())
    entries = re.findall(r"Con E([34])_\d (?:\(parental\) )?(\S+) ([\d.]+) "
                         r"([FM]) (\S+) (Fibroblasts|PBMCs)", text)
    lines = {ident:(group,age,sex,genotype,origin)
             for group,ident,age,sex,genotype,origin in entries}
    if len(lines)!=10 or len(entries)!=10:
        raise ValueError("Inspect the control table")
    return lines

def overlap(supp21,supp20):
    a,b = control_lines(supp21,11),control_lines(supp20,12)
    common = a.keys() & b.keys()
    return dict(shared_ids=len(common),matching_metadata=sum(a[k]==b[k] for k in common),
                shared_sources=Counter("E"+a[k][0]+" "+a[k][-1] for k in common))

def main(pdf,tiff,table,supp21,supp20,dest):
    if [hashlib.sha256(f.read_bytes()).hexdigest() for f in (pdf,tiff,table,supp21,supp20)] != HASHES:
        raise ValueError("Use the original files")
    with fitz.open(pdf) as doc:
        image = doc.extract_image(doc[13].get_images()[0][0])["image"]
    a = np.asarray(Image.open(io.BytesIO(image)).convert("RGB"),dtype=float)[20:1550,635:]
    results = [audit(a,mode,r) for r in (5.5,5,6) for mode in ("ring","contrast","luminance","rays")]
    for row in results:
        print({k:v for k,v in row.items() if k!="panels"})
    report = dict(sha256=HASHES,control_cohort=overlap(supp21,supp20),
                  versions=[sys.version.split()[0],fitz.VersionBind,
                  PIL.__version__,np.__version__],organoid=results,cortex=cortex(tiff,table))
    dest.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n",encoding="utf8")

if __name__ == "__main__":
    main(*map(Path,sys.argv[1:]))
