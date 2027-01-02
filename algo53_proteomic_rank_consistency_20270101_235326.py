"""Check isolated P or q transcription changes in McHugh Supplementary Data 2.

python <this_script> h2v6-new-2026-S2.xlsx rank.json
Uses reported values only. Checks ordering, without assigning new P or q values.
"""
from bisect import bisect_left, bisect_right
from hashlib import sha256
from pathlib import Path
import json
import sys
import openpyxl

SHA = "3470d8d33ddee6bf12ccdd21e5d23089cd450f1a259542d52cf5710598ad8b21"
EPS = 1e-5


def close(a,b):
    return abs(a-b)<=max(abs(a),abs(b))*EPS


def cycle(row,group,p,q):
    # Reproduce algo08's strongest check, including contrast closure.
    return bool(row[5] and row[6]=="APOE4 / APOE3" and row[7:9]==("APOE4","APOE3")
        and close(row[16],row[12]/row[11]) and close(row[16],2**row[13])
        and close(row[16],1+row[15]/100) and 0<=p<=1 and 0<=q<=1
        and close(row[16],group["APOE2 / APOE3"][16]/group["APOE2 / APOE4"][16]))


def main(src,dest):
    if sha256(src.read_bytes()).hexdigest()!=SHA:
        raise ValueError("Wrong supplement version")
    book=openpyxl.load_workbook(src,read_only=True,data_only=True)
    groups={}
    table={}
    for n,row in enumerate(book["All_Quantifiable"].iter_rows(min_row=6,max_col=20,values_only=True),6):
        k=row[2]
        g=groups.setdefault(k,{})
        if row[6] in g:
            raise ValueError("Duplicate protein and comparison")
        g[row[6]]=row
        if row[6]=="APOE4 / APOE3":
            table[k]=(n,row)
    book.close()
    if len(table)!=4270:
        raise ValueError("Check table coverage")
    keys=list(table)
    ordered=sorted((r[18],r[19],k) for k,(_,r) in table.items())
    ps=[p for p,q,k in ordered]
    def neighbors(k,p):
        # Remove the test record. Exclude ties in P from both strict bounds.
        a=bisect_left(ps,p)-1
        b=bisect_right(ps,p)
        if a>=0 and ordered[a][2]==k:
            a-=1
        if b<len(ps) and ordered[b][2]==k:
            b+=1
        return (ordered[a][1] if a>=0 else 0.,ordered[b][1] if b<len(ps) else 1.)
    out=dict(version=1,sha256=SHA,python=sys.version.split()[0],openpyxl=openpyxl.__version__,
             rows=len(keys),results={},focus={})
    for i,k in enumerate(keys):
        n,r=table[k]
        p,q=r[18:20]
        p2,q2=table[keys[(i+1)%len(keys)]][1][18:20]
        if k in ("Q92581","P62330"):
            out["focus"][k]=dict(row=n,gene=r[1],p=p,q=q,neighbor_q=neighbors(k,p))
        for test,x,y in (("original",p,q),("P_only",p2,q),("q_only",p,q2),("joint",p2,q2),("interchanged",q,p)):
            if test!="original" and (x,y)==(p,q):
                continue
            item=out["results"].setdefault(test,dict(n=0,cycle_pass=0,rank_pass=0,rank_pass_relaxed=0))
            base=cycle(r,groups[k],x,y)
            lo,hi=neighbors(k,x)
            item["n"]+=1
            item["cycle_pass"]+=int(base)
            for tol,field in ((1e-12,"rank_pass"),(1e-5,"rank_pass_relaxed")):
                item[field]+=int(base and lo-tol<=y<=hi+tol)
    dest.write_text(json.dumps(out,indent=2,allow_nan=False)+"\n",encoding="utf8")
    print(json.dumps(out))


if __name__=="__main__":
    main(*map(Path,sys.argv[1:]))
