"""Reconstruct genotype, diagnosis and interaction tests in Zhao et al. (2020).

Usage: python algo35_organoid_ancova_20261228_140625.py SOURCE.xlsx SUPPLEMENT.pdf OUTPUT.json
The inputs are the original MOESM6 and MOESM1 files for PMC7608683.
Only aggregated diagnostics leave the analysis function. No network requests.
"""
import hashlib
import json
from pathlib import Path
import re
import sys

import fitz
import numpy as np
import openpyxl
import scipy
from scipy.stats import f, pearsonr, spearmanr, t

BOOK = '86586828f81c88e5fe199b993652f8f34f7767165375d80af33d5d2cb0546ad6'
SUPP = 'ab085ed2e07e76af4ddec24b6c7ac167985a6553e2de24c30d0766a63c6b8ce9'
# Published genotype, AD, interaction tests. Decimal places matter.
TARGET = {
    'S4D_week4': ('0.0249', '0.0139', '0.9253'),
    'S4D_week8': ('0.0801', '0.0249', '0.4763'),
    '5A_RIPA': ('0.0322', '0.3691', '0.4301'),
    '5B_FA': ('0.641', '0.0244', '0.4023'),
}


def key(label):
    # Table 1 has mc0192 where the source data have mc192.
    return re.sub('^mc0+', 'mc', label.strip().lower())


def inputs(book, supplement):
    for p, sha in ((book, BOOK), (supplement, SUPP)):
        if hashlib.sha256(p.read_bytes()).hexdigest() != sha:
            raise ValueError('Unexpected input bytes for ' + p.name)
    with fitz.open(supplement) as doc:
        raw = ' '.join(doc[11].get_text().split())
    rows = re.findall(r'(Con|AD) E([34])_\d+ (\S+) ([\d.]+) ([MF]) \S+ (Fibroblasts|PBMCs)', raw)
    meta = {}
    for status, iso, label, age, sex, tissue in rows:
        group = status + '-E' + iso
        meta[key(label)] = (group, int(iso == '4'), int(status == 'AD'),
                            float(age), int(sex == 'M'), int(tissue == 'PBMCs'))
    if len(rows) != 20 or len(meta) != 20:
        raise ValueError('Expected 20 uniquely labeled donor lines')
    w = openpyxl.load_workbook(book, data_only=True, read_only=True)
    panels = {name: {} for name in TARGET}

    def put(panel, group, label, value):
        k = key(label)
        if k in panels[panel] or group != meta[k][0] or not isinstance(value, (int, float)):
            raise ValueError('Invalid line or discordant group in ' + panel)
        panels[panel][k] = float(value)

    for group, label, week4, week8 in w['Fig.S4D'].iter_rows(
            min_row=2, max_row=21, max_col=4, values_only=True):
        if group:
            current = group
        put('S4D_week4', current, label, week4)
        put('S4D_week8', current, label, week8)
    for sheet, panel in [('Fig.5A', '5A_RIPA'), ('Fig.5B', '5B_FA')]:
        data = list(w[sheet].iter_rows(min_row=2, max_row=7, max_col=13, values_only=True))
        for c in (2, 5, 8, 11):
            for r in data[1:]:
                put(panel, data[0][c], r[c], r[c+1])
    w.close()
    if any(set(values) != set(meta) for values in panels.values()):
        raise ValueError('Missing line in one or more panels')
    keys = sorted(meta)
    cov = np.array([meta[k][1:] for k in keys], dtype=float)
    return cov, {name: np.array([vals[k] for k in keys]) for name, vals in panels.items()}


def fit(x, y):
    # Solve by QR without forming normal equations. Two-sided coefficient
    # tests equal the one-degree-of-freedom partial F tests.
    df = len(y) - x.shape[1]
    if df < 1 or np.linalg.matrix_rank(x) != x.shape[1]:
        raise ValueError('Insufficient residual degrees of freedom or aliased columns')
    q, r = np.linalg.qr(x, mode='reduced')
    b = np.linalg.solve(r, q.T @ y)
    err = y - x @ b
    se = np.linalg.norm(np.linalg.inv(r), axis=1) * np.sqrt(err @ err / df)
    return b[1:4], se[1:4], df


