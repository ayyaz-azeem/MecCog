"""Search Europe PMC and rerank evidence for the five APOE hypotheses.

Run python algo17_europe_pmc_reranking_20261224_132932.py fetch then python algo17_europe_pmc_reranking_20261224_132932.py rank.
Use Python 3.14, torch 2.9 and transformers 4.57.1. Put ncbi/MedCPT-Cross-Encoder
(revision 71caf65d4927987813984f54c284405a13fcca49) in .mec-work/medcpt-71caf65.
The published algo01_medcpt_reranking_20261216_134557.py supplies the cross-encoder scoring function.
Optional .mec-work/active24.json contains prior worksheet rows by hypothesis,
for post-ranking overlap checks only. No workbook information goes to the API.
For full text use python algo18_pmc_full_text_fetch_20261224_132932.py PMID ... with public PMIDs. An optional
Europe PMC XML route is python algo17_europe_pmc_reranking_20261224_132932.py texts PMID ...
Public search results change over time. Cached searches preserve result order.
"""
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import urlencode
from xml.etree import ElementTree as ET
from collections import Counter
import re, json, sys, time, math, html

ROOT = Path('.mec-work')
OUT = ROOT/'screen24'
OUT.mkdir(parents=True,exist_ok=True)
API='https://www.ebi.ac.uk/europepmc/webservices/rest/'
AP='(APOE4 OR "ApoE-4" OR "ApoE isoforms" OR "apolipoprotein E4" OR "APOE genotype")'
ASK={
'1':('APOE4 versus APOE3 endosomal pH or acidification in astrocytes microglia neurons',
 ('("endosomal pH" OR "endosome acidification" OR "endosomal acidification" OR NHE6 OR "lysosomal pH")',
 '(endosom* OR lysosom*) AND (pHrodo OR acidification OR hyperacidification OR alkalinization OR "proton leak")')),
'2':('ApoE4 versus ApoE3 impaired receptor recycling ARF6 Rab11 surface trafficking in brain cells',
 ('(ARF6 OR "recycling endosomes" OR "receptor recycling" OR RAB11 OR "surface expression")',
 '(ApoER2 OR LRP1 OR LDLR OR sortilin OR "insulin receptor" OR ABCA1) AND (sequest* OR recycl* OR intracellular trafficking)')),
'3':('ApoE4 compared with ApoE3 aggregation oligomerization insoluble apolipoprotein in endosomes and lysosomes',
 ('(lysosom* OR endosom*) AND ("ApoE aggregation" OR "APOE4 aggregation" OR "ApoE aggregates" OR "aggregated apoE" OR "insoluble ApoE" OR "self-aggregation")',
 '("apoE oligomerization" OR "aggregation of ApoE" OR "ApoE4 aggregates" OR "apoE self-association" OR "apoE oligomers" OR "aggregates of ApoE")')),
'4':('ApoE4 compared to ApoE3 binding affinity dissociation of LDLR LRP1 ApoER2 neuronal receptors and recycling',
 ('(ApoER2 OR LRP1 OR LDLR OR sortilin OR "insulin receptor") AND ("binding affinity" OR "dissociation" OR "surface plasmon resonance" OR "receptor binding")',
 '("ApoE receptors" OR "receptor binding" OR "receptor recycling") AND (affinity OR binding OR dissociation) AND (brain OR neuron* OR astrocyte*)')),
'5':('APOE4 compared to APOE3 lipid cholesterol accumulation disrupts lysosomal degradation autophagy in human microglia neurons astrocytes',
 ('(cholesterol OR lipid*) AND (lysosom* OR endolysosom*) AND (microgli* OR astrocyt* OR neuron*)',
 '(lysosom* OR endolysosom*) AND (autophag* OR cathepsin* OR proteolysis OR "lysosomal degradation" OR "lysosomal function") AND (astrocyt* OR microgli* OR neuron*)'))}
def read(p):
    return json.loads(p.read_text(encoding='utf8'))
def save(p,x):
    p.write_text(json.dumps(x,ensure_ascii=False,indent=1),encoding='utf8')
def get(url):
    time.sleep(.36)
    with urlopen(Request(url,headers={'User-Agent':'MecCog-Literature-Review/1.0'}),timeout=25) as r:
        return r.read()
def search(q,limit):
    params=dict(query=q,format='json',resultType='core',pageSize=limit)
    return json.loads(get(API+'search?'+urlencode(params)))['resultList']['result']
def plain(x):
    return ' '.join(html.unescape(re.sub('<[^>]*>',' ',x or '')).split())
def trim(r):
    return dict(id=r['id'],title=plain(r.get('title')),snippet=plain(r.get('abstractText')),doi=r.get('doi','').lower(),
                author=r.get('authorString','').split(',')[0],year=r.get('pubYear'),pmc=r.get('pmcid'),source=r.get('source'))
