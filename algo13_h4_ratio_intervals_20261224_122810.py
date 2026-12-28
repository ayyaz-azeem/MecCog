"""Match reported fold changes to their numerator and denominator under rounding uncertainty."""
from pathlib import Path
import datetime,sys,csv,json,hashlib
from fractions import Fraction as Fr
p=Path(__file__).parent
src=p/'wheeler23-ec50.csv'
rows=list(csv.DictReader(src.open()))
assert len(rows)==9
def interval(v):
    delta=Fr(1,2*10**len(v.split('.')[1]))
    return Fr(v)-delta,Fr(v)+delta
def possible(a,b,r):
    al,ah=interval(a)
    bl,bh=interval(b)
    rl,rh=interval(r)
    return max(al/bh,rl)<=min(ah/bl,rh)
def infer(a,b,r):
    labels=['7.4/6.0','6.0/7.4']
    choices=[l for (x,y),l in zip([(a,b),(b,a)],labels) if possible(x,y,r)]
    dist=[abs(Fr(x)/Fr(y)-Fr(r)) for x,y in [(a,b),(b,a)]]
    return {'nearest':labels[dist.index(min(dist))],'interval':choices[0] if len(choices)==1 else 'unresolved'}
obs=[]
for row in rows:
 for name in ['pbs','bicarb']:
    a,b,r=row[name+'74'],row[name+'6'],row['fold'+name.capitalize() if name!='pbs' else 'foldPBS']
    for kind,ratio,reference in [('printed',r,'7.4/6.0'),('corrupted',format(float(r)*1.2,'.2f'),'unresolved'),('reciprocal',format(float(Fr(b)/Fr(a)),'.2f'),'6.0/7.4')]:
        obs.append(dict(kind=kind,isoform=row['isoform'],receptor=row['receptor'],buffer=name,neutral=a,acid=b,ratio=ratio,
               reference=reference,header='6.0/7.4',**infer(a,b,ratio)))
scores={}
for kind in ['printed','corrupted','reciprocal']:
 group=[r for r in obs if r['kind']==kind]
 scores[kind]={m:sum(r[m]==r['reference'] for r in group) for m in ['header','nearest','interval']}
 scores[kind]['total']=len(group)
print(scores)
out=dict(trial='20261223-02',time_pkt=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=5))).isoformat(),
 python=sys.version,model='Exact rational interval compatibility v1, no weights',
 source='https://www.bioatla.com/wp-content/uploads/2023/02/AAIC-ApoE-Poster-Final-070821.pdf Table 1 receptor rows only. EC50 in micrograms/mL. Transcribed from printed values.',
 baseline='Choose the direction minimizing absolute discrepancy using displayed means. Also show literal column headers.',
 candidate='Assume rounding to nearest displayed digit for numerator, denominator and fold. Compare both possible ratio intervals with the printed fold interval. Report only a unique compatible orientation.',
 scope='Retrospective. Table caption used as reference, not an independent external test. Synthetic reciprocal of displayed mean ratio and 20 percent upward errors checked separately. These synthetic tests establish consistency checks only. No inference about significance or receptor recycling.',
 hashes={f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in [src,Path(__file__)]},scores=scores,observations=obs)
(p/'20261223-02-h4-ratio-audit.json').write_text(json.dumps(out,indent=2),encoding='utf8')
