"""Run four new retrieval configurations against the frozen H2/H5 pilot pool."""

import argparse
from collections import Counter
from hashlib import sha256
import json
from math import log1p
from pathlib import Path
import re
import sys

SCRIPT_DIR = Path(__file__).resolve().parent
REPO = SCRIPT_DIR.parent if SCRIPT_DIR.name == ".mec-work" else SCRIPT_DIR
sys.path.insert(0, str(REPO))

from algo01_medcpt_reranking_20261216_134557 import ranking_summary, reciprocal_rank, score_pairs


WORK = REPO / ".mec-work"
DATA = WORK / "retrieval-pilot-20261216.json"
MODEL = WORK / "medcpt-71caf65"
OUTPUT = WORK / "20261217-four-rank-results.json"
ASPECTS = {
    "H2": (
        "ApoE4 compared with ApoE3 changes ARF6-dependent trafficking, endocytosis or recycling of ABCA1 in human isogenic astrocytes.",
        "ApoE4 compared with ApoE3 changes transferrin uptake or receptor return to the cell surface in brain cells.",
    ),
    "H5": (
        "ApoE4 compared with ApoE3 changes cholesterol trafficking and lysosomal proteolysis in human astrocytes or microglia.",
        "Cholesterol depletion or efflux rescue in ApoE4 human brain cells restores lysosomal degradation, pH or autophagy.",
    ),
}
TOKEN = re.compile(r"[a-z]+\d*(?:[a-z]\d*)*|\d+(?:\.\d+)?", re.I)


def bm25(query, docs):
    frequencies = [Counter(TOKEN.findall(f"{d['title']} {d['snippet']}".lower())) for d in docs]
    lengths = [sum(terms.values()) for terms in frequencies]
    average = sum(lengths) / len(docs)
    relevance = {}
    for term in set(TOKEN.findall(query.lower())):
        containing = sum(term in terms for terms in frequencies)
        relevance[term] = log1p((len(docs) - containing + 0.5) / (containing + 0.5))
    return [
        sum(relevance[term] * frequency * 2.2 / (frequency + 1.2 * (0.25 + 0.75 * length / average))
            for term, frequency in terms.items() if term in relevance)
        for terms, length in zip(frequencies, lengths)
    ]


def indexes(scores):
    return sorted(range(len(scores)), key=lambda i: (-scores[i], i))


def reciprocal_fusion(*ranks):
    scores = [0.0] * len(ranks[0])
    for ranking in ranks:
        for rank, index in enumerate(ranking, 1):
            scores[index] += 1 / (60 + rank)
    return indexes(scores)


def rank_likelihood(ranking):
    result = [0.0] * len(ranking)
    for rank, index in enumerate(ranking, 1):
        result[index] = 1 - rank / (len(ranking) + 1)
    return result


def normalize(scores):
    low, high = min(scores), max(scores)
    if high == low:
        return [0.0] * len(scores)
    return [(score - low) / (high - low) for score in scores]


def convex_score_fusion(sparse, neural_queries):
    """Interpolate lexical and mean neurally scored query relevance."""
    lexical = normalize(sparse)
    neural = [normalize(scores) for scores in neural_queries]
    return indexes([
        0.5 * sparse_score + 0.5 * sum(semantic_scores) / len(neural)
        for sparse_score, semantic_scores in zip(lexical, zip(*neural))
    ])


def xquad(base, aspect_ranks):
    """Diversify the neural ranking with an equal prior over two aspects."""
    relevance = rank_likelihood(base)
    aspects = [rank_likelihood(ranking) for ranking in aspect_ranks]
    uncovered = [1.0] * len(aspects)
    chosen = []
    remaining = set(base)
    while remaining:
        best = max(remaining, key=lambda i: (
            0.5 * relevance[i]
            + 0.5 * sum(likelihood[i] * left for likelihood, left in zip(aspects, uncovered)) / len(aspects),
            -i,
        ))
        chosen.append(best)
        remaining.remove(best)
        uncovered = [left * (1 - likelihood[best]) for likelihood, left in zip(aspects, uncovered)]
    return chosen


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DATA)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    parser.add_argument("--model-dir", type=Path, default=MODEL)
    args = parser.parse_args()

    import torch
    from transformers import AutoModelForSequenceClassification, AutoTokenizer

    torch.set_num_threads(4)
    tokenizer = AutoTokenizer.from_pretrained(args.model_dir, local_files_only=True)
    model = AutoModelForSequenceClassification.from_pretrained(args.model_dir, local_files_only=True)
    model.eval()

    raw = args.input.read_bytes()
    data = json.loads(raw.decode("utf-8-sig"))
    report = {
        "dataset": args.input.name,
        "dataset_sha256": sha256(raw).hexdigest(),
        "interpretation": "Retrospective closed-pool known-positive counts. Unlabeled papers were not judged negative. Not competition scores.",
        "model": args.model_dir.name,
        "aspects": ASPECTS,
        "results": {},
    }
    for hypothesis, pool in data.items():
        docs = pool["documents"]
        query = pool["query"]
        query_channel = hypothesis + "b"
        original = sorted(
            (i for i, document in enumerate(docs) if query_channel in document["ranks"]),
            key=lambda i: docs[i]["ranks"][query_channel],
        )
        search = indexes([reciprocal_rank(document) for document in docs])
        sparse_scores = bm25(query, docs)
        sparse = indexes(sparse_scores)
        neural_scores = [score_pairs(q, docs, torch, tokenizer, model) for q in (query, *ASPECTS[hypothesis])]
        neural = [indexes(scores) for scores in neural_scores]
        rankings = {
            "baseline_single_query": original,
            "baseline_search_rrf": search,
            "baseline_medcpt": neural[0],
            "baseline_bm25": sparse,
            "new_sparse_neural_rrf": reciprocal_fusion(search, sparse, neural[0]),
            "new_multi_query_medcpt_rrf": reciprocal_fusion(*neural),
            "new_aspect_diversified_medcpt": xquad(neural[0], neural[1:]),
            "new_convex_sparse_multiquery_scores": convex_score_fusion(sparse_scores, neural_scores),
        }
        report["results"][hypothesis] = {
            "pool_size": len(docs),
            "known_papers": pool["knownLabels"],
            "known_positive_in_pool": sum(doc["relevant"] for doc in docs),
            "rankings": {name: ranking_summary([docs[i] for i in ranking]) for name, ranking in rankings.items()},
        }
        for name, result in report["results"][hypothesis]["rankings"].items():
            print(hypothesis, name, result["known_hits_at_5"], result["known_hits_at_10"], flush=True)
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
