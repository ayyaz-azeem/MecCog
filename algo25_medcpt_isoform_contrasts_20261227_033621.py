"""Retrieve APOE comparisons in article text with the local MedCPT model.

Usage: python algo25_medcpt_isoform_contrasts_20261227_033621.py
Inputs are public article copies in .mec-work. Optional review27/articles.json
is a list of additional paths relative to .mec-work. No workbook is used for
ranking. Output offsets refer to whitespace-normalized text in algo19_quotation_alignment_20261224_132932.py.
"""
import re
import sys
from collections import Counter
from algo17_europe_pmc_reranking_20261224_132932 import ROOT, ASK, read, save
from algo01_medcpt_reranking_20261216_134557 import MODEL, score_pairs
from algo19_quotation_alignment_20261224_132932 import load

DIR = ROOT/'review27'
ENDPOINT = {
 '1': (r'acidif|alkalini|pH\b|pHrodo', r'endosom|lysosom|NHE6|SLC9A6'),
 '2': (r'recycl|resurfac|cell.surface|plasma.membrane|ARF6', r'receptor|apoer2|tfr|ldlr|lrp\d|sortilin|abca1|rab11|transferrin'),
 '3': (r'aggregat|oligomer|insolub|fibril|self.assoc|precipitat', r'lysosom|endosom|LAMP1|fraction|puncta'),
 '4': (r'bind|affinit|dissociat|retention|sequest',r'receptor|apoer2|lrp1|ldlr|sortilin|vldlr|TREM2'),
 '5': (r'cholesterol|lipid|cyclodextrin|sphingolipid|saturation|efflux',r'lysosom|late.endosom|rab7|cathepsin|DQ.BSA|lamp1')}
CELL=r'astrocyt|neuron|microgli|iMG\b|organoid|brain endothelial|glial'
SYSTEM=r'human|iPSC|isogenic|pluripotent'
E3=r'apo.?e[\s-]?3|ε3|\bE3\b'
E4=r'apo.?e[\s-]?4|ε4|\bE4\b'
RESULT=r'increas|decreas|reduc|differ|rescu|unchanged|less|greater|higher|lower|similar|impair'
def hit(p,t):
    return int(bool(re.search(p,t,re.I)))

def texts():
    files=[]
    for d in ['screen24','human24','review27']:
        files.extend(sorted((ROOT/d).glob('PMC*.txt')))
        files.extend(sorted((ROOT/d).glob('PMC*.html')))
    files.extend(sorted(ROOT.glob('*-PMC*.txt')))
    files.extend(sorted(ROOT.glob('*-main.txt')))
    if (DIR/'articles.json').exists():
        files += [ROOT/p for p in read(DIR/'articles.json')]
    seen=set()
    for f in files:
        raw=load(f)
        key=re.search(r'10\.\d{4,9}/[a-z0-9./_-]+',raw[:3200],re.I)
        key=key[0].lower().strip('.') if key else f.name
        if key in seen or len(raw)<4000:continue
        seen.add(key)
        doc=re.split(r' (?:References|REFERENCES|Literature cited) (?:1\b|\[1\])',raw)[0]
        yield f.relative_to(ROOT).as_posix(),key,doc

def retrieve():
    candidates={h:[] for h in ASK}
    n=0
    for name,key,t in texts():
        n+=1
        words=list(re.finditer(r'\S+',t))
        for i in range(0,len(words),48):
            a=words[i].start()
            z=words[min(len(words)-1,i+107)].end()
            part=t[a:z]
            if not hit(E4,part) or not hit(CELL,part):continue
            context=t[max(0,a-720):z+720]
            dual=hit(E3,part)
            cell=hit(SYSTEM,part)
            base=3*dual+2*cell+hit(RESULT,part)+hit(SYSTEM,context)+hit(r'fig(?:ure)?\.?\s*S?\d',part)
            for h,(left,right) in ENDPOINT.items():
                if not hit(right,part) or not hit(left,context):continue
                score=base+3*hit(left,part)+hit(r'\bp\s*[<=>]',part)
                candidates[h].append(dict(source=name,doi=key,offset=a,title='',snippet=part,anchor=score))
    print('Sources',n,flush=True)
    return candidates

def rank():
    import torch
    from transformers import AutoTokenizer,AutoModelForSequenceClassification
    DIR.mkdir(exist_ok=True)
    candidates=retrieve()
    torch.set_num_threads(4)
    tok=AutoTokenizer.from_pretrained(MODEL,local_files_only=True)
    model=AutoModelForSequenceClassification.from_pretrained(MODEL,local_files_only=True).eval()
    for h,allrows in candidates.items():
        cap=Counter()
        rows=[]
        for d in sorted(allrows,key=lambda r:-r['anchor']):
            if cap[d['source']]>=3:continue
            if any(d['source']==x['source'] and abs(d['offset']-x['offset'])<400 for x in rows):continue
            rows.append(d)
            cap[d['source']]+=1
            if len(rows)>=36:break
        for i,d in enumerate(rows,1):d['lex_rank']=i
        for d,v in zip(rows,score_pairs('Human isogenic iPSC '+ASK[h][0],rows,torch,tok,model)):d['neural']=v
        for i,d in enumerate(sorted(rows,key=lambda x:-x['neural']),1):
            d['neural_rank']=i
            d['rrf']=1/(15+d['lex_rank'])+1/(15+i)
        save(DIR/f'contrast-{h}.json',dict(candidates=len(allrows),items=sorted(rows,key=lambda x:-x['rrf'])))
        print(h,len(allrows),len(rows),flush=True)

def overlap(paths):
    """Count prior per-hypothesis DOI matches only after ranking finishes."""
    from openpyxl import load_workbook
    if len(paths)!=5:
        raise ValueError('Pass the five prior workbooks in H1 to H5 order')
    keys=('lex_rank','neural_rank','rrf')
    totals=Counter()
    for h,path in enumerate(paths,1):
        wb=load_workbook(path,read_only=True)
        try:
            prior={r[1].lower() for r in wb['Submission'].iter_rows(min_row=3,values_only=True) if r[1]}
        finally:
            wb.close()
        rows=read(DIR/f'contrast-{h}.json')['items']
        seen={}
        for key in keys:
            ordered=sorted(rows,key=lambda d:d[key],reverse=(key=='rrf'))
            identifiers=list(dict.fromkeys(d['doi'] for d in ordered))[:10]
            seen[key]=len(prior.intersection(identifiers))
        totals.update(seen)
        print(h,seen)
    print(dict(totals))

if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='overlap':
        overlap(sys.argv[2:])
    else:
        rank()
