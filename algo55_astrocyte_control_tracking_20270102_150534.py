"""Audit DQ-BSA dextran-normalized curves, Mesentier-Louro et al. Fig. S4E.

Usage: python <script> supplement.pdf controls.json
Use the published supplement. No P values are computed from the figure.
"""
from pathlib import Path
import sys
import json

import fitz
import numpy as np
import PIL
from algo48_astrocyte_auc_reconciliation_20261231_140425 import load_pdf, measure, PAGES

PAGE=(8,(1648,1929),PAGES[2][2])
BARS=([48.5,125.5,202.5,279.5],30,[505,546,600,641],22,5)
X=np.rint(np.linspace(86.5,356,13)).astype(int)
LABELS=["E3","E4","E3_baf","E4_baf"]
# Coarse lane limits from the plot, independent of AUC heights. Hollow
# squares sit above hollow circles and both lie below the filled series.
LANES=[(121,251),(182,258),(271,295),(245,278)]
COLOURS=[[62,123,209],[236,197,52]]
Y0=308.3
SCALE=3/(Y0-111.1)


def templates(img,group,x,ys):
    """Score disk or square outlines and coloured/transparent centers."""
    dy,dx=np.mgrid[-9:10,-9:10]
    tile=img[ys[:,None,None]+dy,x+dx]
    if group%2:
        r=np.maximum(abs(dx),abs(dy))
    else:
        r=np.hypot(dx,dy)
    black=1-tile.max(axis=-1)/255
    border=black[:,(r>=4.7)&(r<=6.8)].mean(axis=1)
    # Prefer clear background just beyond the shape except at the stem
    # and the connector. SEM strokes can mask either side of a marker.
    outside=black[:,(r>8)&(abs(dx)>2)&(abs(dy)>3)].mean(axis=1)
    if group<2:
        center=tile[:,r<3.5,:]
        score=np.maximum(0,1-np.linalg.norm(center-COLOURS[group],axis=-1)/100).mean(axis=1)
        return score*2+border-.25*outside
    core=(r<=3.7)&(abs(dy)>=2)&(abs(dx)>=1)
    light=tile[:,core,:].min(axis=-1).mean(axis=1)/255
    return border-.5*outside+.55*light


def link(img,x1,x2,ys):
    """Measure line support between markers for every feasible transition."""
    a,b=np.meshgrid(ys,ys,indexing="ij")
    score=np.zeros(a.shape)
    for x in range(x1+9,x2-8):
        y=np.rint(a+(b-a)*(x-x1)/(x2-x1)).astype(int)
        score+=1-img[y,x].max(axis=-1)/255
    return score/(x2-x1-17)


def track(img,group,weight,shift):
    xs=X+shift
    ys=np.arange(*LANES[group])
    ys0=[templates(img,group,x,ys) for x in xs]
    if weight==0:
        return ys[np.argmax(ys0,axis=1)]
    acc=ys0[0]
    parent=[]
    for i in range(1,len(xs)):
        delta=ys[:,None]-ys[None,:]
        edge=link(img,xs[i-1],xs[i],ys)-.012*np.abs(delta)
        costs=acc[:,None]+weight*edge
        parent.append(costs.argmax(axis=0))
        acc=costs.max(axis=0)+ys0[i]
    j=acc.argmax()
    path=[ys[j]]
    for p in reversed(parent):
        j=p[j]
        path.append(ys[j])
    return np.array(path[::-1])


def colour_baseline(img):
    """algo48 colour centroids with Fig. S4E coordinates and native colours."""
    out=[]
    for colour in COLOURS:
        y=[]
        for x in X:
            pix=img[111:308,x-6:x+7]
            w=np.maximum(0,1-np.linalg.norm(pix-colour,axis=-1)/80)**2
            y.append(np.average(np.arange(111,308),weights=w.sum(axis=1)) if w.sum()>=.55 else np.nan)
        keep=np.flatnonzero(np.isfinite(y))
        if len(keep)<8:
            raise ValueError("Too few markers")
        out.append(np.interp(np.arange(13),keep,np.array(y)[keep]))
    return np.array(out)


def evaluate(rows,bars):
    curves=(Y0-rows)*SCALE
    auc=np.trapezoid(curves,dx=1,axis=1)
    ref=bars[:len(auc)]
    err=abs(auc/ref-1)*100
    return dict(y=rows.tolist(),auc=auc.tolist(),percent_error=err.tolist(),
                mape=float(err.mean()),untreated_mape=float(err[:2].mean()),
                within_5=int((err<=5).sum()),ratio_e4_e3=float(auc[1]/auc[0]))


def bar_reference(plot,limit):
    # In S4E the lower SEM caps extend INTO the bars. The algo48
    # interior estimator can stop on those caps. Use full-width black strokes.
    ticks,peak,xs,width,_=BARS
    gray=np.asarray(plot.convert("L"),float)
    scale=np.polyfit(ticks,np.linspace(peak,0,len(ticks)),1)
    locations=[]
    for x in xs:
        means=gray[:,x-width//2+1:x+width//2].mean(axis=1)
        dark=np.flatnonzero((means<limit)&(np.arange(len(means))>78)
                           &(np.arange(len(means))<ticks[-1]-4))
        spans=np.split(dark, np.where(np.diff(dark)>1)[0]+1)
        spans=[s for s in spans if len(s)>=4]
        if len(spans)!=1:
            raise ValueError("Recheck upper border and SEM for "+str(x))
        locations.append(float(spans[0].mean()))
    return locations,np.polyval(scale,locations)


def main(pdf,dest):
    im=load_pdf(pdf,PAGE)
    plot=im.crop((0,870,662,1212))
    a=np.asarray(plot,dtype=float)
    raw=measure(plot,BARS)
    centers,bar=bar_reference(plot,12)
    def run(weight,shift=0):
        paths=np.array([track(a,i,weight,shift) for i in range(4)])
        return evaluate(paths,bar)
    data=dict(version=2,sha256=PAGE[2],python=sys.version.split()[0],numpy=np.__version__,
              pillow=PIL.__version__,pymupdf=fitz.VersionBind,labels=LABELS,
              earlier_bar_methods=raw,bar_centers=centers,bars=bar.tolist(),
              reference_checks={str(t):bar_reference(plot,t)[1].tolist() for t in (8,18)},
              colour=evaluate(colour_baseline(a),bar),independent=run(0),
              linked=run(1),sensitivity={str((w,x)):run(w,x)
                                          for w,x in [(.5,0),(1.5,0),(1,-1),(1,1)]},
              within_genotype_bar_ratios=(bar[2:]/bar[:2]).tolist(),
              relative_after_baf=float(bar[3]/bar[2]),
              caveat="Same panel, no raw replicates. Only 0-12 h appear despite 24 h in caption.")
    dest.write_text(json.dumps(data,indent=2,allow_nan=False)+"\n",encoding="utf8")
    print("Plotted AUCs",bar)
    for k in ("colour","independent","linked"):
        print(k,data[k]["auc"],data[k]["mape"],data[k]["within_5"])
    print(data["linked"]["y"])


if __name__=="__main__":
    main(*map(Path,sys.argv[1:]))
