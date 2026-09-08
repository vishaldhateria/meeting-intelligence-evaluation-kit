#!/usr/bin/env bash
set -euo pipefail
uv run --with pytest --with ruff --with mypy pytest -q
uv run --with ruff ruff check src tests
uv run --with mypy mypy src
uv run meeting-eval baseline --transcript examples/transcripts/planning.json --output build/prediction.json
uv run meeting-eval evaluate --gold examples/gold/planning.json --prediction build/prediction.json --transcript examples/transcripts/planning.json --output build/report.json
python scripts/scan_secrets.py .
