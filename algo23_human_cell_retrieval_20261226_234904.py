"""Find human brain-cell experiments. Run python algo23_human_cell_retrieval_20261226_234904.py fetch then rank.
Uses algo17_europe_pmc_reranking_20261224_132932.py, algo01_medcpt_reranking_20261216_134557.py and their local MedCPT snapshot.
Documents come from Europe PMC. The optional local reference JSON has the same
worksheet row layout as active24.json in algo17_europe_pmc_reranking_20261224_132932.py. No labels go online.
"""
import re, sys
from algo17_europe_pmc_reranking_20261224_132932 import ROOT, ASK, read, save, search, trim, features
BASE = ROOT / 'human24'
BASE.mkdir(exist_ok=True)
COMMON = ('(APOE4 OR "apolipoprotein E4" OR "APOE genotype") AND '
          '(iPSC* OR hiPSC* OR isogenic OR "human induced pluripotent" OR "human astrocytes" OR '
          '"human neurons" OR "human microglia" OR "cerebral organoids") AND '
          '(astrocyt* OR microgli* OR neuron* OR brain OR glia* OR organoid*)')
QUERIES = [
    '(lysosom* OR endolysosom* OR endosom* OR acidification OR cathepsin*)',
    '(recycl* OR ARF6 OR endocyto* OR "receptor trafficking" OR "receptor binding" OR LRP1 OR ApoER2)',
    '(aggregat* OR oligomer* OR insoluble OR autophag* OR proteolys*)',
    '(cholesterol OR lipid*) AND (transport OR degrad* OR clearance OR storage OR efflux)',
    '(Rab11 OR "early endosomes" OR "late endosomes" OR LysoTracker OR LAMP1 OR endosomal OR "DQ-BSA")',
]
def fetch():
    for i,expr in enumerate(QUERIES):
        f=BASE/f'pool-{i}.json'
        if f.exists():continue
        q=COMMON+' AND '+expr+' AND (SRC:MED OR SRC:PPR) AND FIRST_PDATE:[1900-01-01 TO 2026-12-26] NOT PUB_TYPE:review'
        try:
            items=[trim(x) for x in search(q,100)]
            save(f,dict(query=q,items=items))
            print(i,len(items),flush=True)
        except Exception as e: print(i, str(e),flush=True)

def signal(d):
    t=d['title']+' '+d['snippet']
    patterns = [r'\bh?ipsc|induced pluripotent|isogenic|human (astrocyt|microgl|neuron|brain)',r'APOE[ -]?3|ε3|E3/E3|3/3',
                r'astrocyt|microgli|neuron|glia|organoid',r'isogenic',r'APOE[ -]?4|ε4|E4/E4|4/4']
    return sum(bool(re.search(x,t,re.I)) for x in patterns)

def rank():
    import torch
    from transformers import AutoModelForSequenceClassification, AutoTokenizer
    from algo01_medcpt_reranking_20261216_134557 import MODEL, score_pairs
    torch.set_num_threads(4)
    data={}
    for f in sorted(BASE.glob('pool-*.json')):
        for i,x in enumerate(read(f)['items'],1):
            d=data.setdefault(x['doi'] or x['id'],dict(**x,rrf=0))
            d['rrf']+=1/(60+i)
    print('Unique',len(data),flush=True)
    tok=AutoTokenizer.from_pretrained(MODEL,local_files_only=True)
    model=AutoModelForSequenceClassification.from_pretrained(MODEL,local_files_only=True).eval()
    known=read(BASE/'entries.json') if (BASE/'entries.json').exists() else {}
    for h in '51234':
        docs=[dict(**d,biological=features(h,d)+signal(d)) for d in data.values()]
        docs.sort(key=lambda d:(-d['biological'],-d['rrf']))
        rows=docs[:48]
        queries=[ASK[h][0], 'Isogenic human iPSC brain cells paired APOE4 and APOE3 measurements of '+re.split(r'APOE3',ASK[h][0],flags=re.I)[-1].strip()]
        for key,q in zip(('med','cell'),queries):
            for d,v in zip(rows,score_pairs(q,rows,torch,tok,model)):d[key]=v
        for key in ('med','cell','biological','rrf'):
            for rankno,d in enumerate(sorted(rows,key=lambda z:-z[key]),1):d[key+'_rank']=rankno
        for d in rows:
            d['hybrid']=sum(w/(20+d[k+'_rank']) for k,w in [('med',2),('cell',2),('biological',1),('rrf',1)])
        prior={r[1].lower() for r in known.get(h,[])[2:] if r[1]}
        metrics={k:sum(d['doi'] in prior for d in sorted(rows,key=lambda z:-z[k])[:10]) for k in ('med','cell','biological','hybrid')}
        print(h,len(rows),metrics,flush=True)
        save(BASE/f'genes-{h}.json',dict(queries=queries,overlap=metrics,items=sorted(rows,key=lambda z:-z['hybrid'])))
if __name__=='__main__':
    {'rank':rank,'fetch':fetch}[sys.argv[1]]()
