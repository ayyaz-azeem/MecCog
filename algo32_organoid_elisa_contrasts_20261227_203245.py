"""Check human cerebral organoid ELISA contrasts against the public source data.

python algo32_organoid_elisa_contrasts_20261227_203245.py 41467_2020_19264_MOESM6_ESM.xlsx results.json
Source: https://doi.org/10.1038/s41467-020-19264-0
Uses the figure 7 caption for evaluation only. Never estimates an ANCOVA P
from unadjusted means. The analysis unit for figure 7 is a pool of organoids.
"""
import hashlib
import itertools
import json
import math
import sys
from pathlib import Path
from statistics import mean, median
import openpyxl
import scipy
from scipy.stats import mannwhitneyu

DIGEST = '86586828f81c88e5fe199b993652f8f34f7767165375d80af33d5d2cb0546ad6'
# Reported values transcribed independently of the calculations below.
CAPTION = {'C': .0043, 'D': .0043, 'E': .0152, 'H': .0411, 'J1': .0152,
           'J2': .0411, 'K': .0152, 'L': .0022, 'M': .0022}


def exact(x, y):
    """Two-sided rank sum by complete enumeration, using doubled midranks."""
    z = x + y
    ranks = [1 + sum((a < v) + (a <= v) for a in z) for v in z]
    midpoint = len(x) * (len(z) + 1)
    threshold = abs(sum(ranks[:len(x)]) - midpoint)
    hits = sum(abs(sum(c) - midpoint) >= threshold
               for c in itertools.combinations(ranks, len(x)))
    total = math.comb(len(z), len(x))
    return dict(p=hits / total, extreme=hits, allocations=total)


def effects(e4, e3):
    # Delete one observation at a time, never a fictitious pair across groups.
    changes = [mean(e4[:i] + e4[i+1:]) - mean(e3) for i in range(len(e4))]
    changes += [mean(e4) - mean(e3[:i] + e3[i+1:]) for i in range(len(e3))]
    return dict(n=[len(e4), len(e3)], means=[mean(e4), mean(e3)],
                median_difference=median(e4)-median(e3),
                ratio=mean(e4)/mean(e3), difference=mean(e4)-mean(e3),
                deletion_range=[min(changes), max(changes)])


def panel5(w, name):
    """Require the same donor-line mapping in the ELISA and correlation sheets."""
    rows = list(w['Fig.5'+name].values)
    other = 'C' if name == 'A' else 'D'
    check = list(w['Fig.5'+other].values)
    marker = 'RIPA' if name == 'A' else 'FA'
    assert marker in rows[0][1] and marker in check[1][2]
    mirror = {r[1]:r[2] for r in check[2:]}
    seen, groups = set(), {}
    for j in [2, 5, 8, 11]:
        label = rows[1][j]
        current = []
        for r in rows[2:]:
            key, value = r[j:j+2]
            assert key not in seen and math.isclose(value, mirror[key], abs_tol=1e-5)
            seen.add(key)
            current.append(value)
        groups[label] = current
    assert len(seen) == len(mirror) == 20
    result = {status:effects(groups[status+'-E4'], groups[status+'-E3'])
              for status in ('Con','AD')}
    result['matched_lines'] = len(seen)
    result['pooled_descriptive'] = effects(groups['Con-E4']+groups['AD-E4'],
                                           groups['Con-E3']+groups['AD-E3'])
    return result


def panel7(w):
    # Header lookup accommodates shifted columns and the two blots in J.
    tests = {}
    for name in 'CDEFGHJKLM':
        rows = list(w['Fig.7'+name].values)
        starts = [i for i, key in enumerate(rows[1]) if key == 'AD-E4/4']
        assert len(starts) == (2 if name == 'J' else 1)
        for index, j in enumerate(starts, 1):
            assert rows[1][j+1] == 'Iso-E3/3'
            a, b = [[r[k] for r in rows[2:] if isinstance(r[k], (int, float))]
                    for k in (j, j+1)]
            assert len(a) == len(b) == 6
            key = name + str(index) if len(starts) > 1 else name
            tests[key] = dict(columns=[chr(65+j), chr(66+j)], **effects(a, b),
                              enumeration=exact(a, b),
                              **{method:float(mannwhitneyu(a, b, alternative='two-sided',
                                  method=method).pvalue) for method in ('auto','asymptotic')})
    return tests


def run(source, output):
    digest = hashlib.sha256(source.read_bytes()).hexdigest()
    if digest != DIGEST:
        raise ValueError('Unexpected source file. Recheck figure labels before use.')
    w = openpyxl.load_workbook(source, read_only=True, data_only=True)
    try:
        broad = {k:panel5(w, k) for k in 'AB'}
        tests = panel7(w)
    finally:
        w.close()
    summary = {}
    for tag in ['auto','asymptotic','enumeration']:
        diffs = {}
        for key, target in CAPTION.items():
            v = tests[key][tag]
            if tag == 'enumeration':
                v = v['p']
            diffs[key] = abs(v-target)
        summary[tag] = dict(n=len(diffs), agree4=sum(d < .00005 for d in diffs.values()),
                            mean_absolute_error=mean(diffs.values()), errors=diffs)
    report = dict(source_sha256=digest, python=sys.version, openpyxl=openpyxl.__version__,
                  scipy=scipy.__version__, fig5=broad, fig7=tests, caption=CAPTION,
                  score=summary, order='E4 then E3', notes='Retrospective numerical checks. '
                  'The two fig. 5 views reuse the same lines. Unreported P values stay '
                  'unreported. Pool-level tests do not establish between-donor effects.')
    output.write_text(json.dumps(report, indent=2), encoding='utf8')
    print('5', broad)
    print('7', {k:tests[k] for k in 'GH'})
    print('Caption agreement', summary)


if __name__ == '__main__':
    run(Path(sys.argv[1]), Path(sys.argv[2]))
