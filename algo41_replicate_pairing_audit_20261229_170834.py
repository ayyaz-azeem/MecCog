"""Reconcile the test scale and column pairing of Krogsaeter et al., S1E.

Usage: python <script> KAUP_A_2576613_SM9712.xlsx results.json
Data: https://pmc-oa-opendata.s3.amazonaws.com/PMC12758178.1/KAUP_A_2576613_SM9712.xlsx
No fitted model. This checks arithmetic, not independence or biological replication.
"""
import hashlib
import json
import math
from itertools import permutations
from pathlib import Path
from statistics import mean
import sys

import numpy as np
import openpyxl
import scipy
from scipy.stats import ttest_ind, ttest_rel


def columns(table, fraction, treatment="Untreated"):
    out = {}
    for allele in ("3", "4", "-/-"):
        expected = ("HsAPOE" + allele, "Tagged", treatment, fraction)
        pos = [i for i in range(3, len(table[1]))
               if tuple(row[i] for row in table[1:5]) == expected]
        if len(pos) != 3:
            raise ValueError(f"Expected triplicates for {expected}")
        out[allele] = pos
    return out


def numeric(x):
    return isinstance(x, (int, float)) and math.isfinite(x)


def levels(row, pos, log_input):
    if row is None or not all(numeric(row[i]) for i in pos):
        return None
    samples = [2 ** row[i] if log_input else row[i] for i in pos]
    return samples if min(samples) > 0 else None


def evaluate(records):
    # Each label is the supplement's -log10(P), kept out of row alignment.
    x = np.array([r["e4"] for r in records])
    y = np.array([r["control"] for r in records])
    target = np.array([r["reported"] for r in records])
    other = np.array([r["symbol"] != "APOE" for r in records])
    if not other.any():
        raise ValueError("No non-APOE comparisons")
    all_tests = {}

    def measure(name, p):
        if not np.all(np.isfinite(p) & (p > 0) & (p <= 1)):
            raise ValueError(f"Undefined result for {name}")
        error = np.abs(-np.log10(p) - target)
        all_tests[name] = {
            "matches": int(np.sum(error[other] <= 1e-7)),
            "median_abs_error": float(np.median(error[other])),
            "max_abs_error": float(error[other].max()),
            "human_apoE": [float(p[i]) for i, r in enumerate(records)
                           if r["accession"] == "P02649"],
        }

    for scale, a, b in (("linear", x, y), ("log2", np.log2(x), np.log2(y))):
        for equal in (True, False):
            name = scale + ("_pooled" if equal else "_welch")
            measure(name, ttest_ind(a, b, axis=1, equal_var=equal,
                                    alternative="two-sided").pvalue)
        for order in permutations(range(3)):
            name = scale + "_paired_" + "".join(str(i + 1) for i in order)
            measure(name, ttest_rel(a, b[:, order], axis=1,
                                    alternative="two-sided").pvalue)
    focus = next(r for r in records if r["accession"] == "P02649")
    if len(all_tests["linear_paired_123"]["human_apoE"]) != 1:
        raise ValueError("Ambiguous human ApoE row")
    # Hold the variance model and measurement scale fixed, vary pairing only.
    paired = [v["human_apoE"][0] for k, v in all_tests.items()
              if k.startswith("linear_paired_")]
    return dict(non_APOE=int(other.sum()), methods=all_tests,
                human=dict(**focus, fold=2 ** focus["effect"],
                           published_p=10 ** -focus["reported"],
                           paired_range=[min(paired), max(paired)]))


def reconcile(a, d, e, f):
    tables = {"whole": columns(a, "Whole-cell"), "lyso": columns(d, "LysoIP")}
    lookup = {row[0]: row for row in a[6:]}
    if len(lookup) != len(a) - 6 or len(d) - 6 != len(e) - 4:
        raise ValueError("Unexpected accession duplication or table length")
    comparisons = {}
    for fraction in tables:
        for control in ("3", "-/-"):
            index = (1 if fraction == "whole" else 5) + (0 if control == "3" else 2)
            if e[3][index:index+2] != ("Log2(HsAPOE4:HsAPOE" + control + ")", "-Log10(P)"):
                raise ValueError("Check S1E contrast header")
            records = []
            for nr, (dr, er) in enumerate(zip(d[6:], e[4:], strict=True), start=5):
                symbol = str(dr[1]).upper()
                if symbol in ("", "NA", "NONE") or str(er[0]).upper() != symbol:
                    continue
                effect, reported = er[index:index+2]
                if not (numeric(effect) and numeric(reported)):
                    continue
                whole = fraction == "whole"
                row = lookup.get(dr[0]) if whole else dr
                x, y = [levels(row, tables[fraction][g], whole) for g in ("4", control)]
                if x is None or y is None:
                    continue
                if abs(math.log2(mean(x) / mean(y)) - effect) > 1e-6:
                    continue
                records.append(dict(accession=dr[0], symbol=symbol, E_row=nr,
                                    e4=x, control=y, effect=effect, reported=reported))
            key = fraction + ("_E3" if control == "3" else "_parent")
            comparisons[key] = dict(excluded_or_missing=len(e) - 4 - len(records),
                                    **evaluate(records))
    target = next(row for row in d[6:] if row[0] == "P02649")
    treated = columns(d, "LysoIP", "BafA1")
    baf = {g: levels(target, pos, False) for g, pos in treated.items()}
    if any(v is None for v in baf.values()):
        raise ValueError("Missing BafA1 value")
    # No new P value for this descriptive check. S1E is for untreated samples.
    quotient = comparisons["lyso_E3"]["human"]["fold"] / comparisons["whole_E3"]["human"]["fold"]
    entry, = [r for r in f[3:] if r[0] == "APOE"]
    return dict(comparisons=comparisons, columns_zero_based=tables,
                treated=dict(columns_zero_based=treated, values=baf,
                             E4_over_E3=mean(baf["4"]) / mean(baf["3"])),
                separate_metrics=dict(quotient_of_S1E_folds=quotient,
                                      log2_quotient=math.log2(quotient),
                                      S1F_APOE_E4_E3=entry[1]))


def main(source, output):
    book = openpyxl.load_workbook(source, read_only=True, data_only=True)
    try:
        result = reconcile(*(list(book[s].values) for s in "ADEF"))
    finally:
        book.close()
    result.update(doi="10.1080/15548627.2025.2576613", version=1,
                  input_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
                  script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  versions=dict(python=sys.version.split()[0], numpy=np.__version__,
                                scipy=scipy.__version__, openpyxl=openpyxl.__version__),
                  settings="Two-sided tests. Match log2 fold within 1e-6 before checking -log10(P) to 1e-7.",
                  limits="Retrospective. APOE inspected first, excluded from method counts. "
                         "Same-study reference values. Agreement does not establish pairing validity, "
                         "specificity for human protein, aggregation, or causality.")
    output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n", encoding="utf8")
    for name, r in result["comparisons"].items():
        print(name, r["non_APOE"], {k: v["matches"] for k, v in r["methods"].items()})
        print(r["human"])


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("Supply the Table S1 XLSX input and a JSON output path.")
    main(Path(sys.argv[1]), Path(sys.argv[2]))
