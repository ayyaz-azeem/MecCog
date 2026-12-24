"""Trace pairwise significance brackets. Never infer a P value or replace the printed legend."""
from pathlib import Path
import sys,datetime,hashlib,json,itertools
from PIL import Image
import PIL
base=Path(__file__).parent
# Panel crops, group x coordinates, approximate x,y of printed labels and text as transcribed.
panels={
 "3E":("h5rev21-3e.png",[361,538],[(450,252,"*")]),
 "3G":("h1micro21-3g.png",[305,410,515,620,725,829],[(620,245,"****"),(515,315,"****"),(510,404,"ns"),(409,477,"***"),(345,561,"ns"),(462,565,"**"),(575,564,"*")]),
 "3H":("h5rev21-3h.png",[541,719,898,1076],[(810,295,"****"),(720,428,"****"),(629,561,"****")]),
 "7K":("h5rev21-7k.png",[290,462],[(376,124,"***")]),
 "7M":("h1micro21-7m.png",[292,379,466,552],[(422,182,"***"),(510,237,"****"),(466,313,"***"),(379,429,"*"),(421,488,"*")]),
 "5A":("h5seek22-f5.png",[556,584,629,656],[(570,318,"***"),(643,318,"**")]),
 "5B":("h5seek22-f5.png",[354,402,430,458,486,515,543,572],[(409,930,"****"),(392,957,"**"),(376,983,"****"),(432,983,"*"),(416,1011,"***")]),
 "5C":("h5seek22-f5.png",[1202,1249,1277,1305],[(1277,272,"**"),(1223,306,"*"),(1266,306,"**")]),
 "5D":("h5seek22-f5.png",[1186,1233,1261,1289],[(1206,610,"*"),(1264,610,"*")]),
 "5E":("h5seek22-f5.png",[1191,1237,1266,1294],[(1240,873,"*"),(1264,906,"***"),(1251,954,"**")]),
 "5F":("h5seek22-f5.png",[1056,1109,1141],[(1078,1229,"***"),(1125,1229,"*")])
}
# Same-panel visual references. 1-based indices from left. No training.
visual={"3E":["12"],"3G":["26","15","24","13","12","23","34"],"3H":["14","13","12"],"7K":["12"],"7M":["14","34","24","13","23"],"5A":["12","34"],"5B":["14","13","12","24","23"],"5C":["24","12","23"],"5D":["12","24"],"5E":["14","24","23"],"5F":["12","23"]}
def read(im,cols,x,y):
    gap=min(b-a for a,b in zip(cols,cols[1:]))
    pairs=list(itertools.combinations(range(len(cols)),2))
    center=min(pairs,key=lambda t:(abs((cols[t[0]]+cols[t[1]])/2-x),t[1]-t[0]))
    def label(pair):return ''.join(str(i+1) for i in pair) if pair else ''
    candidates=[]
    for yy in range(y+max(3,int(.12*gap)),y+int(.49*gap)+1):
        if im.getpixel((x,yy))>182: continue
        lo=hi=x
        while lo>0 and im.getpixel((lo-1,yy))<=182: lo-=1
        while hi+1<im.width and im.getpixel((hi+1,yy))<=182: hi+=1
        if hi-lo<.58*gap: continue
        i,j=min(pairs,key=lambda t:abs(cols[t[0]]-lo)+abs(cols[t[1]]-hi))
        error=abs(cols[i]-lo)+abs(cols[j]-hi)+abs((lo+hi)/2-x)
        if error<=.75*gap:candidates.append((error,yy,lo,hi,(i,j)))
    z=min(candidates) if candidates else None
    return label(center),label(z[-1]) if z else "",z
rows=[]
for k,(img,cols,anchors) in panels.items():
    im=Image.open(base/img).convert("L")
    for j,(x,y,symbol) in enumerate(anchors):
        baseline,candidate,trace=read(im,cols,x,y)
        rows.append(dict(panel=k,anchor=[x,y],symbol=symbol,manual=visual[k][j],center=baseline,endpoints=candidate,trace=trace))
scores={}
for name,subset in [('Revanna',[r for r in rows if r['panel'][0]!='5']),('Mesentier-Louro',[r for r in rows if r['panel'][0]=='5']),('combined',rows)]:
    scores[name]=dict(n=len(subset),correct={key:sum(r[key]==r['manual'] for r in subset) for key in ('center','endpoints')},abstained=sum(not r['endpoints'] for r in subset))
details=dict(trial="20261222-01",time_pkt=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=5))).isoformat(),
vers=dict(python=sys.version,Pillow=PIL.__version__,model="Deterministic bracket reader v1. No fitted weights. Codex GPT-6 visual annotations, precise build unavailable."),
baseline="Nearest pair midpoint to label, short-span tie break. Visual readings remain the reference.",
candidate="Trace continuous horizontal ink <=182 below label at y + max(3,0.12g) .. y + 0.49g for minimum gap g. Require span >=0.58g and combined endpoint and midpoint mismatch <=0.75g. Lowest mismatch wins.",
limitations="Retrospective manual labels from two papers, group and label coordinates provided. No OCR. No independent test split. Pair assignments only, abstentions count as misses. No significance inferred.",
doi=["10.64898/2026.05.12.724612","10.1016/j.stem.2026.08.001"],
sha256={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [Path(__file__),*sorted({base/v[0] for v in panels.values()})]},
panels=panels,scores=scores,observations=rows)
(base/"20261222-01-h5-bracket-audit.json").write_text(json.dumps(details,indent=2),encoding="utf-8")
print(scores)
for row in rows:
    if row['endpoints']!=row['manual']:print(row)
