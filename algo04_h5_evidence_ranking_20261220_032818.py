"""Evaluate four independent lexical and evidence-ranking techniques on frozen H5 pools."""

import argparse
from collections import Counter
from datetime import datetime, timedelta, timezone
from hashlib import sha256
from math import exp, log1p, log2, sqrt
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parent / ".mec-work"
POOLS = (
    ("retrieval-pilot-20261216.json", "20261217-four-rank-results.json"),
    ("h5-refresh-20261217-input.json", "h5-refresh-20261217-results.json"),
)
TOKEN = re.compile(r"[a-z][a-z0-9]*|\d+", re.I)
FACETS = {
    "human_model": r"\b(?:human|i?psc[s]?|isogenic|organoids?)\b",
    "brain_cell": r"\b(?:astrocyte\w*|microglia\w*|neuronal|neurons?|glia\w*)\b",
    "lipid": r"\b(?:lipid\w*|cholesterol\w*|lipoprotein\w*|fatty acids?|sterol\w*|oxysterol\w*)\b",
    "functional_outcome": r"\b(?:proteolys\w*|degrad\w*|acidifi\w*|autophag\w*|cathepsin\w*|ph|recycl\w*|trafficking|efflux|lysosomal function)\b",
    "intervention": r"\b(?:rescu\w*|inhibit\w*|cyclodextrin\w*|deplet\w*|dysregulat\w*|manipulat\w*|load\w*)\b",
}
BASELINES = ("baseline_search_rrf", "baseline_medcpt", "new_multi_query_medcpt_rrf")


def terms(text):
    return Counter(TOKEN.findall(text.lower()))


def parts(document):
    return [terms(document["title"]), terms(document["snippet"])]


def order(scores, priors):
    return sorted(range(len(scores)), key=lambda i: (-scores[i], -priors[i], i))


def scale(values):
    minimum, maximum = min(values), max(values)
    if maximum == minimum:
        return [0.5] * len(values)
    return [(v - minimum) / (maximum - minimum) for v in values]


def frequency_weights(parts_by_document):
    df = Counter(word for title, snippet in parts_by_document for word in title.keys() | snippet.keys())
    size = len(parts_by_document)
    return {word: log1p((size - value + 0.5) / (value + 0.5)) for word, value in df.items()}


def bm25f(query, documents, idf):
    mean_lengths = [max(1, sum(sum(d[f].values()) for d in documents) / len(documents)) for f in range(2)]
    query_terms = set(terms(query)) & idf.keys()
    results = []
    for document in documents:
        normalizers = [0.25 + 0.75 * sum(counts.values()) / avg
                       for counts, avg in zip(document, mean_lengths)]
        frequencies = (sum(weight * field.get(term, 0) / divisor
                           for weight, field, divisor in zip((2, 1), document, normalizers))
                       for term in sorted(query_terms))
        results.append(sum(idf[term] * value * 2.2 / (value + 1.2)
                           for term, value in zip(sorted(query_terms), frequencies)))
    return results


def coverage(doc, prior):
    text = doc["title"] + " " + doc["snippet"]
    hits = {key: bool(re.search(expression, text, re.I)) for key, expression in FACETS.items()}
    isoform_pair = all(re.search(r"\b(?:apo\s*)?e" + digit + r"(?:\b|[/⁄])", text, re.I) for digit in ("4", "3"))
    model = (hits["human_model"] + hits["brain_cell"]) / 2
    lipid_and_function = hits["lipid"] and hits["functional_outcome"]
    facets = [isoform_pair, model, hits["lipid"], hits["functional_outcome"], hits["intervention"]]
    return 0.30 * prior + 0.55 * sum(facets) / len(facets) + 0.15 * (model * lipid_and_function)


def cosine_matrix(documents, idf):
    vectors = []
    for title, snippet in documents:
        weights = {word: (1 + log1p(count)) * idf[word] for word, count in (title + snippet).items()}
        norm = sqrt(sum(weight ** 2 for weight in weights.values()))
        vectors.append({word: val / norm for word, val in weights.items()} if norm else {})
    return [[sum(weight * second.get(word, 0) for word, weight in first.items())
             for second in vectors] for first in vectors]


def mmr(rel, similarity):
    chosen = []
    remaining = set(range(len(rel)))
    while remaining:
        best = max(remaining, key=lambda i: (
            0.75 * rel[i] - 0.25 * max((similarity[i][j] for j in chosen), default=0),
            rel[i], -i,
        ))
        chosen.append(best)
        remaining.remove(best)
    return chosen


def pagerank(rel, similarity):
    prior_raw = [exp(3 * score) for score in rel]
    prior = [value / sum(prior_raw) for value in prior_raw]
    transitions = []
    for i, row in enumerate(similarity):
        targets = [j for j in order(row, rel) if j != i and row[j] > 0][:4]
        mass = sum(row[j] for j in targets)
        transitions.append([(j, row[j] / mass) for j in targets])
    scores = prior
    for _ in range(30):
        updated = [0.35 * p for p in prior]
        for i, neighbors in enumerate(transitions):
            if not neighbors:
                neighbors = list(enumerate(prior))
            for j, fraction in neighbors:
                updated[j] += 0.65 * scores[i] * fraction
        scores = updated
    return order(scores, rel)


