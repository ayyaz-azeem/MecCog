"""Audit Guo et al., Cell 2024, Fig. 2D, 2I and S2C, from public figures.

Usage: python SCRIPT Figure2.jpg NIHMS2034721-supplement-1.pdf results.json
Only the right-hand panel of 2I has printed values used for evaluation.
Locations in the parameter table are chart limits, group centers and search
windows read from the axes. Point counts were checked against the figure.
"""
from hashlib import sha256
import json
from pathlib import Path
import sys

import numpy as np
from PIL import Image
import PIL
import fitz

# baseline y, last tick y, range, x positions, candidate y window, radius, half-width
PANELS = {
    "surface": (321, 125, 2.5, [1284,1329,1374], (184,261), 3.8, 16),
    "internal": (1216,1025,3.5,[957,1001,1046], (1059,1190), 3.6, 16),
    "lamp1": (1219.5,1027.5,.8,[1268,1314,1360], (1053,1180), 3.8, 16),
    "transcript": (655.5,527,2.,[227.5,257,287], (534,580), 2.5, 10),
}
GROUPS = ("E2","E3","E4")
PRINTED = {"E2":[.266,.045], "E3":[.410,.049], "E4":[.497,.090]}


def chroma(region,group):
    r,g,b = np.moveaxis(region.astype(float),2,0)
    return {"E2":g-np.maximum(r,b), "E3":b-np.maximum(r,g),
            "E4":r-np.maximum(b,g)}[group]


def markers(region, group, radius, threshold=18):
    """Find circular point centers even when a vertical SEM line joins them."""
    signal = chroma(region,group)
    # Compare mean color excess in a disk with the surrounding annulus.
    # Short narrow strokes should score below filled data symbols.
    positive = np.clip((signal-threshold)/36,0,1)
    pad = int(np.ceil(1.55*radius))
    y,x = np.mgrid[-pad:pad+1,-pad:pad+1]
    dist = np.hypot(y,x)
    disk = dist<=radius
    rim = (dist>=1.10*radius) & (dist<=1.55*radius)
    kernel = disk/disk.sum() - .7*rim/rim.sum()
    windows = np.lib.stride_tricks.sliding_window_view(
        np.pad(positive,pad),kernel.shape)
    scores = np.einsum("ijxy,xy->ij",windows,kernel)
    grid_y,grid_x = np.indices(positive.shape)
    found=[]
    for _ in range(3):
        iy,ix = np.unravel_index(scores.argmax(),scores.shape)
        peak=float(scores[iy,ix])
        if peak < .30:
            raise ValueError(f"Unresolved {group} marker {peak:.3f}")
        area = (grid_y-iy)**2+(grid_x-ix)**2
        weights = np.where(area<=radius**2,positive,0)
        found.append([float(np.average(v,weights=weights)) for v in (grid_x,grid_y)]+[peak])
        scores[area<=(1.62*radius)**2]=-np.inf
    return found, float(np.average(grid_y,weights=positive))


def audit(main,supp,radius_factor=1.,threshold=18):
    panels={}
    for key,(zero,top,maximum,xs,(y1,y2),radius,half) in PANELS.items():
        im,scale=(supp,2) if key=="transcript" else (main,1)
        result={}
        for group,x in zip(GROUPS,xs):
            left=round((x-half)*scale)
            crop=im[y1*scale:y2*scale,left:round((x+half)*scale)]
            found,centroid=markers(crop,group,radius*scale*radius_factor,threshold)
            def to_units(y):
                return (zero-y1-y/scale)*maximum/(zero-top)
            values=[to_units(y) for _,y,_ in found]
            result[group]=dict(mean=float(np.mean(values)),sem=float(np.std(values,ddof=1)/np.sqrt(3)),
                values=values,color_centroid=to_units(centroid),
                xy_score=[[(left+u)/scale,y1+v/scale,w] for u,v,w in found])
        result["E4_over_E3"]=result["E4"]["mean"]/result["E3"]["mean"]
        panels[key]=result
    return panels


def compare(panels):
    p=panels["lamp1"]
    return {key:float(np.mean([abs(p[g][key]-PRINTED[g][int(key=="sem")]) for g in GROUPS]))
            for key in ("color_centroid","mean","sem")}


def main(jpg,pdf,out):
    image=np.asarray(Image.open(jpg).convert("RGB"))
    if image.shape!=(1800,1436,3):
        raise ValueError("Use the full 1436 x 1800 Figure 2 JPG")
    with fitz.open(pdf) as doc:
        p=doc[1]
        if (p.rect.width,p.rect.height)!=(612,792):
            raise ValueError("Check supplement page size")
        pix=p.get_pixmap(matrix=fitz.Matrix(2020/612,2020/612),alpha=False)
        supp=np.frombuffer(pix.samples,dtype=np.uint8).reshape(pix.height,pix.width,3)
    data=audit(image,supp)
    trials=[]
    for factor in (.9,1.,1.1):
        for threshold in (12,18,24):
            test=audit(image,supp,factor,threshold)
            trials.append(dict(radius_factor=factor,threshold=threshold,mae=compare(test),
                ratios={key:p["E4_over_E3"] for key,p in test.items()}))
    ranges={key:[min(row["ratios"][key] for row in trials),max(row["ratios"][key] for row in trials)]
            for key in data}
    result=dict(revision=1,sha256={p.name:sha256(p.read_bytes()).hexdigest() for p in [jpg,pdf]},
                versions=[sys.version.split()[0],np.__version__,PIL.__version__,fitz.VersionBind],
                settings=PANELS,estimates=data,reported_lamp1=PRINTED,mae=compare(data),
                ratio_sensitivity=ranges,trials=trials)
    out.write_text(json.dumps(result,indent=2,allow_nan=False),encoding="utf8")
    for key,p in data.items():
        print(key,[(g,round(p[g]["mean"],4),round(p[g]["sem"],4)) for g in GROUPS])
    print(compare(data),ranges)


if __name__=="__main__":
    main(*map(Path,sys.argv[1:]))
