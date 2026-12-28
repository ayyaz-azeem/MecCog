"""Check published values and estimated figure readings. Run python algo30_assay_panel_verification_20261227_042135.py.

Reads public supplements from .mec-work using read-only openpyxl. Figure
coordinates refer to PyMuPDF page.get_pixmap(dpi=...,clip=...) renders in
PDF page order starting at 1, no adjustments to the raster. Measurements
are descriptive only. No new hypothesis tests are performed.
"""
from statistics import mean,median
from openpyxl import load_workbook
from algo17_europe_pmc_reranking_20261224_132932 import ROOT,save
import pymupdf as pdf
from algo19_quotation_alignment_20261224_132932 import load

def supplemental_text():
    """Pair the journal article with its own publisher-hosted Document S1."""
    main=load(ROOT/'screen24/PMC13528747.1.txt')
    with pdf.open(ROOT/'review27/mes-supp1.pdf') as doc:
        sup=' '.join(' '.join(p.get_text('text',sort=True).split()) for p in doc)
    assert '10.1016/j.stem.2026.08.001' in main
    for s in (main,sup):
        assert 'cholesterol dysregulation in apoe4 astrocytes' in s.lower()
    assert 'Figure S5.' in sup and 'Donor #3' in sup
    (ROOT/'direct27/mes_combined.txt').write_text(main+'\n\n'+sup,encoding='utf8')

def protein():
    w=load_workbook(ROOT/'krogsaeter-KAUP_A_2576613_SM9712.xlsx',read_only=True,data_only=True)
    def row(sheet,n):
        return next(w[sheet].iter_rows(min_row=n,max_row=n,values_only=True))
    whole,lys,table=row('A',287),row('D',1244),row('E',1242)
    w.close()
    assert whole[0]==lys[0]=='P02649' and table[0]=='APOE'
    # Whole-cell intensities are log2. The D worksheet is already on a linear scale.
    raw=[mean(2**v for v in whole[12:15])/mean(2**v for v in whole[3:6]),mean(lys[9:12])/mean(lys[3:6])]
    printed=[2**table[1],2**table[5]]
    for x,y in zip(raw,printed):
        if abs(x-y)>0.001:raise ValueError((x,y))
    return dict(raw=raw,table=printed,p=[10**-table[2],10**-table[6]],ratio_of_ratios=raw[1]/raw[0])

def fields():
    w=load_workbook(ROOT/'human24/41556_2026_2118_MOESM5_ESM.xlsx',read_only=True,data_only=True)
    data=list(w['Figure_4'].values)
    w.close()
    out={}
    for panel,first,last,n in [('4b',3,52,49),('4d',56,105,50)]:
        assert [str(x).strip() for x in data[first-2][:3]]==['APOE3','APOE3Ch','APOE4']
        a,b=([r[j] for r in data[first-1:last] if isinstance(r[j],(float,int))] for j in (0,2))
        assert len(a)==len(b)==n
        k=n//10
        out[panel]={}
        for name,fn in [('mean',mean),('median',median),('trim',lambda x:mean(sorted(x)[k:-k]))]:
            out[panel][name]=[fn(a),fn(b),fn(b)/fn(a)]
    return out

def estimates():
    # Treated compared with the matched vehicle. Each tuple records
    # (zero line, reference top, comparison top, reading tolerance in pixels).
    # Mesentier-Louro: mmc1 pp 8 and 10 full page 152 dpi. Fig 4C:
    # p9, 360 dpi, clip (106,300,245,400). Fig 5B: p12, 160 dpi,
    # clip (0,20,612,450). Units within each panel cancel.
    panels={'S4E_E4_vs_E3':(870,753,790,2),
            'S5B_M_vs_E4':(698,589,628,3),
            'S5C_E4_vs_E3':(712,579,635,2),
            'S5C_M_vs_E4':(712,635,604,2),
            'S5C_2H_vs_E4':(712,635,620,2),
            'S5D_E4_vs_E3':(1049,943,963,3),
            'S5F_E4_vs_E3':(1066,994,1034,3),
            'S5F_M_vs_E4':(1066,1034,993,3),
            '4C_E3_48_vs_24':(333,143,203,4),
            '4C_E4_48_vs_24':(333,131,149,4),
            '5B_2H_vs_E4':(925,883,846,2),
            '5B_M_vs_E4':(925,883,859,2)}
    result={}
    for k,(zero,ref,exp,d) in panels.items():
        if min(zero-ref,zero-exp)<=d:raise ValueError(k)
        result[k]=[(zero-exp-e)/(zero-ref+e) for e in [0,d,-d]]
    # Relative recovery of the difference between vehicle groups.
    # Do not compare raw axes between donors or pool these ratios.
    result['gap_fraction']=[(v-t)/(v-c) for c,v,t in
        [(816,883,846),(816,883,859),(579,635,620),(579,635,604)]]
    return result

def time_course():
    # Endothelial Fig 6D p12, 480 dpi clip (230,240,389,350).
    # Symbols, not fitted curves. Round local centers to whole pixels.
    times=[0,5,10,15,20,30,45,60]
    markers={'1E3':[157,295,374,440,532,559,579,592],
             '1E4':[157,314,420,492,560,571,611,622],
             '2E3':[157,252,367,389,469,467,526,450],
             '2E4':[157,319,343,397,410,540,555,475]}
    def area(y,delta):
        z=[1]+[(662-p+delta)/505 for p in y[1:]]
        return sum((b-a)*(u+v)/2 for a,b,u,v in zip(times,times[1:],z,z[1:]))
    return {k:[area(y,d) for d in (0,-10,10)] for k,y in markers.items()}

def fluorescence():
    # Kaji Fig 3E right. Extract trace centers by channel contrast.
    with pdf.open(ROOT/'review27/dzne.pdf') as d:
        im=d[6].get_pixmap(dpi=480,clip=pdf.Rect(249,515,385,591))
    out={}
    for hour in (144,288,384,420):
        x=round(154+hour*(684-154)/432)
        def signal(channel):
            centers=[]
            for xx in range(x-3,x+4):
                pixels=[y for y in range(95,414) if channel(*im.pixel(xx,y))>32]
                if pixels:centers.append(median(pixels))
            return None if len(centers)<4 else (434-median(centers))*15/(434-81)
        out[hour]=[signal(lambda r,g,b:g-max(r,b)),signal(lambda r,g,b:b-max(r,g))]
    return out

def acidity():
    # Fig 5F, page 10, 480 dpi clip (393,340,518,460).
    # Median is the middle of three dark horizontal strokes across the box.
    with pdf.open(ROOT/'endo21-PMC12447338.1.pdf') as d:
        im=d[9].get_pixmap(dpi=480,clip=pdf.Rect(393,340,518,460))
    series=[]
    for cx in (172,313,550,692):
        runs=[]
        for y in range(510,665):
            if sum(max(im.pixel(x,y))<90 for x in range(cx-27,cx+28))<45:continue
            if not runs or runs[-1][-1]+1!=y:runs.append([])
            runs[-1].append(y)
        assert len(runs)==3
        series.append([(747-mean(r))/175.5 for r in runs])
    return series

if __name__=='__main__':
    out=dict(acidity=acidity(),protein=protein(),fields=fields(),ratios=estimates(),retention=time_course(),tht=fluorescence())
    (ROOT/'direct27').mkdir(exist_ok=True)
    supplemental_text()
    save(ROOT/'direct27/panels.json',out)
    for k,v in out.items():print(k,v)
