"""Detect comparison brackets without label coordinates. Score group pairs only, never P values."""
from pathlib import Path
import ast,sys,datetime,hashlib,json,itertools
from PIL import Image
import PIL
base=Path(__file__).parent
old=base/'algo14_h5_bracket_tracing_20261224_122810.py'
old_result=base/'20261222-01-h5-bracket-audit.json'
src=json.loads(old_result.read_text(encoding='utf8'))
# Earlier audits record the original filename. Always verify the source bytes.
key = old.name if old.name in src['sha256'] else 'h5_brackets_20261222.py'
assert hashlib.sha256(old.read_bytes()).hexdigest() == src['sha256'][key]
tree=ast.parse(old.read_text(encoding='utf8'))
reader=next(k for k in tree.body if isinstance(k,ast.FunctionDef) and k.name=='read')
env={'itertools':itertools}
exec(compile(ast.Module(body=[reader],type_ignores=[]),str(old),'exec'),env)
# Each manually selected plotting area omits title, legend and baseline. Brackets may sit above axes.
areas={'3G':(215,933),'7M':(156,811),'5A':(300,486),'5B':(916,1139),'5C':(258,483),
       '5D':(597,772),'5E':(860,1113),'5F':(1216,1391),'S6H':(98,516),'S6I':(100,515),
       'S8F':(153,561),'S5E':(85,624),'S5F':(90,633),'P3B':(122,363),'P3C':(122,363),'P3D':(125,361),'P5D':(239,669)}
panels={k:v for k,v in src['panels'].items() if k in areas}
panels.update({
'S6H':('h1pr21-s6-16.png',[138,207,276,346],[(310,109,'ns p=0.94'),(242,144,'ns p=0.72'),(168,178,'**p=0.005')]),
'S6I':('h1pr21-s6-16.png',[535,628,721],[(628,135,'ns p=0.905'),(676,175,'ns p=0.20')]),
'S8F':('h1pr21-s8-20.png',[164,307],[(235,257,'ns p=0.797')]),
'S5E':('h1prasad23-S5EF.png',[122,242,363],[(192,114,'ns p=0.628'),(310,169,'****p=0.0005')]),
'S5F':('h1prasad23-S5EF.png',[637,697,758,819,880,940],[(667,141,'****'),(787,139,'NS'),(910,141,'****')]),
'P3B':('h1pr21-3b-05.png',[118,200],[(157,138,'**')]),
'P3C':('h1pr21-3b-05.png',[385,468],[(422,135,'***')]),
'P3D':('h1pr21-3b-05.png',[648,730],[(688,136,'NS')]),
'P5D':('h1pr21-5d-07.png',[184,336],[(269,254,'**')])})
# A second GPT-6 review independently transcribed the first five panels below before execution.
gold={'S6H':['14','13','12'],'S6I':['13','23'],'S8F':['12'],'3G':['26','15','24','13','12','23','34'],'7M':['14','34','24','13','23'],
     'S5E':['12','23'],'S5F':['12','34','56'],'P3B':['12'],'P3C':['12'],'P3D':['12'],'P5D':['12']}
for r in src['observations']:
    if r['panel'].startswith('5'):gold.setdefault(r['panel'],[]).append(r['manual'])
