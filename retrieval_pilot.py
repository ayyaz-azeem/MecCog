"""Compare retrieval rankings on a small, labeled MecCog search pool."""

import argparse
from pathlib import Path
import json


ROOT = Path(__file__).parent / ".mec-work"
DATA = ROOT / "retrieval-pilot-20261216.json"
MODEL = ROOT / "medcpt-71caf65"


def reciprocal_rank(document):
    return sum(1 / (60 + rank) for rank in document["ranks"].values())


def ranking_summary(documents):
    return {
        "known_hits_at_5": sum(doc["relevant"] for doc in documents[:5]),
        "known_hits_at_10": sum(doc["relevant"] for doc in documents[:10]),
        "top_10": [
            {"title": doc["title"], "url": doc["url"], "known_relevant": doc["relevant"]}
            for doc in documents[:10]
        ],
    }


def score_pairs(query, documents, torch, tokenizer, model):
    scores = []
    with torch.inference_mode():
        for start in range(0, len(documents), 8):
            batch = documents[start:start + 8]
            passages = [doc["title"] + "\n" + doc["snippet"] for doc in batch]
            inputs = tokenizer(
                [query] * len(batch), passages, truncation="only_second",
                padding=True, max_length=384, return_tensors="pt",
            )
            scores.extend(model(**inputs).logits.squeeze(1).tolist())
    return scores


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fusion-only", action="store_true")
    parser.add_argument("--input", type=Path, default=DATA)
    parser.add_argument("--model-dir", type=Path, default=MODEL)
    options = parser.parse_args()
    data = json.loads(options.input.read_text(encoding="utf-8-sig"))
    if not options.fusion_only:
        import torch
        from transformers import AutoModelForSequenceClassification, AutoTokenizer

        torch.set_num_threads(4)
        tokenizer = AutoTokenizer.from_pretrained(options.model_dir, local_files_only=True)
        model = AutoModelForSequenceClassification.from_pretrained(options.model_dir, local_files_only=True)
        model.eval()
    report = {}
    for hypothesis, pool in data.items():
        docs = pool["documents"]
        baseline = hypothesis + "b"
        single_query = sorted(
            (doc for doc in docs if baseline in doc["ranks"]),
            key=lambda doc: doc["ranks"][baseline],
        )
        fused = sorted(docs, key=reciprocal_rank, reverse=True)
        result = report[hypothesis] = {
            "documents": len(docs),
            "known_papers": pool["knownLabels"],
            "single_query": ranking_summary(single_query),
            "rank_fusion": ranking_summary(fused),
        }
        if not options.fusion_only:
            scores = score_pairs(pool["query"], docs, torch, tokenizer, model)
            reranked = sorted(zip(scores, docs), key=lambda pair: pair[0], reverse=True)
            result["MedCPT"] = ranking_summary([doc for _, doc in reranked])
    output = options.input.parent / (
        "retrieval-fusion-results.json" if options.fusion_only else "retrieval-medcpt-results.json"
    )
    output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    for h, results in report.items():
        print(h, "documents", results["documents"], "known papers", results["known_papers"])
        for name, entry in results.items():
            if isinstance(entry, dict):
                print(" ", name, "known hits at 5/10", entry["known_hits_at_5"], entry["known_hits_at_10"])


if __name__ == "__main__":
    main()

