"""Audit one-way ANOVA sensitivity to sample counts and printed precision.

Usage: python SCRIPT PMC12357307.1.txt mmc1.pdf results.json
No raw observations or participant files are required. A compatible result
does not identify the true n or establish equivalence. Never fill in a
missing pairwise P from an omnibus test.
"""
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import re
import sys

import fitz

HASHES = ('af27c6ed09f6118c216af2a1f0e2519f80854d7b1860aade8223478246f8a2e0',
          'a2230c12857f1bad7f9b1bbc96ef7bc73b323d395528296392f68f9128023d37')
# Caption P, lower and upper n per group, and optional count check from
# plotted dots in KO, E3, E4 order. Panel 6J selects a subset of 6I.
PANELS = {
    '6I': ('0.207',7,8,(7,7,8)),
    '6J': ('0.0005',7,8,(7,5,5)),
    '6L': ('0.334',4,5,(5,5,6)),
    'S3U': ('0.309',6,6,None), 'S3V': ('0.334',6,6,None),
    'S3W': ('0.176',6,6,None), 'S3X': ('0.278',5,5,None),
    'S3Y': ('0.174',5,5,None), 'S4A': ('0.381',7,8,(7,7,8)),
    'S4C': ('0.173',6,7,None), 'S4D': ('0.867',6,7,None),
    'S4F': ('0.306',4,5,(5,5,4)), 'S4G': ('0.18',4,5,(5,5,4)),
}


def interval(text):
    delta = .5 * 10**(-len(text.partition('.')[2]))
    return float(text)-delta, float(text)+delta


def ss_between(mu,n):
    grand = sum(x*k for x,k in zip(mu,n))/sum(n)
    return sum(k*(x-grand)**2 for x,k in zip(mu,n))


def min_between(box,n):
    # For fixed grand mean, the minimizer in each interval is its
    # projection. Bisect the monotone derivative of the resulting convex sum.
    a, b = min(x for x,y in box), max(y for x,y in box)
    for _ in range(64):
        c = (a+b)/2
        point = [max(x,min(y,c)) for x,y in box]
        if sum(k*(c-x) for k,x in zip(n,point)) > 0:
            b = c
        else:
            a = c
    return ss_between(point,n)


def prob(between, sd, n):
    # For k=3 groups, F has df1=2. Its upper tail simplifies directly.
    within = sum((k-1)*x*x for x,k in zip(sd,n))
    if within <= 0 or min(sd)<0 or min(n)<2 or len(n)!=3:
        raise ValueError('invalid group summaries')
    return (1+between/within)**(-(sum(n)-3)/2)


def audit(means, sds, n):
    mu, sd = list(map(float,means)), list(map(float,sds))
    box = list(map(interval,means))
    sdlo,sdhi = zip(*(interval(x) for x in sds))
    # A convex function attains a maximum at a box vertex.
    hi = max(ss_between(x,n) for x in product(*box))
    lo = min_between(box,n)
    p = prob(ss_between(mu,n),sd,n)
    limits = prob(hi,sdlo,n),prob(lo,sdhi,n)
    if not limits[0]-1e-12 <= p <= limits[1]+1e-12:
        raise ArithmeticError('inverted P bounds')
    return dict(n=n,center=p,limits=limits)


def match(options, label, bounded):
    a,b = interval(label)
    for item in options:
        x,y = item['limits'] if bounded else (item['center'],)*2
        if max(a,x) <= min(b,y):
            return True
    return False


def summaries(main, supplement, panel):
    # The source omits the KO label in 6J and prints "E4 ±" in S4D.
    pat = r'(?:KO = )?([\d.]+) ± ([\d.]+), E3 = ([\d.]+) ± ([\d.]+), E4 [=±] ([\d.]+) ± (\d+(?:\.\d+)?)'
    if panel.startswith('S'):
        region = supplement.split('S3: MEAN')[0] if panel.startswith('S3') else supplement
        row = re.search(r'\b'+panel+r' '+pat,region)
    else:
        region = main.split('Figure 6 ApoE isoform dependent')[1].split('Without cholesterol supplementation')[0]
        key = {'6I':'I: ', '6J':'J: ', '6L':'p = 0.334. Bar graph presented as mean ± SD, '}[panel]
        row = re.search(re.escape(key)+pat,region)
    if not row:
        raise ValueError('cannot locate '+panel)
    numbers = row.groups()
    return numbers[::2], numbers[1::2]


def evaluate(text,supp):
    panels = {}
    for key,(p,low,high,dots) in PANELS.items():
        mu,sd = summaries(text,supp,key)
        counts = list(product(range(low,high+1),repeat=3))
        results = [audit(mu,sd,n) for n in counts]
        panels[key] = dict(means=mu,sd=sd,reported=p,caption_grid=results,
                           center=match(results,p,False),bounded=match(results,p,True))
        if dots:
            check = audit(mu,sd,dots)
            panels[key]['visual'] = dict(**check,within_caption=dots in counts,
                                        compatible=match([check],p,True))
    metrics = {}
    for bounded,name in [(False,'center'),(True,'bounded')]:
        # Mismatched labels probe how permissive the test can be.
        # They are stress tests, not independently verified negative labels.
        checks = [match(r['caption_grid'],s['reported'],bounded)
                  for r in panels.values() for s in panels.values()
                  if r['reported']!=s['reported']]
        metrics[name] = dict(own=sum(r[name] for r in panels.values()),total=len(panels),
                             reassigned=sum(checks),reassigned_total=len(checks))
    return dict(panels=panels,metrics=metrics)


def main(article, pdf, dest):
    if tuple(sha256(f.read_bytes()).hexdigest() for f in (article,pdf)) != HASHES:
        raise ValueError('use the original PMC text and supplement')
    with fitz.open(pdf) as doc:
        supp = ' '.join(' '.join(doc[i].get_text() for i in [6,7]).split())
    out = evaluate(' '.join(article.read_text('utf8').split()),supp)
    out.update(hashes=HASHES,python=sys.version.split()[0],pymupdf=fitz.VersionBind)
    dest.write_text(json.dumps(out,indent=2,allow_nan=False)+'\n',encoding='utf8')
    print(out['metrics'])
    for key,r in out['panels'].items():
        print(key,r['reported'],r['center'],r['bounded'],r.get('visual',''))


if __name__ == '__main__':
    main(*map(Path,sys.argv[1:]))
