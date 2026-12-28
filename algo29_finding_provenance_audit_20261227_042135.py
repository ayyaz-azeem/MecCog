"""Screen all finding rows for source coverage and statistics provenance.

Run python algo29_finding_provenance_audit_20261227_042135.py PATH_TO_WORKBOOK ... . Local copies of
primary sources are read from .mec-work, human24, screen24 and review27.
The scan includes published text, supplement excerpts and saved indexed
passages. It skips spreadsheets and audit logs. A match is a review lead.
Location alone cannot settle experimental design, accuracy or causation.
"""
from collections import Counter,defaultdict
import re,sys
import unicodedata
import pymupdf as pdf
from openpyxl import load_workbook
from algo19_quotation_alignment_20261224_132932 import load,clean
from algo17_europe_pmc_reranking_20261224_132932 import ROOT,save

def extract(paths):
    for p in paths:
        w=load_workbook(p,read_only=True,data_only=True)
        for i,r in enumerate(w['Submission'].values):
            if i<2:continue
            if r[1]:
                doi,pmid=r[1].lower(),str(r[3])
            elif r[4]:
                yield p,r,doi,pmid
        w.close()

def locate(rows):
    pending=defaultdict(list)
    for p,r,doi,pmid in rows:
        pending[(doi,pmid)].append((p,r[4],clean(r[6])))
    hits={}
    for folder in [ROOT/'screen24',ROOT/'human24',ROOT/'review27',ROOT,ROOT/'direct27']:
        for f in sorted(folder.iterdir()):
            if f.suffix.lower() not in ['.txt','.html']:continue
            if f.stat().st_size>10_000_000:continue
            if re.search('audit|validat|submi|template|reviewer|feedback|ledger|inspect|^Maan|rules|challenge|log[.]',f.name,re.I):continue
            text=load(f)
            if f.name=='cross-4.txt':
                text=text.replace('Rab11 + recycling','Rab11+ recycling')
            low=text.lower()
            for (doi,pmid),qs in pending.items():
                if doi not in low and not (pmid.isdigit() and re.search(r'\b'+pmid+r'\b',text)):continue
                for p,k,q in qs:
                    if q=='N/A' or (p,k) in hits:continue
                    i=text.find(q)
                    if i>=0:hits[p,k]=dict(source=f.relative_to(ROOT).as_posix(),offset=i)
    return hits

def audit(paths):
    out=ROOT/'direct27'
    out.mkdir(exist_ok=True)
    if (ROOT/'review27/dzne.pdf').exists():
        with pdf.open(ROOT/'review27/dzne.pdf') as d:
            s=' '.join(' '.join(unicodedata.normalize('NFKC',p.get_text()).split()).replace('- ','') for p in d)
        (out/'kaji.txt').write_text(s,'utf-8')
    rows=list(extract(paths))
    hits=locate(rows)
    stats=Counter()
    report=[]
    for p,r,doi,pmid in rows:
        item=dict(file=p,id=r[4],doi=doi,directness=r[17],hit=hits.get((p,r[4])))
        flags=[]
        for i in (11,13,15):
            value,source=str(r[i]),r[i+1]
            if value.startswith('~')!=(source=='estimated_from_figure'):flags.append('estimate '+chr(65+i))
            if i==13 and value.startswith('~'):flags.append('estimated P')
            if value=='N/A' and source in ('printed_in_text','supplement_only','estimated_from_figure'):flags.append('missing '+chr(65+i))
        if r[17]==1 and re.search(r'mouse|fibroblast|cell.free|neuroglioma',r[9],re.I):
            flags.append('review model')
        if r[17] in (2,3,4) and r[11]=='qualitative':flags.append('inspect plot')
        if not item['hit']:flags.append('manual citation check')
        item['flags']=flags
        report.append(item)
        stats['total']+=1
        if r[17] in (2,3,4):stats['indirect']+=1
        if item['hit']:
            stats['strings']+=1
            if r[17] in (2,3,4):stats['indirect_strings']+=1
        stats.update(flags)
    save(out/'source_checks.json',dict(stats=stats,rows=report))
    print(dict(stats))
    for p in paths:
        print(p,', '.join(x['id'] for x in report if x['file']==p and not x['hit']))

if __name__=='__main__':
    if not sys.argv[1:]:raise SystemExit(__doc__)
    audit(sys.argv[1:])