def fetch():
    for h,(_,qs) in ASK.items():
        for i,q in enumerate(qs):
            f=OUT/f'search-{h}-{i}.json'
            if f.exists():continue
            fields=('TITLE_ABS:' if i==0 and h in '45' else '')
            query=f'{AP} AND {fields}{q} AND (SRC:MED OR SRC:PPR) AND FIRST_PDATE:[1900-01-01 TO 2026-12-24] NOT PUB_TYPE:review'
            try:
                items=[trim(r) for r in search(query,100)]
                print(h,i,len(items),flush=True)
                if items:save(f,dict(query=query,items=items))
            except Exception as e:print(h,i,str(e),flush=True)
def texts(ids):
    for start in range(0,len(ids),18):
        chunk=ids[start:start+18]
        records=search('SRC:MED AND ('+' OR '.join('EXT_ID:'+k for k in chunk)+')',len(chunk))
        for r in records:
            x=trim(r)
            pid=x['id']
            save(OUT/f'meta-{pid}.json',x)
            pmc=x['pmc']
            f=OUT/f'full-{pid}.xml'
            if not pmc or f.exists():continue
            try:
                data=get(API+pmc+'/fullTextXML')
                if ET.fromstring(data).find('.//body') is not None:f.write_bytes(data)
            except Exception as e:print(pid,str(e),flush=True)
    print('Metadata',len(list(OUT.glob('meta-*'))),'full texts',len(list(OUT.glob('full-*'))))
if __name__=='__main__' and sys.argv[1]=='fetch':fetch()
if __name__=='__main__' and sys.argv[1]=='texts':
    assert all(x.isdigit() for x in sys.argv[2:])
    texts(sys.argv[2:])
FEATURES={
'1':[r'endosom',r'\bpH\b|acidi[ft]|alkalin',r'nhe6|slc9a6|phrodo|transferrin'],
'2':[r'recycl|traffick',r'receptor|apoer2|ldlr|lrp|sortilin|abca1',r'arf6|rab11|rab4|surface'],
'3':[r'lysosom|endosom',r'aggregat|oligomeri|insolub',r'apo[e ]4?[- ]+(?:self|aggreg|oligomer)|(?:aggregat\w*|insoluble) (?:of )?apoe'],
'4':[r'receptor|apoer2|ldlr|lrp|sortilin',r'affinity|dissociat|binding|bound',r'recycl|sequest|retention|surface plasmon'],
'5':[r'lipid|cholesterol|fatty acid',r'lysosom|endosom',r'degrad|autophag|proteoly|acidif|catheps|efflux']}
def features(h,d):
    t=plain(d['title']+' '+d['snippet']).lower()
    common=[r'apoe[- ]?4|apolipoprotein e4',r'apoe[- ]?3|isoform|isogenic',r'neuron|astrocyt|microgli|brain|glia',r'human|ipsc|pluripotent']
    def count(pats,s):return sum(bool(re.search(p,s,re.I)) for p in pats)
    parts=re.split(r'(?<=[.!?])\s+',t)
    co=max(count(FEATURES[h],s) for s in parts)
    return count(common,t)+2*count(FEATURES[h],t)+co
def rank():
    from algo01_medcpt_reranking_20261216_134557 import score_pairs,MODEL
    from transformers import AutoModelForSequenceClassification,AutoTokenizer
    import torch
    torch.set_num_threads(4)
    tok=AutoTokenizer.from_pretrained(MODEL,local_files_only=True)
    model=AutoModelForSequenceClassification.from_pretrained(MODEL,local_files_only=True).eval()
    prior=read(ROOT/'active24.json') if (ROOT/'active24.json').exists() else {}
    for h in '51234':
        docs={}
        for f in sorted(OUT.glob('search-'+h+'-*.json')):
            for i,d in enumerate(read(f)['items'],1):
                k=d['doi'] or d['id']
                doc=docs.setdefault(k,dict(**d,rrf=0))
                doc['rrf']+=1/(60+i)
        pool=list(docs.values())
        for d in pool:d['facets']=features(h,d)
        pool.sort(key=lambda d:(d['facets'],d['rrf']),reverse=True)
        # Bound inference time. Compare rankings only in the identical shortlist.
        cand=pool[:64]
        scores=score_pairs(ASK[h][0],cand,torch,tok,model)
        for d,s in zip(cand,scores):d['med']=s
        for name in ('med','rrf','facets'):
            for i,d in enumerate(sorted(cand,key=lambda d:-d[name]),1):
                d[name+'_rank']=i
        for d in cand:
            d['hybrid']=sum(w/(20+d[k+'_rank']) for k,w in [('med',2),('facets',1),('rrf',1)])
        known={r[1].lower() for r in prior.get(h,[])[2:] if r[1]}
        hit=lambda ds:sum(d['doi'] in known for d in ds)
        stats={k:hit(sorted(cand,key=lambda d:-d[k])[:10]) for k in ('rrf','facets','med','hybrid')}
        print(h,len(pool),hit(pool),hit(cand),stats,flush=True)
        save(OUT/f'rank-{h}.json',dict(pool=len(pool),overlap=hit(pool),shortlist_overlap=hit(cand),top10=stats,items=sorted(cand,key=lambda d:-d['hybrid'])))
if __name__=='__main__' and sys.argv[1]=='rank':rank()
