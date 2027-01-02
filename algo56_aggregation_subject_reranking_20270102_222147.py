"""Compare ApoE aggregation retrieval with and without explicit analyte matching.

Use the adjacent algo01, algo17 and algo23 modules and MedCPT snapshot.
python <script> fetch OUTPUT
python <script> rank OUTPUT
python <script> trace CITATION_FOLDER
No text, workbook or private feedback is sent to an inference service.
"""
from hashlib import sha256
import json
from pathlib import Path
import re
import sys
from urllib.request import urlopen
import time

from algo01_medcpt_reranking_20261216_134557 import MODEL,score_pairs
from algo17_europe_pmc_reranking_20261224_132932 import AP, ASK, features, search, trim
from algo23_human_cell_retrieval_20261226_234904 import signal

# Public literature used to evaluate overlap after ranking. Covers both
# direct measurements of assembly and indirect compartment-specific studies.
CHECK=set("28684412 31051176 31058310 31641056 33139712 34453582 34982109 37280636 37290814 39419029 39532095 41103078 42180376".split())
# Match Crossref DOIs as well as MED identifiers. A PPR record can represent
# the same preprint as a MED record, e.g. PPR1264900 and PMID 42180376.
CHECK_DOI=set("""10.1007/s00401-021-02361-9 10.1038/s41467-020-19264-0 10.1016/j.cell.2024.10.027
10.1002/alz.092614 10.1074/jbc.M117.784264 10.1523/JNEUROSCI.1400-19.2019 10.1080/15548627.2025.2576613
10.1016/j.immuni.2024.09.014 10.26508/lsa.202201887 10.1242/jcs.258687 10.1016/j.jmb.2019.04.019
10.1186/s13024-023-00620-9 10.64898/2026.05.09.26352797 10.1002/1873-3468.13428""".lower().split())
CACHED=[f"search-3-{i}.json" for i in range(2)]


def trace(folder):
    """Independent title screen across one hop in each direction."""
    folder.mkdir(parents=True,exist_ok=True)
    pool={}
    counts={}
    for pmid in "28684412 31641056 34982109 39419029 39532095".split():
        for kind in ("citation","reference"):
            f=folder/f"{pmid}-{kind}s.json"
            if not f.exists():
                url=f"https://www.ebi.ac.uk/europepmc/webservices/rest/MED/{pmid}/{kind}s?format=json&pageSize=1000"
                with urlopen(url,timeout=60) as response:
                    packet=response.read()
                json.loads(packet)
                f.write_bytes(packet)
                time.sleep(.5)
            obj=json.loads(f.read_text(encoding="utf-8-sig"))
            rows=obj.get(kind+"List",{}).get(kind,[])
            counts[f.name]=[len(rows),obj.get("hitCount")]
            for row in rows:
                if row.get("title"):
                    pool[row["title"]]=row.get("id",row.get("doi",""))
    hits={t:v for t,v in pool.items() if re.search(r"apo\s*e|apolipoprotein e",t,re.I)
          and re.search(r"endosom|lysosom|oligomer|assembl|aggreg|self.assoc|intracell|fibril|unfold|solubility",t,re.I)}
    output=dict(counts=counts,titles=len(pool),matched=len(hits),leads=hits)
    (folder/"trace.json").write_text(json.dumps(output,indent=2),encoding="utf8")
    print(counts,len(pool),len(hits))


def fetch(folder):
    folder.mkdir(parents=True,exist_ok=True)
    for i,expr in enumerate(ASK["3"][1]):
        target=folder/CACHED[i]
        if target.exists():
            continue
        query=f"{AP} AND {expr} AND (SRC:MED OR SRC:PPR) AND FIRST_PDATE:[1900-01-01 TO 2026-12-24] NOT PUB_TYPE:review"
        items=[trim(row) for row in search(query,100)]
        if items:
            target.write_text(json.dumps(dict(query=query,items=items),indent=2),encoding="utf8")


