"""Recalculate Kulkarni Fig. 4 means and digitize Somogyi Fig. 3C.

Run python algo22_human_panel_measurements_20261226_234904.py DIRECTORY. Inputs under DIRECTORY are from
https://pmc-oa-opendata.s3.amazonaws.com/PMC13855368.1/41556_2026_2118_MOESM5_ESM.xlsx
https://pmc-oa-opendata.s3.amazonaws.com/PMC10112969.1/joces-136-259875-g3.jpg
Uses openpyxl in read-only mode and Pillow. No inference from field-level data.
"""
import sys, json, hashlib
from pathlib import Path
from statistics import mean
from openpyxl import load_workbook
from PIL import Image

def tau(path):
    w=load_workbook(path,read_only=True,data_only=True)
    r=list(w['Figure_4'].values)
    w.close()
    answer={}
    for panel,n in [('4b',49),('4d',50)]:
        start=next(i for i,row in enumerate(r) if str(row[0]).strip().lower()=='figure '+panel)
        names=[str(x).strip() for x in r[start+1]]
        if names!=['APOE3','APOE3Ch','APOE4']:raise ValueError(names)
        end=start+2
        while end<len(r) and any(isinstance(x,(int,float)) for x in r[end]):end+=1
        x,y=([row[j] for row in r[start+2:end] if isinstance(row[j],(float,int))] for j in (0,2))
        if (len(x),len(y))!=(n,n):raise ValueError((panel,len(x),len(y)))
        answer[panel]=dict(first_row=start+3,last_row=end,n_fields=n,E3=mean(x),E4=mean(y),
                           ratio=mean(y)/mean(x),reduction_percent=100*(1-mean(y)/mean(x)))
    return answer

def ph(path):
    # Fixed panel C crop in the NIH JPEG. Tick centres from 0 to 1.5.
    im=Image.open(path).convert('L')
    if im.size!=(682,325):raise ValueError('Different image version')
    scale=lambda y:(125-y)*1.5/(125-39)
    output={}
    for cutoff in (85,112,155):
        ratios={}
        # Locate the mean line by its horizontal span, inside the two error caps.
        for group,center in [('E3',603),('E4',622)]:
            def ink(y):return sum(im.getpixel((x,y))<cutoff for x in range(center-7,center+8))
            lines=[y for y in range(60,74) if ink(y)>=11]
            if not lines:raise ValueError('Check mean marker')
            ratios[group]=scale(mean(lines))
        ratios['delta']=ratios['E4']-ratios['E3']
        output[cutoff]=ratios
    return output

if __name__=='__main__':
    directory=Path(sys.argv[1])
    book=directory/'41556_2026_2118_MOESM5_ESM.xlsx'
    image=directory/'joces-136-259875-g3.jpg'
    result=dict(inputs={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (book,image)},
                intensity_ratios=ph(image),tau=tau(book))
    print(json.dumps(result,indent=2))
