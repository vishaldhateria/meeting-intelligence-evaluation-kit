# Evaluation rubric

## Automated score

| Dimension | Weight | Definition |
|---|---:|---|
| Extraction F1 | 80% | Exact set match over `(type, normalized text, owner, due_date)` |
| Evidence coverage | 20% | Share of predicted insights with at least one evidence link |

A perfect score is 1.0. Report component scores; never compare only the aggregate. Exact matching makes regression changes obvious but under-credits valid paraphrases.

## Human audit (0–2 each)

1. **Fidelity:** 0 contradicted/unsupported; 1 partly supported; 2 fully supported.
2. **Modality:** 0 proposal presented as decision; 1 ambiguous; 2 correct distinction.
3. **Accountability:** 0 invented owner/date; 1 unresolved hidden; 2 explicit or visibly null.
4. **Evidence usability:** 0 cannot locate; 1 link is broad; 2 verbatim, minimal, correct.
5. **Clarity:** 0 changes meaning; 1 verbose/ambiguous; 2 concise and actionable.

Use two reviewers on consequential datasets. Record disagreements and adjudication; do not silently rewrite gold labels.
