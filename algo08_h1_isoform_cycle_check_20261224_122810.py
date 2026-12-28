"""MecCog H1. Check isoform contrasts in McHugh Supplementary Data 2.
Run from workspace. Reads the unmodified source workbook. No fitting or significance inference.
"""
from pathlib import Path
from hashlib import sha256
from datetime import datetime,timezone,timedelta
import json,sys,openpyxl
root=Path(__file__).parent
file=root/'h2v6-new-2026-S2.xlsx'
book=openpyxl.load_workbook(file,read_only=True,data_only=True)
rows=list(book['All_Quantifiable'].values)
assert [rows[4][j] for j in [2,6,7,8,16,18,19]]==['ProteinGroups','Comparison (group1/group2)','Condition Numerator','Condition Denominator','Ratio','Pvalue','Qvalue']
groups={}
for n,r in enumerate(rows[5:],6):
    key=r[2]
    contrast=(r[7],r[8])
    assert contrast not in groups.setdefault(key,{})
    groups[key][contrast]=(n,r)
c43=('APOE4','APOE3')
c23=('APOE2','APOE3')
c24=('APOE2','APOE4')
def close(a,b):
    return abs(a-b)<=max(abs(a),abs(b))*1e-5
def baseline(r):
    return r[5] and r[6]=='APOE4 / APOE3' and r[7:9]==c43 and close(r[16],r[12]/r[11]) and close(r[16],2**r[13]) and close(r[16],1+r[15]/100) and 0<=r[18]<=1 and 0<=r[19]<=1
# Fixed relative tolerance. A coherent payload can pass the local checks despite a row shift.
def compare(r,implied):
    b=bool(baseline(r))
    return b,b and close(r[16],implied)
methods=['within_row','within_row_and_cycle']
score={m:{'original_accepted':0,'swap_rejected':0,'wrong_contrast_rejected':0} for m in methods}
eligible=[]
missing=[]
for key,g in groups.items():
    if all(c in g and all(isinstance(g[c][1][j],(float,int)) and g[c][1][j]>0 for j in [11,12,16]) for c in [c43,c23,c24]):
        eligible.append(key)
    else:
        missing.append(key)
mismatches=[]
focus={}
for i,key in enumerate(eligible):
    group=groups[key]
    n,r=group[c43]
    _,other=group[c23]
    implied=other[16]/group[c24][1][16]
    adjacent=groups[eligible[(i+1)%len(eligible)]][c43][1]
    tests={'original_accepted':r,'swap_rejected':r[:11]+adjacent[11:22]+r[22:],
           'wrong_contrast_rejected':r[:11]+other[11:22]+r[22:]}
    for test,payload in tests.items():
        flags=compare(payload,implied)
        for method,accepted in zip(methods,flags):
            if accepted==(test=='original_accepted'):
                score[method][test]+=1
            else:
                if method==methods[1]:
                    mismatches.append([key,n,test])
    if key in ['Q92581','P62330']:
        focus[key]=dict(gene=r[1],row=n,ratio=r[16],p=r[18],q=r[19],inferred_ratio=implied,
            e2_e3=other[16],e2_e4=group[c24][1][16],checks=compare(r,implied))
author={r[2] for r in list(book['Signif_APOE4_vs_APOE3'].values)[5:]}
derived={k for k,g in groups.items() if c43 in g and g[c43][1][19]<.05 and abs(g[c43][1][13])>.58}
report=dict(trial='20261221-03',time_pkt=datetime.now(timezone(timedelta(hours=5))).isoformat(),input=file.name,
 input_sha256=sha256(file.read_bytes()).hexdigest(),script_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
 version={'python':sys.version,'openpyxl':openpyxl.__version__,'method':'cycle checker v1, deterministic, no trained model'},
 baseline='Check validity, exact group labels, P and q bounds, numerator/denominator, exponentiated log2 ratio and percent change.',
 candidate='Additionally compare E4/E3 to (E2/E3)/(E2/E4) by protein group, relative tolerance 1e-5 for all numeric checks.',
 challenge='For each complete protein group, use the source row, a circular shift by one protein and the same protein E2/E3 numeric block. Header, labels and protein identity fixed. Numeric blocks span L:V. Original rows are presumed clean. Negative labels are synthetic. Same study, no independent biological validation. P-only edits cannot be detected.',
 total=len(groups),eligible=len(eligible),excluded=missing,scores=score,disagreements=mismatches,focus=focus,
 author_list=dict(reference=len(author),reconstructed=len(derived),overlap=len(author&derived),unmatched=sorted(author^derived)))
(root/'20261221-03-h1-cycle-audit.json').write_text(json.dumps(report,indent=2),encoding='utf8')
print('Total',len(groups),'eligible',len(eligible),'disagreements',len(mismatches))
print(score,focus,report['author_list'])
