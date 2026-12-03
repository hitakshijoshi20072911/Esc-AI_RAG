from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from escai.evaluation import paper_composite  # noqa: E402

CRITERIA = (
    "hallucination_absence",
    "doctrine_accuracy",
    "format_compliance",
    "relevance",
    "consistency",
)


def main() -> None:
    annotations_path = ROOT / "evals" / "generation_annotations.jsonl"
    if not annotations_path.exists():
        raise SystemExit(
            "Missing evals/generation_annotations.jsonl. Add human-reviewed or clearly attributed judge scores first."
        )
    records = [json.loads(line) for line in annotations_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    if not records:
        raise SystemExit("No generation annotations found")

    scored = []
    for record in records:
        missing = [key for key in CRITERIA if key not in record]
        if missing:
            raise SystemExit(f"Annotation {record.get('run_id', 'unknown')} missing: {missing}")
        score = paper_composite(*(float(record[key]) for key in CRITERIA))
        scored.append({"run_id": record.get("run_id"), "inject_type": record.get("inject_type"), "composite": score,
                       "deterministic_flags": record.get("deterministic_flags", [])})

    flag_counts: dict[str, int] = {}
    flagged_runs = 0
    for item in scored:
        flags = item["deterministic_flags"]
        if flags:
            flagged_runs += 1
        for flag in flags:
            flag_counts[flag] = flag_counts.get(flag, 0) + 1

    report = {
        "annotation_count": len(scored),
        "mean_paper_composite": round(sum(item["composite"] for item in scored) / len(scored), 4),
        "fraction_with_any_deterministic_flag": round(flagged_runs / len(scored), 4),
        "diagnostic_occurrences": flag_counts,
        "scored_records": scored,
        "note": "Scores are only as independent and reliable as the stated annotator/judge. Do not compare to paper results unless protocol and test set match.",
    }
    output_path = ROOT / "evals" / "generation_report.json"
    output_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps({key: report[key] for key in ("annotation_count", "mean_paper_composite", "fraction_with_any_deterministic_flag", "diagnostic_occurrences")}, indent=2))
    print(f"Saved: {output_path}")


if __name__ == "__main__":
    main()
