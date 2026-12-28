"""Read Xian receptor figures and compare with the author spreadsheets. No data fitting."""
import json,ast,datetime,hashlib,sys,statistics 
from pathlib import Path
import PIL,openpyxl
from PIL import Image
p=Path(__file__).parent
def reuse(file,fn):
    # Run only the named pure function of each archived version.
    tree=ast.parse((p/file).read_text(encoding='utf8'))
    node=next(k for k in tree.body if isinstance(k,ast.FunctionDef) and k.name==fn)
    env={'statistics':statistics}
    exec(compile(ast.Module(body=[node],type_ignores=[]),file,'exec'),env)
    return env[fn]
v0='algo10_h2_subpixel_calibration_20261224_122810.py'
v1='algo15_h5_adaptive_bar_contrast_20261224_122810.py'
sub=reuse(v0,'calibrated')
med=reuse(v1,'infer')
# 0, upper, upper label, centers in reading order, width, H=hollow, F=filled (includes gray)
panels={
'2C':(463,223,150,[78,98,117,155,175,194,233,252,271,310,329,348,387,407,426],19,'HFF'*5),
'2E':(676,516,200,[567,596],20,'FF'),
'4C':(308.5,170,150,[543,575,608,640,672,704],22,'HFFFFF'),
'4G':(735.5,582,150,[545,580,615,650,685,721,756],24,'HFFFFFF'),
'5B':(190.5,8.5,150,[496,523,549,576,603,630,656,683,709,736],17,'HF'*5),
'5D':(505.5,321.5,150,[493,514,535,556,577,598,619,640,661,682,703,724],14,'HF'*6)}
def consensus(im,x,b,t,w,h):
    # Fit one transition per vertical scan, reject columns crossing errors or marks, robust consensus.
    votes=[]
    for d in range(-w,w+1):
        if not .13*w<=abs(d)<=.39*w:continue
        ys=range(int(b)-5,int(t),-1)
        a=lambda y:1-im.getpixel((x+d,y))/255
        for y in ys:
            if h:
                if a(y)<.34:continue
                mass=[(j,max(0,a(j)-.05)) for j in range(y-2,y+2)]
                votes.append(sum(j*z for j,z in mass)/sum(z for _,z in mass))
            else:
                if a(y)>.14 or a(y-1)>.14:continue
                # integrate ink across the antialiased edge before correcting for the outline
                votes.append(y+2.5-sum(a(j) for j in range(y,y+3))+.7)
            break
    if not votes:return None
    cluster=max(([v for v in votes if abs(v-u)<=1.0] for u in votes),key=len)
    return statistics.mean(cluster) if len(cluster) >= .5*len(votes) else None
files={k:(('Xian20-2.jpg','Xian20-f2.xlsx') if k=='2' else (f'Xian21-fig{k}.jpg',f'Xian21-fig{k}-data1.xlsx')) for k in '245'}
rows=[]
for k,(b,t,m,xs,w,kinds) in panels.items():
    im=Image.open(p/files[k[0]][0]).convert('L')
    for j,(x,typ) in enumerate(zip(xs,kinds,strict=True)):
        row=dict(panel=k,j=j+1)
        for mode,method in [('subpixel',lambda:sub(im,x,b,t,typ=='H')),('median',lambda:med(im,x,b,t,w,1.5,typ=='H')),('consensus',lambda:consensus(im,x,b,t,w,typ=='H'))]:
            try:y=method()
            except (StopIteration,ZeroDivisionError):y=None
            row[mode]=None if y is None else m*(b-y)/(b-t)
        rows.append(row)
for k in panels:
    sheet=list(openpyxl.load_workbook(p/files[k[0]][1],read_only=True,data_only=True)['Fig'+k].values)
    for r in [z for z in rows if z['panel']==k]:
        j=r['j']-1
        if k=='2C':
            # the image plots ApoER2 before LRP1 and LDLR
            ix=[3,1,2,4,5][j//3]
            col=1+j%3*3
            label=sheet[ix][0]+' '+sheet[0][col]
            vals=sheet[ix][col:col+3]
        else:
            vals=[v[j] for v in sheet[1:]]
            label=sheet[0][j]
        assert len(vals)==3
        r.update(source=label,mean=statistics.mean(vals),observations=vals)
scores={}
for tag,ss in [('all',rows)]+[(k,[z for z in rows if z['panel']==k]) for k in panels]:
    scores[tag]={}
    for mode in ['subpixel','median','consensus']:
        errs=[abs(z[mode]-z['mean']) for z in ss if z[mode] is not None]
        scores[tag][mode]=dict(total=len(ss),returned=len(errs),mae_pp=statistics.mean(errs),within2=sum(x<=2 for x in errs),max_pp=max(errs))
    print(tag,[(k,round(v['mae_pp'],3),v['within2'],v['returned']) for k,v in scores[tag].items()])
for z in rows:
    if z['panel'] in ['4C','2C']:print(z['panel'],z['source'],round(z['mean'],2),round(z['consensus'] or 0,2))
out=dict(trial='20261223-01',time_pkt=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=5))).isoformat(),
 versions=dict(python=sys.version,pillow=PIL.__version__,openpyxl=openpyxl.__version__,model='vertical scan consensus v1, deterministic, no weights'),
 scope='Retrospective internal comparison to author triplicates in eLife 40048. Manually specified coordinates. Figures already inspected. Statistics describe figure/data agreement only, including possible author discrepancies. No P values inferred.',
 baseline='Prior trimmed 50 percent edge plus 0.75 pixel and width-scaled median with 1.5 pixel outline. Archived functions reused unchanged.',
 candidate='Per-column edge interpolation by ink integration or hollow centroid, offsets 13 to 39 percent of width, mean of densest ±1 pixel cluster requiring half the votes. Figures 2C,2E,4C,4G,5B,5D, manually supplied geometry. See script for full cutoffs.',
 hashes={f:hashlib.sha256((p/f).read_bytes()).hexdigest() for f in [Path(__file__).name,v0,v1,*sum(files.values(),())]},geometry=panels,scores=scores,rows=rows)
(p/'20261223-01-h4-edges-audit.json').write_text(json.dumps(out,indent=2),encoding='utf8')
