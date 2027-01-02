"""Rank the H3 citation neighborhood, excluding all seeds from evaluation.

Run python <script> CITATIONS OUTPUT.json after setting up algo56.
Public Europe PMC titles stay local. Evaluation uses only public identifiers.
"""
from collections import Counter
from hashlib import sha256
import json
import math
from pathlib import Path
import re
import sys

from algo56_aggregation_subject_reranking_20270102_222147 import (
    ASK, CHECK, MODEL, score_pairs, trace,
)

SEEDS = ("28684412", "31641056", "34982109", "39419029", "39532095")
TERMS = "apoe aggregation oligomerization endosomes lysosomes neuron microglia astrocyte human"


def graph(folder):
    trace(folder)
    nodes, hashes = {}, {}
    for seed in SEEDS:
        for direction in ("citation", "reference"):
            p = folder / f"{seed}-{direction}s.json"
            hashes[p.name] = sha256(p.read_bytes()).hexdigest()
            page = json.loads(p.read_text(encoding="utf-8-sig"))
            for row in page[direction+"List"][direction]:
                key = row.get("id")
                if not key or key in SEEDS or not row.get("title"):
                    continue
                doc = nodes.setdefault(key, dict(id=key, title=re.sub("<[^>]+>", "", row["title"]),
                                                 snippet="", sources=[], seeds=[]))
                if seed not in doc["seeds"]:
                    doc["seeds"].append(seed)
                doc["sources"].append([seed, direction])
    return [nodes[k] for k in sorted(nodes)], hashes


def terms(text):
    text = re.sub(r"\b(?:apolipoprotein[\s-]*e|apo[\s-]*e)[234]?\b", "apoe", text.lower())
    roots = ("aggreg", "oligom", "endosom", "lysosom", "neuron", "microgli", "astrocyt")
    return [next((r for r in roots if w.startswith(r)), w) for w in re.findall("[a-z]+",text)]


def bm25(docs):
    counts = [Counter(terms(d["title"])) for d in docs]
    mean = sum(c.total() for c in counts) / len(counts)
    idf = {}
    for term in terms(TERMS):
        df = sum(term in c for c in counts)
        idf[term] = math.log(1+(len(counts)-df+.5)/(df+.5))
    for d,c in zip(docs,counts):
        k = 1.2*(.25+.75*c.total()/mean)
        d["bm25"] = sum(v*c[t]*2.2/(c[t]+k) for t,v in idf.items())


def ranks(docs, key):
    return sorted(docs, key=lambda d: (-d[key], d["id"]))


def evaluate(docs, key):
    ranked = ranks(docs,key)
    pos = {d["id"]:i for i,d in enumerate(ranked,1) if d["id"] in CHECK}
    return dict(hits=pos, at10=sum(n<=10 for n in pos.values()),
                at20=sum(n<=20 for n in pos.values()), at50=sum(n<=50 for n in pos.values()),
                ap=sum(i/n for i,n in enumerate(pos.values(),1))/max(len(pos),1))


def group_versions(docs):
    """Screen each matched preprint/article title once at its first rank."""
    groups = {}
    for d in docs:
        title = "".join(c for c in d["title"].casefold() if c.isalnum())
        groups.setdefault(title,[]).append(d)
    methods = ("bm25","med","cell","walk","fusion","boost")
    grouped = []
    pairs = {}
    for title, rows in groups.items():
        pubs = [r for r in rows if r["id"].isdigit()]
        pre = [r for r in rows if r["id"].startswith("PPR")]
        if not title or len(rows)!=2 or len(pubs)!=1 or len(pre)!=1:
            grouped.extend(rows)
            continue
        pair = dict(pubs[0])
        pairs[pair["id"]] = pre[0]["id"]
        for key in methods:
            pair[key] = max(r[key] for r in rows)
        grouped.append(pair)
    return dict(pool=len(grouped), pairs=pairs, metrics={k:evaluate(grouped,k) for k in methods})


def run(folder, output):
    import torch, transformers
    from transformers import AutoModelForSequenceClassification, AutoTokenizer
    docs, hashes = graph(folder)
    bm25(docs)
    torch.set_num_threads(4)
    tok = AutoTokenizer.from_pretrained(MODEL,local_files_only=True)
    model = AutoModelForSequenceClassification.from_pretrained(MODEL,local_files_only=True).eval()
    q = ASK["3"][0]
    cell = "Isogenic human iPSC brain cells paired APOE4 and APOE3 measurements of "+q.split("ApoE3")[-1].strip()
    for key,query in (("med",q),("cell",cell)):
        print("Scoring",key,len(docs),flush=True)
        for d,v in zip(docs,score_pairs(query,docs,torch,tok,model),strict=True):
            d[key] = v
    # Each seed casts one vote, divided by its neighborhood size. A reference
    # found from several short bibliographies can outrank one from a large list.
    degrees = Counter(s for d in docs for s in d["seeds"])
    for d in docs:
        d["walk"] = sum(1/(len(SEEDS)*degrees[s]) for s in d["seeds"])
    assert math.isclose(sum(d["walk"] for d in docs),1.)
    keyset = ["bm25","med","cell","walk"]
    for k in keyset:
        for i,d in enumerate(ranks(docs,k),1):
            d[k+"_rank"] = i
    for d in docs:
        # Keep tied walk scores tied instead of imposing an arbitrary PMID order.
        d["fusion"] = sum(1/(20+d[k+"_rank"]) for k in ("bm25","med","cell"))
        d["boost"] = d["fusion"] * (1+math.log1p(len(docs)*d["walk"])/2)
    metrics = {k:evaluate(docs,k) for k in keyset+["fusion","boost"]}
    result = dict(version=2, hashes=hashes, terms=TERMS, queries=[q,cell], degrees=degrees,
                  python=sys.version.split()[0], torch=torch.__version__, transformers=transformers.__version__,
                  pool=len(docs), metrics=metrics, results=ranks(docs,"boost"),
                  grouped=group_versions(docs))
    output.write_text(json.dumps(result,indent=2,allow_nan=False),encoding="utf8")
    print(metrics, result["grouped"])


if __name__ == "__main__":
    run(Path(sys.argv[1]),Path(sys.argv[2]))
