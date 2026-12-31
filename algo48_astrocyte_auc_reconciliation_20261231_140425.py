"""Reconcile astrocyte DQ-BSA curves and areas across published panels."""
import hashlib
from io import BytesIO
import json
from pathlib import Path
import sys

import fitz
import numpy as np
import PIL
from PIL import Image

# Order matters. The two publication versions are not independent experiments.
PAGES = [
    (12, (869,963), "b96c5299f8ee2d840a019a67d0658adf411be4be48d8ee793ced95240a2deff2"),
    (37, (1652,1968), "8432ac534f43c2e48a6626e3d9b81f90e1a96179eae83280582f6844d59128f8"),
    (10, (2534,3086), "33507f9d31e51f1e2aaca4a471fccc63a7ef76f6cf4138030a543cb4a19291a5"),
]
LABELS = ["E3 vehicle","E4 vehicle","2HBCD","MBCD","atorvastatin","efavirenz","LXR-623","T0901317"]
# Axis ticks (top to bottom), maximum in millions of fluorescence-hours,
# bar centres, approximate width and outline thickness in native raster pixels.
BARS = [
    ([575,616,656,697],15,[96,133,155,178,201,224,246,269],12,3),
    ([689,766,843,919.5],15,[181,252,295,337,381,423,466,509],23,5.7),
    ([145.5,234,322.5,411,499.5],80,[880,988,1053,1118],35,8.8),
]


def load_pdf(path, spec):
    page,size,expected = spec
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    with fitz.open(path) as doc:
        matches = [r for r in doc[page-1].get_images() if r[2:4] == size]
        if len(matches) != 1:
            raise ValueError("Check PDF edition, page and image size")
        xref,mask = matches[0][:2]
        def read(n):
            return Image.open(BytesIO(doc.extract_image(n)["image"]))
        image = read(xref).convert("RGB")
        if mask:
            image = Image.composite(image,Image.new("RGB",size,"white"),read(mask).convert("L"))
    if digest != expected:
        raise ValueError(f"PDF hash changed. Check the graphs before reuse: {digest}")
    return image


def measure(image,spec,threshold=.5):
    ticks, ymax, centres, width, stroke = spec
    gray = np.asarray(image.convert("L"),float)/255
    bottom = int(round(ticks[-1]))
    axis = np.polyfit(ticks,np.linspace(ymax,0,len(ticks)),1)
    def height(x):
        # Bottom-up adaptive contrast from algo15, scaled to native resolution.
        dx = np.arange(-width,width+1)
        strip = x+dx[(abs(dx)>=width*.18)&(abs(dx)<=width*.405)]
        ink = np.median(1-gray[:,strip],axis=1)
        t = max(.055,.5*np.median(ink[bottom-7:bottom-3]))
        edge = next(i for i in range(bottom-5,int(ticks[0]),-1)
                    if ink[i]<t and ink[i-1]<t)
        baseline = edge+(t-ink[edge])/max(.01,ink[edge+1]-ink[edge])+stroke/2
        # Locate the *inside* of the top border, so a merged SEM cap
        # on the outside cannot extend the measured bar. Sample both sides.
        ys = []
        for sign in (-1,1):
            for j in range(round(width*.12),round(width*.28)+1):
                column = gray[:,x+sign*j]
                level = np.median(column[bottom-7:bottom-3])*threshold
                k = next(i for i in range(bottom-5,int(ticks[0]),-1)
                         if column[i]<level and column[i-1]<level)
                ys.append(k+(level-column[k])/(column[k+1]-column[k])-stroke/2)
        return baseline,np.median(ys)
    detected = np.asarray([height(x) for x in centres])
    values = np.polyval(axis,detected)
    h = -axis[0]
    bounds = [(values[:,1]+s*h)/(values[1,1]-s*h) for s in [-1,1]]
    return dict(rows=detected.tolist(),adaptive=values[:,0].tolist(),
                interior=values[:,1].tolist(),versus_E4=(values[:,1]/values[1,1]).tolist(),
                ratio_bounds_one_pixel=np.array(bounds).T.tolist())


