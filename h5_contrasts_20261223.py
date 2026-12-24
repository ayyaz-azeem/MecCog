"""Extract labeled omnibus and E3 vs E4 tests from Nyberg legends. No training or inference of missing P values."""
import sys,hashlib,json,datetime,re
from pathlib import Path
p=Path(__file__).parent
src=p/'h1v5-PMC12357307.txt'
text=src.read_text(encoding='utf8')
# Manual transcription of the omnibus tests and explicitly labeled E3/E4 post hoc tests
# Figure 4K Tukey test has no named pair in the caption. Do not infer the pair from context.
omni={1:dict(C=.572,D=.862,E=.836,F=.289,H=.98,I=.044,J=.115,K=.823),
      2:dict(C=.235,G=.582,H=.219),
      3:dict(D=.065,F=.503,E=.472,G=.289),
      4:dict(B=.288,C=.356,D=.952,E=.351,G=.025,H=.0003,J=.0033,K=.014,N=.206,O=.09),
      6:dict(B=.163,C=.0136,G=.226,H=.510,I=.207,J=.0005,K=.551,L=.334,M=.272)}
pair={'1I':.039,'4G':.0495,'4H':.0195,'4J':.0059,'6J':.0006}
gold={str(f)+k:{'omnibus':v,'pair':pair.get(str(f)+k)} for f,labels in omni.items() for k,v in labels.items()}
vs=r'(?:Apo)?E([34])\s+versus\s+(?:Apo)?E([34])'
# Derive panel boundaries without using test labels.
obs=[]
for f in omni:
    caption=text.split('Figure '+str(f)+' ',1)[1].split('\n',1)[0]
    tag=None
    for m in re.finditer(r'\bp = (0\.\d+)',caption):
        context=caption[:m.start()]
        parts=list(re.finditer(r'(?:^|[.]\s*)([A-O])(?:[-–][A-O])?[.,]\s+|\(([A-O])\)',context))
        if not parts:continue
        tag=next(x for x in parts[-1].groups() if x)
        prev=context.rsplit('p = ',1)[-1]
        scope=re.split(r'[,;]|\.\s',prev)[-1].strip()
        obs.append(dict(panel=str(f)+tag,test=scope,p=float(m[1]),window=context[-60:]))
pred={}
for alg in ['first_value','window','scoped']:
    result={}
    for row in obs:
        vals=result.setdefault(row['panel'],dict(omnibus=None,pair=None))
        if vals['omnibus'] is None and (alg!='scoped' or re.search(r'ANOVA|Kruskal.Wallis',row['test'])):vals['omnibus']=row['p']
        if alg=='first_value':
            if vals['pair'] is None:vals['pair']=row['p']
        elif alg=='window':
            if re.search(r'\bE3 versus E4\b',row['window']):vals['pair']=row['p']
        else:
            m=re.search(vs+r':?\s*$',row['test'])
            if m and m[1]!=m[2]:vals['pair']=row['p']
    pred[alg]=result
def score(d):
    tp=sum(k in d and d[k]['pair']==g for k,g in pair.items())
    called=sum(v['pair']!=None for v in d.values())
    return dict(omnibus_exact=sum(d.get(k,{}).get('omnibus')==v['omnibus'] for k,v in gold.items()),total=len(gold),
        pair_exact=tp,pair_reported=called,pair_reference=len(pair),false_attributions=called-tp,unmatched=len(pair)-tp,
        precision=tp/called if called else 0,recall=tp/len(pair),both_fields_exact=sum(d.get(k)==v for k,v in gold.items()))
scores={k:score(d) for k,d in pred.items()}
print(scores)
print([(k,pred['scoped'].get(k),v) for k,v in gold.items() if v!=pred['scoped'].get(k)])
report=dict(trial='20261223-03',time_pkt=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=5))).isoformat(),
 version=dict(python=sys.version,method='Panel and contrast parser v1, no trained weights'),
 source='https://pmc-oa-opendata.s3.amazonaws.com/PMC12357307.1/PMC12357307.1.txt',
 scope='Single study, retrospective. Human-readable manual labels from the same captions by Codex GPT-6, precise build unavailable. No independent validation. Figures 1-4,6 are three-group analyses. 5 has within-group and other tests. Figure 4K is not explicitly paired in the caption.',
 baseline='First P per panel and exact forward E3 versus E4 in 60 preceding characters. Stronger baseline is the window check.',
 candidate='Link P to preceding panel label, restrict to nearest comma/semicolon/sentence or previous P, type ANOVA and Kruskal-Wallis as omnibus and allow either order of E3 or E4 with optional Apo prefix and explicit versus. No recovery of implied pairwise labels.',
 inputs={x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in (src,Path(__file__))},scores=scores,raw=obs,reference=gold,predictions=pred)
(p/'20261223-03-h5-contrasts-audit.json').write_text(json.dumps(report,indent=2),encoding='utf8')
