"""Independent reported labels and a separate application to H5. No fitting or image editing."""
from pathlib import Path
import json,sys,hashlib,datetime,statistics
import PIL
from PIL import Image
base=Path(__file__).parent
old=json.loads((base/'20261221-02-h2-chart-audit.json').read_text())
# lower pixel, upper pixel, lower value, upper value, x centers, approximate bar width, outline of filled bars
panels={
 '3B':('h1pr21-3b-05.png',366,118,4,7,[118,200],55,0),
 '3C':('h1pr21-3b-05.png',365,118,3,6,[385,467],55,0),
 '3D':('h1pr21-3b-05.png',367,121,5,8,[648,730],55,0),
 '4D':('h5seek22-f4.png',385,258,0,150,[988,1013,1055,1080],14,2),
 '5A':('h5seek22-f5.png',490,336,0,2,[556,584,629,656],14,2),
 '5B-low':('h5seek22-f5.png',1142,989,0,15,[354,402,430,458,486,515,543,572],16,2.7),
 '5C':('h5seek22-f5.png',486,333,0,50,[1202,1249,1277,1305],14,2),
 '5D-right':('h5seek22-f5.png',776,622,0,1.5,[1186,1233,1261,1289],14,2),
 '3H':('h5rev21-3h.png',1206,432,0,100000,[541,719],110,8)}
for name,(bottom,top,centers,manual) in old['geometry'].items():
    panels['Xian-'+name]=('Xian21-fig5.jpg',bottom,top,0,150,centers,16,1.5)
def infer(im,x,bottom,top,width,border,hollow):
    # Bottom-up. Use a variable strip on each side of the error bar.
    offsets=[i for i in range(-width,width+1) if width*.18<=abs(i)<=width*.405]
    def strength(y):
        return statistics.median(1-im.getpixel((x+i,y))/255 for i in offsets)
    s={y:strength(y) for y in range(int(top)-2,int(bottom)+1)}
    # Relative threshold accounts for low contrast. Require 2 consecutive background rows.
    ref=statistics.median(s[y] for y in range(int(bottom)-7,int(bottom)-3))
    if hollow:
        y0=next((y for y in range(int(bottom)-5,int(top),-1) if s[y]>.28),None)
        if y0 is None:return None
        mass=[(y,max(0,s[y]-.05)) for y in range(y0-2,y0+2)]
        return sum(v*y for y,v in mass)/sum(v for y,v in mass)
    t=max(.055,ref*.50)
    y0=next((y for y in range(int(bottom)-5,int(top),-1) if s[y]<t and s[y-1]<t),None)
    if y0 is None:return None
    return y0+(t-s[y0])/max(.01,s[y0+1]-s[y0])+border/2
def prior(im,x,zero,limit):
    def ink(y):
        v=sorted(1-im.getpixel((x+dx,y))/255 for dx in range(-6,7) if abs(dx)>2)
        return sum(v[1:-1])/6
    t=next((y for y in range(int(zero)-5,int(limit),-1) if ink(y)<.5 and ink(y-1)<.5),None)
    if t is None:return None
    return t+(.5-ink(t))/max(.01,ink(t+1)-ink(t))+.75
rows=[]
for name,(img,b,t,low,high,xs,width,border) in panels.items():
    im=Image.open(base/img).convert('L')
    def units(y):
        return low+(b-y)*(high-low)/(b-t) if y is not None else None
    for j,x in enumerate(xs):
        isx=name.startswith('Xian')
        r=dict(panel=name,column=j+1,x=x,candidate=units(infer(im,x,b,t,width,border,isx and j%2==0)))
        if isx:
            control=next(rr for rr in old['observations'] if rr['panel']==name[-2:] and rr['column']==j+1)
            r.update(previous=control['calibrated'],label=control['author_mean'])
        else:r['previous']=units(prior(im,x,b,t))
        rows.append(r)
# Numeric bar labels from Prasad and Rao Fig. 3B-D. Withheld from computation, already seen by operator.
labels={'3B':[6.21,5.37],'3C':[4.08,5.20],'3D':[7.19,7.01]}
for r in rows:
    if r['panel'] in labels:r['label']=labels[r['panel']][r['column']-1]
scores={}
for group,subset in [('Prasad_ph',[r for r in rows if r['panel'] in labels]),('Xian_pp',[r for r in rows if r['panel'].startswith('Xian')])]:
    scores[group]={}
    for key in ['previous','candidate']:
        errors=[abs(r[key]-r['label']) for r in subset if r[key] is not None]
        scores[group][key]=dict(n=len(subset),returned=len(errors),mae=sum(errors)/len(errors),worst=max(errors))
print(scores)
for name in panels:
    if not name.startswith('Xian'):
        print(name,[(round(r['candidate'] or 0,3),round(r['previous'] or 0,3)) for r in rows if r['panel']==name])
data=dict(trial='20261222-02',time_pkt=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=5))).isoformat(),
versions=dict(python=sys.version,Pillow=PIL.__version__,method="width-scaled median reader v1, no fitted weights"),
baseline="December 21 subpixel reader, eight fixed samples trimmed by one at each end, .5 threshold and .75-pixel correction for filled bars. Xian predictions and reference data reused.",
candidate="Median of intensities 18 to 40.5 percent of bar width off center at each side. Filled bars require two rows below half the reference ink measured near the bottom (threshold floor .055). Linear interpolation plus half border width. Hollow bars use prior centroid with new sampling.",
reference="Prasad and Rao 10.1073/pnas.1801612115 printed Figure 3B-D values. Xian eLife 40048 Figures 5B and D, existing independent published source means. Retrospective, geometry entered manually. New H5 panels lack independent numeric labels. Never use this method to obtain P values.",
inputs={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [Path(__file__),base/'20261221-02-h2-chart-audit.json',*sorted({base/v[0] for v in panels.values()})]},
panels=panels,observations=rows,scores=scores)
(base/"20261222-02-h5-contrast-audit.json").write_text(json.dumps(data,indent=2),encoding='utf-8')
