"""Check TREM2-associated uptake and binding estimates against panel-matched controls."""
import hashlib
from itertools import product
import json
from pathlib import Path
from statistics import mean
import sys

import numpy as np
import openpyxl
import PIL
from PIL import Image


FILES = {
    'mcq3.jpg':'e47b397691bc9b9fdd0bc2f9505c4fc7dea12e613297b340b0794455470a60fb',
    'Atagi1.jpg':'32bb578cf8a5c400448e4bc4f202fa0f11896a2c49d37aa3a1f754d58bc65c0b',
    'Bailey4.jpg':'5e880f6709e977007d3e7f493881c60c9b024597ab2efb3a0c802297a0ae4c2c',
    'McQ.xlsx':'c7bc623c9d8a6dd7bcf002e842f1192c8341c4fee6493cdebbacf9706bb0915a'
}
# Native raster coordinates. Top tick, baseline, upper limit, centres, bar width,
# border width, number of independent wells for each condition in the export.
PANELS = [
    (16.5,155,.06,[518,539,560,581,616,637,658,679],17,1,3),
    (228.5,334.5,.04,[736,750,771,786],13,.65,4),
    (387.5,494,.4,[732,747,768,782],13,.65,3),
    (552,658,.6,[732,747,767,782],13,.65,3),
    (706,812,.15,[736,750,771,786],13,.65,4),
]
ATAGI = (405.5,643.5,1.5,[263,342,500,579],59,0,3)
ORDER = ['TREM2 '+r+' '+ligand for r in ('+/+','-/-')
         for ligand in ('Vehicle','APOE2','APOE3','APOE4')]


def step_fit(img,top,base,x,width,border,dx):
    # Profile either side of the bar centre, excluding SEM lines and side walls.
    off = np.arange(-width,width+1)
    strip = x+dx+off[(abs(off)>=width*.17)&(abs(off)<=width*.385)]
    ink = np.median(1-img[:,strip],axis=1)
    lo, hi = int(top), int(base)
    fill = np.median(ink[hi-7:hi-3])
    threshold = max(.055,.5*fill)
    edge = next(i for i in range(hi-5,lo,-1) if max(ink[i],ink[i-1]) < threshold)
    adaptive = edge+(threshold-ink[edge])/max(.01,ink[edge+1]-ink[edge])+border/2

    # Fit all candidate top edges to a template integrated over one pixel.
    # Use an L1 discrepancy to limit the influence of dots and thin brackets.
    # A dark outline can boost the apparent edge on a lightly filled bar.
    grid = np.arange(lo,hi-4,.05)[:,None]
    y = np.arange(lo,hi-2)[None,:]
    outside = np.clip(y-grid+.5+border/2,0,1)
    inside = np.clip(y-grid+.5-border/2,0,1)
    expected = fill*inside+(.85+.15*fill)*(outside-inside)
    loss = np.abs(expected-ink[None,lo:hi-2]).sum(axis=1)
    fitted = float(grid[loss.argmin(),0])
    return adaptive, fitted


def read_panel(im, spec, dx=0):
    top,base,lim,centres,width,stroke,_ = spec
    y = np.array([step_fit(im,top,base,x,width,stroke,dx) for x in centres])
    return (base-y.T)*lim/(base-top)


def read_workbook(path):
    w=openpyxl.load_workbook(path,read_only=True,data_only=True)
    try:
        rows=list(w['Figure 3'].values)
    finally:
        w.close()
    groups=[]
    for i,(k,spec) in enumerate(zip([2,7,12,17,22],PANELS)):
        n=spec[-1]
        a={rows[k-1][j]:rows[k][j:j+n] for j in range(0,len(spec[3])*n,n)}
        if i==0:
            a={key:a[key] for key in ORDER}
        elif len(a)!=4 or any(('+/+' in label)!=(idx<2) or
                             ('R406' in label)!=(idx%2==1) for idx,label in enumerate(a)):
            raise ValueError('Check corrected panel assignment')
        if not all(len(x)==n and all(isinstance(t,(float,int)) for t in x) for x in a.values()):
            raise ValueError('Incomplete well data')
        groups.append(a)
    return groups


def score(readings,reference):
    errors=(readings-reference)/reference
    return dict(mae_pct=100*np.abs(errors).mean(), within_5pct=int((np.abs(errors)<=.05).sum()),
                n=len(errors),max_pct=100*np.max(abs(errors)))


