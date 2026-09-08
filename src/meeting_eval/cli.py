from __future__ import annotations

import argparse
import json
from collections.abc import Sequence
from pathlib import Path

from .baseline import extract_insights
from .evaluator import evaluate_prediction
from .io import load_json, validate_evidence


def parser() -> argparse.ArgumentParser:
    root = argparse.ArgumentParser(prog="meeting-eval")
    commands = root.add_subparsers(dest="command", required=True)
    baseline = commands.add_parser("baseline")
    baseline.add_argument("--transcript", type=Path, required=True)
    baseline.add_argument("--output", type=Path, required=True)
    evaluate = commands.add_parser("evaluate")
    evaluate.add_argument("--gold", type=Path, required=True)
    evaluate.add_argument("--prediction", type=Path, required=True)
    evaluate.add_argument("--transcript", type=Path)
    evaluate.add_argument("--output", type=Path, required=True)
    return root


def main(argv: Sequence[str] | None = None) -> int:
    args = parser().parse_args(argv)
    if args.command == "baseline":
        result = extract_insights(load_json(args.transcript))
    else:
        prediction = load_json(args.prediction)
        if args.transcript:
            validate_evidence(prediction, load_json(args.transcript))
        result = evaluate_prediction(load_json(args.gold), prediction)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, sort_keys=True))
    return 0


def entrypoint() -> None:
    raise SystemExit(main())
