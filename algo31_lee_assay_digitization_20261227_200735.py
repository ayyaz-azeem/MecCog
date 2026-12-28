"""Measure published Lee et al. graphics, DOI 10.1016/j.celrep.2023.113183.

python algo31_lee_assay_digitization_20261227_200735.py ARTICLE.pdf SUPPLEMENT.pdf DIRECTORY
Requires Python 3 and PyMuPDF. Coordinates refer to the published versions
with the graphical abstract and the supplement title page both present.
Trials concern plotted bar heights, not inference from experimental data.
"""
from pathlib import Path
from statistics import mean, median
import hashlib, json, sys
import pymupdf as pdf

# Page, baseline y, upper tick y, lower and upper tick values, approximate
# bar centers and width, PDF fill path indices used as evaluation references.
# Entries in these lists are geometries, never numerical experimental labels.
PANELS = {
 '3G': (6,355.33,263.0,0,80,[365,385],12.6,[523,525]),
 '3H': (6,353.32,263.6,3500,6500,[464,484],12.6,[500,502]),
 '3J': (6,510.6,428.7,0,150,[361.5,382.7],13.4,[35,37]),
 '3K': (6,511.47,426.1,0,80,[446.2,468.3],14,[0,2]),
 '3M': (6,664.41,570.4,0,150,[326.2,347.4],13.4,[140,142]),
 '3N': (6,664.37,568,0,100,[414.5,436.8],14,[68,70]),
 '3O': (6,663.37,567.6,0,2.5,[502.2,523.8],13.7,[210,212]),
 '4B': (8,241.84,136.9,0,3,[337.7,365],17.3,[39,41]),
 '4C': (8,241.88,136.4,0,100,[435.5,460.6],15,[173,176]),
 '4F': (8,416.82,324.1,0,100,[495.3,517.3],6.6,[85,91]),
 '4H': (8,574.06,495,0,1,[361.1,373.3,385.5],7.5,[236,238,240]),
 '4I': (8,574.60,495,0,5,[452.7,465,477.4],7.6,[362,364,366]),
 '5B': (10,217.63,123.3,0,80,[334.1,347.9,361.7],8.5,[61,63,65]),
 '5C': (10,217.10,125.3,0,100,[418.8,432.5,446.2],8.5,[3,5,7]),
 '5D': (10,217.36,119.8,0,6,[493.9,508.5,523.2],9,[117,119,121])
}
DPIS=(144,216,288)
def read_bar(pix, cx, width, base, top, scale):
    # Areas immediately inside each wall avoid the central error bar.
    x=cx*scale-pix.x
    lo,hi=round(top*scale)-pix.y,round(base*scale)-pix.y
    start,stop=lo+2,hi-round(2*scale)
    radius=width*scale/2
    def ink(xp,y):
        r,g,b=pix.pixel(round(xp),y)
        return max(0,(246-(.299*r+.587*g+.114*b))/240)
    def segment(y,d,fractions):
        return [ink(x+d*radius*u,y) for u in fractions]
    rows={}
    for y in range(lo,hi):
        sides=[segment(y,d,(.50,.60,.70,.80)) for d in (-1,1)]
        gray=median(sides[0]+sides[1])
        pair=min(mean(s) for s in sides)
        walls=min(max(segment(y,d,(.92,1,1.08))) for d in (-1,1))
        rows[y]=(gray,pair,walls)
    def center(y,idx,r):
        weights=[(u,rows[u][idx]) for u in range(y-r,y+r+1) if u in rows]
        mass=sum(w for u,w in weights)
        if mass<=0:return None
        return (sum((u+.5)*w for u,w in weights)/mass+pix.y)/scale
    # Adapted hollow-bar baseline from the earlier Xian edge reader.
    first=next((y for y in range(stop-1,start-1,-1) if rows[y][0]>.25),None)
    prior=center(first,0,2) if first is not None else None
    peak=max(range(start,stop),key=lambda y:rows[y][1])
    balanced=center(peak,1,round(.7*scale))
    # A genuine top has two walls extending downwards. A whisker cap does not.
    def corner(y):
        n=round(2*scale)
        before=mean(rows[u][2] for u in range(max(y-n,lo),y))
        after=mean(rows[u][2] for u in range(y+1,min(y+n+1,hi)))
        return rows[y][1]+.75*(after-before)
    best=max(range(start,stop),key=corner)
    joint=center(best,1,round(.7*scale))
    return prior,balanced,joint

def quality(rows,method):
    # A missing reading costs the complete axis span. The other errors
    # are in percent of the full plotted range to handle unequal scales.
    err=[100*abs(row[method]-row['ref'])/row['span'] if row[method] is not None else 100
         for row in rows]
    return dict(n=len(err),mae=mean(err),maximum=max(err),within1=sum(e<=1 for e in err),
                missing=sum(row[method] is None for row in rows))