def summarize(result,expected):
    metrics={}
    for name,pick in [('3a',slice(0,8)),('3b_e',slice(8,None)),('all',slice(None))]:
        metrics[name]={k:score(r[pick],expected[pick])
                       for k,r in zip(['adaptive','step'],result)}
    return metrics


def ligand_checks(data):
    def ratios(a,b):
        # No well pairing is assumed. Remove one well per group independently.
        return [mean(a[:i]+a[i+1:])/mean(b[:j]+b[j+1:])
                for i,j in product(range(len(a)),range(len(b)))]
    results={}
    for key in ['TREM2 +/+ ','TREM2 -/- ']:
        a,b,v=[data[key+lig] for lig in ('APOE4','APOE3','Vehicle')]
        folds=ratios(a,b)
        results[key.strip()]=dict(e4=mean(a),e3=mean(b),vehicle=mean(v),
            e4_over_e3=mean(a)/mean(b),difference=mean(a)-mean(b),
            leave_one_each=[min(folds),max(folds)],positive=sum(r>1 for r in folds))
    return results


def bailey(im):
    # Audit the 2-fold dilution only. A fixed grid is taken from the two axes.
    # E3 triangles and E4 squares have different colours. Retain the widest
    # continuous band to avoid counting separate error bar caps as markers.
    r,g,b=np.moveaxis(im.astype(float),-1,0)
    blue=(b>r+55)&(b>g+24)&(g>r+18)
    purple=(b>g+27)&(r>g+27)&(b>r-55)
    panels={}
    for x,title in [(278,'TREM2_Ig'),(500,'antiserum')]:
        # The plotted reference marks for OD 0 and 1 are at y 450.5 and 363.
        measures={}
        for col,m in [('e3',purple),('e4',blue)]:
            win=m[342:432,x-6:x+7]
            present=(win[:,:5].any(axis=1)&win[:,8:].any(axis=1) if col=='e4'
                     else (win.sum(axis=1)>=2))
            ys=np.flatnonzero(present)+342
            run=max(np.split(ys,np.flatnonzero(np.diff(ys)>1)+1),key=len)
            if len(run)<6:
                raise ValueError('Inspect marker')
            mid=(run[0]+run[-1])/2
            measures[col]=(450.5-mid)/87.5
        panels[title]=dict(**measures,e4_over_e3=measures['e4']/measures['e3'])
    return panels


def main(source,output):
    for f,h in FILES.items():
        if hashlib.sha256((source/f).read_bytes()).hexdigest()!=h:
            raise ValueError('Recheck version and panel coordinates: '+f)
    def image(name):
        with Image.open(source/name) as im:
            return np.asarray(im.convert('L'),float)/255
    data=read_workbook(source/'McQ.xlsx')
    expected=np.array([mean(x) for a in data for x in a.values()])
    im=image('mcq3.jpg')
    results={}
    for shift in (0,-1,1):
        observed=np.hstack([read_panel(im,spec,shift) for spec in PANELS])
        atagi=read_panel(image('Atagi1.jpg'),ATAGI,shift)
        results[str(shift)]=dict(scores=summarize(observed,expected),
            readouts=observed.tolist(),atagi=atagi.tolist(),
            atagi_ratios=(atagi[:,1::2]/atagi[:,::2]).tolist())
    with Image.open(source/'Bailey4.jpg') as im:
        controls=bailey(np.asarray(im.convert('RGB')))
    summary=dict(version=2,python=sys.version.split()[0],numpy=np.__version__,
        pillow=PIL.__version__,openpyxl=openpyxl.__version__,source=FILES,
        expected=expected.tolist(),labels=[list(a) for a in data],
        microglia=ligand_checks(data[0]),bailey=controls,results=results,
        limitations='Retrospective, manual panel coordinates. Only McQuade has well labels. No new P values.')
    output.mkdir(exist_ok=True,parents=True)
    (output/'audit.json').write_text(json.dumps(summary,indent=2,allow_nan=False)+'\n',encoding='utf-8')
    print(summary['microglia'],controls)
    for k,r in results.items():
        print(k,r['scores']['all'],r['atagi_ratios'])


if __name__=='__main__':
    main(Path(sys.argv[1]),Path(sys.argv[2]))
