"""Audit Xian et al. (eLife 40048) receptor contrasts, error bars and brackets.

python algo36_receptor_figure_audit_20261228_170656.py INPUT_DIRECTORY OUTPUT.json
See the method README for filenames. No participant inputs or network access.
The results are retrospective. Figure symbols must still be checked by eye.
"""
import ast
import hashlib
import json
from pathlib import Path
from statistics import mean, stdev, median
import statistics
import sys

import numpy as np
import openpyxl
import PIL
from PIL import Image
import scipy
from scipy.stats import ttest_ind, ttest_rel

FILES = {
    'elife-40048-fig1-data1.xlsx': 'b3fe047e5c1242d04c82ddbbfdfb63e777bb620918129f57bfe46d26b98371da',
    'elife-40048-fig2-data1.xlsx': '3026d362c5cc8c4f130a93b282e70771b5bd46875532cb2053d04800b8c15bf9',
    'elife-40048-fig4-data1.xlsx': '3e126702cf7ace880d264458b6c5466d7804259434a6236e590130c402de72ad',
    'elife-40048-fig2.jpg': '659e4b610676e5b7e19855735e4691e7f1bfe9a8482c44c1f8b50af8e4214be1',
    'elife-40048-fig4.jpg': '679e7e6ecccf3cb59f0f5db92eb17443fae4990af49def8e247a183f9fe823fc'
}
# x centers from the figure, vertical scan range, visually read reference pairs.
# Numbers are one-based within a panel. No star count or P is inferred.
PANELS = {
    '2C': ([78,98,117], 235, 315, ['12', '13']),
    '2E': ([567,596], 520, 565, ['12']),
    '2G': ([443,475,505,537,568,599], 742, 850, ['12','35','36']),
    '4C': ([543,575,608,640,672,704], 153, 252, ['24','25','26']),
    '4G': ([545,580,615,650,685,721,756], 583, 658, ['12','16','17']),
}


def prior(file, name, digest):
    # Extract just the pure function. The archival scripts analyze data at top level.
    source = Path(__file__).with_name(file).read_text(encoding='utf-8')
    if hashlib.sha256(source.encode()).hexdigest() != digest:
        raise ValueError('Different baseline revision: ' + file)
    tree = ast.parse(source)
    fn = next(node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == name)
    ns = {'statistics': statistics}
    exec(compile(ast.Module(body=[fn], type_ignores=[]), file, 'exec'), ns)
    return ns[name]


def bracket_audit(images):
    detect = prior('algo07_h1_bracket_detection_20261224_122810.py', 'pair_scan',
                   '6cdc7d574ba35459f10a9f6e8137e52b6bf683c1676b2a4c71976a91263e38b9')
    results = {}
    for panel, (cols, top, bottom, ref) in PANELS.items():
        image = images[panel[0]]
        base = [r[0] for r in detect(image, cols, top, bottom)]
        # Also recognize flat annotation lines. Require matching endpoints and
        # a short central mark above a thin span, with whitespace below its middle.
        added = set()
        ink = np.asarray(image) < 182
        gap = min(np.diff(cols))
        for y in range(top, bottom):
            edges = np.flatnonzero(np.diff(np.r_[False, ink[y], False])).reshape(-1, 2)
            for a,b in edges:
                if b-a < .7*gap:
                    continue
                i,j = [int(np.argmin(abs(np.array(cols)-u))) for u in (a, b-1)]
                if i >= j or max(abs(a-cols[i]),abs(b-1-cols[j])) > .22*gap:
                    continue
                mid = (a+b)//2
                above = ink[y-10:y-1,mid-9:mid+10]
                below = ink[y+2:y+5,mid-4:mid+5]
                if above.sum() >= 9 and below.sum() <= 2:
                    added.add(str(i+1)+str(j+1))
        results[panel] = dict(reference=ref, baseline=sorted(base),
                              augmented=sorted(set(base) | added))
    scores = {}
    for mode in ('baseline','augmented'):
        tp = total = expected = exact = 0
        for row in results.values():
            tp += len(set(row[mode]) & set(row['reference']))
            total += len(row[mode])
            expected += len(row['reference'])
            exact += row[mode] == sorted(row['reference'])
        scores[mode] = dict(correct=tp, detected=total, reference=expected, exact_panels=exact)
    return dict(scores=scores, panels=results)


