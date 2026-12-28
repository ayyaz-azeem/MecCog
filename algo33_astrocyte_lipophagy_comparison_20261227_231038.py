"""Reconcile astrocyte lipophagy source data across backgrounds and units.

python algo33_astrocyte_lipophagy_comparison_20261227_231038.py 41467_2026_76565_MOESM6_ESM.xlsx report.json
Source: https://doi.org/10.1038/s41467-026-76565-6
Data rows are technical observations unless the source identifies otherwise.
The P calculations are checks of reported statistics, not new biological tests.
"""
from pathlib import Path
from statistics import mean, median
import hashlib
import json
import sys

import openpyxl
import scipy
from scipy.stats import ttest_ind, tukey_hsd

EXPECTED = 'b2c21e787d74041f67a8ccee90a14ac83679dd8596948120fd357d2434473ceb'
# Fig. 5 caption values and their printed precision. The supplement is not
# used to choose tests, tune thresholds, or infer a numerical P from stars.
TARGETS = {'5C_2': '0.000006', '5C_3': '0.000038', '5F_2': '0.004',
           '5L_2': '0.025', '5N_2': '0.012', '5P_2': '0.050', '5R_2': '0.0069'}
# Panel, comparator, corresponding replication panel in a second background.
PAIRS = [('5C', 3, 'S7B'), ('5C', 2, 'S7B'), ('5F', 2, 'S7H'),
         ('5L', 2, 'S8O'), ('5N', 2, 'S8P')]


def arms(sheet):
    rows = list(sheet.iter_rows(values_only=True))
    h = next(i for i, r in enumerate(rows) if 'APOE4' in r)
    cols = {int(s[-1]):j for j, s in enumerate(rows[h])
            if s in ('APOE2','APOE3','APOE4')}
    assert set(cols) == ({2,3,4} if sheet.title in ('5C','S7B') else {2,4})
    # Percent retained is stored as a fraction in 5F and on a 0–100 scale
    # in S7H. Fig. 5F and the S7H axis determine the conversion, not a cutoff.
    factor = 100 if sheet.title == '5F' else 1
    out = {g:[] for g in cols}
    group = None
    for i, row in enumerate(rows[h+1:], h+2):
        if isinstance(row[1], str) and row[1].startswith('Exp'):
            group = row[1]
        for g, col in cols.items():
            v = row[col]
            if v is None:
                continue
            if not isinstance(v, (int,float)):
                raise ValueError((sheet.title,i,col))
            if sheet.title in ('5F','S7H') and not group:
                raise ValueError('Missing experiment header')
            out[g].append((group, factor*v, chr(65+col)+str(i)))
    return out


def checks(groups, comp):
    labels = sorted(groups)
    data = {g:[v for _,v,_ in group] for g,group in groups.items()}
    a,b = data[4],data[comp]
    pooled = float(ttest_ind(a,b,equal_var=True).pvalue)
    welch = float(ttest_ind(a,b,equal_var=False).pvalue)
    if len(labels) == 3:
        test = tukey_hsd(*(data[g] for g in labels))
        declared = float(test.pvalue[labels.index(4),labels.index(comp)])
    else:
        declared = pooled
    summary = {}
    for g in (4,comp):
        rows = groups[g]
        blocks = {}
        for tag,v,_ in rows:
            if tag is not None:
                blocks.setdefault(tag,[]).append(v)
        summary[g] = dict(n=len(rows), first=rows[0][2], last=rows[-1][2],
                          mean=mean(data[g]), median=median(data[g]),
                          block_n={k:len(v) for k,v in blocks.items()},
                          block_means={k:mean(v) for k,v in blocks.items()})
    result = dict(arms=summary, difference=mean(a)-mean(b), ratio=mean(a)/mean(b),
                  median_difference=median(a)-median(b),
                  p_checks=dict(pooled=pooled,welch=welch,caption_design=declared))
    if summary[4]['block_means']:
        # No assumption of pairing across arms. Drop any one block from one arm.
        x,y = (list(summary[g]['block_means'].values()) for g in (4,comp))
        delta = [mean(x[:i]+x[i+1:])-mean(y) for i in range(len(x))]
        delta += [mean(x)-mean(y[:i]+y[i+1:]) for i in range(len(y))]
        result.update(equal_experiment=[mean(x),mean(y)],
                      one_experiment_out=[min(delta),max(delta)])
    return result


def run(path, output):
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    if digest != EXPECTED:
        raise ValueError('Source revision changed. Recheck labels and units.')
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    try:
        tables = {k:arms(wb[k]) for k in ['5C','5F','5L','5N','5P','5R',
                                          'S7B','S7H','S8O','S8P']}
    finally:
        wb.close()
    results = {f'{k}_{c}':checks(groups,c) for k,groups in tables.items()
               for c in groups if c != 4}
    scores = {}
    for method in ['pooled','welch','caption_design']:
        errors = {k:abs(results[k]['p_checks'][method]-float(v))
                  for k,v in TARGETS.items()}
        exact = [k for k,v in TARGETS.items()
                 if errors[k] <= 0.5*10**(-len(v.split('.')[1]))]
        scores[method] = dict(n=len(errors), within_rounding=exact,
                              mean_absolute_error=mean(errors.values()))
    replication = {}
    for k,c,other in PAIRS:
        a,b = results[f'{k}_{c}'],results[f'{other}_{c}']
        replication[f'{k}_{c}'] = dict(second=other,
            same_mean_direction=a['difference']*b['difference']>0,
            same_median_direction=a['median_difference']*b['median_difference']>0)
    report = dict(source_sha256=digest, python=sys.version, scipy=scipy.__version__,
        openpyxl=openpyxl.__version__, targets=TARGETS, scores=scores,
        results=results, replication=replication,
        limits='Retrospective check. Different backgrounds, correlated comparisons, '
               'few experiment blocks. No new P values for the submission.')
    output.write_text(json.dumps(report,indent=2),encoding='utf8')
    print(scores)
    print(replication)
    for k,v in results.items():
        print(k,[(a['n'],round(a['mean'],6),a['first'],a['last']) for a in v['arms'].values()],
              round(v['ratio'],5),round(v['p_checks']['caption_design'],8),
              v.get('equal_experiment',''), v.get('one_experiment_out',''))


if __name__ == '__main__':
    run(Path(sys.argv[1]),Path(sys.argv[2]))
