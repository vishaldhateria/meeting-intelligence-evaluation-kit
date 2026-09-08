# Privacy and data handling

This repository contains synthetic meetings only. Never paste real employer, customer, patient, employee, sales, or production transcripts into examples or issues.

## Production adaptation

1. Establish purpose, lawful basis, retention, residency and access policy before ingestion.
2. Obtain notice/consent where required; support recording indicators and opt-out paths.
3. Minimize at collection: redact contact details, secrets, credentials, health/financial data and irrelevant conversation.
4. Encrypt in transit/at rest; separate tenant keys and enforce least privilege.
5. Keep raw audio/transcripts on a shorter retention schedule than derived metrics.
6. Log access and deletion; propagate deletion to indexes, caches, backups and model stores.
7. Prohibit training or vendor reuse unless explicitly contracted and disclosed.
8. Evaluate re-identification, prompt injection in transcript text, cross-tenant retrieval and insider access.

Evidence links can amplify exposure. Authorize transcript snippets independently from insight metadata. A hidden UI element is not access control.