def error_length(image, x, y, pixels_per_unit):
    # Baseline follows one central column until the first white pixel.
    a = np.asarray(image)
    start = round(y)-2
    column = start
    while column > start-20 and a[column, x] < 182:
        column -= 1
    # Search narrow horizontal cap wings, avoiding central stems, bar outlines
    # and longer significance brackets. Select the nearest distinct stroke.
    dark = 1.0 - a[:, x-8:x+9].astype(float)/255
    wings = np.minimum(dark[:,4:7].mean(axis=1),dark[:,10:13].mean(axis=1))
    outer = (dark[:,:2].mean(axis=1)+dark[:,-2:].mean(axis=1))/2
    strength = np.maximum(0, wings-outer)
    candidates = [k for k in range(start,start-18,-1) if strength[k] > .35]
    if not candidates:
        raise ValueError(f'No cap found at x={x}, y={y}')
    near = [k for k in candidates if abs(k-candidates[0]) <= 1]
    cap = float(np.average(near, weights=strength[near]))
    return dict(edge=y, cap=cap, column=(y-column-1)/pixels_per_unit,
                wings=(y-cap)/pixels_per_unit)


def error_audit(image, book):
    consensus = prior('algo12_h4_edge_consensus_20261224_122810.py', 'consensus',
                      'ee0e9a92690bb5068b6a816343865182420215540409c6c2a1397fb46bedac7a')
    groups = {}
    for panel, bottom, top, scale, centers in [
        ('2C',463,223,150,[78,98,117,155,175,194,233,252,271,310,329,348,387,407,426]),
        ('2E',676,516,200,[567,596])]:
        rows = list(book['Fig'+panel].values)
        readings = []
        for idx, x in enumerate(centers):
            if panel == '2C':
                label = ['Apoer2','Lrp1','LDLR','IR','TfR'][idx//3]
                row = next(r for r in rows if r[0] == label)
                c = 1 + 3*(idx%3)
                values = row[c:c+3]
                label += ' '+rows[0][c]
            else:
                values = [r[idx] for r in rows[1:]]
                label = rows[0][idx]
            hollow = panel == '2C' and idx%3 == 0
            y = consensus(image,x,bottom,top,19 if panel == '2C' else 20,hollow)
            rate = (bottom-top)/scale
            measured = error_length(image,x,y,rate)
            mu, sd = mean(values), stdev(values)
            readings.append(dict(label=label, x=x, mean=mu, sd=sd, sem=sd/len(values)**.5,
                                 mean_to_cap=(bottom-measured['cap'])/rate-mu, **measured))
        mae = {mode+'_'+ref:mean(abs(r[mode]-r[ref]) for r in readings)
               for mode in ('column','wings') for ref in ('sem','sd')}
        groups[panel] = dict(mae=mae, readings=readings)
    return groups


def numbers(one, two, four):
    curve = list(one['Fig1B'].values)
    if list(curve[0][2:4]) != ['E3','E4'] or [r[0] for r in curve[1:]] != [0,.1,.3,1,3,10]:
        raise ValueError('Unexpected binding table')
    ratio = {str(r[0]):r[3]/r[2] for r in curve[2:]}
    e = list(two['Fig2E'].values)
    if e[0][:2] != ('E3','E4'):
        raise ValueError('Check co-IP labels')
    e3,e4 = zip(*e[1:])
    gap = mean(e4)-mean(e3)
    removed = [mean(e4[:i]+e4[i+1:])-mean(e3[:j]+e3[j+1:]) for i in range(3) for j in range(3)]
    coip = dict(difference=gap, drop_one_each=[min(removed), max(removed)],
                student=float(ttest_ind(e3,e4).pvalue), paired_sensitivity=float(ttest_rel(e3,e4).pvalue))
    rows = list(four['Fig4E'].values)
    if [r[0] for r in rows[1:4]] != ['C+R','E3+R','E4+R']:
        raise ValueError('Check intervention rows')
    doses = []
    for c in [1,4,7,10]:
        v3,v4 = [r[c:c+3] for r in rows[2:4]]
        doses.append(dict(dose=rows[0][c], e3=mean(v3), e4=mean(v4), gap=mean(v4)-mean(v3),
                          bounds=[min(v4)-max(v3),max(v4)-min(v3)]))
    return dict(binding_ratios=ratio, coip=coip, dose_series=doses)


def run(directory, out):
    for name,sha in FILES.items():
        if hashlib.sha256((directory/name).read_bytes()).hexdigest()!=sha:
            raise ValueError('Wrong file version: '+name)
    images = {i:Image.open(directory/f'elife-40048-fig{i}.jpg').convert('L') for i in '24'}
    books = [openpyxl.load_workbook(directory/f'elife-40048-fig{i}-data1.xlsx',
                                  data_only=True, read_only=True) for i in '124']
    report = dict(inputs=FILES, versions=[sys.version.split()[0], PIL.__version__,
                  openpyxl.__version__, np.__version__, scipy.__version__],
                  caps=error_audit(images['2'], books[1]), brackets=bracket_audit(images),
                  contrasts=numbers(*books))
    for book in books:
        book.close()
    out.write_text(json.dumps(report, indent=2, allow_nan=False)+'\n',encoding='utf-8')


if __name__ == '__main__':
    run(*(Path(p) for p in sys.argv[1:]))
