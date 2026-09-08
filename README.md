# Meeting Intelligence Evaluation Kit

> **PRIVATE REVIEW ARTIFACT — NOT APPROVED FOR PUBLIC RELEASE**

A runnable, vendor-neutral reference for evaluating whether meeting intelligence is useful **and traceable**. Every person, company, date, and statement is synthetic.

## Why this exists

Meeting summaries often blur proposals into decisions, invent owners, or provide no path back to source evidence. This kit makes those failures measurable using a strict JSON contract, verbatim evidence links, a deterministic regex baseline, and an explainable rubric.

## Quick start

```bash
uv sync --dev
uv run meeting-eval baseline --transcript examples/transcripts/planning.json --output build/prediction.json
uv run meeting-eval evaluate --gold examples/gold/planning.json --prediction build/prediction.json --transcript examples/transcripts/planning.json --output build/report.json
uv run pytest -q
```

The baseline intentionally recognizes explicit `Decision:`, `Action:`, `Risk:`, and `Question:` markers. It is a benchmark floor, not an LLM substitute. Scoring uses exact normalized tuples: type, text, owner, due date. Overall = 80% extraction F1 + 20% evidence coverage.

## Repository map

- `examples/transcripts/`: two synthetic, timestamped meetings
- `examples/gold/`: reviewed reference answer
- `schema/insight.schema.json`: evidence-linked output contract
- `src/meeting_eval/`: baseline, validation, scoring, CLI
- `docs/`: rubric, failure taxonomy, privacy and annotation guidance
- `tests/`: executable behavior and evidence-integrity checks

## Acceptance criteria

Predictions are deterministic JSON; every insight links to at least one source utterance with a verbatim quote; unsupported IDs and altered quotes fail validation; scoring reports precision, recall, F1, evidence coverage and error counts.

## Limits

Exact matching is deliberately conservative and does not measure semantic equivalence. The tiny fixtures establish mechanics, not production quality. Extend with synthetic paraphrases, disagreement, missing speakers, ASR corruption and inter-annotator adjudication before comparing models.
