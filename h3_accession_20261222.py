"""Cross-check Krogsaeter et al. S1A and S1D against the two E4/E3 columns of S1E."""
from pathlib import Path
from collections import defaultdict
from datetime import datetime,timezone,timedelta
from math import log2
import sys,json,hashlib,openpyxl
root=Path(__file__).parent
src=root/'krogsaeter-KAUP_A_2576613_SM9712.xlsx'
b=openpyxl.load_workbook(src,read_only=True,data_only=True)
a,d,e=[list(b[s].values) for s in 'ADE']
def num(x):return isinstance(x,(float,int))
def columns(sheet,genotype,fraction):
    idx=[j for j in range(3,len(sheet[1])) if tuple(r[j] for r in sheet[1:5])==(genotype,'Tagged','Untreated',fraction)]
    assert len(idx)==3
    return idx
conditions={s:[columns(sheet,'HsAPOE'+g,frac) for g in '34'] for s,sheet,frac in [('A',a,'Whole-cell'),('D',d,'LysoIP')]}
def contrast(r,table):
    if not r:return None
    v=[[r[j] for j in idx] for idx in conditions[table]]
    if any(not num(x) for g in v for x in g):return None
    v=[sum(2**x if table=='A' else x for x in g)/3 for g in v]
    return log2(v[1]/v[0]) if min(v)>0 else None
assert all(e[3][j]=='Log2(HsAPOE4:HsAPOE3)' for j in (1,5))
arows={r[0]:(i,r) for i,r in enumerate(a[6:],7)}
assert len(a)==len(arows)+6
assert len(d)-6==len(e)-4
def key(s):return str(s).upper()
records=[]
for i,r in enumerate(d[6:],7):
    j,arow=arows.get(r[0],(None,None))
    records.append(dict(D=i,A=j,accession=r[0],symbol=key(r[1]),whole=contrast(arow,'A'),lyso=contrast(r,'D')))
# Reference only for scored rows, never used for numerical matching.
rows=list(enumerate(e[4:],5))
labels=defaultdict(list)
for n,r in rows:labels[key(r[0])].append((n,r))
def find(rec,group):
    fit=[]
    for j,r in group:
        pairs=[(rec[k],r[col]) for k,col in [('whole',1),('lyso',5)] if num(rec[k]) and num(r[col])]
        if pairs and all(abs(x-y)<=1e-6 for x,y in pairs):fit.append(j)
    return fit[0] if len(fit)==1 else None
def evaluate(view):
    bysym=defaultdict(list)
    for j,r in view:bysym[key(r[0])].append((j,r))
    out=[]
    for idx,rec in enumerate(records):
        s=rec['symbol']
        if s in ('NA','NONE',''):continue
        ref=rows[idx][0]
        if key(rows[idx][1][0])!=s:continue
        nth,r=view[idx]
        exact=nth if s==key(r[0]) else None
        pool=bysym[s]
        single=pool[0][0] if len(pool)==1 else None
        match=find(rec,pool)
        out.append(dict(**rec,ref=ref,positional=exact,unique_gene=single,numeric=match,combined=single if single else match))
    return out
def metrics(obs):
    return {k:dict(correct=sum(r[k]==r['ref'] for r in obs),wrong=sum(r[k] is not None and r[k]!=r['ref'] for r in obs),abstain=sum(r[k] is None for r in obs)) for k in ['positional','unique_gene','numeric','combined']}
orig=evaluate(rows)
reordered=evaluate(sorted(rows,key=lambda row:(key(row[1][0]),-row[0])))
focus=[dict(**r,printed_E=rows[r['ref']-5][1],A_samples=[[arows[r['accession']][1][j] for j in idx] for idx in conditions['A']],D_samples=[[d[r['D']-1][j] for j in idx] for idx in conditions['D']]) for r in orig if r['symbol'] in ('APOE','TMEM192')]
report=dict(trial="20261222-03",time_pkt=datetime.now(timezone(timedelta(hours=5))).isoformat(),source="Krogsaeter et al. DOI 10.1080/15548627.2025.2576613, Supplementary Tables S1A,D,E",
versions=dict(python=sys.version,openpyxl=openpyxl.__version__,model="Deterministic accession and fold-change reconciliation v1, no trained weights."),
baseline="Existing S1D to S1E row offset of two with uppercase symbol check. Secondary baseline uses only a unique gene symbol.",
candidate="Use unique gene symbol if unambiguous. Resolve repeated symbols by unique agreement at 1e-6 log2 units across all available complete triplicates with at least one comparable contrast. Convert A from log2 to linear first. D normalized intensities are linear. Take log2 of E4/E3 ratio of arithmetic means in each fraction.",
conditions_zero_based=conditions,scope="Same-study internal test. Reference alignment assumes published order after headers and excludes missing symbols. No independent full accession annotations on S1E. Sorting by symbol and descending source row within ties is synthetic. No significance recomputation, no competition score.",
hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [Path(__file__),src]},total=len(records),scored=len(orig),excluded=len(records)-len(orig),original=metrics(orig),sorted=metrics(reordered),focus=focus)
print({k:report[k] for k in ('total','scored','excluded','original','sorted')})
print([(r['accession'],r['A'],r['D'],r['ref'],r['numeric'],r['whole'],r['lyso']) for r in focus])
(root/'20261222-03-h3-accession-audit.json').write_text(json.dumps(report,indent=2),encoding='utf8')
