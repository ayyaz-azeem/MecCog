"""Two-query assay retrieval with design checks. No automatic class assignment.

Run python algo28_dual_query_causal_screen_20261227_042135.py fetch, then python algo28_dual_query_causal_screen_20261227_042135.py rank.
Uses the public article set from algo25_medcpt_isoform_contrasts_20261227_033621.py and Europe PMC searches.
Results are local. Each source has one slot per hypothesis across both retrieval channels.
"""
import re, sys
from algo17_europe_pmc_reranking_20261224_132932 import ROOT, AP, read, save, search, trim
from algo25_medcpt_isoform_contrasts_20261227_033621 import E3, E4, SYSTEM, CELL, hit, texts, MODEL, score_pairs

OUT=ROOT/'direct27'
OUT.mkdir(exist_ok=True)
# Mechanism words and assay words can appear in different sentences.
DESIGNS={
'1':('endosomal pH acidification','transferrin ratio pHrodo endosomal pH',
     r'endosom', r'pHrodo|ratiometric|endosom\w* (?:acidification|pH)|pH of .{0,55}endosom',
     '"endosomal pH" OR "endosome pH" OR pHrodo OR "ratiometric pH"'),
'2':('ARF6 recycling of cell surface receptors','pulse chase return of internalized receptor to plasma membrane',
     r'recycl|ARF6|resurfac',r'pulse.chase|biotinyl|surface recovery|recycling rate|washout|surface return',
     '"recycling rate" OR "receptor recycling" OR "surface recovery" OR ARF6'),
'3':('endolysosomal aggregation of apolipoprotein E itself','isoform specific insoluble ApoE oligomers in isolated lysosomes',
     r'endosom|lysosom|LAMP1|CD68', r'apo.?e\w*.{0,38}(?:oligomer|aggregat|fibril|insolub)|(?:oligomer|aggregat|fibril|insolub)\w*.{0,34}apo.?e',
     '"aggregated APOE" OR "APOE aggregates" OR "insoluble APOE" OR "APOE oligomers"'),
'4':('recycling receptor retention by apolipoprotein E','receptor dissociation affinity and return to the surface LRP1 ApoER2 LDLR',
     r'receptor|ApoER2|LDLR|LRP1|sortilin',r'dissociat|affinity|surface plasmon|binding kinetic|co.immunoprecipitat',
     '("binding affinity" OR "dissociation" OR "off-rate") AND (ApoER2 OR LRP1 OR LDLR OR sortilin)'),
'5':('lysosomal impairment after lipid accumulation','cholesterol correction rescues DQ-BSA cleavage lysosomal protein degradation in astrocytes',
     r'lipid|cholesterol|cyclodextrin|MβCD|statin|efflux',r'DQ.?BSA|proteoly|cathepsin.{0,24}activity|lysosom\w* (?:function|degradation|flux)',
     '("DQ-BSA" OR "lysosomal proteolysis" OR "lysosomal degradation" OR "cathepsin activity") AND (lipid* OR cholesterol OR cyclodextrin)')}
def fetch():
    for h,(*_,expr) in DESIGNS.items():
        path=OUT/f'assay-{h}.json'
        if path.exists():continue
        query=(f'{AP} AND ({expr}) AND (iPSC* OR isogenic OR "human brain" OR "human astrocytes" OR "human neurons") '
               'AND (SRC:MED OR SRC:PPR) NOT PUB_TYPE:review AND FIRST_PDATE:[1900-01-01 TO 2026-12-26]')
        rows=[trim(r) for r in search(query,100)]
        save(path,dict(query=query,items=rows))
        print(h,len(rows),flush=True)

def collect(h,docs):
    _,_,mechanism,assay,_=DESIGNS[h]
    def feature(t,p):
        return [hit(pat,t) for pat in (E3,E4,CELL,SYSTEM,mechanism,assay,
          r'isogenic|gene.edited|CRISPR|corrected|rescue|vehicle|treat(?:ed|ment)',r'\bp\s*[<=]|Fig(?:ure)?\.?\s*S?\d')] + [hit(assay,p)]
    table={}
    def add(source,doi,title,s,offset,channel):
        local=s[max(0,offset-500):offset+700]
        context=s[max(0,offset-1300):offset+1500]
        flags=feature(context,local)
        if not all(flags[k] for k in (1,2,4,5)):return
        weight=sum(a*b for a,b in zip(flags,(4,1,1,4,1,1,3,1,3)))+2*hit(E3,local)+2*hit(E4,local)
        key=doi or source
        row=dict(source=source,doi=doi,offset=offset,channel=channel,flags=flags,weight=weight,title=title,snippet=local)
        if key not in table or table[key]['weight']<weight:table[key]=row
    for file,doi,s in docs:
        for m in re.finditer(assay,s,re.I):add(file,doi,'',s,m.start(),'text')
    for r in read(OUT/f'assay-{h}.json')['items']:
        s=r['title']+' '+r['snippet']
        m=re.search(assay,s,re.I)
        if m:add(r['id'],r['doi'],r['title'],s,m.start(),'abstract')
    return sorted(table.values(),key=lambda r:-r['weight'])

def rank():
    import torch
    from transformers import AutoTokenizer,AutoModelForSequenceClassification
    torch.set_num_threads(4)
    tok=AutoTokenizer.from_pretrained(MODEL,local_files_only=True)
    model=AutoModelForSequenceClassification.from_pretrained(MODEL,local_files_only=True).eval()
    docs=list(texts())
    print('Full texts',len(docs),flush=True)
    for h,(claim,assay,*_) in DESIGNS.items():
        pool=collect(h,docs)
        rows=pool[:36]
        for i,r in enumerate(rows,1):r['ranks']=[i]
        for query in [claim,assay]:
            scores=score_pairs('APOE4 versus APOE3 isogenic human brain cells '+query,rows,torch,tok,model)
            for k,i in enumerate(sorted(range(len(rows)),key=lambda i:-scores[i]),1):
                rows[i]['ranks'].append(k)
        # Penalize a poor rank on either question. Ties favor better design coverage.
        for r in rows:
            a,b,c=r['ranks']
            r['consensus']=1/(10+a)+1/(10+max(b,c))+0.5/(10+min(b,c))
        rows.sort(key=lambda r:-r['consensus'])
        save(OUT/f'leader-{h}.json',rows)
        print(h,len(pool),len(rows),[r['doi'] for r in rows[:3]],flush=True)
if __name__=='__main__':
    {'fetch':fetch,'rank':rank}[sys.argv[1]]()