def evaluate(x, panels):
    errors, hits, results = [], [], {}
    for name, y in panels.items():
        b, se, df = fit(x, y)
        p = 2 * t.sf(abs(b / se), df)
        # Independent SVD fits with each 1-df term removed in turn.
        def rss(a):
            residual = y - a @ np.linalg.lstsq(a, y, rcond=None)[0]
            return float(residual @ residual)
        full = rss(x)
        partial = [f.sf((rss(np.delete(x, j, axis=1))-full)*df/full, 1, df)
                   for j in (1, 2, 3)]
        if not np.allclose(p, partial, rtol=1e-9, atol=1e-11):
            raise ArithmeticError('QR t and nested-model F tests disagree')
        delta = se[0] * t.ppf(0.975, df)
        loo = [fit(np.delete(x, i, axis=0), np.delete(y, i))[0][0] for i in range(len(y))]
        matched = []
        for test, printed in zip(p, TARGET[name]):
            error = abs(float(test) - float(printed))
            errors.append(error)
            matched.append(error <= 0.5 * 10**-len(printed.split('.')[1]))
        hits.extend(matched)
        results[name] = dict(df=df, p=p.tolist(), match=matched, genotype=b[0],
                             interval95=[b[0]-delta, b[0]+delta],
                             delete_one_range=[min(loo), max(loo)])
    return dict(matches=sum(hits), tests=len(hits), mae=sum(errors)/len(errors), results=results)


def correlations(book):
    # Publisher PDF p. 7, Fig. 5c-h. Preserve the extra digit of 5f.
    reference = {'C': ('0.4857', '0.0299'), 'D': ('0.4730', '0.0349'),
                 'E': ('0.1248', '0.6010'), 'F': ('0.09774', '0.6818'),
                 'G': ('0.6451', '0.0021'), 'H': ('0.6496', '0.0019')}
    w = openpyxl.load_workbook(book, data_only=True, read_only=True)
    columns, report = {}, {}
    for panel in 'AB':
        rows = list(w['Fig.5'+panel].iter_rows(min_row=3, max_row=7,
                                               max_col=13, values_only=True))
        columns[panel] = {key(r[c]): r[c+1] for r in rows for c in (2, 5, 8, 11)}
    pairs = {}
    for panel in reference:
        rows = list(w['Fig.5'+panel].iter_rows(min_row=3, max_row=22,
                                               min_col=2, max_col=4, values_only=True))
        if len(rows) != 20 or len({key(r[0]) for r in rows}) != 20:
            raise ValueError('Expected 20 pairs in ' + panel)
        if panel in 'CDEF':
            original = columns['B' if panel == 'D' else 'A']
            if any(original[key(k)] != v for k, v, _ in rows):
                raise ValueError('Different ApoE readings in ' + panel)
        pairs[panel] = list(zip(*[r[1:] for r in rows]))
    w.close()
    for method in (pearsonr, spearmanr):
        hits, estimates, err = [], {}, []
        for panel, (x, y) in pairs.items():
            result = method(x, y)
            estimates[panel] = [float(result.statistic), float(result.pvalue)]
            errors = [abs(a-float(b)) for a, b in zip(estimates[panel], reference[panel])]
            hits.append(all(e <= 0.5 * 10**-len(b.split('.')[1])
                            for e, b in zip(errors, reference[panel])))
            err.extend(errors)
        report[method.__name__] = dict(pairs_matching=sum(hits), mae=sum(err)/len(err),
                                       values=estimates)
    return dict(reference=reference, comparisons=report)


def run(book, supplement, out):
    meta, panels = inputs(book, supplement)
    g, d, age, sex, pbmc = meta.T
    # +/- 0.5 coding gives each diagnosis equal weight in the genotype contrast.
    g, d = g - .5, d - .5
    x = np.column_stack((np.ones(len(g)), g, d, g*d))
    adjusted = np.column_stack((x, age - age.mean(), sex, pbmc))
    report = dict(source_sha256=BOOK, supplement_sha256=SUPP, n=len(g), targets=TARGET,
                  versions=[sys.version.split()[0], fitz.VersionBind, openpyxl.__version__,
                            np.__version__, scipy.__version__],
                  unadjusted=evaluate(x, panels), adjusted=evaluate(adjusted, panels),
                  figure5=correlations(book))
    out.write_text(json.dumps(report, indent=2, allow_nan=False) + '\n', encoding='utf-8')


if __name__ == '__main__':
    run(*(Path(p) for p in sys.argv[1:]))
