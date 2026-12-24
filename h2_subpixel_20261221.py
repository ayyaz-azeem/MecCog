"""Read-only bar extraction test, eLife 40048. Run in workspace with Python.
Panel bounds, bar centers, primary metric and manual estimates fixed before label lookup.
"""
from pathlib import Path
import json,sys,hashlib,datetime
import PIL,openpyxl
from PIL import Image
root=Path(__file__).parent
# zero, 150, centers, visual readings before labels
panels={
 '5B':(190.5,8.5,[496,523,549,576,603,630,656,683,709,736],[100,26,100,27,98,102,97,28,101,26]),
 '5D':(505.5,321.5,[493,514,535,556,577,598,619,640,661,682,703,724],[100,27,100,26,99,29,101,102,100,100,100,95])
}
def calibrated(im,x,zero,limit,hollow):
    def ink(y):
        v=sorted(1-im.getpixel((x+dx,y))/255 for dx in range(-6,7) if abs(dx)>2)
        return sum(v[1:-1])/6
    ys=range(int(zero)-5,int(limit),-1)
    if hollow:
        t=next(y for y in ys if ink(y)>.28)
        w=[(y,max(0,ink(y)-.05)) for y in range(t-2,t+2)]
        return sum(y*a for y,a in w)/sum(a for y,a in w)
    t=next(y for y in ys if ink(y)<.5 and ink(y-1)<.5)
    return t+(.5-ink(t))/max(.01,ink(t+1)-ink(t))+.75
def top_edge(im,x,zero,limit,hollow):
    def is_ink(y):
        return sum(im.getpixel((x+dx,y)) < (190 if hollow else 235)
                   for dx in range(-7,8) if abs(dx)>2)>=7
    ys=range(int(zero)-5,int(limit),-1)
    if hollow:
        return next(y for y in ys if is_ink(y))
    return next(y for y in ys if not is_ink(y))+.5
sha=lambda path:hashlib.sha256(path.read_bytes()).hexdigest()
images={i:root/f'Xian21-fig{i}.jpg' for i in '5'}
sheets={i:root/f'Xian21-fig{i}-data1.xlsx' for i in '5'}
results=[]
for name,(zero,limit,centers,manual) in panels.items():
    im=Image.open(images[name[0]]).convert('L')
    for c,(x,m) in enumerate(zip(centers,manual),1):
        y=top_edge(im,x,zero,limit,c%2==1)
        yc=calibrated(im,x,zero,limit,c%2==1)
        results.append(dict(panel=name,column=c,x=x,top=y,visual=m,calibrated=(zero-yc)*150/(zero-limit),quorum=(zero-y)*150/(zero-limit)))
# Score only after all image predictions have been made.
tables={i:openpyxl.load_workbook(p,read_only=True,data_only=True) for i,p in sheets.items()}
for r in results:
    vals=list(tables[r['panel'][0]]['Fig'+r['panel']].values)
    j=r['column']-1
    v=[row[j] for row in vals[1:]]
    assert len(v)==3
    r.update(label=vals[0][j],samples=v,author_mean=sum(v)/3)
scores={}
for mode in ['visual','quorum','calibrated']:
    errors=[abs(r[mode]-r['author_mean']) for r in results]
    scores[mode]=dict(mae=sum(errors)/len(errors),within_2pp=sum(e<=2 for e in errors),max_error=max(errors),n=len(errors))
report=dict(run_pkt=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=5))).isoformat(),
 trial='20261221-02',scope='Single-paper verification trial, held-out figure 5B and D, development on figures 4 and 6. Independent author means. Geometry manually specified. No P values inferred. No leaderboard result.',
 baseline='Graph readings by Codex GPT-6 from the same source figures, precise model build unavailable.',
 previous='Seven of ten off-axis pixels. Hollow bars below intensity 190, filled below 235. Bottom-up transition from five pixels above zero. Linear axis 0-150. No trained weights.',
 candidate='Trimmed average of eight off-center samples. Hollow outline centroid and 50% interpolated transition for filled bars plus a 0.75 pixel correction for border. No trained weights.',
 versions=dict(python=sys.version,Pillow=PIL.__version__,openpyxl=openpyxl.__version__),
 sha256={p.name:sha(p) for p in [Path(__file__),*images.values(),*sheets.values()]},
 geometry=panels,scores=scores,observations=results)
(root/'20261221-02-h2-chart-audit.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(scores)
for k in panels:
    print(k,[(r['label'],round(r['author_mean'],2),round(r['calibrated'],2)) for r in results if r['panel']==k])
