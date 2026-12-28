"""Read Xian Figure 6 and compare with the author spreadsheets. No data fitting."""
import json,ast,datetime,hashlib,sys,statistics 
from pathlib import Path
import PIL,openpyxl
from PIL import Image
p=Path(__file__).parent
def reuse(file,fn):
    # Run only the named pure function of each archived version.
    tree=ast.parse((p/file).read_text(encoding='utf8'))
    node=next(k for k in tree.body if isinstance(k,ast.FunctionDef) and k.name==fn)
    env={'statistics':statistics}
    exec(compile(ast.Module(body=[node],type_ignores=[]),file,'exec'),env)
    return env[fn]

prior=p/'algo15_h5_adaptive_bar_contrast_20261224_122810.py'
old=reuse(prior.name,'infer')
f=p/'Xian21-fig6.jpg'
book=p/'Xian21-fig6-data1.xlsx'
im=Image.open(f).convert('L')
xs=[486,516,545,575,605,634,663,693]
panels={'6C':(146,18,xs),'6D':(297,169,xs),'6E':(456,328,[x+1 for x in xs]),'6F':(607,479,xs)}
def shade(x,y):return max(0,(246-im.getpixel((x,y)))/240)
def scale(b,t):
    ticks=[]
    for label in (0,50,100,150):
        center=round(b-(b-t)*label/150)
        d=[(y,statistics.mean(shade(x,y) for x in range(467,470))) for y in range(center-3,center+4)]
        mass=sum(a for y,a in d)
        ticks.append((label,sum(y*a for y,a in d)/mass,mass))
    avg=statistics.mean(r[1] for r in ticks)
    slope=sum((label-75)*(y-avg) for label,y,_ in ticks)/12500
    return lambda y:75+(y-avg)/slope,statistics.median(z[2] for z in ticks),ticks
def area(x,b,t,outline,hollow):
    offset=[-8,-7,-6,-5,5,6,7,8]
    profile={y:statistics.median(shade(x+i,y) for i in offset) for y in range(t-3,b)}
    if hollow:
        edge=next(y for y in range(b-5,t,-1) if profile[y]>.25)
        rows=range(edge-2,edge+2)
        return sum(y*profile[y] for y in rows)/sum(profile[y] for y in rows)
    edge=next(y for y in range(b-5,t,-1) if profile[y]<.5)
    return edge+2.5-sum(profile[y] for y in range(edge-1,edge+3))+outline/2
pred=[]
detected={}
for k,(b,t,xx) in panels.items():
    scale_fn,thickness,ticks=scale(b,t)
    detected[k]=ticks
    for j,x in enumerate(xx):
        y=old(im,x,b,t,20,1.5,j==0)
        pred.append(dict(panel=k,column=j+1,prior=150*(b-y)/(b-t),new=scale_fn(area(x,b,t,thickness,j==0))))
wb=openpyxl.load_workbook(book,read_only=True,data_only=True)
for k in panels:
    rows=list(wb['Fig'+k].values)
    assert len(rows)==4 and len(rows[0])==8
    for r in [r for r in pred if r['panel']==k]:
        j=r['column']-1
        r.update(condition=rows[0][j],reported=[line[j] for line in rows[1:]])
        r['mean']=statistics.mean(r['reported'])
scores={}
for k in ['all',*panels]:
    scores[k]={}
    for tag in ['prior','new']:
        errors=[abs(r[tag]-r['mean']) for r in pred if k=='all' or r['panel']==k]
        scores[k][tag]=dict(n=len(errors),mae=statistics.mean(errors),largest=max(errors),within_one_pp=sum(e<=1 for e in errors))
obj=dict(trial='20261223-05',time_pkt=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=5))).isoformat(),
 versions={'python':sys.version,'Pillow':PIL.__version__,'openpyxl':openpyxl.__version__,'model':'Tick-fit area reader v1. Deterministic, no weights.'},
 inputs={q.name:hashlib.sha256(q.read_bytes()).hexdigest() for q in (prior,Path(__file__),f,book)},
 doi='10.7554/eLife.40048.015',panels=panels,ticks=detected,
 prior='Dec 22 width-scaled median, 20 pixel bar width, 1.5 pixel stroke, manually identified 0 and 150 ticks.',
 new='Four tick centers estimated from horizontal ink mass x=467..469 in seven rows per tick, linear least squares, median tick mass for stroke. Median ink at 5-8 pixels either side of the bar center. Four-row transition area for solid bars with half-stroke adjustment and center of mass for hollow bars.',
 scope='Retrospective on Figure 6C-F from one study. Published source values independent of digitization, already seen. Group positions and endpoint tick locations manually specified. No inferring P values.',
 scores=scores,observations=pred)
(p/'20261223-05-h2-ticks-audit.json').write_text(json.dumps(obj,indent=2),encoding='utf8')
print(scores)
for r in pred:
    if abs(r['new']-r['mean'])>1.5:print(r)
