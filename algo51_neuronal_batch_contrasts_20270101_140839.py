"""Check published neuronal protein contrasts allowing unequal coverage by batch.

Run with the original PMC13419530.1 Table S3 and the adjacent algo49 module.
All contrasts concern abundance. These data do not measure endosomal pH.
"""
from collections import defaultdict
from itertools import combinations
import hashlib
import json
from math import log2
from pathlib import Path
from statistics import mean, median
import sys

import openpyxl

from algo49_arf6_normalization_audit_20261231_170319 import (
    DOI, SOURCE, check, literal_row, number, rows,
)


TARGETS = ("Q92581-2", "Q92581-3")
EPS = 1e-6


def fitted(deltas):
    """Weighted within-batch difference, equivalent to a batch fixed effect."""
    if not deltas:
        return None
    return sum(d*w for d,w in deltas) / sum(w for _,w in deltas)


def extract(sheet):
    out = {}
    for row,r in rows(sheet):
        key = r["Protein_ID"]
        if key in out:
            out[key] = None
            continue
        fc,fold,p,q = [r[k] for k in ("log2_fold_change","fold_change","p_value","adj_p_value")]
        if not all(map(number,[fc,fold,p,q])):
            continue
        groups = [[[],[]] for _ in range(6)]
        for b,pair in enumerate(groups,1):
            for g,arm in enumerate(pair,3):
                for j in range(1,4):
                    value = r[f"D{b}.E{g}.{j}"]
                    if number(value):
                        arm.append(value)
        arms = [[x for pair in groups for x in pair[g]] for g in (0,1)]
        valid = (fold>0 and abs(log2(fold)-fc)<EPS and 0<=p<=1 and 0<=q<=1
                 and r["significant_BH"] == (q<.05))
        for g,arm in enumerate(arms,3):
            valid = (valid and bool(arm) and len(arm)==r[f"n_samples_E{g}"]
                     and abs(mean(arm)-r[f"mean_intensity_E{g}"])<EPS)
        pooled = r["mean_intensity_E4"] - r["mean_intensity_E3"]
        deltas = [(mean(y)-mean(x),len(x)*len(y)/(len(x)+len(y)))
                  for x,y in groups if x and y]
        counts = [len(a) for a in arms]
        out[key] = dict(row=row,gene=r["geneSym"],log2=fc,ratio=fold,p=p,bh=q,
                        consistent=valid,complete=counts==[18,18],counts=counts,
                        contrast_matches=abs(pooled-fc)<EPS,pooled=pooled,
                        equal=mean(d for d,_ in deltas) if deltas else None,
                        fixed=fitted(deltas),matched_batches=len(deltas))
        if key in TARGETS:
            out[key]["availability"] = [[len(a) for a in pair] for pair in groups]
            out[key]["omit_one_ratio"] = [
                2**fitted(deltas[:i]+deltas[i+1:]) for i in range(len(deltas))
            ] if len(deltas)>1 else []
    return {k:v for k,v in out.items() if v}


def references(sheet):
    out = {}
    for i,r in rows(sheet):
        k = r["Protein_ID"]
        if k in out or not all(number(r[f]) for f in ("log2FC","adj.pvalue")):
            out[k] = None
        else:
            out[k] = dict(row=i,gene=r["geneSym"],log2=r["log2FC"],bh=r["adj.pvalue"])
    return {k:v for k,v in out.items() if v}


def summarize(data):
    result = {}
    for group in ("complete","incomplete"):
        cases = [r for r in data.values() if r["complete"]==(group=="complete")]
        by_method = {}
        for method in ("pooled","equal","fixed"):
            errs=[abs(r[method]-r["log2"]) for r in cases if r[method] is not None]
            by_method[method]=dict(evaluable=len(errs),within_1e_6=sum(e<EPS for e in errs),
                                   median_abs=median(errs) if errs else None,
                                   max_abs=max(errs,default=None))
        result[group] = dict(n=len(cases),methods=by_method)
    return result


def accepted(row,ref,tol):
    # Each pipeline also requires the algo49 accession, gene and S3C checks.
    baseline=check(row,ref,tol)[1]
    changed=dict(row,contrast_matches=row["fixed"] is not None
                 and abs(row["fixed"]-row["log2"])<EPS)
    return int(baseline),int(check(changed,ref,tol)[1])


def benchmark(left,right,ref,tol):
    keys=sorted(left.keys() & right.keys() & ref.keys())
    genes=defaultdict(list)
    for k in keys:
        if right[k]["gene"]:
            genes[right[k]["gene"]].append(k)
    def count(pairs):
        v=[accepted(x,y,tol) for x,y in pairs]
        return dict(n=len(v),algo49=sum(i for i,_ in v),batch=sum(j for _,j in v))
    return dict(
        normalized=count((right[k],ref[k]) for k in keys),
        wrong_normalization=count((left[k],ref[k]) for k in keys),
        same_gene_wrong_entry=count((right[i],ref[j]) for members in genes.values()
            for a,b in combinations(members,2) for i,j in ((a,b),(b,a))),
    )


def run(src,dest):
    if hashlib.sha256(src.read_bytes()).hexdigest()!=SOURCE:
        raise ValueError("Recheck supplemental version")
    book=openpyxl.load_workbook(src,read_only=True,data_only=True)
    try:
        a,b=extract(book["S3A"]),extract(book["S3B"])
        ref=references(book["S3C"])
        index=book.sheetnames.index("S3B")+1
    finally:
        book.close()
    result=dict(version=1,doi=DOI,sha256=SOURCE,openpyxl=openpyxl.__version__,
                python=sys.version.split()[0],S3A=summarize(a),S3B=summarize(b),
                cross_sheet={str(t):benchmark(a,b,ref,t) for t in (1e-8,1e-6,1e-4)},
                targets={},limitations="Retrospective author tables. D1-D6 are differentiations, not donors.")
    dest.mkdir(exist_ok=True,parents=True)
    excerpts=[DOI+" Table S3B, AW through BA"]
    for key in TARGETS:
        row=b[key]
        if row["gene"]!="SLC9A6" or accepted(row,ref[key],EPS)[1]!=1:
            raise ValueError("Check NHE6 entry "+key)
        raw=literal_row(src,index,row["row"])
        for col,field in (("AT","log2"),("AW","p"),("AX","bh"),("BA","ratio")):
            if abs(float(raw[col])-row[field])>1e-12:
                raise ValueError("Check column "+col)
        excerpts.extend([f"{key} row {row['row']}",
                         "\t".join(raw[c] for c in ("AW","AX","AY","AZ","BA"))])
        result["targets"][key]=dict(S3B=row,S3C=ref[key],in_S3A=key in a)
    (dest/"excerpts.txt").write_text("\n".join(excerpts)+"\n",encoding="utf8")
    (dest/"contrasts.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n",encoding="utf8")
    print(result["cross_sheet"][str(EPS)])
    for key in TARGETS:
        print(key,b[key]["row"],b[key]["counts"],b[key]["fixed"],b[key]["ratio"])


if __name__=="__main__":
    run(Path(sys.argv[1]),Path(sys.argv[2]))
