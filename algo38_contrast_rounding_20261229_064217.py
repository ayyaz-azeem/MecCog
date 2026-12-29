"""Audit printed percentage contrasts in JBC 110479, using exact rounding intervals.

Run with PMC12357307.1.txt and a destination JSON filename. Only aggregate
numbers are used. A feasible permutation is a discrepancy flag, not a correction.
"""
import hashlib
from itertools import permutations
import json
from pathlib import Path
import re
import sys
from fractions import Fraction as Q
from statistics import mean

DIGEST = 'af27c6ed09f6118c216af2a1f0e2519f80854d7b1860aade8223478246f8a2e0'
# Caption reading order, panel, comparator, test group. The source prints
# EKO for one KO comparison and omits "KO =" in the panel 6J means.
KEYS = [('1I', 'E3', 'E4'), ('4G', 'E3', 'E4'), ('4H', 'E3', 'KO'),
        ('4H', 'E3', 'E4'), ('4J', 'E3', 'E4'), ('4K', 'E3', 'E4'),
        ('5M', 'KO', 'E4'), ('5M', 'E3', 'E4'), ('6C', 'E3', 'KO'),
        ('6J', 'E3', 'E4'), ('6J', 'KO', 'E4')]


def span(token):
    step = Q(1, 2 * 10**len(token.partition('.')[2]))
    return Q(token)-step, Q(token)+step


def percent(x, y, symmetric=True):
    return 100*abs(y-x)/((x+y)/2 if symmetric else x)


def feasible(a, b, printed, symmetric=True):
    lo, hi = span(a)
    lower, upper = span(b)
    if min(lo, lower) <= 0:
        raise ValueError('Only positive measurements are supported')
    # Positive ratios are monotone. Extremes lie at opposing corners
    # unless intervals overlap, in which case zero is also possible.
    extremes = [percent(lo,upper,symmetric),percent(hi,lower,symmetric)]
    if max(lo,lower) <= min(hi,upper):
        extremes.append(Q(0))
    left, right = span(printed)
    return (max(left,min(extremes)) <= min(right,max(extremes)),
            [float(min(extremes)),float(max(extremes))])


def extract(text):
    if 'Mean difference = difference/average.' not in text:
        raise ValueError('Recheck the statistical definition')
    values = list(re.finditer(r'(\d+(?:\.\d+)?)% mean difference', text))
    fields = {}
    for (panel, ref, test), m in zip(KEYS, values, strict=True):
        if re.findall(r'Figure (\d) ', text[:m.start()])[-1] != panel[0]:
            raise ValueError('Figure changed')
        triplet = re.search(r'\b'+panel[1]+r': (?:KO = )?([\d.]+) ± [\d.]+, E3 = ([\d.]+) ± [\d.]+, E4 (?:= )?([\d.]+) ±',
                            text[m.end():m.end()+600])
        if not triplet:
            raise ValueError('Missing means in '+panel)
        means = dict(zip(('KO','E3','E4'),triplet.groups()))
        fields.setdefault(panel,[]).append((ref,test,means[ref],means[test],m[1]))
    return fields


def audit(text):
    rows, checks = [], {}
    for panel, entries in extract(text).items():
        for ref,test,a,b,p in entries:
            fits, bounds = feasible(a,b,p)
            baseline, _ = feasible(a,b,p,False)
            sym = float(percent(Q(a),Q(b)))
            rows.append(dict(panel=panel, reference=ref, other=test, printed=p,
                             reference_mean=a, other_mean=b, symmetric=sym,
                             signed_relative=float(100*(Q(b)-Q(a))/Q(a)),
                             compatible=fits, relative_compatible=baseline,
                             symmetric_bounds=bounds, point_match=span(p)[0] <= percent(Q(a),Q(b)) <= span(p)[1]))
        if len(entries)>1:
            # Reassign only effect magnitudes within one panel. Retain the
            # published P and group labels. No pairing is inferred across panels.
            choices = []
            for perm in permutations([row[-1] for row in entries]):
                ok = [feasible(row[2],row[3],value)[0] for row,value in zip(entries,perm)]
                choices.append(dict(assignment=perm, compatible_count=sum(ok)))
            checks[panel] = choices
    metrics = {field: sum(r[field] for r in rows) for field in ('compatible','relative_compatible','point_match')}
    for name in ('symmetric','signed_relative'):
        metrics[name+'_mae'] = mean(abs(abs(r[name])-float(r['printed'])) for r in rows)
    return dict(python=sys.version.split()[0], sha256=DIGEST, contrasts=rows,
                within_panel=checks, metrics=metrics)


if __name__ == '__main__':
    src, dest = map(Path,sys.argv[1:])
    data = src.read_bytes()
    if hashlib.sha256(data).hexdigest() != DIGEST:
        raise ValueError('Expected original PMC text')
    out = audit(data.decode('utf8'))
    dest.write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
    print(out['metrics'], out['within_panel'])
    for row in out['contrasts']:
        print(row['panel'],row['printed'],round(row['symmetric'],3),row['compatible'],
              [round(x,3) for x in row['symmetric_bounds']], round(row['signed_relative'],2))