def evaluate(ordering, docs):
    top_10 = [docs[i] for i in ordering[:10]]
    top_5 = top_10[:5]
    return {
        "known_hits_at_5": sum(bool(d["relevant"]) for d in top_5),
        "known_hits_at_10": sum(bool(d["relevant"]) for d in top_10),
        "known_dcg_at_10": round(sum(bool(d["relevant"]) / log2(rank + 1)
                               for rank, d in enumerate(top_10, 1)), 6),
        "top_10": [{"title": d["title"], "url": d["url"], "known_positive": bool(d["relevant"])}
                   for d in top_10],
    }


def rank_pool(pool):
    docs = pool["documents"]
    sparse_parts = [parts(doc) for doc in docs]
    idf = frequency_weights(sparse_parts)
    raw_rrf = [sum(1 / (60 + r) for r in doc["ranks"].values()) for doc in docs]
    rrf = scale(raw_rrf)
    field = bm25f(pool["query"], sparse_parts, idf)
    balanced = [(lexical + prior) / 2 for lexical, prior in zip(scale(field), rrf)]
    similarity = cosine_matrix(sparse_parts, idf)
    return {
        "bm25f": order(field, rrf),
        "evidence_facet_coverage": order([coverage(d, r) for d, r in zip(docs, rrf)], rrf),
        "lexical_mmr": mmr(balanced, similarity),
        "query_seeded_lexical_pagerank": pagerank(balanced, similarity),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fresh-input", type=Path, help="An H5 title/snippet pool to rank without consulting any labels.")
    parser.add_argument("--pool-dir", type=Path, default=ROOT, help="Directory of frozen pools and prior results.")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    now = datetime.now(timezone.utc)
    report = {
        "run": "H5 evidence retrieval ranking",
        "run_at_utc": now.isoformat(),
        "run_at_pkt": now.astimezone(timezone(timedelta(hours=5))).isoformat(),
        "methodology": "Closed-pool ranking of saved public titles and snippets. Labels are known-positive recovery markers; all other records are unjudged. Settings were fixed before inspecting outcomes. Two snapshots overlap.",
        "settings": {
            "bm25f": {"k1": 1.2, "b": 0.75, "title_weight": 2, "snippet_weight": 1},
            "coverage": {"rrf_prior_weight": 0.30, "facet_fraction_weight": 0.55, "joint_model_lipid_function_weight": 0.15, "facet_expressions": FACETS},
            "lexical_mmr": {"relevance_weight": 0.75, "similarity_weight": 0.25, "prior": "balanced BM25F and search RRF"},
            "lexical_graph": {"neighbors": 4, "damping": 0.65, "iterations": 30, "restart_logit_multiplier": 3, "prior": "balanced BM25F and search RRF"},
        },
        "inputs": {},
    }
    if args.fresh_input:
        raw = args.fresh_input.read_bytes()
        pool = json.loads(raw.decode("utf-8-sig"))["H5"]
        docs = pool["documents"]
        report["methodology"] = "Prospective closed-pool ranking. No relevance labels consulted."
        report["inputs"][args.fresh_input.name] = {
            "sha256": sha256(raw).hexdigest(),
            "size": len(docs),
            "rankings": {name: [{"title": docs[i]["title"], "url": docs[i]["url"]} for i in ranking[:10]]
                         for name, ranking in rank_pool(pool).items()},
        }
        args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return
    for filename, prior_name in POOLS:
        raw = (args.pool_dir / filename).read_bytes()
        pool = json.loads(raw.decode("utf-8-sig"))["H5"]
        prior_report = json.loads((args.pool_dir / prior_name).read_text(encoding="utf-8-sig"))
        checksum = sha256(raw).hexdigest()
        if checksum != prior_report["dataset_sha256"]:
            raise ValueError(f"Baseline provenance mismatch for {filename}")
        docs = pool["documents"]
        reviews = rank_pool(pool)
        url_to_index = {doc["url"]: i for i, doc in enumerate(docs)}
        previous = {
            method: [url_to_index[row["url"]]
                     for row in prior_report["results"]["H5"]["rankings"][method]["top_10"]]
            for method in BASELINES
        }
        results = {name: evaluate(ranking, docs) for name, ranking in {**previous, **reviews}.items()}
        report["inputs"][filename] = {
            "sha256": checksum,
            "source_baseline": prior_name,
            "size": len(docs),
            "labeled_positives_present": sum(bool(d["relevant"]) for d in docs),
            "rankings": results,
        }
        for method, metrics in results.items():
            print(filename, method, metrics["known_hits_at_5"], metrics["known_hits_at_10"], metrics["known_dcg_at_10"])
    args.output.write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8",
    )


if __name__ == "__main__":
    main()
