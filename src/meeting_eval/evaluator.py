from __future__ import annotations

from typing import Any

JsonObject = dict[str, Any]


def _key(item: JsonObject) -> tuple[str, str, str, str]:
    return (
        str(item.get("type", "")), str(item.get("text", "")).casefold(),
        str(item.get("owner") or "").casefold(), str(item.get("due_date") or ""),
    )


def evaluate_prediction(gold: JsonObject, prediction: JsonObject) -> JsonObject:
    gold_keys = {_key(item) for item in gold.get("insights", [])}
    predicted_keys = {_key(item) for item in prediction.get("insights", [])}
    true_positive = len(gold_keys & predicted_keys)
    false_positive = len(predicted_keys - gold_keys)
    false_negative = len(gold_keys - predicted_keys)
    precision = true_positive / max(1, true_positive + false_positive)
    recall = true_positive / max(1, true_positive + false_negative)
    f1 = 0.0 if precision + recall == 0 else 2 * precision * recall / (precision + recall)
    evidence_coverage = sum(bool(item.get("evidence")) for item in prediction.get("insights", [])) / max(1, len(predicted_keys))
    return {
        "overall": round((0.8 * f1) + (0.2 * evidence_coverage), 4),
        "precision": round(precision, 4), "recall": round(recall, 4), "f1": round(f1, 4),
        "evidence_coverage": round(evidence_coverage, 4),
        "counts": {"true_positive": true_positive, "false_positive": false_positive, "false_negative": false_negative},
    }
