"""Read-only bar extraction test, eLife 40048. Run in workspace with Python.
Panel bounds, bar centers, primary metric and manual estimates fixed before label lookup.
"""
from pathlib import Path
import json,sys,hashlib,datetime
import PIL,openpyxl
from PIL import Image
root=Path(__file__).parent
# zero, 150, centers, visual readings before labels
panels={
 '4C':(308.5,170,[543,575,608,640,672,704],[112,23,33,55,84,128]),
 '4G':(735.5,582,[545,580,615,650,685,721,756],[100,26,100,100,96,52,33]),
 '6C':(146,18,[486,516,545,575,605,634,663,693],[100,25,94,98,24,100,94,98]),
 '6D':(297.5,169,[486,516,545,575,605,635,664,694],[100,24,95,97,24,100,100,94]),
 '6E':(456.5,328,[487,517,546,576,606,636,665,695],[100,30,94,99,24,100,99,98]),
 '6F':(607,479,[485,515,545,575,604,634,664,694],[100,28,95,100,27,100,99,95])
}
def top_edge(im,x,zero,limit,hollow):
    def is_ink(y):
        return sum(im.getpixel((x+dx,y)) < (190 if hollow else 235)
                   for dx in range(-7,8) if abs(dx)>2)>=7
    ys=range(int(zero)-5,int(limit),-1)
    if hollow:
        return next(y for y in ys if is_ink(y))
    return next(y for y in ys if not is_ink(y))+.5
sha=lambda path:hashlib.sha256(path.read_bytes()).hexdigest()
images={i:root/f'Xian21-fig{i}.jpg' for i in '46'}
sheets={i:root/f'Xian21-fig{i}-data1.xlsx' for i in '46'}
results=[]
for name,(zero,limit,centers,manual) in panels.items():
    im=Image.open(images[name[0]]).convert('L')
    for c,(x,m) in enumerate(zip(centers,manual),1):
        y=top_edge(im,x,zero,limit,c==1)
        results.append(dict(panel=name,column=c,x=x,top=y,visual=m,quorum=(zero-y)*150/(zero-limit)))
# Score only after all image predictions have been made.
tables={i:openpyxl.load_workbook(p,read_only=True,data_only=True) for i,p in sheets.items()}
for r in results:
    vals=list(tables[r['panel'][0]]['Fig'+r['panel']].values)
    j=r['column']-1
    v=[row[j] for row in vals[1:]]
    assert len(v)==3
    r.update(label=vals[0][j],samples=v,author_mean=sum(v)/3)
scores={}
for mode in ['visual','quorum']:
    errors=[abs(r[mode]-r['author_mean']) for r in results]
    scores[mode]=dict(mae=sum(errors)/len(errors),within_2pp=sum(e<=2 for e in errors),max_error=max(errors),n=len(errors))
report=dict(run_pkt=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=5))).isoformat(),
 trial='20261221-01',scope='Single-paper verification trial, figures 4C, 4G, 6C–F. Independent author means. Geometry manually specified. No P values inferred. No leaderboard result.',
 baseline='Graph readings by Codex GPT-6 from the same source figures, precise model build unavailable.',
 candidate='Seven of ten off-axis pixels. Hollow bars below intensity 190, filled below 235. Bottom-up transition from five pixels above zero. Linear axis 0-150. No trained weights.',
 versions=dict(python=sys.version,Pillow=PIL.__version__,openpyxl=openpyxl.__version__),
 sha256={p.name:sha(p) for p in [Path(__file__),*images.values(),*sheets.values()]},
 geometry=panels,scores=scores,observations=results)
(root/'20261221-01-h2-chart-audit.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(scores)
for k in panels:
    print(k,[(r['label'],round(r['author_mean'],2),round(r['quorum'],2)) for r in results if r['panel']==k])
print('4E',list(tables['4']['Fig4E'].values))