def subject_score(d):
    # Distinguish the measured protein from a co-mentioned cargo or a risk allele.
    text=(d["title"]+". "+d["snippet"]).lower()
    text=re.sub(r"\b(?:apolipoprotein[\s-]*e|apo[\s-]*e)[\s-]*([234])\b",r"apoe\1",text)
    text=re.sub(r"\b(?:apolipoprotein[\s-]*e|apo[\s-]+e)\b","apoe",text)
    protein=r"\bapoe[234]?\b"
    assembly=r"(?:aggregat\w*|oligom\w*|self[- ]associat\w*|self[- ]assembl\w*|insoluble|multimer\w*|fibrilli\w*)"
    subject=rf"(?:{protein} (?:protein |self[- ]|homo[- ]|can |forms? |undergoes )?{assembly}|{assembly} (?:of |human |lipidated )?{protein})"
    cargo=r"amyloid[- ]?(?:beta|\u03b2)|a\u03b2|tau\b|synuclein"
    best=0
    for s in re.split(r"(?<=[.!?])\s+|;",text):
        if not re.search(protein,s) or not re.search(assembly,s):
            continue
        exact=bool(re.search(subject,s))
        near=bool(re.search(rf"{protein}.{{0,36}}{assembly}|{assembly}.{{0,36}}{protein}",s))
        score=4*exact+near+bool(re.search(r"endosom|lysosom|intracellular|acidic ph",s))
        if not exact and re.search(cargo,s):
            score-=2
        best=max(best,score)
    return best


def metrics(ranked):
    positions=[i for i,d in enumerate(ranked,1) if d["id"] in CHECK or (d["doi"] or "").lower() in CHECK_DOI]
    return dict(ranks=positions,at5=sum(i<=5 for i in positions),
                at10=sum(i<=10 for i in positions),at20=sum(i<=20 for i in positions),
                ap_in_pool=sum(i/n for i,n in enumerate(positions,1))/max(1,len(positions)))


def rank(folder):
    import torch,transformers
    from transformers import AutoModelForSequenceClassification,AutoTokenizer
    torch.set_num_threads(4)
    items={}
    inputs={}
    for name in CACHED:
        f=folder/name
        inputs[name]=sha256(f.read_bytes()).hexdigest()
        batch=json.loads(f.read_text(encoding="utf-8-sig"))["items"]
        for n,d in enumerate(batch,1):
            doc=items.setdefault(d["doi"] or d["id"],dict(**d,rrf=0))
            doc["rrf"]+=1/(60+n)
    docs=list(items.values())
    for d in docs:
        d["biological"]=features("3",d)+signal(d)
        d["subject"]=subject_score(d)
    docs.sort(key=lambda d:(-d["biological"],-d["rrf"]))
    tok=AutoTokenizer.from_pretrained(MODEL,local_files_only=True)
    model=AutoModelForSequenceClassification.from_pretrained(MODEL,local_files_only=True).eval()
    q=ASK["3"][0]
    cell="Isogenic human iPSC brain cells paired APOE4 and APOE3 measurements of "+re.split("APOE3",q,flags=re.I)[-1].strip()
    for key,query in (("med",q),("cell",cell)):
        for d,v in zip(docs,score_pairs(query,docs,torch,tok,model)):
            d[key]=v
    for key in ("med","cell","biological","rrf"):
        for n,d in enumerate(sorted(docs,key=lambda row:-row[key]),1):
            d[key+"_rank"]=n
    for d in docs:
        d["hybrid"]=sum(w/(20+d[k+"_rank"]) for k,w in (("med",2),("cell",2),("biological",1),("rrf",1)))
        for strength in (.10,.20,.40):
            d[f"analyte_{strength}"]=d["hybrid"]*(1+strength*d["subject"])
    by={}
    for key in ("rrf","biological","med","cell","hybrid","analyte_0.1","analyte_0.2","analyte_0.4"):
        ranked=sorted(docs,key=lambda row:-row[key])
        by[key]=metrics(ranked)
        for n,d in enumerate(ranked,1):
            d[key+"_rank"]=n
    result=dict(version=2,python=sys.version.split()[0],torch=torch.__version__,
                transformers=transformers.__version__,inputs=inputs,queries=[q,cell],
                size=len(docs),metrics=by,labels=14,missing_abstracts=sum(not d["snippet"] for d in docs),
                results=sorted(docs,key=lambda d:d["analyte_0.2_rank"]))
    (folder/"ranking.json").write_text(json.dumps(result,indent=2,allow_nan=False),encoding="utf8")
    print(len(docs),by,flush=True)


if __name__=="__main__":
    {"fetch":fetch,"rank":rank,"trace":trace}[sys.argv[1]](Path(sys.argv[2]))

