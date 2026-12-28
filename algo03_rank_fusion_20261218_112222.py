"""Compare four rank fusion configurations on saved scholarly-search rankings."""

import argparse
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
from statistics import median


CHANNELS = ("baseline_search_rrf", "baseline_medcpt", "new_multi_query_medcpt_rrf")
WEIGHTS = (2, 1, 1)
MAX_RANK = 10
MISSING = MAX_RANK + 1


def fuse(rankings):
    positions = [{url: rank for rank, url in enumerate(ranking, 1)} for ranking in rankings]
    candidates = list(dict.fromkeys(url for ranking in rankings for url in ranking))
    ranks = {url: tuple(position.get(url, MISSING) for position in positions) for url in candidates}

    def sorted_by(score):
        return sorted(candidates, key=lambda url: (-score(url), ranks[url][0], url))

    def weighted_reciprocal(url):
        return sum(weight / (10 + rank) for weight, rank in zip(WEIGHTS, ranks[url]) if rank != MISSING)

    pairwise = dict.fromkeys(candidates, 0)
    for first, second in combinations(candidates, 2):
        margin = sum((a < b) - (b < a) for a, b in zip(ranks[first], ranks[second]))
        if margin:
            pairwise[first] += 1 if margin > 0 else -1
            pairwise[second] -= 1 if margin > 0 else -1

    return {
        "weighted_rrf_k10": sorted_by(weighted_reciprocal),
        "borda_top10": sorted_by(lambda url: sum(MISSING - rank for rank in ranks[url])),
        "median_rank": sorted_by(lambda url: -median(ranks[url])),
        "copeland_pairwise": sorted_by(pairwise.__getitem__),
    }


def evaluate(report):
    evaluated = {}
    for hypothesis, pool in report["results"].items():
        rankings = [pool["rankings"][channel]["top_10"] for channel in CHANNELS]
        labels = {}
        for ranking in rankings:
            for row in ranking:
                url = row["url"]
                label = row["known_relevant"]
                if labels.setdefault(url, label) != label:
                    raise ValueError(f"Conflicting known-paper labels for {url}")
        ordered = [[row["url"] for row in ranking] for ranking in rankings]
        evaluated[hypothesis] = {
            "pool_size": pool["pool_size"],
            "known_positive_in_pool": pool["known_positive_in_pool"],
            "candidate_union_size": len(labels),
            "rankings": {
                method: {
                    "known_hits_at_5": sum(labels[url] for url in ranking[:5]),
                    "known_hits_at_10": sum(labels[url] for url in ranking[:10]),
                    "top_10": ranking[:10],
                }
                for method, ranking in {**dict(zip(CHANNELS, ordered)), **fuse(ordered)}.items()
            },
        }
    return evaluated


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, nargs="+", required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    inputs = {}
    for path in args.input:
        raw = path.read_bytes()
        report = json.loads(raw.decode("utf-8-sig"))
        inputs[path.name] = {
            "sha256": sha256(raw).hexdigest(),
            "upstream_model": report["model"],
            "upstream_dataset_sha256": report["dataset_sha256"],
            "results": evaluate(report),
        }
    result = {
        "interpretation": "Retrospective recovery of known papers. Other papers are unjudged.",
        "settings": {"depth": MAX_RANK, "missing_rank": MISSING, "channels": CHANNELS, "weighted_rrf_weights": WEIGHTS, "weighted_rrf_k": 10},
        "inputs": inputs,
    }
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
