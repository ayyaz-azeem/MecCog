"""Retrospective quotation retrieval test using the previous release as labels.

Run python algo24_panel_quote_retrieval_20261226_234904.py <prior-rows.json> <sources.json> <report.json>.
Prior rows are keyed by hypothesis, in the official Submission column order.
Sources map lowercase DOIs to local UTF-8 texts or HTML paths relative to
sources.json. Unavailable labels are excluded from accuracy denominators.
Passages are candidates only. Review the actual panel before quoting.
"""
import sys, math, re, json
from pathlib import Path
from collections import Counter
from algo19_quotation_alignment_20261224_132932 import load, clean

def tokens(s):
    return re.findall(r'[^\W_]{2,}',s.casefold())

def panels(s):
    return set(re.findall(r'\b(?:fig(?:ure)?s?\.?\s*|table\s*)(s?\d{1,2}[a-z]?)\b',s.lower()))

def evaluate(rows,sources):
    corpus={}
    results=[]
    for h, records in rows.items():
        for r in records[2:]:
            if r[1]:
                doi=r[1].lower()
                continue
            if not r[4] or doi not in sources:
                continue
            if doi not in corpus:
                doc=load(sources[doi])
                words=doc.split()
                blocks=[' '.join(words[i:i+82]) for i in range(0,len(words),41)]
                counts=[Counter(tokens(b)) for b in blocks]
                df=Counter(w for bag in counts for w in bag)
                length=sum(map(lambda b:sum(b.values()),counts))/len(blocks)
                corpus[doi]=doc,blocks,counts,df,length
            doc,blocks,counts,df,length=corpus[doi]
            query=set(tokens(' '.join(str(r[k]) for k in (5,7,9))))
            refs=panels(r[10] or '')
            lexical=[]
            panel=[]
            for b,bag in zip(blocks,counts):
                k=1.2*(0.25+0.75*sum(bag.values())/length)
                value=sum(math.log((1+len(blocks))/(0.5+df[w]))*2.2*bag[w]/(k+bag[w])
                          for w in sorted(query.intersection(bag)))
                lexical.append(value)
                names=panels(b)
                same_number=bool({v.rstrip('abcdefghijklmnopqrstuvwxyz') for v in refs}
                                 & {v.rstrip('abcdefghijklmnopqrstuvwxyz') for v in names})
                panel.append(value+(14 if refs & names else 6 if same_number else 0))
            q=clean(r[6] or '')
            label=bool(q and q!='N/A' and q in doc)
            entry={'hypothesis':h,'id':r[4],'doi':doi,'matched_label':label}
            for method,scores in [('bm25',lexical),('panel',panel)]:
                order=sorted(range(len(blocks)),key=lambda i:-scores[i])
                entry[method]=[41*i for i in order[:5]]
                if label:
                    entry[method+'_rank']=next((n for n,i in enumerate(order,1) if q in blocks[i]),None)
            results.append(entry)
    checked=[x for x in results if x['matched_label']]
    counts={m:{k:sum(0<(x[m+'_rank'] or math.inf)<=k for x in checked) for k in (1,5)}
            for m in ('bm25','panel')}
    return dict(articles=len(corpus),rows=len(results),matched=len(checked),hits=counts,lookup=results)

if __name__=='__main__':
    prior,paths,output=map(Path,sys.argv[1:])
    sources={k:paths.parent/v for k,v in json.loads(paths.read_text(encoding='utf-8')).items()}
    report=evaluate(json.loads(prior.read_text(encoding='utf-8')),sources)
    output.write_text(json.dumps(report,indent=2),encoding='utf-8')
    print({k:v for k,v in report.items() if k!='lookup'})
