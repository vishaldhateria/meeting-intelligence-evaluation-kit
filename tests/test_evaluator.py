from __future__ import annotations

import json
from pathlib import Path

import pytest

from meeting_eval.evaluator import evaluate_prediction
from meeting_eval.io import load_json, validate_evidence
from meeting_eval.models import EvaluationError

FIXTURES = Path(__file__).parent.parent / "examples"


def test_perfect_prediction_scores_one() -> None:
    gold = load_json(FIXTURES / "gold" / "planning.json")
    result = evaluate_prediction(gold, gold)
    assert result["overall"] == 1.0
    assert result["counts"]["false_positive"] == 0
    assert result["counts"]["false_negative"] == 0


def test_baseline_is_deterministic_and_evaluable() -> None:
    from meeting_eval.baseline import extract_insights

    transcript = load_json(FIXTURES / "transcripts" / "planning.json")
    first = extract_insights(transcript)
    second = extract_insights(transcript)
    assert first == second
    assert first["meeting_id"] == transcript["meeting_id"]
    assert all(item["evidence"] for item in first["insights"])
    action = next(item for item in first["insights"] if item["type"] == "action")
    assert action["owner"] == "Jon Bell"
    assert action["due_date"] == "2030-04-15"


def test_unsupported_evidence_is_rejected() -> None:
    transcript = load_json(FIXTURES / "transcripts" / "planning.json")
    prediction = {
        "meeting_id": "planning-001",
        "insights": [{
            "id": "x1", "type": "decision", "text": "Invented",
            "owner": None, "due_date": None,
            "evidence": [{"utterance_id": "missing", "quote": "Invented"}],
        }],
    }
    with pytest.raises(EvaluationError, match="unknown utterance"):
        validate_evidence(prediction, transcript)


def test_quote_must_be_verbatim() -> None:
    transcript = load_json(FIXTURES / "transcripts" / "planning.json")
    prediction = {
        "meeting_id": "planning-001",
        "insights": [{
            "id": "x1", "type": "decision", "text": "Bad quote",
            "owner": None, "due_date": None,
            "evidence": [{"utterance_id": "u1", "quote": "not in source"}],
        }],
    }
    with pytest.raises(EvaluationError, match="verbatim"):
        validate_evidence(prediction, transcript)


def test_cli_writes_machine_readable_report(tmp_path: Path) -> None:
    from meeting_eval.cli import main

    output = tmp_path / "report.json"
    exit_code = main([
        "evaluate",
        "--gold", str(FIXTURES / "gold" / "planning.json"),
        "--prediction", str(FIXTURES / "gold" / "planning.json"),
        "--output", str(output),
    ])
    assert exit_code == 0
    assert json.loads(output.read_text())["overall"] == 1.0