def experiment(doc):
    paths={i:doc[i-1].get_drawings() for i in [6,8,10]}
    rows=[]
    for name,(pg,b,t,low,high,centers,w,idxs) in PANELS.items():
        clip=pdf.Rect(min(centers)-w,t-4,max(centers)+w,b+2)
        images=[doc[pg-1].get_pixmap(dpi=d,clip=clip) for d in DPIS]
        for j,(cx,k) in enumerate(zip(centers,idxs)):
            readings=[read_bar(im,cx,w,b,t,d/72) for im,d in zip(images,DPIS)]
            # Targets are only read after the raster predictions.
            bar=paths[pg][k]['rect']
            assert abs((bar.x0+bar.x1)/2-cx)<.65 and abs(bar.y1-b)<.6,(name,k,bar)
            quant=low+(b-bar.y0)*(high-low)/(b-t)
            row=dict(panel=name,arm=j,ref=bar.y0,physical=quant,span=b-t,readings=readings)
            row.update(zip(('baseline','balanced','corner'),readings[-1]))
            votes=[r[2] for r in readings if r[2] is not None]
            row['ensemble']=median(votes) if len(votes)>=2 else None
            rows.append(row)
    scores={m:quality(rows,m) for m in ('baseline','balanced','corner','ensemble')}
    return rows,scores,paths

def healthy(sup):
    # S6I is embedded as pixels. Independent visual bounds used for a check:
    # crop at 410 dpi. The origin is y=513, the 2.0 tick is y=78.
    box=pdf.Rect(445,410,520,514)
    pix=sup[6].get_pixmap(clip=box,dpi=410)
    base=(513+pix.y)*72/410
    top=(78+pix.y)*72/410
    estimates=[]
    for x in [159,223,286]:
        cx=(x+pix.x)*72/410
        results=[]
        for dpi in [270,340,410]:
            im=sup[6].get_pixmap(clip=box,dpi=dpi)
            r=read_bar(im,cx,7.0,base,top,dpi/72)
            results.append([2*(base-v)/(base-top) if v is not None else None for v in r])
        estimates.append(results)
    return estimates

def counts(doc,paths):
    # Caption values for the two compared arms. The count denotes observations,
    # not necessarily independent cultures. Omit panels with a range-only caption.
    expected={'3H':3,'3M':29,'3N':29,'3O':29,'4B':16,'4H':8,'4I':8}
    report=[]
    for name,n in expected.items():
        pg,b,t,low,high,xs,w,_=PANELS[name]
        for j,x in enumerate(xs[:2]):
            scale=4
            pix=doc[pg-1].get_pixmap(dpi=72*scale,clip=pdf.Rect(x-w*.69,t-2,x+w*.69,b+1))
            # Raster baseline: connected components in the series color.
            colored=set()
            for u in range(pix.width):
                for v in range(pix.height):
                    r,g,blue=pix.pixel(u,v)
                    if (blue-r if j==0 else r-blue)>55:colored.add((u,v))
            count=0
            while colored:
                stack=[colored.pop()]
                group=[]
                while stack:
                    a,c=stack.pop()
                    group.append((a,c))
                    for xy in [(a+1,c),(a-1,c),(a,c+1),(a,c-1)]:
                        if xy in colored:
                            colored.remove(xy)
                            stack.append(xy)
                if 12<=len(group)<=115:count+=1
            # A round marker uses four Bezier segments, even at overlaps.
            markers=[]
            for obj in paths[pg]:
                q=obj['rect']
                if not (1<q.width<3 and abs(q.width-q.height)<.12):continue
                if len(obj['items'])!=4 or not all(a[0]=='c' for a in obj['items']):continue
                cy=(q.y0+q.y1)/2
                if t-1<cy<b+1 and abs((q.x0+q.x1)/2-x)<w*.70:markers.append(cy)
            report.append(dict(panel=name,arm=j,caption=n,raster=count,paths=len(markers),
               dot_mean=low+(b-mean(markers))*(high-low)/(b-t) if markers else None))
    return report

def run(article,supplement,out):
    out.mkdir(exist_ok=True,parents=True)
    with pdf.open(article) as doc,pdf.open(supplement) as sup:
        assert '113183' in doc[0].get_text() and 'Figure S6' in sup[7].get_text()
        rows,scores,paths=experiment(doc)
        markers=counts(doc,paths)
        values=healthy(sup)
        # The hatched 4E tops are centered on the ink outline.
        four_e=[]
        for k in [206,212]:
            r=paths[8][k]
            y=(r['rect'].y0+r['items'][1][1].y)/2
            four_e.append(100*(417.49-y)/(417.49-325))
        # Source text stays local. Use the supplement and main paper together.
        block=' '.join(' '.join(p.get_text(sort=True).split()) for p in sup)
        (out/'supplement.txt').write_text(block,encoding='utf-8')
    point_scores={tag:dict(n=len(markers),
        exact=sum(m[tag]==m['caption'] for m in markers),
        mae=mean(abs(m[tag]-m['caption']) for m in markers)) for tag in ('raster','paths')}
    version=dict(python=sys.version,pymupdf=pdf.VersionBind)
    report=dict(versions=version,sha256=[hashlib.sha256(p.read_bytes()).hexdigest()
          for p in [article,supplement]],dpi=DPIS,panels=PANELS,bar_results=rows,
          scores=scores,count_results=markers,count_scores=point_scores,S6I=values,
          four_e=four_e,limitations='Retrospective figure evaluation. The vector labels and raster images are from the same publication. No raw measurements or new statistical tests.')
    (out/'trials.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
    print(version,scores,point_scores,sep='\n')
    print('4E',four_e,'S6I',values)
    for name in PANELS:
        print(name,[round(a['physical'],3) for a in rows if a['panel']==name],
            [(a['paths'],round(a['dot_mean'] or 0,3)) for a in markers if a['panel']==name])

if __name__=='__main__':
    run(*(Path(a) for a in sys.argv[1:]))
