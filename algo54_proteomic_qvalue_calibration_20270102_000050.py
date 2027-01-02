"""Check adjusted probabilities in the original McHugh Supplementary Data 2.

Run: python <script> h2v6-new-2026-S2.xlsx adjusted.json
Full P lists are fixed. The q columns of held-out proteins are used for
evaluation only. This retrospective check cannot establish raw P values.
"""
from hashlib import sha256
from pathlib import Path
import json
import sys

import numpy as np
import openpyxl


HASH = "3470d8d33ddee6bf12ccdd21e5d23089cd450f1a259542d52cf5710598ad8b21"
LABELS = ["APOE2 / APOE3", "APOE2 / APOE4", "APOE4 / APOE3"]


def step_up(p):
    """Unscaled reverse cumulative minimum, preserving original order."""
    n = len(p)
    order = np.argsort(p, kind="stable")
    vals = p[order]*n / np.arange(1,n+1)
    out = np.empty(n)
    out[order] = np.minimum.accumulate(vals[::-1])[::-1].clip(0,1)
    return out


def read(path):
    if sha256(path.read_bytes()).hexdigest()!=HASH:
        raise ValueError("Expected original public table")
    book=openpyxl.load_workbook(path,read_only=True,data_only=True)
    data={name:{} for name in LABELS}
    try:
        sheet=book["All_Quantifiable"]
        for n,r in enumerate(sheet.iter_rows(min_row=5,max_col=20,values_only=True),5):
            if n==5:
                if r[18:]!=("Pvalue","Qvalue"):
                    raise ValueError("Column mismatch")
                continue
            g=data[r[6]]
            if r[2] in g or not r[5]:
                raise ValueError(f"Check {n}")
            g[r[2]]=r[18],r[19],n
    finally:
        book.close()
    groups=list(data[LABELS[-1]])
    if len(groups)!=4270 or not all(g.keys()==set(groups) for g in data.values()):
        raise ValueError("Unexpected comparison coverage")
    return groups,np.array([[g[k] for k in groups] for g in data.values()])


def evaluate(obs,pred):
    e=abs(obs-pred)
    return dict(n=int(e.size),mae=float(e.mean()),maximum=float(e.max()),
                within_1e_6=int((e<=1e-6).sum()),within_1e_3=int((e<=1e-3).sum()),
                same_side_005=int(((obs<.05)==(pred<.05)).sum()))


def estimate(b,q,train):
    use=(b>0) & train
    return float(np.median(q[use]/b[use]).clip(0,1))


def main(path,out):
    keys,table=read(path)
    p,q=table[:,:,0],table[:,:,1]
    if not (np.isfinite(table).all() and ((table[:,:,:2]>=0)&(table[:,:,:2]<=1)).all()):
        raise ValueError("Invalid value")
    train=np.array([sha256(k.encode()).digest()[0]<128 and k not in ("Q92581","P62330")
                    for k in keys])
    test=~train
    per=np.array([step_up(x) for x in p])
    pooled=step_up(p.ravel()).reshape(p.shape)
    global_scale=estimate(pooled,q,train)
    shared=estimate(per,q,train)
    scales=[estimate(b,y,train) for b,y in zip(per,q)]
    pred=per*np.array(scales)[:,None]
    comparisons={"unscaled_per_comparison":per, "pooled_scaled":pooled*global_scale,
                 "separate_shared_scale":per*shared,"separate_scaled":pred}
    results={k:evaluate(q[:,test],v[:,test]) for k,v in comparisons.items()}
    focus={}
    for key in ["Q92581","P62330"]:
        i=keys.index(key)
        focus[key]=dict(row=int(table[-1,i,2]),p=float(p[-1,i]),reported=float(q[-1,i]),
                        unscaled=float(per[-1,i]),fitted=float(pred[-1,i]))
    # Compare fixed-P transcription checks to algo53 on exactly the same E4/E3
    # held-out rows. Corrupt q only. Retain ties when scoring the original.
    x,y=p[-1],q[-1]
    order=np.argsort(x,kind="stable")
    lo=np.searchsorted(x[order],x,"left")-1
    hi=np.searchsorted(x[order],x,"right")
    low=np.where(lo<0,0,y[order[lo]])
    high=np.where(hi>=len(x),1,y[order[hi.clip(0,len(x)-1)]])
    controls={}
    for name,obs in {"original":y,"next_row":np.roll(y,-1),"different_contrast":q[0],
                     "plus_0.0001":np.minimum(y+.0001,1.)}.items():
        use=test if name=="original" else test & (obs!=y)
        rank=(obs>=low-1e-12)&(obs<=high+1e-12)
        fit=abs(obs-pred[-1])<=1e-6
        controls[name]=dict(n=int(use.sum()),rank_pass=int((rank&use).sum()),
                            fit_pass=int((fit&use).sum()),both_pass=int((fit&rank&use).sum()))
    report=dict(version=1,source=HASH,python=sys.version.split()[0],numpy=np.__version__,
                openpyxl=openpyxl.__version__,calibration=int(train.sum()),held_out=int(test.sum()),
                labels=LABELS,scales=scales,shared=shared,pooled_scale=global_scale,
                results=results,focus=focus,controls=controls)
    out.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n",encoding="utf8")
    print(json.dumps(report))


if __name__=="__main__":
    main(*map(Path,sys.argv[1:]))
