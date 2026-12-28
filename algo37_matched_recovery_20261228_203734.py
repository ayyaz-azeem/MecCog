"""Verify matched controls and held-out recovery estimates, Xian et al. Fig. 6.

Usage: python SCRIPT elife-40048-fig6-data1.xlsx report.json
The source triplicates, never predictions, supply the reported measurements.
"""
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
from statistics import mean, median, stdev
import sys

import openpyxl

DIGEST = '90e7769c181e1427ca036c37bccdb088e8c0572ba588498b51114522a33d028a'
LABELS = ('C+R', 'E4+R', 'E4+R+EMD87580', 'R+scramble', 'E4+R+scramble',
          'E4+R+shNHE6(1)', 'E4+R+shNHE6(2)', 'E4+R+shNHE6(3)')
PANELS = {'Fig6C': 'ApoER2', 'Fig6D': 'GluN2B', 'Fig6E': 'GluA1', 'Fig6F': 'GluA2/3'}


def recovery(reference, exposed, restored):
    deficit = reference - exposed
    if deficit <= 0:
        raise ValueError('No positive deficit to normalize')
    return (restored - exposed) / deficit


def omit_one(samples):
    return [mean(samples[:i] + samples[i+1:]) for i in range(len(samples))]


def analyze(rows):
    if rows[0] != LABELS or len(rows) != 4:
        raise ValueError('Unexpected lane order or sample count')
    arms = list(zip(*rows[1:], strict=True))
    center = list(map(mean, arms))
    a, b, c, d, e, *kd = center
    results = []
    for k, value in enumerate(kd):
        # Independent omissions cover all possible row alignments across arms.
        triples = list(product(*(omit_one(arms[i]) for i in (3, 4, 5+k))))
        fractions = [recovery(*x) for x in triples]
        gains = [z-y for _, y, z in triples]
        results.append(dict(construct=k+1, gain_pp=value-e, fraction=recovery(d,e,value),
                            sensitivity_n=len(triples), min_gain_pp=min(gains),
                            max_gain_pp=max(gains), min_fraction=min(fractions),
                            max_fraction=max(fractions)))
    return dict(means=center, sem=[stdev(x)/len(x)**0.5 for x in arms],
                scramble_deficit_pp=d-e, drug_gain_pp=c-b, drug_fraction=recovery(a,b,c),
                contrasts=results)


def benchmark(data):
    # For each holdout, know the five control/drug measurements but hide
    # all three knockdown arms together. Do not split correlated constructs.
    errors = {}
    folds = {}
    for label, current in data.items():
        training = [v for key, v in data.items() if key != label]
        a, b, c, d, e = current['means'][:5]
        est = {
            'control': [a]*3,
            'matched_control': [d]*3,
            'drug_level': [c]*3,
            'drug_transfer': [e+recovery(a,b,c)*(d-e)]*3,
            'pooled_construct_level': [median(v['means'][5+j] for v in training) for j in range(3)],
            'matched_construct_transfer': [
                e + (d-e)*median(v['contrasts'][j]['fraction'] for v in training) for j in range(3)]
        }
        target = current['means'][5:]
        folds[label] = dict(predictions=est, observed=target)
        for method, prediction in est.items():
            errors.setdefault(method, []).extend(abs(x-y) for x,y in zip(prediction,target,strict=True))
    return dict(absolute_error_pp={key: mean(v) for key,v in errors.items()},
                folds=folds, held_out_means=3*len(data))


def main(path, dest):
    if sha256(path.read_bytes()).hexdigest() != DIGEST:
        raise ValueError('Different source workbook')
    book = openpyxl.load_workbook(path, read_only=True, data_only=True)
    try:
        data = {label: analyze(list(book[key].values)) for key,label in PANELS.items()}
    finally:
        book.close()
    report = dict(doi='10.7554/eLife.40048.015', sha256=DIGEST,
                  python=sys.version.split()[0], openpyxl=openpyxl.__version__,
                  panels=PANELS, lane_order=LABELS, measurements=data, benchmark=benchmark(data))
    dest.write_text(json.dumps(report, indent=2, allow_nan=False)+'\n', encoding='utf-8')
    print(report['benchmark']['absolute_error_pp'])
    for label,row in data.items():
        print(label, [round(x,2) for x in row['means']],
              'min gain after omissions', min(x['min_gain_pp'] for x in row['contrasts']))


if __name__ == '__main__':
    main(*map(Path, sys.argv[1:]))