def pair_scan(im,cols,top,bottom):
    gap=min(b-a for a,b in zip(cols,cols[1:]))
    low=round(cols[0]-.4*gap)
    high=round(cols[-1]+.4*gap)
    # Extract all candidate line segments. Require plateaus wider than neighboring stems.
    segments={}
    for y in range(top,bottom):
        left=None
        for x in range(low,high+2):
            if x<=high and im.getpixel((x,y))<=182:
                if left is None:left=x
                continue
            if left is None:continue
            right=x-1
            if right-left>=.58*gap:
                i,j=[min(range(len(cols)),key=lambda k:abs(cols[k]-a)) for a in (left,right)]
                if i<j and max(abs(cols[i]-left),abs(cols[j]-right))<=.31*gap:
                    segments.setdefault(str(i+1)+str(j+1),[]).append((y,left,right))
            left=None
    found=[]
    for pair,lines in segments.items():
        groups=[]
        for line in lines:
            if not groups or line[0]>groups[-1][-1][0]+1:groups.append([])
            groups[-1].append(line)
        for group in groups:
            if len(group)>max(3,.16*gap):continue
            y,a,b=max(group,key=lambda t:t[2]-t[1])
            # At each end require short perpendicular strokes, allowing conventional capped lines.
            radius=max(2,round(.055*gap))
            def support(edge):
                return max(sum(im.getpixel((u,t))<=182 for t in range(group[0][0]-radius,group[-1][0]+radius+1) if t<group[0][0] or t>group[-1][0]) for u in range(edge-radius,edge+radius+1))
            if min(support(a),support(b))<max(1,round(.018*gap)):continue
            found.append((pair,y,a,b))
    return sorted(found,key=lambda r:(r[1],r[2]))
obs={}
for k,(img,cols,anchors) in panels.items():
    im=Image.open(base/img).convert('L')
    assert len(anchors)==len(gold[k])
    picked=pair_scan(im,cols,*areas[k])
    obs[k]={'reference':gold[k],'anchored':[env['read'](im,cols,x,y)[1] for x,y,s in anchors],
        'auto':[r[0] for r in picked],'geometry':picked}
def metric(m,keys):
    ref=pred=correct=exact=0
    for k in keys:
        expected=obs[k]['reference'][:]
        est=[v for v in obs[k][m] if v]
        ref+=len(expected)
        pred+=len(est)
        exact+=sorted(est)==sorted(expected)
        for pair in est:
            if pair in expected:
                expected.remove(pair)
                correct+=1
    return dict(reference=ref,detected=pred,correct=correct,missed=ref-correct,extra=pred-correct,
        exact_panels=exact,panels=len(keys),precision=correct/pred if pred else 0,recall=correct/ref)
groups=dict(all=list(obs),separate_reader=['S6H','S6I','S8F','3G','7M'],new_prasad=[k for k in obs if k.startswith(('S','P'))],
            repeated=[k for k in obs if not k.startswith(('S','P'))])
scores={s:{m:metric(m,keys) for m in ('anchored','auto')} for s,keys in groups.items()}
result=dict(trial='20261223-04',time_pkt=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=5))).isoformat(),
    version=dict(python=sys.version,pillow=PIL.__version__,method='Panel scan v1, no trained weights'),
    baseline='December 22 bracket v1 with one manual anchor per label, unchanged.',
    candidate='No symbol positions. Manual group centers and vertical plot limits. Gray <=182, span >=0.58 minimum spacing g, each end within 0.31g, merge adjacent lines and reject thick fills over max(3,0.16g). Require perpendicular ink within max(2,0.055g) of each end, at least max(1,round(0.018g)) pixels.',
    limitations='Unordered pair multiset per panel. No OCR or check of P-value text or label association. Retrospective panels seen in development. Separate GPT-6 agent labels for 18 brackets, same model family, build unavailable. No external blinded evaluation. Group centers and vertical limits provided manually. Fixed an initial S6I label-coordinate transcription error before scoring the baseline. Originally used y=326/366 instead of 135/175, missing two labels.',
    sources=['10.1073/pnas.1801612115','10.64898/2026.05.12.724612','10.1016/j.stem.2026.08.001'],
    sha256={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [Path(__file__),old,old_result,*sorted({base/v[0] for v in panels.values()})]},
    areas=areas,panels=panels,observations=obs,groups=groups,scores=scores)
(base/'20261223-04-h1-brackets-audit.json').write_text(json.dumps(result,indent=2),encoding='utf8')
print(scores)
for k,r in obs.items():
    if any(sorted(r[a])!=sorted(r['reference']) for a in ('anchored','auto')):print(k,r)
