from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .models import EvaluationError

JsonObject = dict[str, Any]


def load_json(path: Path) -> JsonObject:
    value: object = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise EvaluationError("top-level JSON must be an object")
    return value


def validate_evidence(prediction: JsonObject, transcript: JsonObject) -> None:
    utterances = {item["id"]: item["text"] for item in transcript["utterances"]}
    if prediction.get("meeting_id") != transcript.get("meeting_id"):
        raise EvaluationError("meeting_id mismatch")
    for insight in prediction.get("insights", []):
        if not insight.get("evidence"):
            raise EvaluationError("every insight requires evidence")
        for evidence in insight["evidence"]:
            utterance_id = evidence.get("utterance_id")
            if utterance_id not in utterances:
                raise EvaluationError(f"unknown utterance: {utterance_id}")
            if evidence.get("quote", "") not in utterances[utterance_id]:
                raise EvaluationError("evidence quote must be verbatim")
