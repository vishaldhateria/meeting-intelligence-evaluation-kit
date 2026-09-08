from __future__ import annotations

import re
from typing import Any

JsonObject = dict[str, Any]


def extract_insights(transcript: JsonObject) -> JsonObject:
    insights: list[JsonObject] = []
    patterns = [
        ("decision", re.compile(r"^Decision:\s*(.+)", re.IGNORECASE)),
        ("action", re.compile(r"^Action:\s*(.+?)\s+Owner:\s*(.+?)\s+Due:\s*(\d{4}-\d{2}-\d{2})\.?$", re.IGNORECASE)),
        ("risk", re.compile(r"^Risk:\s*(.+)", re.IGNORECASE)),
        ("question", re.compile(r"^Question:\s*(.+)", re.IGNORECASE)),
    ]
    for utterance in transcript.get("utterances", []):
        text = utterance["text"]
        for kind, pattern in patterns:
            match = pattern.match(text)
            if not match:
                continue
            groups = match.groups()
            insights.append({
                "id": f"b{len(insights)+1}", "type": kind, "text": groups[0].strip().rstrip("."),
                "owner": groups[1].strip() if kind == "action" and len(groups) > 1 and groups[1] else None,
                "due_date": groups[2] if kind == "action" and len(groups) > 2 else None,
                "evidence": [{"utterance_id": utterance["id"], "quote": text}],
            })
            break
    return {"meeting_id": transcript["meeting_id"], "insights": insights}
