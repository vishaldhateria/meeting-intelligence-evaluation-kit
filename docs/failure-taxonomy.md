# Failure taxonomy

| Code | Failure | Example | Detection |
|---|---|---|---|
| F01 | Hallucinated insight | Adds an unspoken launch decision | No supporting utterance |
| F02 | Proposal promoted | “Could” becomes “we decided” | Modality review |
| F03 | Missed commitment | Explicit action omitted | False negative |
| F04 | Invented owner | “Team” mapped to a person | Compare evidence |
| F05 | Invented due date | Urgency converted into a date | Compare evidence |
| F06 | Wrong type | Risk labeled decision | Type mismatch |
| F07 | Evidence drift | Quote altered or unrelated | Verbatim validator |
| F08 | Over-merging | Two commitments collapsed | Evidence/acceptance audit |
| F09 | Fragmentation | One decision duplicated | Duplicate review |
| F10 | Speaker confusion | Commitment assigned to speaker not owner | Transcript audit |
| F11 | Negation loss | “Not approved” becomes approved | Fidelity review |
| F12 | Sensitive-data echo | Personal data copied unnecessarily | Privacy scan |

Report failures by code and severity. Security/privacy failures are release blockers even if aggregate accuracy is high.
