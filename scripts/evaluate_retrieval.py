from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from escai.evaluation import ndcg_at_k, precision_at_k, recall_at_k, reciprocal_rank  # noqa: E402
from escai.retrieval import HybridRetriever  # noqa: E402
from escai.settings import get_settings  # noqa: E402


def main() -> None:
    qrels_path = ROOT / "evals" / "retrieval_qrels.jsonl"
    if not qrels_path.exists():
        raise SystemExit(
            "Missing evals/retrieval_qrels.jsonl. Create human-reviewed query-to-chunk relevance labels first."
        )
    cases = [json.loads(line) for line in qrels_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    if not cases:
        raise SystemExit("No evaluation cases found")

    retriever = HybridRetriever(get_settings())
    rows = []
    for case in cases:
        retrieved, stage, diagnostics = retriever.retrieve(
            case["query"], case["inject_type"], top_k=int(case.get("k", 5))
        )
        ids = [item.chunk_id for item in retrieved]
        relevant = set(case["relevant_chunk_ids"])
        k = int(case.get("k", 5))
        rows.append({
            "query_id": case.get("query_id", "unlabelled"),
            "inject_type": case["inject_type"],
            "retrieval_stage": stage,
            "precision_at_k": precision_at_k(ids, relevant, k),
            "recall_at_k": recall_at_k(ids, relevant, k),
            "mrr": reciprocal_rank(ids, relevant),
            "ndcg_at_k": ndcg_at_k(ids, relevant, k),
            "retrieved_chunk_ids": ids,
            "diagnostics": diagnostics,
        })

    metric_names = ("precision_at_k", "recall_at_k", "mrr", "ndcg_at_k")
    summary = {name: round(sum(row[name] for row in rows) / len(rows), 4) for name in metric_names}
    report = {
        "dataset": str(qrels_path.relative_to(ROOT)),
        "query_count": len(rows),
        "k": "per-query",
        "summary_macro_average": summary,
        "per_query": rows,
    }
    output = ROOT / "evals" / "retrieval_report.json"
    output.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps({"query_count": len(rows), "summary_macro_average": summary, "saved_to": str(output)}, indent=2))


if __name__ == "__main__":
    main()
