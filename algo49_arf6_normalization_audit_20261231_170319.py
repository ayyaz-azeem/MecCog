"""Audit neuronal ARF6 abundance by accession, normalization and sample block."""
import hashlib
import json
from math import isfinite, log2
from pathlib import Path
import re
from statistics import mean
import sys
from xml.etree import ElementTree as ET
from zipfile import ZipFile

import openpyxl


SOURCE = "8c7a340b856dccebf61e511561fbbe3da98476721516009a5fe582858f85a84a"
DOI = "10.64898/2026.07.15.738801"
ARF6 = "P62330"


def number(value):
    return type(value) in (int, float) and isfinite(value)


def literal_row(path, sheet_index, number_):
    # Single row only. Preserve the numeric tokens, including Excel precision.
    with ZipFile(path) as z, z.open(f"xl/worksheets/sheet{sheet_index}.xml") as stream:
        for _, row in ET.iterparse(stream, events=("end",)):
            if not row.tag.endswith("}row"):
                continue
            if int(row.get("r")) == number_:
                return {re.sub("[0-9]", "", c.get("r")): c.findtext("{*}v")
                        for c in row.findall("{*}c") if c.get("t","n") == "n"}
            row.clear()
    raise ValueError(number_)


def rows(ws):
    data = ws.iter_rows(min_row=2, values_only=True)
    names = next(data)
    for i, values in enumerate(data, 3):
        if values[0]:
            yield i, dict(zip(names, values))


def collect(ws):
    records = {}
    for i,r in rows(ws):
        pid = r["Protein_ID"]
        # Only exact, unambiguous accession strings are compared across sheets.
        if pid in records:
            records[pid] = None
            continue
        fields = ["log2_fold_change","fold_change","p_value","adj_p_value"]
        if not all(number(r[k]) for k in fields):
            records[pid] = None
            continue
        fc,fold,p,q = [r[k] for k in fields]
        groups = [[[r[f"D{b}.E{g}.{j}"] for j in range(1,4)] for b in range(1,7)]
                  for g in (3,4)]
        nonempty = [[x for block in group for x in block if number(x)] for group in groups]
        counts = [len(v) for v in nonempty]
        checks = [0 <= p <= 1, 0 <= q <= 1, fold > 0 and abs(log2(fold)-fc)<1e-6,
                  r["significant_BH"] == (q < .05)]
        for g,values in zip(("E3","E4"),nonempty):
            checks += [len(values)==r["n_samples_"+g],
                       bool(values) and abs(mean(values)-r["mean_intensity_"+g])<1e-6]
        effect = r["mean_intensity_E4"]-r["mean_intensity_E3"]
        complete = counts==[18,18]
        records[pid] = dict(row=i,gene=r["geneSym"],log2=fc,ratio=fold,p=p,bh=q,
                            counts=counts,complete=complete,consistent=all(checks),
                            contrast_matches=abs(effect-fc)<1e-6)
        if pid==ARF6:
            if not complete or r["geneSym"]!="ARF6":
                raise ValueError("Recheck ARF6 label or missing data")
            delta = [mean(b)-mean(a) for a,b in zip(*groups)]
            # Descriptive stress test only. D1-D6 are not six different donors.
            records[pid].update(block_deltas=delta,leave_one_D_out=[
                2**mean(delta[:j]+delta[j+1:]) for j in range(len(delta))])
    return {k:v for k,v in records.items() if v}


def reproduce_bh(data):
    ordered = sorted(data.values(),key=lambda r:r["p"],reverse=True)
    n = len(ordered)
    bound = 1.
    errors = []
    for i,r in enumerate(ordered):
        bound = min(bound, r["p"]*n/(n-i))
        errors.append(abs(bound-r["bh"]))
    return dict(n=n,within_1e_6=sum(x<=1e-6 for x in errors),maximum=max(errors))


def check(source,reference,tolerance):
    x,y = source,reference
    same = x["gene"] == y["gene"] and x["consistent"] and x["contrast_matches"]
    return (same, same and abs(x["log2"]-y["log2"])<=tolerance
            and abs(x["bh"]-y["bh"])<=tolerance)


def run(path,folder):
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    if digest != SOURCE:
        raise ValueError("Check the source version and column labels before reuse")
    book=openpyxl.load_workbook(path,read_only=True,data_only=True)
    try:
        a,b = [collect(book[s]) for s in ("S3A","S3B")]
        ref = {}
        for i,r in rows(book["S3C"]):
            k = r["Protein_ID"]
            if k in ref or not all(number(r[h]) for h in ("log2FC","adj.pvalue")):
                ref[k] = None
            else:
                ref[k]=dict(row=i,gene=r["geneSym"],log2=r["log2FC"],bh=r["adj.pvalue"])
        ref = {k:v for k,v in ref.items() if v}
        sheet = book.sheetnames.index("S3B")+1
    finally:
        book.close()
    common = sorted(a.keys() & b.keys() & ref.keys())
    complete = [k for k in common if a[k]["complete"] and b[k]["complete"]]
    def evaluate(ids,tol):
        # Positive control: the normalized record. Negative control: deliberately
        # substitute the pre-normalization row with the same accession.
        output = dict(n=len(ids))
        for name,table in [("normalized",b),("substituted",a)]:
            labels = [check(table[k],ref[k],tol) for k in ids]
            output[name]=dict(baseline_pass=sum(z[0] for z in labels),
                              cross_sheet_pass=sum(z[1] for z in labels))
        return output
    info = dict(doi=DOI,source_sha256=digest,version=1,python=sys.version.split()[0],
                openpyxl=openpyxl.__version__,unambiguous=[len(a),len(b),len(ref)],
                common=len(common),complete=len(complete),bh=[reproduce_bh(x) for x in (a,b)],
                sensitivity={str(t):evaluate(complete,t) for t in [1e-8,1e-6,1e-4]},
                all_matched=evaluate(common,1e-6),
                arf6=dict(S3A=a[ARF6],S3B=b[ARF6],S3C=ref[ARF6]),
                limitations="Same study, synthetic substitutions. No independent biological validation.")
    print(json.dumps(info,indent=2))
    if ARF6 not in complete or not check(b[ARF6],ref[ARF6],1e-6)[1]:
        raise ValueError("Check the matched ARF6 row")
    current=b[ARF6]
    raw=literal_row(path,sheet,current["row"])
    for col,key in [("AT","log2"),("AW","p"),("AX","bh"),("BA","ratio")]:
        if abs(float(raw[col])-current[key])>1e-12:
            raise ValueError(col)
    folder.mkdir(parents=True,exist_ok=True)
    (folder/"normalization.json").write_text(json.dumps(info,indent=2,allow_nan=False)+"\n",encoding="utf8")
    span="\t".join(raw[c] for c in ("AW","AX","AY","AZ","BA"))
    (folder/"excerpt.txt").write_text(
        f"{DOI} Table S3B, ARF6 {ARF6}, row {current['row']}, AW through BA\n{span}\n",encoding="utf8")


if __name__=="__main__":
    run(Path(sys.argv[1]),Path(sys.argv[2]))