def integrate(image,second):
    # Only the four distinct colour series. Black markers occlude one another.
    # No bar information is used to locate the dots or to choose endpoints.
    if second:
        xs = np.linspace(159,630,13)
        y0,span,peak,step,radius = 529.5,354,4,2,9
        colours = [[60,120,210],[234,200,51],[184,41,39],[215,40,242]]
    else:
        xs = np.linspace(153.5,521,24)
        y0,span,peak,step,radius = 458.4,230.7,1,1,5
        colours = [[25,110,184],[255,193,15],[164,14,30],[143,18,182]]
    rgb = np.asarray(image,float)
    result = []
    for colour in colours:
        series = []
        for x in np.rint(xs).astype(int):
            lo,hi = int(y0-span),int(y0)+radius+1
            patch = rgb[lo:hi,x-radius:x+radius+1]
            dist = np.sqrt(np.sum((patch-colour)**2,axis=2))
            w = np.maximum(0,1-dist/80)**2
            if colour==colours[3]:
                # Black SEM strokes obscure some diamond centres. Both red
                # and blue exceed green in the surviving purple side pixels.
                purple = np.minimum(patch[:,:,0],patch[:,:,2])-patch[:,:,1]
                w = (np.maximum(0,purple-30)/80)**2
            if w.sum()<.55:
                series.append(None)
            else:
                center = np.average(np.arange(lo,hi),weights=w.sum(axis=1))
                series.append(float((y0-center)*peak/span))
        keep = [i for i,y in enumerate(series) if y is not None]
        if len(keep)<len(xs)*.6:
            raise ValueError("Too many hidden points")
        # Linear for interior gaps. Endpoint carry only for a missing boundary.
        y = np.interp(np.arange(len(xs)),keep,[series[i] for i in keep])
        area = float(step*np.sum((y[1:]+y[:-1])/2))
        # Diagnostic only. A straight line from zero instead of a flat
        # leading segment tests how much early marker overlap matters.
        alternative = area - step*keep[0]*series[keep[0]]/2
        result.append(dict(points=series,missing_hours=[i*step for i in range(len(xs)) if i not in keep],
                           area=area,area_zero_start_if_missing=alternative,
                           first_hour=0,last_hour=(len(xs)-1)*step))
    return result


def main(journal,preprint,supplement,output):
    im = [load_pdf(p,s) for p,s in zip([journal,preprint,supplement],PAGES)]
    im[1] = im[1].crop((0,510,620,1560))
    im[2] = im[2].crop((1350,916,2534,1580))
    names = ["journal_5B","preprint_4C","journal_S5C"]
    reports = [measure(i,s) for i,s in zip(im,BARS)]
    curves = [integrate(im[1],False),integrate(im[2],True)]
    ref = np.array([q["area"] for panel in curves for q in panel])
    def metrics(y,reference):
        err = 100*np.abs(np.asarray(y)/reference-1)
        return dict(mean_absolute_percent_error=float(err.mean()),errors=err.tolist(),
                    within_5_percent=int((err<=5).sum()))
    tests = {}
    for mode in ("adaptive","interior"):
        values = reports[0][mode][:4]+reports[2][mode]
        tests[mode] = dict(curve_check=metrics(values,ref),
                           edition_check=metrics(reports[0][mode],np.array(reports[1][mode])))
    # Approximate hand readings on the preprint plot. The visual check
    # is separate from the algorithm but uses the same underlying data.
    visual = (919.5-np.array([727,846,779,803,860,867,897,897]))*15/(919.5-689)
    # Earlier published summary values from the main panel, millions.
    previous = [12.5,4.9,9.2,7.7]
    complete = np.array([not q["missing_hours"] for panel in curves for q in panel])
    for mode in ("adaptive","interior"):
        values = reports[0][mode][:4]+reports[2][mode]
        tests[mode]["complete_only"] = metrics(np.array(values)[complete],ref[complete])
        tests[mode]["versus_visual"] = metrics(reports[0][mode],visual)
    tests["prior_four"] = dict(curve_check=metrics(previous,ref[:4]),
                               versus_visual=metrics(previous,visual[:4]))
    tests["interior_four"] = dict(curve_check=metrics(reports[0]["interior"][:4],ref[:4]),
                                  versus_visual=metrics(reports[0]["interior"][:4],visual[:4]))
    sensitivity = {}
    for level in (.35,.5,.65):
        run = [measure(i,s,level) for i,s in zip(im,BARS)]
        sensitivity[str(level)] = dict(ratios=run[0]["versus_E4"],
            curve_check=metrics(run[0]["interior"][:4]+run[2]["interior"],ref))
    report = dict(inputs=[p[2] for p in PAGES],version=1,
        libraries=[sys.version.split()[0],fitz.VersionBind,PIL.__version__,np.__version__],
        order=LABELS,units="millions of integrated fluorescence x hours",
        bars=dict(zip(names,reports)),curves=dict(zip(names[1:],curves)),tests=tests,
        sensitivity=sensitivity,limitations="Retrospective. Shared plots, manual axes. No P values inferred.")
    output.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n",encoding="utf8")
    for name,r in zip(names,reports):
        print(name,np.round(r["interior"],3),np.round(r["versus_E4"],3))
    print("Curve estimates",np.round(ref,3))
    print("Missing hours", [r["missing_hours"] for group in curves for r in group])
    print(tests)


if __name__=="__main__":
    main(*map(Path,sys.argv[1:]))
